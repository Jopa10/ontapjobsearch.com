import { createHash, randomUUID } from "node:crypto";
import { Pool } from "pg";
import { leedsPilotPreferences, publicLeedsPilotEnabled, productionAlertUnsubscribeEnabled, leedsBrowserTestEnabled, leedsBrowserTestRecipient } from "./leeds-alert-pilot";
import { ALERT_SIGNUP_TEST_BRANCH, productionPrivateAlertEnabled, privateNeonRecipientAllowed } from "./private-job-alert-test";

type Env = Record<string, string | undefined>;
type Row = Record<string, unknown>;
type QueryResult = { rows: Row[]; rowCount?: number | null };
type DbClient = {
  query(text: string, values?: unknown[]): Promise<QueryResult>;
  release(): void;
};
export type AlertDbPool = { connect(): Promise<DbClient> };

export class AlertPreferenceLimitError extends Error {}

export type NeonAlertPreference = { role: string; location: string; salary: string; region?: string; preferenceId: string; signupJobId: string | null; signupJobPublicId: string | null };
export type NeonAlertSignup = { email: string; userId: string; userEmailId: string; subscriberId: string; preferences: NeonAlertPreference[] };

type Signup = {
  email: string; role: string; location: string; salary: string; region?: string;
  jobId: string; source: string; signupAttemptId: string; signupDevice: "mobile" | "laptop" | "unknown";
  consentText: string; consentVersion: string; consentSource: string;
};

const globalPool = globalThis as typeof globalThis & { __ontapAlertSignupPool?: Pool };

function requireAlertDatabase(env: Env, email: string, operation: "private" | "signup" | "unsubscribe" | "tracking" = "private"): string {
  if (leedsBrowserTestEnabled(env)) {
    if (!["signup","unsubscribe","tracking"].includes(operation) || (email && !leedsBrowserTestRecipient(env,email))) throw new Error("Unapproved test recipient.");
    const url=env.LEEDS_BROWSER_TEST_DATABASE_URL;
    if (!url) throw new Error("Isolated browser test database not configured.");
    const u=new URL(url);
    if (u.username!=="ontap_prod_email_web" || !/^ep-misty-tooth-zagkjvuz(?:-pooler)?\.c-2\.eu-west-2\.aws\.neon\.tech$/.test(u.hostname) ||
       u.pathname!=="/neondb" || !["require","verify-full"].includes(u.searchParams.get("sslmode")||"")) throw new Error("Isolated browser test database host required.");
    return url;
  }
  if (env.VERCEL_ENV === "production") {
    const allowed = (productionPrivateAlertEnabled(env) && privateNeonRecipientAllowed(env, email)) ||
      (operation === "signup" && publicLeedsPilotEnabled(env)) ||
      ((operation === "unsubscribe" || operation === "tracking") && productionAlertUnsubscribeEnabled(env));
    if (!allowed ||
        env.ONTAP_NEON_PROD_NEON_PROJECT_ID !== "curly-frog-14746520") {
      throw new Error("Production Neon alert access requires the approved private test.");
    }
    const url = env.ONTAP_NEON_PROD_EMAIL_DATABASE_URL;
    if (!url) throw new Error("Production Neon connection is not configured.");
    const parsed = new URL(url);
    if (parsed.username !== "ontap_prod_email_web" || !/^ep-green-sunset-zaycl73a(?:-pooler)?\.c-2\.eu-west-2\.aws\.neon\.tech$/.test(parsed.hostname) ||
        parsed.pathname !== "/neondb" ||
        !["require", "verify-full"].includes(parsed.searchParams.get("sslmode") || "")) {
      throw new Error("Production Neon connection must use the approved host and TLS.");
    }
    return url;
  }
  if (env.VERCEL_ENV !== "preview" || env.VERCEL_GIT_COMMIT_REF !== ALERT_SIGNUP_TEST_BRANCH) {
    throw new Error("Email-alert Neon writes are limited to the dedicated Preview test branch.");
  }
  if (env.ONTAP_EMAIL_PREVIEW_NEON_PROJECT_ID !== "withered-bread-65990253") {
    throw new Error("Email-alert writes are limited to the approved Preview Neon project.");
  }
  const url = env.ONTAP_EMAIL_PREVIEW_DATABASE_URL;
  if (!url) throw new Error("Preview Neon connection is not configured.");
  const parsed = new URL(url);
  if (!parsed.hostname.endsWith(".neon.tech") ||
      !["require", "verify-full"].includes(parsed.searchParams.get("sslmode") || "")) {
    throw new Error("Preview Neon connection must use TLS and the approved Neon host.");
  }
  return url;
}

function poolFor(url: string): AlertDbPool {
  globalPool.__ontapAlertSignupPool ??= new Pool({
    connectionString: url, max: 1, idleTimeoutMillis: 5_000, connectionTimeoutMillis: 8_000,
  });
  return globalPool.__ontapAlertSignupPool as unknown as AlertDbPool;
}

function normalized(value: string): string {
  return value.trim().replace(/\s+/g, " ").toLowerCase();
}

function preferenceKey(signup: Signup): string {
  return createHash("sha256").update(JSON.stringify([
    normalized(signup.role), normalized(signup.location), normalized(signup.salary),
  ])).digest("hex");
}

export async function saveJobAlertSignupToNeon(
  signup: Signup,
  { env, pool, now = () => new Date() }: { env: Env; pool?: AlertDbPool; now?: () => Date },
): Promise<{ userId: string; userEmailId: string; subscriberId: string; preferenceId: string; consentId: string; alertCount: number; unchanged: boolean }> {
  if (publicLeedsPilotEnabled(env) && !leedsPilotPreferences(signup)) throw new Error("Pilot preferences must be Leeds only.");
  const url = requireAlertDatabase(env, signup.email, "signup");
  const db = pool || poolFor(url);
  const connectStarted = performance.now();
  const client = await db.connect();
  const connectedAt = performance.now();
  const email = signup.email.trim().toLowerCase();
  const emailKey = normalized(email);
  const createdAt = now().toISOString();
  const key = preferenceKey(signup);
  const criteria = { role: signup.role.trim(), location: signup.location.trim(), salary: signup.salary.trim(), region: signup.region || null };
  const consentId = randomUUID();

  try {
    await client.query("BEGIN");
    await client.query("SELECT pg_advisory_xact_lock(hashtext($1))", [emailKey]);

    const identity = (await client.query(
      "SELECT id, user_id, alert_status FROM ontap_shadow.user_emails WHERE email_key = $1 FOR UPDATE", [emailKey],
    )).rows[0];
    let userId: string;
    let userEmailId: string;
    const wasActive = identity?.alert_status === "active";

    if (identity) {
      userId = String(identity.user_id);
      userEmailId = String(identity.id);
      await client.query(
        "UPDATE ontap_shadow.user_emails SET email = $2, alert_status = 'pending', updated_at = $3 WHERE id = $1",
        [userEmailId, email, createdAt],
      );
    } else {
      userId = randomUUID();
      userEmailId = randomUUID();
      await client.query("INSERT INTO ontap_shadow.users (id, created_at) VALUES ($1, $2)", [userId, createdAt]);
      await client.query(
        "INSERT INTO ontap_shadow.user_emails (id, user_id, email, email_key, alert_status, created_at, updated_at) VALUES ($1, $2, $3, $4, 'pending', $5, $5)",
        [userEmailId, userId, email, emailKey, createdAt],
      );
    }

    const subscriber = (await client.query(
      "INSERT INTO ontap_shadow.subscribers (id, email, email_key, status, created_at, updated_at, user_id, user_email_id) " +
      "VALUES ($1, $2, $3, 'pending', $4, $4, $5, $6) " +
      "ON CONFLICT (email_key) DO UPDATE SET email = EXCLUDED.email, status = 'pending', updated_at = EXCLUDED.updated_at " +
      "WHERE ontap_shadow.subscribers.user_id = EXCLUDED.user_id RETURNING id",
      [randomUUID(), email, emailKey, createdAt, userId, userEmailId],
    )).rows[0];
    if (!subscriber) throw new Error("The alert address is already linked to a different user record.");
    const subscriberId = String(subscriber.id);

    const job = (await client.query("SELECT id FROM ontap_shadow.jobs WHERE public_id = $1", [signup.jobId])).rows[0];
    const signupJobId = job ? String(job.id) : null;

    const currentPreferences = (await client.query(
      "SELECT id, preference_key, criteria FROM ontap_shadow.subscriber_preferences WHERE subscriber_id = $1 AND active = true FOR UPDATE",
      [subscriberId],
    )).rows;
    const currentPreference = currentPreferences.find(row => String(row.preference_key) === key);
    if (!currentPreference && currentPreferences.length >= 10) {
      throw new AlertPreferenceLimitError("You already have 10 saved alerts. Your existing alerts have been kept.");
    }
    const savedCriteriaRaw = currentPreference?.criteria;
    const savedCriteriaValue = typeof savedCriteriaRaw === "string" ? JSON.parse(savedCriteriaRaw) : savedCriteriaRaw;
    const savedCriteria = savedCriteriaValue && typeof savedCriteriaValue === "object" && !Array.isArray(savedCriteriaValue)
      ? savedCriteriaValue as Record<string, unknown>
      : null;
    const unchanged = Boolean(wasActive && currentPreference && savedCriteria &&
      String(savedCriteria.role || "") === criteria.role &&
      String(savedCriteria.location || "") === criteria.location &&
      String(savedCriteria.salary || "") === criteria.salary &&
      String(savedCriteria.region || "") === String(criteria.region || ""));

    const preference = (await client.query(
      "INSERT INTO ontap_shadow.subscriber_preferences " +
      "(id, subscriber_id, user_id, preference_key, criteria, signup_job_id, signup_job_public_id, active, created_at, updated_at) " +
      "VALUES ($1, $2, $3, $4, $5::jsonb, $6, $7, true, $8, $8) " +
      "ON CONFLICT (subscriber_id, preference_key) DO UPDATE SET user_id = EXCLUDED.user_id, criteria = EXCLUDED.criteria, " +
      "signup_job_id = COALESCE(EXCLUDED.signup_job_id, ontap_shadow.subscriber_preferences.signup_job_id), " +
      "signup_job_public_id = EXCLUDED.signup_job_public_id, active = true, updated_at = EXCLUDED.updated_at RETURNING id",
      [randomUUID(), subscriberId, userId, key, JSON.stringify(criteria), signupJobId, signup.jobId, createdAt],
    )).rows[0];
    if (!preference) throw new Error("The alert preference could not be saved.");

    const consent = (await client.query(
      "INSERT INTO ontap_shadow.consent_history " +
      "(id, subscriber_id, user_email_id, purpose, action, wording_version, wording_text, source, occurred_at, evidence, idempotency_key, signup_device) " +
      "VALUES ($1, $2, $3, 'cpc_job_alerts', 'granted', $4, $5, $6, $7, $8::jsonb, $9, $10) " +
      "ON CONFLICT (idempotency_key) DO NOTHING RETURNING id",
      [consentId, subscriberId, userEmailId, signup.consentVersion, signup.consentText, signup.consentSource, createdAt,
        JSON.stringify({ signupAttemptId: signup.signupAttemptId, sourceJobPublicId: signup.jobId, preferenceKey: key }),
        signup.signupAttemptId, signup.signupDevice],
    )).rows[0];
    await client.query("COMMIT");

    return {
      userId, userEmailId, subscriberId, preferenceId: String(preference.id),
      consentId: consent ? String(consent.id) : consentId,
      alertCount: currentPreferences.length + (currentPreference ? 0 : 1), unchanged,
    };
  } catch (error) {
    await client.query("ROLLBACK").catch(() => undefined);
    throw error;
  } finally {
    client.release();
    console.info("Job alert Neon timing", { operation: "signup-save", connectMs: Math.round(connectedAt - connectStarted), transactionMs: Math.round(performance.now() - connectedAt), region: env.VERCEL_REGION || "unknown" });
  }
}

export async function getJobAlertPreferencesFromNeon(
  email: string,
  { env, pool }: { env: Env; pool?: AlertDbPool },
): Promise<NeonAlertSignup | null> {
  const url = requireAlertDatabase(env, email);
  const client = await (pool || poolFor(url)).connect();
  const emailKey = normalized(email);
  try {
    const rows = (await client.query(
      "SELECT ue.email, ue.user_id, ue.id AS user_email_id, s.id AS subscriber_id, " +
      "p.id AS preference_id, p.criteria, p.signup_job_id, p.signup_job_public_id " +
      "FROM ontap_shadow.user_emails ue " +
      "JOIN ontap_shadow.subscribers s ON s.user_email_id = ue.id AND s.user_id = ue.user_id " +
      "JOIN ontap_shadow.subscriber_preferences p ON p.subscriber_id = s.id AND p.user_id = ue.user_id " +
      "JOIN LATERAL (SELECT c.action FROM ontap_shadow.consent_history c " +
      "WHERE c.user_email_id = ue.id AND c.purpose = 'cpc_job_alerts' " +
      "ORDER BY c.occurred_at DESC, c.id DESC LIMIT 1) latest_consent ON latest_consent.action = 'granted' " +
      "WHERE ue.email_key = $1 AND ue.alert_status = 'active' AND s.status = 'active' AND p.active = true " +
      "ORDER BY p.created_at, p.id LIMIT 10",
      [emailKey],
    )).rows;
    if (!rows.length) return null;
    const preferences = rows.map(row => {
      const rawCriteria = typeof row.criteria === "string" ? JSON.parse(row.criteria) : row.criteria;
      const criteria = rawCriteria && typeof rawCriteria === "object" && !Array.isArray(rawCriteria)
        ? rawCriteria as Record<string, unknown>
        : null;
      if (!criteria || typeof criteria.role !== "string" || !criteria.role.trim() ||
          typeof criteria.location !== "string" || !criteria.location.trim() ||
          typeof criteria.salary !== "string" ||
          (criteria.region != null && typeof criteria.region !== "string")) {
        throw new Error("Saved Neon alert preferences are invalid.");
      }
      return {
        role: criteria.role, location: criteria.location, salary: criteria.salary,
        ...(typeof criteria.region === "string" && criteria.region.trim() ? { region: criteria.region.trim() } : {}),
        preferenceId: String(row.preference_id), signupJobId: row.signup_job_id ? String(row.signup_job_id) : null,
        signupJobPublicId: row.signup_job_public_id ? String(row.signup_job_public_id) : null,
      };
    });
    const first = rows[0];
    return { email: String(first.email), userId: String(first.user_id), userEmailId: String(first.user_email_id),
      subscriberId: String(first.subscriber_id), preferences };
  } finally {
    client.release();
  }
}

export async function unsubscribeJobAlertInNeon(
  email: string,
  { env, pool, now = () => new Date() }: { env: Env; pool?: AlertDbPool; now?: () => Date },
): Promise<void> {
  const url = requireAlertDatabase(env, email, "unsubscribe");
  const connectStarted = performance.now();
  const client = await (pool || poolFor(url)).connect();
  const connectedAt = performance.now();
  const emailKey = normalized(email);
  try {
    await client.query("BEGIN");
    await client.query("SELECT pg_advisory_xact_lock(hashtext($1))", [emailKey]);
    const row = (await client.query(
      "SELECT ue.id AS user_email_id, s.id AS subscriber_id, c.id AS latest_consent_id, " +
      "c.action AS latest_consent_action, c.wording_version, c.wording_text " +
      "FROM ontap_shadow.user_emails ue JOIN ontap_shadow.subscribers s ON s.user_email_id = ue.id " +
      "LEFT JOIN LATERAL (SELECT id, action, wording_version, wording_text FROM ontap_shadow.consent_history " +
      "WHERE user_email_id = ue.id AND purpose = 'cpc_job_alerts' ORDER BY occurred_at DESC, id DESC LIMIT 1) c ON true " +
      "WHERE ue.email_key = $1 FOR UPDATE OF ue, s",
      [emailKey],
    )).rows[0];
    if (!row) { await client.query("COMMIT"); return; }
    const occurredAt = now().toISOString();
    await client.query(
      "UPDATE ontap_shadow.user_emails SET alert_status = 'unsubscribed', updated_at = $2 WHERE id = $1",
      [row.user_email_id, occurredAt],
    );
    await client.query(
      "UPDATE ontap_shadow.subscribers SET status = 'unsubscribed', updated_at = $2 WHERE id = $1",
      [row.subscriber_id, occurredAt],
    );
    await client.query(
      "UPDATE ontap_shadow.subscriber_preferences SET active = false, updated_at = $2 WHERE subscriber_id = $1",
      [row.subscriber_id, occurredAt],
    );
    if (row.latest_consent_action === "granted" && row.latest_consent_id) {
      const id = randomUUID();
      const key = "withdrawn:" + String(row.latest_consent_id);
      await client.query(
        "INSERT INTO ontap_shadow.consent_history " +
        "(id, subscriber_id, user_email_id, purpose, action, wording_version, wording_text, source, occurred_at, evidence, idempotency_key, signup_device) " +
        "SELECT $1, $2, $3, 'cpc_job_alerts', 'withdrawn', $4, $5, 'job_alerts_unsubscribe', $6, jsonb_build_object('withdrawsConsentId', $7::text), $8, 'unknown' " +
        "WHERE NOT EXISTS (SELECT 1 FROM ontap_shadow.consent_history WHERE idempotency_key = $8)",
        [id, row.subscriber_id, row.user_email_id, row.wording_version || "v1",
          row.wording_text || "Job-alert email consent withdrawn by unsubscribe link.", occurredAt,
          row.latest_consent_id, key],
      );
    }
    await client.query("COMMIT");
  } catch (error) {
    await client.query("ROLLBACK").catch(() => undefined);
    throw error;
  } finally {
    client.release();
    console.info("Job alert Neon timing", { operation: "unsubscribe", connectMs: Math.round(connectedAt - connectStarted), transactionMs: Math.round(performance.now() - connectedAt), region: env.VERCEL_REGION || "unknown" });
  }
}

export async function activateJobAlertSignupInNeon(
  email: string,
  { env, pool }: { env: Env; pool?: AlertDbPool },
): Promise<void> {
  const url = requireAlertDatabase(env, email, "signup");
  const connectStarted = performance.now();
  const client = await (pool || poolFor(url)).connect();
  const connectedAt = performance.now();
  const emailKey = normalized(email);
  try {
    await client.query("BEGIN");
    await client.query(
      "UPDATE ontap_shadow.user_emails SET alert_status = 'active', updated_at = now() WHERE email_key = $1",
      [emailKey],
    );
    const result = await client.query(
      "UPDATE ontap_shadow.subscribers SET status = 'active', updated_at = now() WHERE email_key = $1 AND status = 'pending'",
      [emailKey],
    );
    if (result.rowCount !== 1) throw new Error("The saved alert could not be activated in Preview Neon.");
    await client.query("COMMIT");
  } catch (error) {
    await client.query("ROLLBACK").catch(() => undefined);
    throw error;
  } finally {
    client.release();
    console.info("Job alert Neon timing", { operation: "signup-activate", connectMs: Math.round(connectedAt - connectStarted), transactionMs: Math.round(performance.now() - connectedAt), region: env.VERCEL_REGION || "unknown" });
  }
}

export async function recordRecommendationActivity(
  send: string, job: string, event: "email_job_click" | "apply_click", env: Env,
): Promise<boolean> {
  const client = await poolFor(requireAlertDatabase(env, "jpbt801@gmail.com", "tracking")).connect();
  try {
    const result = await client.query(
      `INSERT INTO ontap_shadow.activity_events
        (id,event_type,occurred_at,subscriber_id,recommendation_id,job_id,user_id,user_email_id,referrer_category,provider_event_id)
       SELECT $1,$2,now(),r.subscriber_id,r.id,r.recommended_job_id,r.user_id,r.user_email_id,'email',$3 || ':' || r.id::text
       FROM ontap_shadow.job_recommendations r
       JOIN ontap_shadow.emails_sent e ON e.id=r.email_id AND e.user_email_id=r.user_email_id
       JOIN ontap_shadow.user_emails ue ON ue.id=r.user_email_id AND (ue.email_key='jpbt801@gmail.com' OR r.reason IN ('leeds_public_alert_match','leeds_public_manual_addition'))
       JOIN ontap_shadow.jobs j ON j.id=r.recommended_job_id
       WHERE e.idempotency_key=$4 AND e.status='sent' AND j.public_id=$5
       ON CONFLICT (provider_event_id) DO NOTHING`,
       [randomUUID(),event,"email-rec:"+event,send,job]);
    return result.rowCount === 1;
  } finally { client.release(); }
}

/** Fixed private recipient; the database function enforces consent and the window lock. */
export async function privateAlertDashboard(email: string, sha: string, ids: string[] | null, env: Env): Promise<unknown> {
  const url = requireAlertDatabase(env, email);
  const client = await poolFor(url).connect();
  try {
    const result = await client.query("SELECT ontap_shadow.private_alert_dashboard($1::text,$2::text[]) AS dashboard", [sha, ids]);
    return result.rows[0]?.dashboard;
  } finally { client.release(); }
}

/** Use the same approved Production host and limited web role; no public database access outside the pilot. */
export async function leedsPilotDbClient(env: Env): Promise<DbClient> {
  if (!publicLeedsPilotEnabled(env)) throw new Error("Leeds pilot disabled.");
  return poolFor(requireAlertDatabase(env, "", "signup")).connect();
}

import { createHmac, randomBytes } from "node:crypto";
import { leedsPilotDbClient } from "./neon-email-alerts";
import { leedsPilotPreferences, publicLeedsPilotEnabled, leedsBrowserTestEnabled, leedsBrowserTestRecipient, leedsPilotOrigin } from "./leeds-alert-pilot";

type Env = Record<string, string | undefined>;
export type PendingLeedsSignup = {
  email: string; role: string; location: string; salary: string; jobId: string; source: string;
  signupAttemptId: string; signupDevice: "mobile" | "laptop" | "unknown";
};
export class PilotRateLimitError extends Error {}
const tokenPattern = /^[a-f0-9]{64}$/;
const hash = (value: string, secret: string) => createHmac("sha256", secret).update(value).digest("hex");

export function pilotClientKey(headers: Headers): string {
  // Vercel overwrites x-vercel-forwarded-for. Never accept a user-supplied x-forwarded-for chain.
  const value = headers.get("x-vercel-forwarded-for")?.trim() || "unknown";
  return value.length <= 128 ? value : "unknown";
}

export async function requestLeedsSignup(signup: PendingLeedsSignup, clientKey: string, env: Env) {
  const secret = env.JOB_ALERTS_UNSUBSCRIBE_SECRET;
  if (!secret || !publicLeedsPilotEnabled(env) || !leedsPilotPreferences(signup) ||
      !env.BREVO_API_KEY || !env.BREVO_SENDER_EMAIL) throw new Error("Pilot signup disabled.");
  if (leedsBrowserTestEnabled(env) && !leedsBrowserTestRecipient(env,signup.email)) throw new Error("Unapproved test inbox.");
  const token = randomBytes(32).toString("hex");
  const tokenHash = hash("leeds-token:" + token, secret);
  const emailHash = hash("leeds-address:" + signup.email.toLowerCase(), secret);
  const clientHash = hash("leeds-client:" + clientKey, secret);
  const client = await leedsPilotDbClient(env);
  try {
    await client.query("BEGIN");
    // Serialize the pilot's small global request budget across serverless instances.
    await client.query("SELECT pg_advisory_xact_lock(hashtext('ontap-leeds-public-signup-rate-v1'))");
    await client.query("DELETE FROM ontap_shadow.leeds_pilot_pending_signup WHERE created_at < now() - interval '24 hours'");
    const { rows } = await client.query(
      `SELECT count(*)::int AS total,
              count(*) FILTER (WHERE email_hash=$1)::int AS address_count,
              count(*) FILTER (WHERE client_hash=$2)::int AS client_count
       FROM ontap_shadow.leeds_pilot_pending_signup WHERE created_at >= now() - interval '24 hours'`,
      [emailHash, clientHash],
    );
    if (Number(rows[0]?.total) >= 100 || Number(rows[0]?.address_count) >= 3 || Number(rows[0]?.client_count) >= 15) {
      throw new PilotRateLimitError("Too many alert requests. Please try again tomorrow.");
    }
    await client.query(
      `INSERT INTO ontap_shadow.leeds_pilot_pending_signup
       (token_hash,email_hash,client_hash,payload,expires_at)
       VALUES ($1,$2,$3,$4::jsonb,now()+interval '2 hours')`,
      [tokenHash,emailHash,clientHash,JSON.stringify(signup)],
    );
    await client.query("COMMIT");
  } catch (error) {
    await client.query("ROLLBACK").catch(() => undefined);
    throw error;
  } finally { client.release(); }
  const link = leedsPilotOrigin(env) + "/api/job-alerts/leeds-confirm?token=" + token;
  const response = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST", headers: {"api-key":env.BREVO_API_KEY,"content-type":"application/json"},
    body: JSON.stringify({
      sender:{name:"Ontap Jobs",email:env.BREVO_SENDER_EMAIL},to:[{email:signup.email}],
      subject:"Confirm your Ontap Leeds job alert",
      textContent:"Confirm your requested Leeds job alert: " + link + "\nIf you did not request this, ignore this email. The link expires in two hours.",
      htmlContent:'<p>Confirm your requested Leeds job alert:</p><p><a href="' + link + '">Confirm your email address</a></p><p>If you did not request this, ignore this email. The link expires in two hours.</p>',
    }),
    signal:AbortSignal.timeout(8000),cache:"no-store",
  });
  if (!response.ok) throw new Error("Confirmation request could not be sent.");
}

export async function claimLeedsSignup(token: string, env: Env): Promise<PendingLeedsSignup | null> {
  const secret = env.JOB_ALERTS_UNSUBSCRIBE_SECRET;
  if (!secret || !publicLeedsPilotEnabled(env) || !tokenPattern.test(token)) return null;
  const client = await leedsPilotDbClient(env);
  try {
    const { rows } = await client.query(
      `WITH candidate AS MATERIALIZED (
         SELECT token_hash,payload FROM ontap_shadow.leeds_pilot_pending_signup
         WHERE token_hash=$1 AND claimed_at IS NULL AND expires_at>now() FOR UPDATE
       ), claimed AS (
         UPDATE ontap_shadow.leeds_pilot_pending_signup p SET claimed_at=now(),payload='{}'::jsonb
         FROM candidate c WHERE p.token_hash=c.token_hash RETURNING p.token_hash
       )
       SELECT c.payload FROM candidate c JOIN claimed ON claimed.token_hash=c.token_hash`,
      [hash("leeds-token:" + token,secret)],
    );
    return (rows[0]?.payload as PendingLeedsSignup | undefined) || null;
  } finally { client.release(); }
}

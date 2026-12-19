// Public pilot only. No contact roster is logged, persisted as an artifact, or read from Brevo.
import { Pool } from "pg";
import { randomUUID } from "node:crypto";

const env = process.env;
if (env.GITHUB_REF !== "refs/heads/main" ||
    env.GITHUB_WORKFLOW !== "Send Leeds public pilot alerts" ||
    env.CPC_JOB_ALERTS_LEEDS_PILOT_ENABLED !== "true" ||
    env.CPC_JOB_ALERTS_LEEDS_SENDER_READY !== "true" ||
    env.CPC_JOB_ALERTS_LIVE_ENABLED === "true" ||
    env.BREVO_JOB_ALERTS_LIST_ID !== "3" ||
    env.ONTAP_NEON_PROD_NEON_PROJECT_ID !== "curly-frog-14746520") {
  throw new Error("Leeds public sender disabled or wrong environment.");
}
const url = new URL(env.ONTAP_NEON_PROD_DATABASE_URL);
if (!/^ep-green-sunset-zaycl73a(?:-pooler)?\.c-2\.eu-west-2\.aws\.neon\.tech$/.test(url.hostname) ||
    url.pathname !== "/neondb" ||
    !["require", "verify-full"].includes(url.searchParams.get("sslmode") || "")) {
  throw new Error("Approved Production Neon host and TLS required.");
}
const pool = new Pool({ connectionString: url.href, max: 1, connectionTimeoutMillis: 8000 });
const eligibility = `
  FROM ontap_shadow.user_emails ue
  JOIN ontap_shadow.subscribers s ON s.user_email_id=ue.id AND s.user_id=ue.user_id
  JOIN ontap_shadow.subscriber_preferences p ON p.subscriber_id=s.id AND p.user_id=ue.user_id
  JOIN LATERAL (
    SELECT c.action, c.source FROM ontap_shadow.consent_history c
    WHERE c.user_email_id=ue.id AND c.purpose='cpc_job_alerts'
    ORDER BY c.occurred_at DESC,c.id DESC LIMIT 1
  ) consent ON consent.action='granted' AND consent.source='leeds_public_pilot_signup'
  WHERE ue.alert_status='active' AND s.status='active' AND p.active
    AND ue.email_key <> 'jpbt801@gmail.com'
    AND lower(trim(p.criteria->>'location'))='leeds'
    AND coalesce(trim(p.criteria->>'region'),'')=''
`;
let input = "";
for await (const chunk of process.stdin.setEncoding("utf8")) input += chunk;
const payload = JSON.parse(input);
const client = await pool.connect();
try {
  if (payload.action === "window") {
    const { date, sha } = payload;
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !/^[a-f0-9]{40}$/.test(sha)) throw new Error("Invalid window receipt.");
    await client.query("BEGIN");
    await client.query("SELECT pg_advisory_xact_lock(hashtext($1))", ["ontap-leeds-window:" + date]);
    const opened = await client.query(`INSERT INTO ontap_shadow.leeds_pilot_windows(report_date,inventory_sha)
      VALUES ($1,$2) ON CONFLICT(report_date) DO NOTHING`, [date,sha]);
    const result = await client.query(`SELECT inventory_sha,status,opened_at+interval '1 hour' AS deadline
      FROM ontap_shadow.leeds_pilot_windows WHERE report_date=$1`, [date]);
    const row=result.rows[0];
    if (!row || row.inventory_sha!==sha) throw new Error("Window inventory changed.");
    await client.query("COMMIT");
    console.log(JSON.stringify({status:row.status,deadline:row.deadline,newWindow:opened.rowCount===1}));
  } else if (payload.action === "close") {
    const {date,sha}=payload;
    await client.query("BEGIN");
    await client.query("SELECT pg_advisory_xact_lock(hashtext($1))", ["ontap-leeds-window:" + date]);
    const result=await client.query(`UPDATE ontap_shadow.leeds_pilot_windows SET status='closed',closed_at=coalesce(closed_at,now())
      WHERE report_date=$1 AND inventory_sha=$2 AND (status='closed' OR opened_at+interval '1 hour'<=now()) RETURNING report_date`, [date,sha]);
    if (result.rowCount!==1) throw new Error("Window not yet closed or receipt changed.");
    await client.query("COMMIT");
    console.log("closed");
  } else if (payload.action === "read") {
    const result = await client.query(`
      SELECT ue.email,ue.user_id,ue.id AS user_email_id,s.id AS subscriber_id,
             p.id AS preference_id,p.criteria
      ${eligibility}
      ORDER BY s.id,p.created_at,p.id LIMIT 2001
    `);
    if (result.rows.length > 2000) throw new Error("Pilot roster exceeds configured safety limit.");
    const roster = new Map();
    for (const row of result.rows) {
      const key = String(row.user_email_id);
      if (!roster.has(key)) roster.set(key, {
        email: row.email, userId: String(row.user_id), userEmailId: key,
        subscriberId: String(row.subscriber_id), preferences: [],
      });
      roster.get(key).preferences.push({ ...row.criteria, preferenceId: String(row.preference_id) });
    }
    if (roster.size > 200 || [...roster.values()].some(x => x.preferences.length > 10)) {
      throw new Error("Pilot roster exceeds configured safety limit.");
    }
    if (payload.date) {
      const manual=await client.query(`SELECT m.user_email_id,m.public_job_id FROM ontap_shadow.leeds_pilot_manual_selections m
        JOIN ontap_shadow.leeds_pilot_windows w ON w.report_date=m.report_date
        WHERE w.report_date=$1 AND w.inventory_sha=$2 AND w.status='closed' ORDER BY m.public_job_id`,[payload.date,payload.sha]);
      for (const row of manual.rows) {
        const recipient=roster.get(String(row.user_email_id));
        if (recipient) (recipient.manualIds ??= []).push(row.public_job_id);
      }
    }
    console.log(JSON.stringify([...roster.values()]));
  } else if (payload.action === "reserve") {
    const { recipient, key, matches, date, sha } = payload;
    if (!Array.isArray(matches) || matches.length < 1 || matches.length > 20) throw new Error("Invalid match list.");
    await client.query("BEGIN");
    const window=await client.query("SELECT 1 FROM ontap_shadow.leeds_pilot_windows WHERE report_date=$1 AND inventory_sha=$2 AND status='closed'",[date,sha]);
    if (window.rowCount!==1) throw new Error("Verified closed window required.");
    const active = await client.query(`
      SELECT p.id,p.criteria ${eligibility}
      AND s.id=$1 AND ue.user_id=$2 AND ue.id=$3 AND ue.email_key=$4
    `, [recipient.subscriberId,recipient.userId,recipient.userEmailId,recipient.email.toLowerCase()]);
    if (!active.rows.length) {
      await client.query("ROLLBACK");
      console.log("inactive");
    } else {
      const reserved = await client.query(`
        INSERT INTO ontap_shadow.emails_sent (id,subscriber_id,user_id,user_email_id,idempotency_key,status)
        VALUES ($1,$2,$3,$4,$5,'sending')
        ON CONFLICT (idempotency_key) DO NOTHING RETURNING id
      `, [randomUUID(),recipient.subscriberId,recipient.userId,recipient.userEmailId,key]);
      if (!reserved.rowCount) {
        await client.query("ROLLBACK");
        console.log("already-reserved");
      } else {
        for (const match of matches) {
          if (match.manual === true) {
            const inserted=await client.query(`
              INSERT INTO ontap_shadow.job_recommendations
                (id,email_id,subscriber_id,user_id,user_email_id,preference_id,signup_job_id,recommended_job_id,reason,matcher_revision,matching_evidence)
              SELECT $1,$2,$3,$4,$5,NULL,NULL,j.id,'leeds_public_manual_addition',$6,jsonb_build_object('public_job_id',j.public_id,'manual_selection',true)
              FROM ontap_shadow.leeds_pilot_manual_selections m
              JOIN ontap_shadow.jobs j ON j.public_id=m.public_job_id
              WHERE m.report_date=$7 AND m.user_email_id=$5 AND m.public_job_id=$8
                AND j.publication_status='published' AND lower(trim(j.location))='leeds'
            `,[randomUUID(),reserved.rows[0].id,recipient.subscriberId,recipient.userId,recipient.userEmailId,env.GITHUB_SHA,date,match.publicId]);
            if (inserted.rowCount!==1) throw new Error("Manual job ownership or publication check failed.");
            continue;
          }
          const current = active.rows.find(p => String(p.id) === match.preferenceId);
          const previous = recipient.preferences.find(p => p.preferenceId === match.preferenceId);
          if (!current || !previous || ["role","location","salary","region"].some(k => (current.criteria[k] || "") !== (previous[k] || ""))) {
            throw new Error("Saved preference changed; delivery withheld.");
          }
          const inserted = await client.query(`
            INSERT INTO ontap_shadow.job_recommendations
              (id,email_id,subscriber_id,user_id,user_email_id,preference_id,signup_job_id,recommended_job_id,
               reason,matcher_revision,matching_evidence)
            SELECT $1,$2,p.subscriber_id,p.user_id,$3,p.id,signup_job.id,j.id,
                   'leeds_public_alert_match',$4,jsonb_build_object('public_job_id',j.public_id)
            FROM ontap_shadow.subscriber_preferences p
            JOIN ontap_shadow.jobs j ON j.public_id=$5
            LEFT JOIN ontap_shadow.jobs signup_job ON signup_job.public_id=p.signup_job_public_id
            WHERE p.id=$6 AND p.subscriber_id=$7 AND p.user_id=$8 AND p.active
              AND j.publication_status='published' AND lower(trim(j.location))='leeds'
          `, [randomUUID(),reserved.rows[0].id,recipient.userEmailId,env.GITHUB_SHA,
               match.publicId,match.preferenceId,recipient.subscriberId,recipient.userId]);
          if (inserted.rowCount !== 1) throw new Error("Match ownership or publication check failed.");
        }
        await client.query("COMMIT");
        console.log("reserved");
      }
    }
  } else if (["sent","uncertain","failed"].includes(payload.action)) {
    const status = payload.action;
    const result = await client.query(`
      UPDATE ontap_shadow.emails_sent
      SET status=$1,provider_message_id=$2,sent_at=CASE WHEN $1='sent' THEN now() END,
          error_code=CASE WHEN $1='uncertain' THEN 'brevo_result_unconfirmed' WHEN $1='failed' THEN 'suppressed_before_delivery' END
      WHERE idempotency_key=$3 AND user_email_id=$4 AND status='sending'
    `, [status,payload.messageId || null,payload.key,payload.recipient.userEmailId]);
    if (result.rowCount !== 1) throw new Error("Reserved send could not be finalised.");
    console.log("recorded");
  } else throw new Error("Unknown public pilot operation.");
} catch (error) {
  await client.query("ROLLBACK");
  throw error;
} finally {
  client.release();
  await pool.end();
}

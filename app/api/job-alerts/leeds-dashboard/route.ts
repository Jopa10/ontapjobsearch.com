import { NextRequest, NextResponse } from "next/server";
import { privateBrowserAuthorized } from "@/lib/private-alert-browser";
import { leedsPilotDbClient } from "@/lib/neon-email-alerts";
import { leedsPilotJob, publicLeedsPilotEnabled } from "@/lib/leeds-alert-pilot";
import { getPublishedJobs, getPublishedJob } from "@/lib/published-jobs";

export const runtime="nodejs";
export const dynamic="force-dynamic";
const response=(data:unknown,status=200)=>NextResponse.json(data,{status,headers:{"Cache-Control":"private, no-store"}});
const today=()=>new Intl.DateTimeFormat("en-CA",{timeZone:"Europe/London",year:"numeric",month:"2-digit",day:"2-digit"}).format(new Date());
const sha=()=>process.env.VERCEL_GIT_COMMIT_SHA||process.env.VERCEL_DEPLOYMENT_SHA||"";
const authorized=(request:NextRequest)=>publicLeedsPilotEnabled(process.env)&&privateBrowserAuthorized(request);
const eligible=`
  FROM ontap_shadow.user_emails e JOIN ontap_shadow.subscribers s ON s.user_email_id=e.id AND s.user_id=e.user_id
  JOIN ontap_shadow.subscriber_preferences p ON p.subscriber_id=s.id AND p.user_id=e.user_id
  JOIN LATERAL (SELECT action,source FROM ontap_shadow.consent_history
    WHERE user_email_id=e.id AND purpose='cpc_job_alerts' ORDER BY occurred_at DESC,id DESC LIMIT 1) c
    ON c.action='granted' AND c.source='leeds_public_pilot_signup'
  WHERE e.alert_status='active' AND s.status='active' AND p.active AND e.email_key<>'jpbt801@gmail.com'
    AND lower(trim(p.criteria->>'location'))='leeds' AND coalesce(trim(p.criteria->>'region'),'')=''
`;
export async function GET(request:NextRequest) {
  if (!authorized(request)) return response({error:"Operator access required."},403);
  const q=request.nextUrl.searchParams.get("q");
  if (q!==null) {
    const words=q.trim().toLowerCase().slice(0,120).split(/\s+/).filter(Boolean);
    return response({jobs:words.length?getPublishedJobs().filter(j=>leedsPilotJob(j)&&words.every(w=>[j.title,j.company,j.advertiser_name,j.location,j.salary_text].join(" ").toLowerCase().includes(w))).slice(0,100).map(j=>({id:j.job_id,title:j.title,employer:j.company||j.advertiser_name,salary:j.salary_text})):[]});
  }
  try {
    const db=await leedsPilotDbClient(process.env);
    try {
      const date=today();
      const window=(await db.query(`SELECT report_date,status,inventory_sha,opened_at+interval '1 hour' AS deadline,
        (status='open' AND opened_at+interval '1 hour'>now() AND inventory_sha=$2) AS editable
        FROM ontap_shadow.leeds_pilot_windows WHERE report_date=$1`,[date,sha()])).rows[0]||null;
      const recipients=(await db.query(`SELECT e.id AS id,e.email,jsonb_agg(p.criteria ORDER BY p.created_at) AS preferences
        ${eligible} GROUP BY e.id,e.email ORDER BY e.email LIMIT 201`)).rows;
      if (recipients.length>200) throw new Error("Pilot safety cap exceeded.");
      const manual=(await db.query("SELECT user_email_id,public_job_id FROM ontap_shadow.leeds_pilot_manual_selections WHERE report_date=$1",[date])).rows;
      return response({window,recipients,manual});
    } finally {db.release();}
  } catch {return response({error:"Pilot dashboard unavailable."},503);}
}
export async function POST(request:NextRequest) {
  if (!authorized(request)||request.headers.get("origin")!==new URL(request.url).origin) return response({error:"Operator access required."},403);
  const body=await request.json().catch(()=>null);
  if (typeof body?.recipient!=="string"||!/^[a-f0-9-]{36}$/i.test(body.recipient)||!Array.isArray(body?.ids)||body.ids.length>20||
    body.ids.some((id:unknown)=>typeof id!=="string"||!/^[A-Za-z0-9_-]{1,100}$/.test(id)||!(()=>{const j=getPublishedJob(id);return j&&j.job_id===id&&leedsPilotJob(j);})()))
    return response({error:"Choose up to 20 current Leeds jobs for one subscriber."},400);
  try {
    const db=await leedsPilotDbClient(process.env);
    try {
      const date=today();
      await db.query("BEGIN");
      await db.query("SELECT pg_advisory_xact_lock(hashtext($1))",["ontap-leeds-window:"+date]);
      const window=await db.query(`SELECT 1 FROM ontap_shadow.leeds_pilot_windows
        WHERE report_date=$1 AND inventory_sha=$2 AND status='open' AND opened_at+interval '1 hour'>now()`,[date,sha()]);
      if (!window.rows.length) throw new Error("Selection window closed.");
      const active=await db.query(`SELECT 1 ${eligible} AND e.id=$1 LIMIT 1`,[body.recipient]);
      if (!active.rows.length) throw new Error("Subscriber no longer active.");
      await db.query("DELETE FROM ontap_shadow.leeds_pilot_manual_selections WHERE report_date=$1 AND user_email_id=$2",[date,body.recipient]);
      for (const id of new Set<string>(body.ids)) {
        const inserted=await db.query(`INSERT INTO ontap_shadow.leeds_pilot_manual_selections(report_date,user_email_id,public_job_id)
          SELECT $1,$2,public_id FROM ontap_shadow.jobs WHERE public_id=$3 AND publication_status='published' AND lower(trim(location))='leeds'`,[date,body.recipient,id]);
        if (inserted.rowCount!==1) throw new Error("Job not published.");
      }
      await db.query("COMMIT");
      return response({ok:true});
    } catch(error) {await db.query("ROLLBACK").catch(()=>undefined);throw error;}
    finally {db.release();}
  } catch {return response({error:"Could not save. Check the window and subscriber."},409);}
}

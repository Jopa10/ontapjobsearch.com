import { NextRequest, NextResponse } from "next/server";
import { claimLeedsSignup } from "@/lib/leeds-pilot-signup";
import { publicLeedsPilotEnabled, leedsPilotPreferences } from "@/lib/leeds-alert-pilot";
import { saveJobAlertSignupToNeon, activateJobAlertSignupInNeon } from "@/lib/neon-email-alerts";
import { activateBrevoJobAlertDelivery } from "@/lib/job-alert-signup";
import { JOB_ALERT_CONSENT_TEXT, JOB_ALERT_CONSENT_VERSION } from "@/lib/job-alert-consent";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
const valid = (token:string) => /^[a-f0-9]{64}$/.test(token);
function page(message:string, status=200, token="") {
  return new NextResponse(`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Confirm Ontap job alert</title><body style="font:16px/1.5 Arial,sans-serif;max-width:620px;margin:12vh auto;padding:24px"><h1>Ontap Leeds job alerts</h1><p>${message}</p>${token ? `<form method="post"><input type="hidden" name="token" value="${token}"><button type="submit">Confirm my alert</button></form>` : ""}<p><a href="/">Return to Ontap</a></p></body></html>`, {
    status,headers:{"content-type":"text/html; charset=utf-8","cache-control":"no-store","referrer-policy":"no-referrer","x-robots-tag":"noindex,nofollow","content-security-policy":"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'"},
  });
}
export async function GET(request:NextRequest) {
  const token=request.nextUrl.searchParams.get("token")||"";
  if (!valid(token)||!publicLeedsPilotEnabled(process.env)) return page("This confirmation link is unavailable.",400);
  // Email security scanners may open GET links. Only explicit POST claims the token.
  return page("Confirm that you requested daily job alerts for Leeds. You can unsubscribe at any time.",200,token);
}
export async function POST(request:NextRequest) {
  if (!publicLeedsPilotEnabled(process.env)||request.headers.get("origin")!==new URL(request.url).origin) return page("This confirmation request is unavailable.",403);
  const form=await request.formData().catch(()=>null);
  const token=String(form?.get("token")||"");
  if (!valid(token)) return page("Invalid confirmation link.",400);
  try {
    const pending=await claimLeedsSignup(token,process.env);
    if (!pending||!leedsPilotPreferences(pending)) return page("This link has expired or has already been used. Request a new alert if necessary.",400);
    const saved=await saveJobAlertSignupToNeon({...pending,consentText:JOB_ALERT_CONSENT_TEXT,consentVersion:JOB_ALERT_CONSENT_VERSION,consentSource:"leeds_public_pilot_signup"},{env:process.env});
    const result=await activateBrevoJobAlertDelivery(pending,{env:process.env,alertCount:saved.alertCount,unchanged:saved.unchanged});
    if (!result.subscriptionActive) throw new Error("Delivery not active");
    await activateJobAlertSignupInNeon(pending.email,{env:process.env});
    return page("Your Leeds job alert is active. New matching jobs will be included in your daily email.");
  } catch {
    return page("We could not confirm this alert. Please request a new alert and try again.",502);
  }
}

import { isCpcJobAlertEligible } from "./cpc-job-alerts";

// Explicit, independent pilot switches. The legacy nationwide flag must stay off.
// These guards are staged for integration; no public routes use them yet.
export function leedsPilotLocation(value: string): boolean {
  return value.trim().toLowerCase() === "leeds";
}

export function leedsPilotJob(job: { location: string; source: string; apply_url: string }): boolean {
  return leedsPilotLocation(job.location) && isCpcJobAlertEligible(job.source, job.apply_url);
}

const TEST_BRANCH = "test/leeds-public-pilot-browser-dec14";
export function leedsBrowserTestEnabled(env: Record<string,string|undefined>): boolean {
  const list=Number(env.BREVO_JOB_ALERTS_LIST_ID);
  return env.VERCEL_ENV==="preview" && env.VERCEL_GIT_COMMIT_REF===TEST_BRANCH &&
    env.LEEDS_BROWSER_TEST_ENABLED==="true" && env.CPC_JOB_ALERTS_LIVE_ENABLED!=="true" &&
    Number.isInteger(list) && list>0 && list!==3 &&
    Boolean(env.LEEDS_BROWSER_TEST_EMAILS?.trim()) && Boolean(env.LEEDS_BROWSER_TEST_DATABASE_URL) &&
    Boolean(env.JOB_ALERTS_UNSUBSCRIBE_SECRET);
}
export function leedsBrowserTestRecipient(env: Record<string,string|undefined>,email:string): boolean {
  return leedsBrowserTestEnabled(env) && email.toLowerCase()!=="jpbt801@gmail.com" &&
    (env.LEEDS_BROWSER_TEST_EMAILS||"").split(",").map(x=>x.trim().toLowerCase()).includes(email.trim().toLowerCase());
}
export function leedsPilotOrigin(env: Record<string,string|undefined>): string {
  if (leedsBrowserTestEnabled(env) && /^[a-z0-9-]+\.vercel\.app$/i.test(env.VERCEL_URL||"")) return "https://"+env.VERCEL_URL;
  if (env.VERCEL_ENV==="production") return "https://www.ontapjobsearch.com";
  throw new Error("Unapproved pilot origin.");
}
export function publicLeedsPilotEnabled(env: Record<string, string | undefined>): boolean {
  return leedsBrowserTestEnabled(env) || (env.VERCEL_ENV === "production" &&
    env.CPC_JOB_ALERTS_LEEDS_PILOT_ENABLED === "true" &&
    env.CPC_JOB_ALERTS_LEEDS_SENDER_READY === "true" &&
    env.CPC_JOB_ALERTS_LIVE_ENABLED !== "true" &&
    env.BREVO_JOB_ALERTS_LIST_ID === "3");
}

export function leedsPilotPreferences(value: { location: string; region?: string }): boolean {
  return leedsPilotLocation(value.location) && !value.region;
}

// A signed existing unsubscribe must work even after signup or delivery is paused.
export function productionAlertUnsubscribeEnabled(env: Record<string, string | undefined>): boolean {
  return env.VERCEL_ENV === "production" && env.BREVO_JOB_ALERTS_LIST_ID === "3" &&
    env.ONTAP_NEON_PROD_NEON_PROJECT_ID === "curly-frog-14746520";
}

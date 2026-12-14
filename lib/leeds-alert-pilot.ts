import { isCpcJobAlertEligible } from "./cpc-job-alerts";

// Explicit, independent pilot switches. The legacy nationwide flag must stay off.
// These guards are staged for integration; no public routes use them yet.
export function leedsPilotLocation(value: string): boolean {
  return value.trim().toLowerCase() === "leeds";
}

export function leedsPilotJob(job: { location: string; source: string; apply_url: string }): boolean {
  return leedsPilotLocation(job.location) && isCpcJobAlertEligible(job.source, job.apply_url);
}

export function publicLeedsPilotEnabled(env: Record<string, string | undefined>): boolean {
  return env.VERCEL_ENV === "production" &&
    env.CPC_JOB_ALERTS_LEEDS_PILOT_ENABLED === "true" &&
    env.CPC_JOB_ALERTS_LIVE_ENABLED !== "true" &&
    env.BREVO_JOB_ALERTS_LIST_ID === "3";
}

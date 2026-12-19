import signupJobsData from "@/generated/job-alert-published-jobs.json";

type SignupJob = { job_id: string; source: string; region: string; location: string; apply_url: string };

// Generated from the same deduplicated published inventory as the job pages.
// No full descriptions, search metadata, canonical-ID map, or runtime DB read.
const signupJobs = signupJobsData as Record<string, SignupJob>;

export function getPublishedSignupJob(jobId: string): SignupJob | undefined {
  let decoded = jobId;
  try { decoded = decodeURIComponent(jobId); } catch { /* preserve malformed IDs as before */ }
  return Object.hasOwn(signupJobs, decoded) ? signupJobs[decoded] : undefined;
}

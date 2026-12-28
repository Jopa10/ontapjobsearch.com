import { getPublishedSignupJob } from "@/lib/job-alert-published-jobs";
import { handleWhatJobsApply } from "@/lib/whatjobs-apply";

export const runtime = "nodejs";

export async function POST(request: Request) {
  return handleWhatJobsApply(request, getPublishedSignupJob, (jobId) => {
    console.info("WHATJOBS_APPLY_RELEASE", JSON.stringify({ job_id: jobId }));
  });
}

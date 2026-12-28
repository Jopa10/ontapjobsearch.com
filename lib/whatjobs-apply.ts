// This trial is deliberately isolated from JobG8 and every other supplier.
// The provider origin is an analytics label, not a vacancy's commercial URL.
export const WHATJOBS_APPLY_PATH = "/api/whatjobs/apply";
export const WHATJOBS_ANALYTICS_ORIGIN = "https://uk.whatjobs.com/";
export function isWhatJobs(source: string): boolean {
  return source.trim().toLowerCase() === "whatjobs";
}

// Call at the server-to-client boundary, not just inside the rendered control.
export function publicApplyUrl(source: string, url: string): string {
  return isWhatJobs(source) ? "" : url;
}

type PublishedApplyJob = { job_id: string; source: string; apply_url: string };
type Lookup = (id: string) => PublishedApplyJob | undefined;
const headers = {
  "Cache-Control": "no-store, private",
  "Referrer-Policy": "no-referrer",
  "X-Robots-Tag": "noindex, nofollow",
};

function reject(status: number, message: string): Response {
  return new Response(message, { status, headers: { ...headers, "Content-Type": "text/plain; charset=utf-8" } });
}

/** Native, same-origin form submissions only. No GET endpoint or user-supplied destination.
 * This stops passive link crawlers/prefetchers, not a determined bot that submits forms.
 * Absent browser metadata is allowed so privacy tools and older browsers still work.
 */
export async function handleWhatJobsApply(request: Request, lookup: Lookup, onRelease?: (id: string) => void): Promise<Response> {
  if (request.method !== "POST") {
    return new Response("Use Apply Now on the vacancy page.", { status: 405, headers: { ...headers, Allow: "POST" } });
  }
  const site = request.headers.get("sec-fetch-site");
  const mode = request.headers.get("sec-fetch-mode");
  const origin = request.headers.get("origin");
  if ((site && site !== "same-origin") || (mode && mode !== "navigate") ||
      (origin && origin !== "null" && origin !== new URL(request.url).origin && site !== "same-origin")) {
    return reject(403, "Please use Apply Now on the Ontap vacancy page.");
  }
  if (!request.headers.get("content-type")?.toLowerCase().startsWith("application/x-www-form-urlencoded")) {
    return reject(415, "Please use Apply Now on the Ontap vacancy page.");
  }
  if (Number(request.headers.get("content-length") || "0") > 1024) return reject(413, "Invalid application request.");
  let body: string;
  try { body = await request.text(); } catch { return reject(400, "Invalid application request."); }
  if (body.length > 1024) return reject(413, "Invalid application request.");
  const fields = new URLSearchParams(body);
  const id = fields.get("job_id") || "";
  if (!/^whatjobs-[a-f0-9]{64}$/.test(id) || fields.getAll("job_id").length !== 1) {
    return reject(400, "Invalid application request.");
  }
  const job = lookup(id);
  if (!job || job.job_id !== id || !isWhatJobs(job.source)) {
    return reject(404, "This vacancy is no longer available. Return to Ontap to search again.");
  }
  let target: URL;
  try { target = new URL(job.apply_url); } catch { return reject(502, "The application link is temporarily unavailable."); }
  const host = target.hostname.toLowerCase();
  if (target.protocol !== "https:" || target.username || target.password || target.port ||
      !(host === "whatjobs.com" || host.endsWith(".whatjobs.com"))) {
    return reject(502, "The application link is temporarily unavailable.");
  }
  // Count release of a valid destination, never claim that it was a paid supplier click.
  try { onRelease?.(id); } catch { /* diagnostics must never prevent a genuine application */ }
  return new Response(null, { status: 303, headers: { ...headers, Location: target.href } });
}

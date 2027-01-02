import fs from "node:fs";
import { buildFinanceTrial } from "../lib/finance-discovery-trial";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { buildPublishedJobSearchData } from "../lib/job-search";
import { getPublishedCanonicalIds, getPublishedJobs } from "../lib/published-jobs-source";

const target = path.join(process.cwd(), "generated", "published-jobs-search.json");
const publishedJobsTarget = path.join(process.cwd(), "generated", "published-jobs.json");
const canonicalIdsTarget = path.join(process.cwd(), "generated", "published-job-canonical-ids.json");

const publishedJobs = getPublishedJobs();
const signupJobsTarget = path.join(process.cwd(), "generated", "job-alert-published-jobs.json");
const signupJobs = Object.fromEntries(publishedJobs.map(({ job_id, source, region, apply_url }) => [job_id, { job_id, source, region, apply_url }]));

const jobs = publishedJobs.map((job) => {
  const searchData = buildPublishedJobSearchData(job);

  return {
    ...job,
    // The search route uses the prebuilt search metadata below. Keeping the raw
    // advert body out of the serverless bundle reduces parse/startup work while
    // preserving the same title/location/category/company/description matching.
    description: "",
    full_description: "",
    _search: searchData,
  };
});

fs.mkdirSync(path.dirname(target), { recursive: true });
fs.writeFileSync(target, `${JSON.stringify(jobs)}\n`, "utf8");
fs.writeFileSync(publishedJobsTarget, `${JSON.stringify(publishedJobs)}\n`, "utf8");
fs.writeFileSync(signupJobsTarget, `${JSON.stringify(signupJobs)}\n`, "utf8");
console.log(`Signup inventory: ${fs.statSync(signupJobsTarget).size} bytes vs ${fs.statSync(publishedJobsTarget).size} bytes full inventory.`);
fs.writeFileSync(canonicalIdsTarget, `${JSON.stringify(getPublishedCanonicalIds())}\n`, "utf8");
console.log(`Generated indexed search data with ${jobs.length} published jobs.`);

/* Nonessential evidence is a build-only adjunct, never a selection or publication gate.
 * Start empty so failed/timeout extraction cannot retain today's previous evidence. */
const evidenceTarget = path.join(process.cwd(), "generated", "published-job-advert-evidence.json");
const evidenceTemp = evidenceTarget + ".tmp";
fs.writeFileSync(evidenceTarget, "{}\n", "utf8");
try {
  const run = spawnSync("python3", [
    "pipeline/scripts/public_advert_evidence.py", publishedJobsTarget, evidenceTemp,
  ], { timeout: 45_000, stdio: "inherit" });
  if (run.error || run.status !== 0) throw new Error("optional extractor unavailable or timed out");
  const result: unknown = JSON.parse(fs.readFileSync(evidenceTemp, "utf8"));
  if (!result || typeof result !== "object" || Array.isArray(result)) throw new Error("invalid evidence output");
  fs.renameSync(evidenceTemp, evidenceTarget);
} catch {
  console.warn("Optional advert evidence unavailable; publishing complete vacancy inventory without excerpts.");
} finally {
  try { fs.rmSync(evidenceTemp, { force: true }); } catch { /* optional cleanup */ }
}

// Build using the same canonical jobs as the site. Log only IDs/roles/regions,
// not supplier tracking URLs, for the Monday matched-cohort report.
const financeTrial = buildFinanceTrial(publishedJobs);
fs.writeFileSync(path.join(process.cwd(), "generated", "finance-discovery-trial.json"), JSON.stringify(financeTrial) + "\n", "utf8");
console.log("FINANCE_DISCOVERY_TRIAL " + JSON.stringify(financeTrial));

// Sitemap is a static public asset, rebuilt from the same canonical inventory
// on every build. Import only after writing the canonical JSON above:
// published-jobs loads that generated JSON when its module is first evaluated.
async function writeStaticSitemap(): Promise<void> {
  const { buildSitemap } = await import("../lib/sitemap-inventory");
  const { renderSitemap } = await import("../lib/sitemap-xml");
  const entries = buildSitemap();
  const sitemapTarget = path.join(process.cwd(), "public", "sitemap.xml");
  fs.mkdirSync(path.dirname(sitemapTarget), { recursive: true });
  fs.writeFileSync(sitemapTarget, renderSitemap(entries), "utf8");
  console.log(`Generated static sitemap: ${entries.length} URLs, ${fs.statSync(sitemapTarget).size} bytes.`);
}

writeStaticSitemap().catch((error: unknown) => {
  console.error("Static sitemap generation failed:", error);
  process.exitCode = 1;
});

import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { getMatchingOccupationPages } from "./occupation-pages";

export const trialStart = "2026-12-25";
export const trialEnd = "2026-12-31";
const roles = ["accounts-assistant-jobs", "finance-assistant-jobs", "payroll-jobs"];
const maxPairs = 20;

type Candidate = Parameters<typeof getMatchingOccupationPages>[0] & {
  source: string; apply_url: string;
};
type Member = { job_id: string; region: string };
export type TrialPair = { role: string; featured: Member; control: Member };
export type FinanceTrial = { date: string; status: "inactive" | "unavailable" | "ready"; pairs: TrialPair[] };

export function ukDate(now = new Date()): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/London", year: "numeric", month: "2-digit", day: "2-digit" }).format(now);
}

function isJobG8(job: Candidate): boolean {
  if (job.source.trim().toLowerCase() !== "jobg8") return false;
  try {
    const url = new URL(job.apply_url);
    return ["www.jobg8.com", "jobg8.com"].includes(url.hostname.toLowerCase()) && url.pathname.toLowerCase() === "/traffic.aspx";
  } catch { return false; }
}

function hash(seed: string): string {
  return createHash("sha256").update(seed).digest("hex");
}

export function selectFinanceTrial(jobs: readonly Candidate[], newIds: ReadonlySet<string>, date: string): FinanceTrial {
  if (date < trialStart || date > trialEnd) return { date, status: "inactive", pairs: [] };
  const groups = new Map<string, Candidate[]>();
  for (const job of jobs) {
    if (!newIds.has(job.job_id) || !isJobG8(job)) continue;
    const role = roles.find(slug => getMatchingOccupationPages(job).some(page => page.slug === slug && !page.london));
    if (!role) continue;
    const group = groups.get(role) ?? [];
    if (!group.some(item => item.job_id === job.job_id)) group.push(job);
    groups.set(role, group);
  }
  const pairs: TrialPair[] = [];
  for (const [role, group] of groups) {
    // Adjacent candidates share occupation and (when possible) region. Randomise
    // within region and assign each pair using a separate daily stable hash.
    group.sort((a, b) => a.region.localeCompare(b.region, "en-GB") ||
      hash(date + "|" + a.job_id).localeCompare(hash(date + "|" + b.job_id)));
    const regionalGroups = new Map<string, Candidate[]>();
    for (const job of group) {
      const region = regionalGroups.get(job.region) ?? [];
      region.push(job);
      regionalGroups.set(job.region, region);
    }
    const matched: [Candidate, Candidate][] = [];
    const leftovers: Candidate[] = [];
    for (const region of regionalGroups.values()) {
      for (let i = 0; i + 1 < region.length; i += 2) matched.push([region[i], region[i + 1]]);
      if (region.length % 2) leftovers.push(region[region.length - 1]);
    }
    for (let i = 0; i + 1 < leftovers.length; i += 2) matched.push([leftovers[i], leftovers[i + 1]]);
    for (const [a, b] of matched) {
      const first = { job_id: a.job_id, region: a.region };
      const second = { job_id: b.job_id, region: b.region };
      const flip = parseInt(hash(date + "|arm|" + a.job_id + "|" + b.job_id)[0], 16) % 2 === 1;
      pairs.push({ role, featured: flip ? second : first, control: flip ? first : second });
    }
  }
  // Prefer same-region pairs before cross-region pairs; stable selection order.
  pairs.sort((a, b) => Number(a.featured.region !== a.control.region) - Number(b.featured.region !== b.control.region) ||
    hash(date + "|pair|" + a.featured.job_id).localeCompare(hash(date + "|pair|" + b.featured.job_id)));
  return { date, status: "ready", pairs: pairs.slice(0, maxPairs) };
}

function parseCsv(input: string): string[][] {
  const rows: string[][] = [];
  let row: string[] = [], value = "", quoted = false;
  for (let i = 0; i < input.length; i++) {
    const char = input[i];
    if (quoted) {
      if (char === '"' && input[i + 1] === '"') { value += '"'; i++; }
      else if (char === '"') quoted = false;
      else value += char;
    } else if (char === '"') quoted = true;
    else if (char === ",") { row.push(value); value = ""; }
    else if (char === "\n") { rows.push([...row, value.replace(/\r$/, "")]); row = []; value = ""; }
    else value += char;
  }
  if (quoted) throw new Error("Unclosed quoted field");
  if (value || row.length) rows.push([...row, value.replace(/\r$/, "")]);
  return rows;
}

export function readNewJobIds(input: string, date: string): Set<string> {
  const [header, ...rows] = parseCsv(input);
  if (!header) throw new Error("Missing daily ledger header");
  const indices = ["first_seen_date", "tracking_kind", "source", "job_id"].map(field => header.indexOf(field));
  if (indices.some(index => index < 0)) throw new Error("Missing daily ledger columns");
  const [day, kind, source, id] = indices;
  return new Set(rows.filter(row => row[day] === date && row[kind] === "newly_published" &&
    row[source]?.trim().toLowerCase() === "jobg8" && row[id]?.trim()).map(row => row[id].trim()));
}

// Optional build-only enhancement. Never block normal vacancy publication on
// missing/invalid trial data; never substitute yesterday's or supplier-dated jobs.
export function buildFinanceTrial(jobs: readonly Candidate[], date = ukDate(), root = process.cwd()): FinanceTrial {
  if (date < trialStart || date > trialEnd) return { date, status: "inactive", pairs: [] };
  try {
    const csv = fs.readFileSync(path.join(root, "pipeline", "reports-daily", `newly-published-jobs-${date}.csv`), "utf8");
    return selectFinanceTrial(jobs, readNewJobIds(csv, date), date);
  } catch {
    return { date, status: "unavailable", pairs: [] };
  }
}

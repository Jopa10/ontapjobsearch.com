import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { getMatchingOccupationPages } from "./occupation-pages";

export const trialStart = "2026-12-28";
export const trialEnd = "2027-01-03";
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

// Before the daily report runs, derive the same first-seen set from the
// previous complete ledger and today's canonical inventory. If the previous
// day's ledger is missing, suppress the trial rather than label older jobs new.
export function deriveNewJobIds(history: string, date: string, jobs: readonly Candidate[]): Set<string> {
  const [header, ...rows] = parseCsv(history);
  const columns = ["first_seen_date", "tracking_kind", "source", "job_id"].map(field => header?.indexOf(field) ?? -1);
  if (columns.some(i => i < 0) || rows.length === 0) throw new Error("Missing first-seen history");
  const [day, kind, source, id] = columns;
  const known = new Set<string>();
  const today = new Set<string>();
  for (const row of rows) {
    if (!row[id]?.trim() || !/^\d{4}-\d{2}-\d{2}$/.test(row[day] ?? "") || row[day] > date) throw new Error("Invalid first-seen history");
    if (row[day] < date || row[kind] !== "newly_published" || row[source]?.toLowerCase() !== "jobg8") known.add(row[id]);
    else today.add(row[id]);
  }
  return new Set(jobs.filter(job => !known.has(job.job_id) && (today.has(job.job_id) || isJobG8(job))).map(job => job.job_id));
}

// Optional build-only enhancement. No dependency on today's post-publish reports.
export function buildFinanceTrial(jobs: readonly Candidate[], date = ukDate(), root = process.cwd()): FinanceTrial {
  if (date < trialStart || date > trialEnd) return { date, status: "inactive", pairs: [] };
  try {
    const folder = path.join(root, "pipeline", "reports-daily");
    const previous = new Date(date + "T00:00:00Z");
    previous.setUTCDate(previous.getUTCDate() - 1);
    const yesterday = previous.toISOString().slice(0, 10);
    // The ledger and daily first-seen file are committed together downstream.
    const prior = fs.readFileSync(path.join(folder, `newly-published-jobs-${yesterday}.csv`), "utf8");
    readNewJobIds(prior, yesterday); // validate even when no new rows
    const state = JSON.parse(fs.readFileSync(path.join(folder, "jobg8-daily-cycle-state.json"), "utf8"));
    const marker = state.completed_cycles?.[date]?.morning?.completed_at;
    if (!marker || ukDate(new Date(marker)) !== date || new Date(marker).getUTCHours() * 60 + new Date(marker).getUTCMinutes() < 450) throw new Error("Missing current morning marker");
    const history = fs.readFileSync(path.join(folder, "published-job-first-seen-history.csv"), "utf8");
    return selectFinanceTrial(jobs, deriveNewJobIds(history, date, jobs), date);
  } catch {
    return { date, status: "unavailable", pairs: [] };
  }
}

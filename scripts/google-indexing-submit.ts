import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import Papa from 'papaparse';
import { Pool } from 'pg';
import { cleanEmployerName, employerFactLabel } from '../lib/job-facts';
import { buildJobPostingSchema, explicitBaseSalary } from '../lib/job-posting-schema';
import { getPublishedJobs, type PublishedJob } from '../lib/published-jobs';
import {
  attemptKey,
  applyDeletionVisibility,
  createDeletionCandidate,
  daysAgo,
  pacificDate,
  selectIndexingCandidates,
  primaryIndexingFamily,
  indexingPublishedFamilies,
  indexingTitlePriority,
  quotaEligible,
  eligibleNewListingAge,
  quotaPartTime,
  quotaTitleFit,
  commercialBucket,
  isEarlyCareerTitle,
  preferredSalaryBand,
  type CommercialBucket,
  type AttemptSummary,
  type IndexingCandidate,
  type IndexingLane,
  type IndexingSource,
  type NotificationType,
} from '../lib/google-indexing-policy';

const SITE_URL = 'https://www.ontapjobsearch.com';
const ENDPOINT = 'https://indexing.googleapis.com/v3/urlNotifications:publish';
const STATE_PATH = path.join(process.cwd(), 'pipeline', 'manifests', 'google-indexing-state.json');
const FIRST_SEEN_PATH = path.join(
  process.cwd(),
  'pipeline',
  'reports-daily',
  'published-job-first-seen-history.csv'
);
const RUN_REPORT_PATH = process.env.GOOGLE_INDEXING_RUN_REPORT?.trim();
const DAILY_QUOTA = numberSetting('GOOGLE_INDEXING_DAILY_QUOTA', 200);
const NEW_NON_JOBG8_RESERVE = numberSetting('GOOGLE_INDEXING_NEW_NON_JOBG8_RESERVE', 20);
const DELETION_RESERVE = numberSetting('GOOGLE_INDEXING_DELETION_RESERVE', 20);
const PART_TIME_JOBG8_DAILY_LIMIT = 0;
const SKIPPED_WINDOW_DAYS = numberSetting('GOOGLE_INDEXING_SKIPPED_WINDOW_DAYS', 7);

type SubmittedRecord = {
  fingerprint: string;
  source: IndexingSource;
  submittedAt: string;
  hasValidThrough: boolean;
};
type ObservedRecord = {
  fingerprint: string;
  source: IndexingSource;
  firstObservedDate: string;
  missingSinceDate?: string;
};
type AttemptRecord = {
  url: string;
  type: NotificationType;
  source: IndexingSource;
  lane: IndexingLane;
  attemptedAt: string;
  status: 'started' | 'success' | 'failure';
  partTimeJobG8Priority?: boolean;
  commercialBucket?: CommercialBucket;
  httpStatus?: number;
};
type SkippedRecord = {
  fingerprint: string;
  source: IndexingSource;
  firstSkippedDate: string;
  postedDate: string;
  qualityScore: number;
  originalLane: 'new_jobg8' | 'new_non_jobg8';
};
type IndexingStateV2 = {
  version: 2;
  updatedAt: string;
  submitted: Record<string, SubmittedRecord>;
  observed: Record<string, ObservedRecord>;
  day: { date: string; attempts: AttemptRecord[] };
  skipped: Record<string, SkippedRecord>;
};
type LegacyState = { version: 1; updatedAt?: string; urls: Record<string, string> };
type CurrentJob = {
  job: PublishedJob;
  url: string;
  fingerprint: string;
  legacyFingerprint: string;
  source: IndexingSource;
  postedDate: string;
  qualityScore: number;
  hasValidThrough: boolean;
  partTimeJobG8Priority: boolean;
  popularPartTimeMarket: boolean;
};
type RunStatus = 'noop' | 'dry-run' | 'success' | 'partial' | 'failure';
type PriorityAuditEntry = { url: string; title: string | null; source: IndexingSource; reason: string; postedDate: string; firstSkippedDate?: string; priority: number | null };
type RunReport = {
  commercialBuckets: Record<string, number>;
  deletionVisibility: DeletionVisibilityReport;
  priorityAudit: { counts: Record<string, number>; entries: PriorityAuditEntry[] };
  status: RunStatus;
  mode: 'live' | 'dry-run';
  pacificDate: string;
  dailyQuota: number;
  eligibleLive: number;
  migratedFromV1: boolean;
  legacyDeletionsNeutralised: number;
  attemptsBeforeRun: number;
  candidates: Record<IndexingLane, number>;
  selected: Record<IndexingLane, number>;
  liveBySource: Record<IndexingSource, number>;
  candidateSources: Record<IndexingSource, number>;
  selectedSources: Record<IndexingSource, number>;
  attempted: number;
  submitted: number;
  failed: number;
  allowanceRemaining: number;
  skippedNewToday: number;
  recentSkippedAvailable: number;
  partTimeJobG8DailyLimit: number;
  partTimeJobG8Candidates: number;
  partTimeJobG8AttemptsBeforeRun: number;
  selectedPartTimeJobG8: number;
  selectedPopularPartTimeJobG8: number;
  quotaInvariantViolation: boolean;
  message: string;
};

class SubmissionError extends Error {
  constructor(
    message: string,
    readonly status: number
  ) {
    super(message);
  }
}

function numberSetting(name: string, fallback: number): number {
  const value = Number(process.env[name] || String(fallback));
  if (!Number.isInteger(value) || value < 0)
    throw new Error(`${name} must be a non-negative integer; got ${value}`);
  return value;
}

function jobUrl(jobId: string) {
  return `${SITE_URL}/jobs/${encodeURIComponent(jobId)}`;
}

function sourceGroup(source: string): IndexingSource {
  const normalised = source.trim().toLowerCase();
  if (normalised === 'jobg8') return 'jobg8';
  if (normalised === 'nhs jobs') return 'nhs';
  return 'other';
}

function inferSourceFromUrl(url: string): IndexingSource {
  const id = decodeURIComponent(url.split('/').pop() || '').toLowerCase();
  if (id.startsWith('nhs-')) return 'nhs';
  if (id.startsWith('whatjobs-') || id.startsWith('teaching-vacancies-') || id.startsWith('nejobs-') || id.startsWith('vonne-'))
    return 'other';
  return 'jobg8';
}

function fingerprint(job: PublishedJob, legacy = false) {
  const schemaRelevantFields = {
    job_id: job.job_id,
    title: job.title,
    description: job.description,
    company: job.company,
    advertiser_name: job.advertiser_name,
    location: job.location,
    region: job.region,
    posted_date: job.posted_date,
    posted_date_basis: job.posted_date_basis,
    closing_date: job.closing_date,
    closing_datetime: job.closing_datetime,
    ...(!legacy ? { salary_min: job.salary_min, salary_max: job.salary_max, salary_period: job.salary_period,
      salary_text: job.salary_text, employment_type: job.employment_type, work_pattern: job.work_pattern } : {}),
    ...(sourceGroup(job.source) === 'nhs' ? { nhsSchemaVersion: 'posted-date-v1' } : {}),
  };
  return crypto.createHash('sha256').update(JSON.stringify(schemaRelevantFields)).digest('hex');
}

function qualityScore(job: PublishedJob): number {
  let score = 0;
  const employer = (job.company || job.advertiser_name).trim();
  const location = job.location.trim();
  if (employer && !/^(unknown|confidential|not specified)$/i.test(employer)) score += 4;
  if (
    location &&
    !/^(uk|united kingdom|england|scotland|wales|northern ireland|not specified|remote)$/i.test(
      location
    )
  )
    score += 4;
  if (explicitBaseSalary(job)) score += 5;
  if (job.closing_date || job.closing_datetime) score += 3; // schema already validates expiry
  if (job.description.trim().length >= 500) score += 2;
  if (job.description.trim().length >= 1_000) score += 1;
  if (/^\d{4}-\d{2}-\d{2}/.test(job.posted_date)) score += 1;
  return score;
}

function employerPriority(job: PublishedJob): number {
  const name = cleanEmployerName(job).trim();
  if (employerFactLabel(job) === 'Recruiter') return 0;
  if (!name || /^(unknown|confidential|not specified|n\/?a)$/i.test(name)) return 0;
  // No headcount or canonical guesses. PLC is a conservative listed-company proxy,
  // not proof of size or competition. Explicit direct-employer evidence is preferred.
  if (/\bplc\.?$/i.test(name)) return 1;
  const type = (job.advertiser_type || '').replace(/[_-]/g, ' ');
  return /^(?:company|direct employer|employer)$/i.test(type) ? 3 : 2;
}

function commercialFields(job: PublishedJob) {
  return {
    commercialBucket: commercialBucket(job),
    financeEarlyCareer: isEarlyCareerTitle(job.title) && primaryIndexingFamily(job) === 'Finance / Accounts',
    employerPriority: employerPriority(job),
    preferredSalary: preferredSalaryBand(job),
    partTime: isPartTimeJob(job),
  };
}

function isPartTimeJob(job: PublishedJob): boolean {
  return quotaPartTime(job);
}

function isPopularPartTimeMarket(job: PublishedJob): boolean {
  const place = job.location + ' ' + job.region;
  return [
    /\blondon\b/i,
    /\b(birmingham|solihull)\b/i,
    /\b(manchester|salford)\b/i,
    /\bliverpool\b/i,
    /\b(bradford|leeds|west yorkshire|yorkshire[\s-]+west)\b/i,
    /\b(sheffield|south yorkshire|yorkshire[\s-]+south)\b/i,
    /\b(northampton|northamptonshire)\b/i,
    /\b(hull|oxford|chelmsford)\b/i,
  ].some((pattern) => pattern.test(place));
}

function currentJobs(): Map<string, CurrentJob> {
  const current = new Map<string, CurrentJob>();
  const seenDates = firstSeenDates();
  for (const job of getPublishedJobs()) {
    const url = jobUrl(job.job_id);
    const schema = buildJobPostingSchema(job, url);
    if (!schema) continue;
    current.set(url, {
      job,
      url,
      fingerprint: fingerprint(job),
      legacyFingerprint: fingerprint(job, true),
      source: sourceGroup(job.source),
      postedDate: job.posted_date || seenDates.get(url) || '',
      qualityScore: qualityScore(job),
      hasValidThrough: typeof schema.validThrough === 'string',
      partTimeJobG8Priority: false,
      popularPartTimeMarket: isPopularPartTimeMarket(job),
    });
  }
  return current;
}

function firstSeenDates(): Map<string, string> {
  if (!fs.existsSync(FIRST_SEEN_PATH)) return new Map();
  const parsed = Papa.parse<{ first_seen_date?: string; job_id?: string }>(
    fs.readFileSync(FIRST_SEEN_PATH, 'utf8'),
    {
      header: true,
      skipEmptyLines: true,
    }
  );
  return new Map(
    parsed.data
      .filter((row) => row.job_id?.trim() && /^\d{4}-\d{2}-\d{2}$/.test(row.first_seen_date || ''))
      .map((row) => [jobUrl(row.job_id!.trim()), row.first_seen_date!.trim()])
  );
}

function emptyState(date: string): IndexingStateV2 {
  return {
    version: 2,
    updatedAt: '',
    submitted: {},
    observed: {},
    day: { date, attempts: [] },
    skipped: {},
  };
}

function readRawState(): LegacyState | IndexingStateV2 | null {
  if (!fs.existsSync(STATE_PATH)) return null;
  const parsed = JSON.parse(fs.readFileSync(STATE_PATH, 'utf8')) as LegacyState | IndexingStateV2;
  if (parsed.version === 1 && parsed.urls && typeof parsed.urls === 'object') return parsed;
  if (parsed.version === 2 && parsed.submitted && parsed.observed && parsed.day && parsed.skipped)
    return parsed;
  throw new Error(`Unable to read ${STATE_PATH}: unsupported state format`);
}

function prepareState(
  raw: LegacyState | IndexingStateV2 | null,
  current: Map<string, CurrentJob>,
  date: string
) {
  if (!raw)
    return { state: emptyState(date), migratedFromV1: false, migrationFresh: new Set<string>() };
  if (raw.version === 2) {
    if (raw.day.date !== date) raw.day = { date, attempts: [] };
    return { state: raw, migratedFromV1: false, migrationFresh: new Set<string>() };
  }
  const state = emptyState(date);
  const seenDates = firstSeenDates();
  const migrationFresh = new Set<string>();
  for (const [url, hash] of Object.entries(raw.urls)) {
    state.submitted[url] = {
      fingerprint: hash,
      source: current.get(url)?.source ?? inferSourceFromUrl(url),
      submittedAt: raw.updatedAt || '',
      hasValidThrough: current.get(url)?.hasValidThrough ?? false,
    };
  }
  for (const [url, item] of current) {
    const firstSeen = seenDates.get(url);
    state.observed[url] = {
      fingerprint: item.fingerprint,
      source: item.source,
      firstObservedDate: firstSeen || daysAgo(date, SKIPPED_WINDOW_DAYS + 1),
    };
    if (firstSeen === date && !state.submitted[url]) migrationFresh.add(url);
  }
  return { state, migratedFromV1: true, migrationFresh };
}

function writeState(state: IndexingStateV2) {
  state.updatedAt = new Date().toISOString();
  state.submitted = Object.fromEntries(
    Object.entries(state.submitted).sort(([a], [b]) => a.localeCompare(b))
  );
  state.observed = Object.fromEntries(
    Object.entries(state.observed).sort(([a], [b]) => a.localeCompare(b))
  );
  state.skipped = Object.fromEntries(
    Object.entries(state.skipped).sort(([a], [b]) => a.localeCompare(b))
  );
  fs.mkdirSync(path.dirname(STATE_PATH), { recursive: true });
  fs.writeFileSync(STATE_PATH, `${JSON.stringify(state, null, 2)}\n`, 'utf8');
}

function laneCounts(items: IndexingCandidate[]): Record<IndexingLane, number> {
  const counts: Record<IndexingLane, number> = {
    new_jobg8: 0,
    new_non_jobg8: 0,
    deletion: 0,
    material_update: 0,
    recent_skipped: 0,
  };
  for (const item of items) counts[item.lane] += 1;
  return counts;
}

function sourceCounts(items: Array<{ source: IndexingSource }>): Record<IndexingSource, number> {
  const counts: Record<IndexingSource, number> = {
    jobg8: 0,
    nhs: 0,
    other: 0,
    unknown: 0,
  };
  for (const item of items) counts[item.source] += 1;
  return counts;
}

function buildCandidates(
  state: IndexingStateV2,
  current: Map<string, CurrentJob>,
  date: string,
  migrationFresh: Set<string>,
  migratedFromV1: boolean
) {
  let legacyDeletionsNeutralised = 0;
  const candidates: IndexingCandidate[] = [];
  const priorityAuditEntries: PriorityAuditEntry[] = [];
  // Upgrade matching legacy hashes without replaying all existing URLs or losing pending jobs.
  for (const [url, item] of current) {
    for (const ledger of [state.observed, state.submitted, state.skipped]) {
      if (ledger[url]?.fingerprint === item.legacyFingerprint) ledger[url].fingerprint = item.fingerprint;
    }
  }
  const audit = (url: string, reason: string, item?: CurrentJob, skipped?: SkippedRecord) => {
    const priority = item ? indexingTitlePriority(item.job.title, isPartTimeJob(item.job)) : null;
    // Retain missing/changed queue records even if their previous title is no longer available.
    if (priority !== 2 && !skipped) return;
    priorityAuditEntries.push({ url, title: item?.job.title ?? null, source: item?.source ?? skipped?.source ?? 'unknown',
      reason, postedDate: item?.postedDate ?? skipped?.postedDate ?? '', firstSkippedDate: skipped?.firstSkippedDate, priority });
  };
  // A live vacancy with incomplete schema is not an expired vacancy.
  const publishedUrls = new Set(getPublishedJobs().map(job => jobUrl(job.job_id)));
  for (const url of Object.keys(state.submitted)) {
    if (current.has(url) || publishedUrls.has(url)) continue;
    if (migratedFromV1) {
      delete state.submitted[url];
      delete state.observed[url];
      legacyDeletionsNeutralised += 1;
      continue;
    }
    const observed = state.observed[url] ?? {
      fingerprint: state.submitted[url].fingerprint,
      source: state.submitted[url].source,
      firstObservedDate: daysAgo(date, 1),
    };
    const deletion = createDeletionCandidate(url, state.submitted[url], observed, date);
    state.observed[url] = deletion.observed;
    candidates.push(deletion.candidate);
  }
  const canQueue = (item: CurrentJob) => quotaEligible(item.job) &&
    !(item.job.source.toLowerCase() === 'whatjobs' && /\b(?:placements\s*24|gl\s+inc\.?)(?:\b|$)/i.test(cleanEmployerName(item.job))) && (
    Boolean(state.submitted[item.url]) || !['jobg8','whatjobs'].includes((item.job.source || 'JobG8').toLowerCase()) || eligibleNewListingAge(item.postedDate, date));
  for (const [url, item] of current) {
    if (!canQueue(item)) {
      audit(url, state.skipped[url] ? 'queue_removed_ineligible' : 'ineligible', item, state.skipped[url]);
      delete state.skipped[url];
      continue;
    }
    const observed = state.observed[url];
    const isNew = !observed || migrationFresh.has(url);
    if (isNew && !state.submitted[url]) {
      candidates.push({
        url,
        type: 'URL_UPDATED',
        source: item.source,
        lane: item.source === 'jobg8' ? 'new_jobg8' : 'new_non_jobg8',
        fingerprint: item.fingerprint,
        postedDate: item.postedDate,
        qualityScore: item.qualityScore,
        ...commercialFields(item.job),
        deletionRisk: 0,
        partTimeJobG8Priority: item.partTimeJobG8Priority,
        titlePriority: indexingTitlePriority(item.job.title, isPartTimeJob(item.job)),
        titleFit: quotaTitleFit(item.job.title),
        popularPartTimeMarket: item.popularPartTimeMarket,
      });
    } else if (observed && (observed.fingerprint !== item.fingerprint || (state.submitted[url] && state.submitted[url].fingerprint !== item.fingerprint))) {
      candidates.push({
        url,
        type: 'URL_UPDATED',
        source: item.source,
        lane: 'material_update',
        fingerprint: item.fingerprint,
        postedDate: item.postedDate,
        qualityScore: item.qualityScore,
        ...commercialFields(item.job),
        deletionRisk: 0,
        partTimeJobG8Priority: !state.submitted[url] && item.partTimeJobG8Priority,
        titlePriority: indexingTitlePriority(item.job.title, isPartTimeJob(item.job)),
        titleFit: quotaTitleFit(item.job.title),
        popularPartTimeMarket: item.popularPartTimeMarket,
      });
    }
    if (!isNew && observed?.fingerprint === item.fingerprint && !state.skipped[url]) {
      audit(url, state.submitted[url] ? 'already_submitted' : 'observed_not_queued', item);
    }
    state.observed[url] = {
      fingerprint: item.fingerprint,
      source: item.source,
      firstObservedDate: observed?.firstObservedDate || date,
    };
  }
  for (const url of Object.keys(state.observed)) {
    if (!current.has(url) && !state.submitted[url]) delete state.observed[url];
  }
  const oldestAllowed = daysAgo(date, SKIPPED_WINDOW_DAYS - 1);
  for (const [url, skipped] of Object.entries(state.skipped)) {
    const item = current.get(url);
    const queuedPartTimeJobG8 = Boolean(
      item?.partTimeJobG8Priority && skipped.originalLane === 'new_jobg8'
    );
    if (
      !item ||
      !canQueue(item) ||
      item.fingerprint !== skipped.fingerprint ||
      (!queuedPartTimeJobG8 && skipped.firstSkippedDate < oldestAllowed) ||
      state.submitted[url]
    ) {
      audit(url, !item ? 'queue_removed_not_published' :
        !canQueue(item) ? 'queue_removed_ineligible' :
        item.fingerprint !== skipped.fingerprint ? 'queue_removed_fingerprint_changed' :
        (!queuedPartTimeJobG8 && skipped.firstSkippedDate < oldestAllowed) ? 'queue_removed_expired' :
        'queue_removed_already_submitted', item, skipped);
      delete state.skipped[url];
      continue;
    }
    if (candidates.some((candidate) => candidate.url === url)) continue;
    candidates.push({
      url,
      type: 'URL_UPDATED',
      source: skipped.source,
      lane: skipped.firstSkippedDate === date ? skipped.originalLane : 'recent_skipped',
      fingerprint: skipped.fingerprint,
      postedDate: item.postedDate,
      qualityScore: item.qualityScore,
      ...commercialFields(item.job),
      deletionRisk: 0,
      partTimeJobG8Priority: queuedPartTimeJobG8,
      titlePriority: indexingTitlePriority(item.job.title, isPartTimeJob(item.job)),
        titleFit: quotaTitleFit(item.job.title),
      popularPartTimeMarket: item.popularPartTimeMarket,
      partTimeQueueDate: queuedPartTimeJobG8 && skipped.firstSkippedDate < date
        ? skipped.firstSkippedDate
        : undefined,
    });
  }
  return { candidates, legacyDeletionsNeutralised, priorityAuditEntries };
}

async function submit(candidate: IndexingCandidate, token: string) {
  const response = await fetch(ENDPOINT, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ url: candidate.url, type: candidate.type }),
  });
  const body = await response.text();
  if (!response.ok)
    throw new SubmissionError(
      `${candidate.type} ${candidate.url} failed: HTTP ${response.status} ${body}`,
      response.status
    );
}

function writeRunReport(report: RunReport) {
  if (!RUN_REPORT_PATH) return;
  fs.mkdirSync(path.dirname(RUN_REPORT_PATH), { recursive: true });
  fs.writeFileSync(RUN_REPORT_PATH, `${JSON.stringify(report, null, 2)}\n`, 'utf8');
}

function reportAndLog(report: RunReport) {
  writeRunReport(report);
  console.log(`Run status: ${report.status}`);
  console.log(`Pacific quota date: ${report.pacificDate}`);
  console.log(
    `Daily attempts: ${report.attemptsBeforeRun + report.attempted}/${report.dailyQuota}`
  );
  console.log(`Submitted this run: ${report.submitted}; failed: ${report.failed}`);
  console.log(`Allowance remaining: ${report.allowanceRemaining}`);
  console.log(`Candidates: ${JSON.stringify(report.candidates)}`);
  console.log(`Selected: ${JSON.stringify(report.selected)}`);
  console.log(`Live by source: ${JSON.stringify(report.liveBySource)}`);
  console.log(`Candidates by source: ${JSON.stringify(report.candidateSources)}`);
  console.log(`Selected by source: ${JSON.stringify(report.selectedSources)}`);
  console.log(`Selected by commercial allocation: ${JSON.stringify(report.commercialBuckets)}`);
  console.log(`Deletion visibility evidence: ${JSON.stringify(report.deletionVisibility)}`);
  console.log('Dedicated part-time priority removed; part-time jobs compete in ordinary occupational allocations.');
  console.log(report.message);
}

type DeletionVisibilityReport = {
  status: 'available' | 'stale' | 'unavailable' | 'no_candidates';
  settledThrough: string | null;
  pending: number;
  eligible: number;
  deferred: number;
  selected?: Array<{url: string; clicks: number; impressions: number; lastVisibleDate: string}>;
};

async function loadDeletionVisibility(candidates: IndexingCandidate[], date: string): Promise<DeletionVisibilityReport> {
  const pending = candidates.filter(c => c.type === 'URL_DELETED').length;
  const report: DeletionVisibilityReport = {status:'no_candidates',settledThrough:null,pending,eligible:0,deferred:pending};
  if (!pending) return report;
  const url = process.env.ONTAP_NEON_PROD_DAILY_WRITE_URL?.trim();
  if (!url) {
    console.warn('Deletion evidence unavailable: no Neon connection; defer removals and release quota to JobG8.');
    return {...report,status:'unavailable'};
  }
  const pool = new Pool({connectionString:url,max:1,connectionTimeoutMillis:10000,statement_timeout:15000});
  try {
    const from = daysAgo(date,14), through = daysAgo(date,3);
    const result = await pool.query<{latest_date:string|null}>(
      'SELECT max(report_date)::text AS latest_date FROM ontap_shadow.google_job_listing_daily_totals WHERE report_date <= $1::date', [through]);
    const latest = result.rows[0]?.latest_date ?? null;
    report.settledThrough = latest;
    if (!latest || latest < daysAgo(date,5)) {
      console.warn('Deletion evidence stale or missing; defer removals and release quota to JobG8.');
      return {...report,status:'stale'};
    }
    const {rows} = await pool.query<{url:string;report_date:string;clicks:number;impressions:number}>(
      `SELECT p.page_url AS url, p.report_date::text AS report_date, p.clicks, p.impressions
       FROM ontap_shadow.google_job_listing_daily_pages p
       JOIN ontap_shadow.google_job_listing_daily_totals t USING (report_date)
       WHERE p.report_date BETWEEN $1::date AND $2::date AND p.impressions > 0`, [from,latest]);
    const eligible = applyDeletionVisibility(candidates, rows.map(r=>({
      url:r.url,reportDate:r.report_date,clicks:Number(r.clicks),impressions:Number(r.impressions)
    })),date);
    return {...report,status:'available',eligible,deferred:pending-eligible};
  } catch {
    // Never print connection details or block the commercial submissions.
    console.warn('Deletion evidence query unavailable; defer removals and release quota to JobG8.');
    return {...report,status:'unavailable'};
  } finally {
    await pool.end().catch(()=>undefined);
  }
}

async function main() {
  const dryRun = process.argv.includes('--dry-run');
  const date = pacificDate(new Date());
  if (NEW_NON_JOBG8_RESERVE > DAILY_QUOTA)
    throw new Error('Non-JobG8 Google Indexing cap exceeds the daily quota');
  if (PART_TIME_JOBG8_DAILY_LIMIT > DAILY_QUOTA)
    throw new Error('Part-time JobG8 Indexing priority exceeds the daily quota');
  if (DAILY_QUOTA < 1) throw new Error('GOOGLE_INDEXING_DAILY_QUOTA must be at least 1');
  const current = currentJobs();
  const prepared = prepareState(readRawState(), current, date);
  const state = prepared.state;
  const built = buildCandidates(
    state,
    current,
    date,
    prepared.migrationFresh,
    prepared.migratedFromV1
  );
  const deletionVisibility = await loadDeletionVisibility(built.candidates,date);
  const policyAttempts: AttemptSummary[] = state.day.attempts.map((attempt) => ({
    ...attempt,
    commercialBucket: attempt.commercialBucket ?? (current.get(attempt.url)?.job ? commercialBucket(current.get(attempt.url)!.job) : undefined),
    partTimeJobG8Priority: attempt.partTimeJobG8Priority ?? Boolean(
      attempt.source === 'jobg8' &&
      attempt.type === 'URL_UPDATED' &&
      (attempt.lane === 'new_jobg8' || attempt.lane === 'recent_skipped') &&
      current.get(attempt.url)?.partTimeJobG8Priority
    ),
  }));
  const planned = selectIndexingCandidates(built.candidates, policyAttempts, {
    dailyQuota: DAILY_QUOTA,
    selectionDate: date,
    newNonJobg8Reserve: NEW_NON_JOBG8_RESERVE,
    deletionReserve: DELETION_RESERVE,
    partTimeJobG8DailyLimit: PART_TIME_JOBG8_DAILY_LIMIT,
    whatJobsDailyLimit: 5,
  });
  // Manual smoke tests use the same eligibility, priority and daily ledger,
  // but send at most five updates rather than spending the deletion allowance.
  const selected = process.env.GOOGLE_INDEXING_SMOKE_TEST === 'true'
    ? planned.filter((candidate) => candidate.type === 'URL_UPDATED').slice(0, 5)
    : planned;
  const attemptsBeforeRun = state.day.attempts.length;
  const quotaInvariantViolation = attemptsBeforeRun + selected.length > DAILY_QUOTA;
  if (quotaInvariantViolation)
    throw new Error('Selection would exceed the shared Pacific-day quota');
  const newCandidates = built.candidates.filter(
    (candidate) => candidate.lane === 'new_jobg8' || candidate.lane === 'new_non_jobg8'
  );
  const queueCandidates = built.candidates.filter(
    (candidate) =>
      candidate.lane === 'new_jobg8' ||
      candidate.lane === 'new_non_jobg8' ||
      (candidate.lane === 'material_update' && !state.submitted[candidate.url])
  );
  const selectedKeys = new Set(selected.map((item) => attemptKey(item.type, item.url)));
  for (const candidate of queueCandidates) {
    if (!candidate.fingerprint || state.submitted[candidate.url]) continue;
    state.skipped[candidate.url] = {
      fingerprint: candidate.fingerprint,
      source: candidate.source,
      firstSkippedDate: state.skipped[candidate.url]?.firstSkippedDate || date,
      postedDate: candidate.postedDate,
      qualityScore: candidate.qualityScore,
      originalLane: candidate.source === 'jobg8' ? 'new_jobg8' : 'new_non_jobg8',
    };
  }
  const priorityEntries = [...built.priorityAuditEntries];
  const seenPriorityCandidates = new Set<string>();
  for (const candidate of built.candidates) {
    if (candidate.type !== 'URL_UPDATED' || candidate.titlePriority !== 2 || seenPriorityCandidates.has(candidate.url)) continue;
    seenPriorityCandidates.add(candidate.url);
    const item = current.get(candidate.url);
    const chosen = selectedKeys.has(attemptKey(candidate.type, candidate.url));
    priorityEntries.push({ url: candidate.url, title: item?.job.title ?? null, source: candidate.source,
      reason: chosen ? 'selected' : policyAttempts.some(a => attemptKey(a.type, a.url) === attemptKey(candidate.type, candidate.url)) ? 'already_attempted_today' :
        planned.some(a => attemptKey(a.type, a.url) === attemptKey(candidate.type, candidate.url)) ? 'smoke_test_limit' :
        state.skipped[candidate.url] ? 'not_selected_queued' : 'not_selected_not_queued',
      postedDate: candidate.postedDate, firstSkippedDate: state.skipped[candidate.url]?.firstSkippedDate, priority: 2 });
  }
  const priorityAudit = { counts: priorityEntries.reduce<Record<string, number>>((counts, entry) => {
    counts[entry.reason] = (counts[entry.reason] ?? 0) + 1; return counts;
  }, {}), entries: priorityEntries };
  const base = {
    priorityAudit,
    deletionVisibility: {...deletionVisibility, selected: selected.flatMap(c => c.type === 'URL_DELETED' && c.deletionVisibility ? [{url:c.url, ...c.deletionVisibility}] : [])},
    commercialBuckets: selected.reduce<Record<string,number>>((counts,c) => {
      const key = c.type === 'URL_DELETED' ? 'deletion' : c.source === 'jobg8' ? (c.commercialBucket ?? 'unclassified') : c.url.includes('/whatjobs-') ? 'whatjobs' : c.source;
      counts[key] = (counts[key] ?? 0) + 1;
      return counts;
    }, {}),
    mode: dryRun ? ('dry-run' as const) : ('live' as const),
    pacificDate: date,
    dailyQuota: DAILY_QUOTA,
    eligibleLive: current.size,
    migratedFromV1: prepared.migratedFromV1,
    legacyDeletionsNeutralised: built.legacyDeletionsNeutralised,
    attemptsBeforeRun,
    candidates: laneCounts(built.candidates),
    selected: laneCounts(selected),
    liveBySource: sourceCounts([...current.values()]),
    candidateSources: sourceCounts(built.candidates),
    selectedSources: sourceCounts(selected),
    skippedNewToday: newCandidates.filter(
      (item) => !selectedKeys.has(attemptKey(item.type, item.url))
    ).length,
    recentSkippedAvailable: built.candidates.filter((item) => item.lane === 'recent_skipped')
      .length,
    partTimeJobG8DailyLimit: PART_TIME_JOBG8_DAILY_LIMIT,
    partTimeJobG8Candidates: built.candidates.filter((item) => item.partTimeJobG8Priority === true).length,
    partTimeJobG8AttemptsBeforeRun: policyAttempts.filter((item) => item.partTimeJobG8Priority === true).length,
    selectedPartTimeJobG8: selected.filter((item) => item.partTimeJobG8Priority === true).length,
    selectedPopularPartTimeJobG8: selected.filter(
      (item) => item.partTimeJobG8Priority === true && item.popularPartTimeMarket === true
    ).length,
    quotaInvariantViolation,
  };
  if (dryRun) {
    for (const candidate of selected)
      console.log(`[dry-run] ${candidate.lane} ${candidate.type} ${candidate.url}`);
    reportAndLog({
      ...base,
      status: 'dry-run',
      attempted: 0,
      submitted: 0,
      failed: 0,
      allowanceRemaining: DAILY_QUOTA - attemptsBeforeRun,
      message: `[dry-run] Would attempt ${selected.length} notifications without carrying legacy updates into the new policy.`,
    });
    return;
  }
  const token = process.env.GOOGLE_INDEXING_ACCESS_TOKEN?.trim();
  if (!token) {
    const report: RunReport = {
      ...base,
      status: 'failure',
      attempted: 0,
      submitted: 0,
      failed: 0,
      allowanceRemaining: DAILY_QUOTA - attemptsBeforeRun,
      message: 'GOOGLE_INDEXING_ACCESS_TOKEN is required for a live submission.',
    };
    reportAndLog(report);
    throw new Error(report.message);
  }
  let submitted = 0;
  let failed = 0;
  let attempted = 0;
  let terminalFailure = '';
  const analyticsFirstSeen = firstSeenDates();
  for (const candidate of selected) {
    const attempt: AttemptRecord = {
      url: candidate.url,
      type: candidate.type,
      source: candidate.source,
      lane: candidate.lane,
      partTimeJobG8Priority: false,
      commercialBucket: candidate.commercialBucket,
      attemptedAt: new Date().toISOString(),
      status: 'started',
    };
    state.day.attempts.push(attempt);
    // Separate analytical journal; never affects the authoritative quota ledger.
    const journalPath = process.env.GOOGLE_INDEXING_ANALYTICS_PATH;
    const job = current.get(candidate.url)?.job;
    const journal = () => {
      if (!journalPath) return;
      try {
        fs.appendFileSync(journalPath, JSON.stringify({
          ...attempt,
          pacificDate: state.day.date,
          jobId: job?.job_id ?? decodeURIComponent(candidate.url.split('/').pop() || ''),
          title: job?.title || null,
          family: job ? primaryIndexingFamily(job) : null,
          publishedFamilies: job ? indexingPublishedFamilies(job) : null,
          region: job?.region || null,
          supplier: job?.source || null,
          employmentType: job?.employment_type || null,
          workPattern: job?.work_pattern || null,
          partTime: job ? isPartTimeJob(job) : null,
          postedDate: job?.posted_date || null,
          firstSeenDate: analyticsFirstSeen.get(candidate.url) || null,
          runId: process.env.GITHUB_RUN_ID || null,
        }) + '\n', 'utf8');
      } catch {
        console.warn('::warning::Could not write indexing analytics journal; quota ledger remains authoritative.');
      }
    };
    attempted += 1;
    writeState(state);
    journal();
    try {
      await submit(candidate, token);
      attempt.status = 'success';
      submitted += 1;
      if (candidate.type === 'URL_DELETED') {
        delete state.submitted[candidate.url];
        delete state.observed[candidate.url];
      } else if (candidate.fingerprint) {
        const item = current.get(candidate.url);
        state.submitted[candidate.url] = {
          fingerprint: candidate.fingerprint,
          source: candidate.source,
          submittedAt: new Date().toISOString(),
          hasValidThrough: item?.hasValidThrough ?? false,
        };
        delete state.skipped[candidate.url];
      }
      console.log(`${candidate.lane} ${candidate.type} ${candidate.url}`);
    } catch (error) {
      failed += 1;
      attempt.status = 'failure';
      attempt.httpStatus = error instanceof SubmissionError ? error.status : undefined;
      terminalFailure = error instanceof Error ? error.message : String(error);
      console.error(terminalFailure);
      if (attempt.httpStatus === 429 || attempt.httpStatus === 403) {
        writeState(state);
        journal();
        break;
      }
    }
    writeState(state);
    journal();
  }
  writeState(state);
  const allowanceRemaining = DAILY_QUOTA - state.day.attempts.length;
  const status: RunStatus =
    failed > 0
      ? 'failure'
      : attempted === 0
        ? 'noop'
        : submitted < selected.length
          ? 'partial'
          : 'success';
  const report: RunReport = {
    ...base,
    status,
    attempted,
    submitted,
    failed,
    allowanceRemaining,
    message:
      terminalFailure ||
      (attempted
        ? `Attempted ${attempted} selected notifications under the shared Pacific-day allowance.`
        : 'No eligible notification was selected in this run.'),
  };
  reportAndLog(report);
  if (failed > 0) throw new Error(report.message);
}

main().catch((error) => {
  console.error(error instanceof Error ? error.message : error);
  process.exitCode = 1;
});

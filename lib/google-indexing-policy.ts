export type IndexingSource = 'jobg8' | 'nhs' | 'other' | 'unknown';
export type IndexingLane =
  | 'new_jobg8'
  | 'new_non_jobg8'
  | 'deletion'
  | 'material_update'
  | 'recent_skipped';
export type NotificationType = 'URL_UPDATED' | 'URL_DELETED';

export type CommercialBucket = 'early_career' | 'finance' | 'admin' | 'legal' | 'marketing';
export const COMMERCIAL_ALLOCATIONS: Record<CommercialBucket, number> = { early_career: 50, finance: 45, admin: 40, legal: 25, marketing: 15 };

export type IndexingCandidate = {
  url: string;
  type: NotificationType;
  source: IndexingSource;
  lane: IndexingLane;
  fingerprint?: string;
  postedDate: string;
  qualityScore: number;
  deletionRisk: number;
  missingSinceDate?: string;
  deletionVisibility?: { clicks: number; impressions: number; lastVisibleDate: string };
  commercialBucket?: CommercialBucket;
  employerPriority?: number;
  financeEarlyCareer?: boolean;
  preferredSalary?: boolean;
  partTime?: boolean;
  titlePriority?: 0 | 1 | 2;
  titleFit?: number;
  partTimeJobG8Priority?: boolean;
  popularPartTimeMarket?: boolean;
  partTimeQueueDate?: string;
};

export type AttemptSummary = {
  url: string;
  type: NotificationType;
  lane: IndexingLane;
  source?: IndexingSource;
  commercialBucket?: CommercialBucket;
  partTimeJobG8Priority?: boolean;
};

export function createDeletionCandidate(
  url: string,
  submitted: { source: IndexingSource; hasValidThrough: boolean },
  observed: {
    fingerprint: string;
    source: IndexingSource;
    firstObservedDate: string;
    missingSinceDate?: string;
  },
  date: string
) {
  const retainedObservation = {
    ...observed,
    missingSinceDate: observed.missingSinceDate ?? date,
  };

  return {
    observed: retainedObservation,
    candidate: {
      url,
      type: 'URL_DELETED' as const,
      source: submitted.source,
      lane: 'deletion' as const,
      postedDate: '',
      qualityScore: 0,
      deletionRisk: submitted.hasValidThrough ? 1 : 3,
      missingSinceDate: retainedObservation.missingSinceDate,
    },
  };
}

export type SelectionConfig = {
  dailyQuota: number;
  selectionDate?: string;
  newNonJobg8Reserve: number;
  deletionReserve: number;
  partTimeJobG8DailyLimit?: number;
  whatJobsDailyLimit?: number;
};

export function pacificDate(now: Date): string {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone: 'America/Los_Angeles',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(now);
}

export function daysAgo(date: string, days: number): string {
  const parsed = new Date(`${date}T12:00:00Z`);
  parsed.setUTCDate(parsed.getUTCDate() - days);
  return parsed.toISOString().slice(0, 10);
}

export function attemptKey(type: NotificationType, url: string): string {
  return `${type} ${url}`;
}

// Provisional owner-approved title groups. Eligibility is checked separately.
export function indexingTitlePriority(title: string, partTime: boolean): 0 | 1 | 2 {
  const t = title.toLowerCase().replace(/[–—-]/g, ' ').replace(/\s+/g, ' ').trim();
  if (/\b(?:office administrator|executive assistant|receptionist|marketing assistant|junior finance assistant|accounts administrator|graduate finance assistant)\b/.test(t)) return 2;
  if (/^(?:(?:temporary|temp|part time|full time|general)\s+)*administrator(?:\s*\([^)]*\))?$/.test(t)) return 2;
  if (partTime && /^(?:(?:temporary|temp|part time|general|office)\s+)*administrator\b/.test(t)) return 2;
  if (/\bconveyancing assistant\b/.test(t)) return 1;
  return 0;
}

function compareTitleAndMarket(left: IndexingCandidate, right: IndexingCandidate): number {
  return (right.titlePriority ?? 0) - (left.titlePriority ?? 0) ||
    (right.titleFit ?? 0) - (left.titleFit ?? 0) ||
    Number(right.popularPartTimeMarket === true) - Number(left.popularPartTimeMarket === true);
}

export function compareCandidates(left: IndexingCandidate, right: IndexingCandidate): number {
  if (left.type === 'URL_DELETED' || right.type === 'URL_DELETED') {
    const risk = right.deletionRisk - left.deletionRisk;
    if (risk) return risk;
  }
  if (left.type === 'URL_UPDATED' && right.type === 'URL_UPDATED') {
    // Freshness first: never promote an older dated advert over a newer one.
    const date = right.postedDate.localeCompare(left.postedDate);
    if (date) return date;
    const priority = compareTitleAndMarket(left, right);
    if (priority) return priority;
  }
  const date = right.postedDate.localeCompare(left.postedDate);
  if (date) return date;
  const quality = right.qualityScore - left.qualityScore;
  if (quality) return quality;
  return left.url.localeCompare(right.url);
}

// Ordinary queue only: title priority within an inclusive 0–5 day window.
export function compareWindowCandidates(left: IndexingCandidate, right: IndexingCandidate, date: string): number {
  if (left.type !== 'URL_UPDATED' || right.type !== 'URL_UPDATED') return compareCandidates(left, right);
  const cutoff = daysAgo(date, 5);
  const recent = (item: IndexingCandidate) => /^\d{4}-\d{2}-\d{2}$/.test(item.postedDate) && item.postedDate >= cutoff && item.postedDate <= date;
  const l = recent(left), r = recent(right);
  if (l !== r) return Number(r) - Number(l);
  if (l && r) {
    const priority = (right.titlePriority ?? 0) - (left.titlePriority ?? 0);
    if (priority) return priority;
  }
  return compareCandidates(left, right);
}

// Recent, settled Search Console Job Listing rows: evidence after the first
// missing date, not a claim that the URL is currently indexed.
export type DeletionVisibilityRow = { url: string; reportDate: string; clicks: number; impressions: number };
export function applyDeletionVisibility(candidates: IndexingCandidate[], rows: DeletionVisibilityRow[], date: string): number {
  const pending = new Map(candidates.filter(c => c.type === 'URL_DELETED').map(c => [c.url,c]));
  for (const c of pending.values()) delete c.deletionVisibility;
  for (const row of rows) {
    const c = pending.get(row.url);
    if (!c?.missingSinceDate || row.reportDate <= c.missingSinceDate ||
        row.reportDate < daysAgo(date, 14) || row.reportDate > daysAgo(date, 3) ||
        !Number.isFinite(row.impressions) || row.impressions <= 0 ||
        !Number.isFinite(row.clicks) || row.clicks < 0) continue;
    const previous = c.deletionVisibility;
    c.deletionVisibility = {
      clicks: (previous?.clicks ?? 0) + row.clicks,
      impressions: (previous?.impressions ?? 0) + row.impressions,
      lastVisibleDate: !previous || previous.lastVisibleDate < row.reportDate ? row.reportDate : previous.lastVisibleDate,
    };
  }
  return [...pending.values()].filter(c => c.deletionVisibility).length;
}

function compareDeletionVisibility(a: IndexingCandidate, b: IndexingCandidate): number {
  const l = a.deletionVisibility!, r = b.deletionVisibility!;
  return r.clicks - l.clicks || r.lastVisibleDate.localeCompare(l.lastVisibleDate) ||
    r.impressions - l.impressions || compareCandidates(a,b);
}

/** Commercial trial: allocations are targets, not ceilings; protect the shared ledger. */
function compareCommercial(left: IndexingCandidate, right: IndexingCandidate, date?: string): number {
  if (date) {
    const recent = (item: IndexingCandidate) => eligibleNewListingAge(item.postedDate, date) && !!item.postedDate;
    const delta = Number(recent(right)) - Number(recent(left));
    if (delta) return delta;
  }
  return (right.employerPriority ?? 0) - (left.employerPriority ?? 0) ||
    Number(right.financeEarlyCareer === true) - Number(left.financeEarlyCareer === true) ||
    (right.titlePriority ?? 0) - (left.titlePriority ?? 0) ||
    (right.titleFit ?? 0) - (left.titleFit ?? 0) ||
    (right.qualityScore - left.qualityScore) ||
    Number(right.preferredSalary === true) - Number(left.preferredSalary === true) ||
    Number(right.popularPartTimeMarket === true) - Number(left.popularPartTimeMarket === true) ||
    Number(left.partTime === true) - Number(right.partTime === true) ||
    right.postedDate.localeCompare(left.postedDate) ||
    left.url.localeCompare(right.url);
}

export function isWhatJobsIndexingUrl(url: string): boolean {
  return /\/whatjobs-[0-9a-f]{64}(?:[/?#]|$)/i.test(url);
}

export function selectIndexingCandidates(
  candidates: IndexingCandidate[],
  previousAttempts: AttemptSummary[],
  config: SelectionConfig
): IndexingCandidate[] {
  const used = new Set(previousAttempts.map(a => attemptKey(a.type, a.url)));
  const selected: IndexingCandidate[] = [];
  const available = candidates.filter(c => !used.has(attemptKey(c.type, c.url)));
  const remaining = () => Math.max(0, config.dailyQuota - previousAttempts.length - selected.length);
  const take = (pool: IndexingCandidate[], limit: number) => {
    let count = 0;
    for (const candidate of pool) {
      if (count >= limit || remaining() <= 0) break;
      const key = attemptKey(candidate.type, candidate.url);
      if (used.has(key)) continue;
      used.add(key);
      selected.push(candidate);
      count++;
    }
  };

  take(available.filter(c => c.type === 'URL_DELETED' && c.deletionVisibility && c.deletionVisibility.impressions > 0).sort(compareDeletionVisibility),
    Math.max(0, config.deletionReserve - previousAttempts.filter(a => a.type === 'URL_DELETED').length));

  // WhatJobs has five protected trial slots, always within the existing overall non-JobG8 cap.
  const previousNonJobG8 = previousAttempts.filter(a => a.source ? a.source !== 'jobg8' : a.lane === 'new_non_jobg8').length;
  const nonJobG8Remaining = () => Math.max(0, config.newNonJobg8Reserve - previousNonJobG8 -
    selected.filter(c => c.source !== 'jobg8' && c.type === 'URL_UPDATED').length);
  const whatJobsRemaining = Math.max(0, (config.whatJobsDailyLimit ?? 5) -
    previousAttempts.filter(a => a.type === 'URL_UPDATED' && isWhatJobsIndexingUrl(a.url)).length);
  const sort = (a: IndexingCandidate, b: IndexingCandidate) => compareCommercial(a, b, config.selectionDate);
  const updates = available.filter(c => c.type === 'URL_UPDATED');
  const commercial = updates.filter(c => c.source === 'jobg8').sort(sort);
  const whatJobs = updates.filter(c => c.source !== 'jobg8' && isWhatJobsIndexingUrl(c.url)).sort(sort);
  // Reserve available WhatJobs capacity while selecting targets; use it after targets.
  const trialSlots = Math.min(whatJobsRemaining, nonJobG8Remaining(), new Set(whatJobs.map(c => c.url)).size, remaining());
  for (const [bucket, target] of Object.entries(COMMERCIAL_ALLOCATIONS)) {
    const prior = previousAttempts.filter(a => a.type === 'URL_UPDATED' && a.source === 'jobg8' && a.commercialBucket === bucket).length;
    take(commercial.filter(c => c.commercialBucket === bucket), Math.max(0, Math.min(target - prior, remaining() - trialSlots)));
  }
  take(whatJobs, trialSlots);
  // Unfilled family/early-career slots return to JobG8; no dedicated part-time allocation.
  take(commercial, remaining());
  // Preserve existing NHS/other fallback, never expand the shared cap, and never exceed the WhatJobs cap.
  const fallback = updates.filter(c => c.source !== 'jobg8' && !isWhatJobsIndexingUrl(c.url))
    .sort((a,b) => config.selectionDate ? compareWindowCandidates(a,b,config.selectionDate) : compareCandidates(a,b));
  take(fallback, nonJobG8Remaining());
  return selected;
}

// Only the four owner-approved office-job families qualify for URL_UPDATED.
// Keep deletion eligibility independent of family and retain the full live inventory.
export function isCoreIndexingFamily(category: string): boolean {
  return new Set([
    'admin/service – office support',
    'finance / accounts',
    'legal assistant / paralegal',
    'marketing',
  ]).has(category.trim().toLowerCase().replace(/\s+/g, ' ').replace(/[—-]/g, '–'));
}

export function indexingPublishedFamilies(job: { category: string; published_families?: string[] }): string[] {
  return [...new Set(job.published_families ?? [job.category])].filter(Boolean).sort();
}

// Occupational classification for the API only. Do not change page membership.
export function primaryIndexingFamily(job: { title: string; category: string; published_families?: string[] }): string | null {
  const families = indexingPublishedFamilies(job).filter(isCoreIndexingFamily);
  if (!families.length) return null;
  const title = job.title.toLowerCase();
  const finance = 'Finance / Accounts';
  const legal = 'Legal Assistant / Paralegal';
  const marketing = 'Marketing';
  const matches = [
    [finance, /\b(accounts? (?:assistant|administrator|clerk|payable|receivable|semi senior)|assistant accountant|junior accountant|credit control(?:ler)?|bookkeep(?:er|ing)|payroll|purchase ledger|sales ledger|finance (?:assistant|administrator|officer|clerk))\b/],
    [legal, /\b(paralegal|legal (?:assistant|secretary|administrator)|conveyancing assistant)\b/],
    [marketing, /\b(marketing|brand manager|social media|digital design executive)\b/],
  ] as const;
  const titleMatches = matches.filter(([, pattern]) => pattern.test(title));
  if (titleMatches.length === 1) return titleMatches[0][0];
  const specialists = families.filter(f => !/^admin/i.test(f));
  if (specialists.length === 1) return specialists[0];
  // Ambiguous specialist overlap: stable lexical tie-break, independent of file order.
  return specialists[0] ?? families[0];
}

type QuotaJob = { title:string; category:string; published_families?:string[]; region?:string; salary_min?:string; salary_max?:string; salary_period?:string; salary_text?:string; description?:string; work_pattern?:string; employment_type?:string };

export function quotaPartTime(job: Pick<QuotaJob,'title'|'work_pattern'|'employment_type'>): boolean {
  if (/\bpart[\s-]*time\b/i.test(job.title)) return true;
  if (/\bfull[\s-]*time\b/i.test(job.work_pattern || '')) return false;
  return /\bpart[\s-]*time\b/i.test([job.work_pattern,job.employment_type].join(' '));
}

export function isEarlyCareerTitle(title: string): boolean {
  const t = title.toLowerCase().replace(/[–—-]/g, ' ');
  return /\b(?:graduate|trainee|junior|entry level|school leaver|apprentice|apprenticeship|assistant accountant)\b/.test(t);
}

export function commercialBucket(job: QuotaJob): CommercialBucket | undefined {
  const family = primaryIndexingFamily(job);
  if (!family) return undefined;
  if (isEarlyCareerTitle(job.title)) return 'early_career';
  if (family === 'Finance / Accounts') return 'finance';
  if (family === 'Legal Assistant / Paralegal') return 'legal';
  if (family === 'Marketing') return 'marketing';
  return 'admin';
}

export function preferredSalaryBand(job: Pick<QuotaJob, 'salary_min'|'salary_max'|'salary_period'>): boolean {
  const raw = (job.salary_min || job.salary_max || '').replace(/[,£]/g, '');
  const unit = (job.salary_period || '').toLowerCase();
  const multiplier = /hour|^hr$/.test(unit) ? 1950 : /day|daily/.test(unit) ? 260 : /week/.test(unit) ? 52 : /month/.test(unit) ? 12 : /annual|year|annum/.test(unit) ? 1 : 0;
  const salary = Number(raw) * multiplier;
  return salary >= 23000 && salary <= 35000;
}

export function quotaTitleFit(title:string):number {
  return /\b(?:administrator|administrative assistant|executive assistant|receptionist|accounts? assistant|accounts? payable|accounts? receivable|credit controller|bookkeeper|payroll administrator|purchase ledger|finance assistant|legal assistant|legal secretary|paralegal|conveyancing assistant|marketing assistant|marketing executive|marketing coordinator)\b/i.test(title) ? 1 : 0;
}

export function quotaEligible(job:QuotaJob):boolean {
  if (!primaryIndexingFamily(job)) return false;
  const t=job.title.replace(/[–—-]/g,' ');
  if (/\b(?:senior|head of|marketing manager|marketing project manager|brand manager|customer service advisors?|service desk|helpdesk|recovery worker|wellbeing coordinator|support worker|engineering lead|principal engineer|software developer|web developer|service advisor|drivers?)\b/i.test(t)) return false;
  if (/\b(?:speaking|language required|bilingual)\b/i.test(t)) return false;
  if (/\b(?:manager|director)\b/i.test(t) && /\b(?:marketing|brand|digital|ecommerce|e commerce|social media|seo|ppc)\b/i.test(t)) return false;
  const annual=(n:number,period:string)=> n * (/hour|^hr$/i.test(period)?1950:/day|daily/i.test(period)?260:/week/i.test(period)?52:/month/i.test(period)?12:1);
  const raw=(job.salary_min || job.salary_max || '').replace(/[,£]/g,'');
  if (raw && Number.isFinite(Number(raw)) && annual(Number(raw),job.salary_period||'')>50000) return false;
  // Only explicit salary-labelled amounts, or currency amounts in the title.
  const amount=/(?:£\s*|GBP\s*)(\d[\d,]*(?:\.\d+)?)(k\b)?(?:\s*(?:-|–|to)\s*£?\s*\d[\d,.]*k?)?\s*(per\s+(?:hour|day|week|month|annum|year)|\/(?:hr|hour|day|week|month)|p\.?a\.?|hourly|daily|a year)?/gi;
  const description=(job.description||'').replace(/<[^>]*>/g,' ');
  const salaryClauses=description.match(/(?:\bsalary\b|\bpay rate\b|\brate of pay\b|\bpay\s*:)[^.!?\n]{0,120}/gi)||[];
  for (const source of [t,job.salary_text||'',...salaryClauses]) {
    for (const m of source.matchAll(amount)) {
      const n=Number(m[1].replace(/,/g,''))*(m[2]?1000:1);
      const unit=(m[3]||'').replace(/^per\s+|^\//i,'');
      if (annual(n,unit)>50000) return false;
    }
  }
  return true;
}

/** Older live vacancies remain visible; don't spend new-addition quota on them. */
export function eligibleNewListingAge(postedDate: string, asOf: string): boolean {
  const date = postedDate.slice(0, 10);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) return true; // legacy feed without a source date
  const age = (Date.parse(asOf.slice(0, 10)) - Date.parse(date)) / 86400000;
  return Number.isFinite(age) && age >= 0 && age <= 5;
}

export type IndexingSource = 'jobg8' | 'nhs' | 'other' | 'unknown';
export type IndexingLane =
  | 'new_jobg8'
  | 'new_non_jobg8'
  | 'deletion'
  | 'material_update'
  | 'recent_skipped';
export type NotificationType = 'URL_UPDATED' | 'URL_DELETED';

export type IndexingCandidate = {
  url: string;
  type: NotificationType;
  source: IndexingSource;
  lane: IndexingLane;
  fingerprint?: string;
  postedDate: string;
  qualityScore: number;
  deletionRisk: number;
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
    },
  };
}

export type SelectionConfig = {
  dailyQuota: number;
  selectionDate?: string;
  newNonJobg8Reserve: number;
  deletionReserve: number;
  partTimeJobG8DailyLimit: number;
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

export function selectIndexingCandidates(
  candidates: IndexingCandidate[],
  previousAttempts: AttemptSummary[],
  config: SelectionConfig
): IndexingCandidate[] {
  const attemptedKeys = new Set(
    previousAttempts.map((attempt) => attemptKey(attempt.type, attempt.url))
  );
  const selectedKeys = new Set<string>();
  const selected: IndexingCandidate[] = [];
  const isWhatJobsUrl = (url: string) => /\/job\/whatjobs-[0-9a-f]{64}(?:[/?#]|$)/i.test(url) || /\/whatjobs-[0-9a-f]{64}(?:[/?#]|$)/i.test(url);
  const whatJobsCap = config.whatJobsDailyLimit ?? 10;
  const previousWhatJobs = previousAttempts.filter(a => a.type === 'URL_UPDATED' && isWhatJobsUrl(a.url)).length;
  const previousDeletions = previousAttempts.filter((attempt) => attempt.type === 'URL_DELETED').length;
  const previousNonJobG8 = previousAttempts.filter(
    (attempt) => attempt.source ? attempt.source !== 'jobg8' : attempt.lane === 'new_non_jobg8'
  ).length;

  const available = candidates
    .filter((candidate) => !attemptedKeys.has(attemptKey(candidate.type, candidate.url)))
    .sort((left, right) => config.selectionDate ? compareWindowCandidates(left, right, config.selectionDate) : compareCandidates(left, right));
  const remainingDaily = () =>
    Math.max(0, config.dailyQuota - previousAttempts.length - selected.length);

  function takeLane(lane: IndexingLane, count: number) {
    if (count <= 0 || remainingDaily() <= 0) return;
    let taken = 0;
    for (const candidate of available) {
      if (candidate.lane !== lane || selectedKeys.has(attemptKey(candidate.type, candidate.url))) {
        continue;
      }
      selected.push(candidate);
      selectedKeys.add(attemptKey(candidate.type, candidate.url));
      taken += 1;
      if (taken >= count) break;
      if (remainingDaily() <= 0) break;
    }
  }

  // Deletions retain a fixed allowance and are processed before updates.
  takeLane('deletion', Math.max(0, config.deletionReserve - previousDeletions));

  // Give the part-time JobG8 daily slice first claim after deletions. Within
  // the pending queue, process fresh candidates first, then newest skipped batches first; within a batch,
  // title priority comes before existing popular-market preference, then posted date.
  const isPartTimeJobG8 = (candidate: IndexingCandidate) =>
    candidate.source === 'jobg8' &&
    candidate.type === 'URL_UPDATED' &&
    candidate.partTimeJobG8Priority === true;
  const partTimeAttemptCount = previousAttempts.filter(
    (attempt) => attempt.source === 'jobg8' &&
      attempt.type === 'URL_UPDATED' &&
      attempt.partTimeJobG8Priority === true
  ).length;
  const partTimeCandidates = available
    .filter(isPartTimeJobG8)
    .sort((left, right) => {
      const leftQueueDate = left.partTimeQueueDate ?? '';
      const rightQueueDate = right.partTimeQueueDate ?? '';
      if (leftQueueDate && rightQueueDate && leftQueueDate !== rightQueueDate)
        return rightQueueDate.localeCompare(leftQueueDate);
      if (leftQueueDate !== rightQueueDate) return leftQueueDate ? 1 : -1;
      const priority = compareTitleAndMarket(left, right);
      if (priority) return priority;
      return compareCandidates(left, right);
    });
  const partTimeRemaining = Math.max(0, config.partTimeJobG8DailyLimit - partTimeAttemptCount);
  const partTimeCandidateKeys = new Set(
    partTimeCandidates.map((candidate) => attemptKey(candidate.type, candidate.url))
  );
  let selectedPartTime = 0;
  for (const candidate of partTimeCandidates) {
    if (selectedPartTime >= partTimeRemaining || remainingDaily() <= 0) break;
    selected.push(candidate);
    selectedKeys.add(attemptKey(candidate.type, candidate.url));
    selectedPartTime += 1;
  }

  // JobG8 is the commercial priority. Every available JobG8 candidate can use
  // the remaining quota; its old 160-slot reserve is a minimum, not a ceiling.
  const isJobG8 = (candidate: IndexingCandidate) => candidate.source === 'jobg8';
  for (const candidate of available) {
    if (!isJobG8(candidate) || candidate.lane === 'deletion' ||
        partTimeCandidateKeys.has(attemptKey(candidate.type, candidate.url)) ||
        selectedKeys.has(attemptKey(candidate.type, candidate.url))) continue;
    if (remainingDaily() <= 0) break;
    selected.push(candidate);
    selectedKeys.add(attemptKey(candidate.type, candidate.url));
  }

  // Non-paying sources are capped at 10% of the 200-call daily allowance.
  // Unused JobG8 capacity is never released to them.
  const nonJobG8Remaining = Math.max(0, config.newNonJobg8Reserve - previousNonJobG8);
  for (const candidate of available) {
    if (isJobG8(candidate) || candidate.lane === 'deletion' || selectedKeys.has(attemptKey(candidate.type, candidate.url))) continue;
    if (remainingDaily() <= 0 || selected.filter((item) => !isJobG8(item) && item.lane !== 'deletion').length >= nonJobG8Remaining) break;
    if (isWhatJobsUrl(candidate.url) && previousWhatJobs + selected.filter(i => i.type === 'URL_UPDATED' && isWhatJobsUrl(i.url)).length >= whatJobsCap) continue;
    selected.push(candidate);
    selectedKeys.add(attemptKey(candidate.type, candidate.url));
  }

  // The 25-slot part-time slice is a priority, not a hard ceiling when
  // the ordinary allocations leave quota unused. Preserve queue ordering
  // and never displace any candidate selected by the existing rules.
  for (const candidate of partTimeCandidates) {
    if (remainingDaily() <= 0) break;
    const key = attemptKey(candidate.type, candidate.url);
    if (selectedKeys.has(key)) continue;
    selected.push(candidate);
    selectedKeys.add(key);
  }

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

export function quotaTitleFit(title:string):number {
  return /\b(?:administrator|administrative assistant|executive assistant|receptionist|accounts? assistant|accounts? payable|accounts? receivable|credit controller|bookkeeper|payroll administrator|purchase ledger|finance assistant|legal assistant|legal secretary|paralegal|conveyancing assistant|marketing assistant|marketing executive|marketing coordinator)\b/i.test(title) ? 1 : 0;
}

export function quotaEligible(job:QuotaJob):boolean {
  if (!primaryIndexingFamily(job)) return false;
  const t=job.title.replace(/[–—-]/g,' ');
  // Narrow exception for the owner-approved Graduate Finance Assistant title only.
  if (/\bgraduate\b/i.test(t) && !/\bgraduate finance assistant\b/i.test(t)) return false;
  if (/\b(?:senior|head of|marketing manager|marketing project manager|brand manager|customer service advisors?|service desk|helpdesk|recovery worker|wellbeing coordinator|support worker|engineering lead|principal engineer|software developer|web developer|service advisor|drivers?)\b/i.test(t)) return false;
  if (/\b(?:speaking|language required|bilingual)\b/i.test(t)) return false;
  if (/\b(?:manager|director)\b/i.test(t) && /\b(?:marketing|brand|digital|ecommerce|e commerce|social media|seo|ppc)\b/i.test(t)) return false;
  const annual=(n:number,period:string)=> n * (/hour|^hr$/i.test(period)?1950:/day|daily/i.test(period)?260:/week/i.test(period)?52:/month/i.test(period)?12:1);
  const raw=(job.salary_min || job.salary_max || '').replace(/[,£]/g,'');
  if (raw && Number.isFinite(Number(raw)) && annual(Number(raw),job.salary_period||'')>=45000) return false;
  // Only explicit salary-labelled amounts, or currency amounts in the title.
  const amount=/(?:£\s*|GBP\s*)(\d[\d,]*(?:\.\d+)?)(k\b)?(?:\s*(?:-|–|to)\s*£?\s*\d[\d,.]*k?)?\s*(per\s+(?:hour|day|week|month|annum|year)|\/(?:hr|hour|day|week|month)|p\.?a\.?|hourly|daily|a year)?/gi;
  const description=(job.description||'').replace(/<[^>]*>/g,' ');
  const salaryClauses=description.match(/(?:\bsalary\b|\bpay rate\b|\brate of pay\b|\bpay\s*:)[^.!?\n]{0,120}/gi)||[];
  for (const source of [t,job.salary_text||'',...salaryClauses]) {
    for (const m of source.matchAll(amount)) {
      const n=Number(m[1].replace(/,/g,''))*(m[2]?1000:1);
      const unit=(m[3]||'').replace(/^per\s+|^\//i,'');
      if (annual(n,unit)>=45000) return false;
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

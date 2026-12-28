import { cleanEmployerName, employerFactLabel, formatSalary } from '@/lib/job-facts';
import type { PublishedJob } from '@/lib/published-jobs';

const INCOMPLETE_DESCRIPTION = /click apply for full job details|click apply for more details/i;
const GENERIC_LOCATION = /^(?:not specified|unknown|n\/?a|none)$/i;
const RELIABLE_POSTED_DATE_BASES = new Set(['source', 'jobg8_start_date', 'ontap_first_published']);

export type JobPostingSchema = Record<string, unknown>;

function text(value: unknown): string {
  return typeof value === 'string' ? value.trim() : '';
}

function isValidDateOnly(candidate: string): boolean {
  const dateOnly = candidate.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!dateOnly) return false;
  const year = Number(dateOnly[1]);
  const month = Number(dateOnly[2]);
  const day = Number(dateOnly[3]);
  const parsed = new Date(Date.UTC(year, month - 1, day));
  return (
    parsed.getUTCFullYear() === year &&
    parsed.getUTCMonth() === month - 1 &&
    parsed.getUTCDate() === day
  );
}

export function isValidIsoDate(value: string): boolean {
  const candidate = text(value);
  if (isValidDateOnly(candidate)) return true;

  if (candidate.length < 11 || !isValidDateOnly(candidate.slice(0, 10))) {
    return false;
  }

  return (
    /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})$/.test(candidate) &&
    !Number.isNaN(Date.parse(candidate))
  );
}

export function hasCompleteJobDescription(value: string): boolean {
  const normalised = text(value).replace(/\s+/g, ' ');
  return normalised.length >= 200 && !INCOMPLETE_DESCRIPTION.test(normalised);
}

export function isFullyRemoteJob(job: PublishedJob): boolean {
  const title = text(job.title);
  const description = text(job.description);
  const combined = `${title}\n${description}`;

  if (/\b(?:fully|100%)\s+remote\b/i.test(combined)) return true;

  return (
    /\bhome[- ]based\b/i.test(combined) &&
    /\bno geographical restriction\b/i.test(description) &&
    /\b(?:around|across|within) the uk\b/i.test(description)
  );
}

function descriptionHtml(value: string): string {
  const escapeHtml = (content: string) =>
    content
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');

  return value
    .split(/\n{2,}/)
    .map((paragraph) => `<p>${escapeHtml(paragraph).replace(/\n/g, '<br>')}</p>`)
    .join('');
}

function postedDate(job: PublishedJob): string {
  const basis = text(job.posted_date_basis).toLowerCase();
  const legacyNeJobsSourceDate = job.source.toLowerCase() === 'nejobs' && !basis;
  const candidate = text(job.posted_date);

  if (
    (RELIABLE_POSTED_DATE_BASES.has(basis) || legacyNeJobsSourceDate) &&
    isValidIsoDate(candidate)
  ) {
    return candidate;
  }

  // NHS Jobs source timestamps can contain provider precision without a timezone,
  // for example 2026-08-18T11:20:36.306867. Google accepts a factual date-only
  // value, so retain that source date without asserting an unknown timezone.
  if (job.source.trim().toLowerCase() === 'nhs jobs' && basis === 'source') {
    const nhsTimestamp = candidate.match(
      /^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}:\d{2}(?:\.\d+)?$/
    );
    if (nhsTimestamp && isValidDateOnly(nhsTimestamp[1])) return nhsTimestamp[1];
  }
  return '';
}

function validThrough(job: PublishedJob): string {
  if (isValidIsoDate(job.closing_datetime)) return job.closing_datetime;
  if (isValidIsoDate(job.closing_date)) {
    return `${job.closing_date.slice(0, 10)}T23:59:59+01:00`;
  }
  return '';
}

function hiringOrganizationName(job: PublishedJob): string {
  return employerFactLabel(job) === 'Recruiter'
    ? 'Confidential'
    : cleanEmployerName(job) || 'Confidential';
}

function physicalLocation(job: PublishedJob) {
  const locality = text(job.location);
  const region = text(job.region);
  if ((!locality || GENERIC_LOCATION.test(locality)) && !region) return null;

  return {
    '@type': 'Place',
    address: {
      '@type': 'PostalAddress',
      ...(!locality || GENERIC_LOCATION.test(locality) ? {} : { addressLocality: locality }),
      ...(region ? { addressRegion: region } : {}),
      addressCountry: 'GB',
    },
  };
}

// A supplier's salary fields may disagree with explicitly advertised pay.
// Compare only salary-labelled amounts, not benefits, budgets or other money.
function descriptionSalaryConflicts(description: string, min: number, max: number, unit: string): boolean {
  const amount = String.raw`£\s*(\d[\d,]*(?:\.\d+)?)(k)?`;
  const salary = new RegExp(String.raw`\b(?:salary|pay|remuneration)\s*(?:(?:of|is|:|=|-|range|offered)\s*)*(?:(up\s+to|from|starting\s+(?:at|from)|at\s+least)\s+)?`
    + amount + String.raw`(?:\s*(?:[-–—]|to|\s+)\s*` + amount + String.raw`)?\s*(?:(?:per\s+|/\s*|an?\s+)(annum|year|hour|hr|day|week|month)|p\.?a\.?|ph\b)?`, 'gi');
  for (const match of description.matchAll(salary)) {
    const number = (value: string, k?: string) => Number(value.replace(/,/g, '')) * (k ? 1000 : 1);
    const rawFirst = number(match[2], match[3]);
    const rawSecond = match[4] ? number(match[4], match[5]) : undefined;
    const explicitUnit = match[6]?.toLowerCase();
    const advertisedUnit = explicitUnit
      ? ({annum:'YEAR',year:'YEAR',hour:'HOUR',hr:'HOUR',day:'DAY',week:'WEEK',month:'MONTH'} as Record<string,string>)[explicitUnit]
      : rawFirst >= 10000 ? 'YEAR' : undefined;
    if (advertisedUnit !== unit || !Number.isFinite(rawFirst)) continue;
    // Match the visible site's existing whole-pound annual salary format.
    const first = unit === 'YEAR' ? Math.round(rawFirst) : rawFirst;
    const second = rawSecond === undefined ? undefined : unit === 'YEAR' ? Math.round(rawSecond) : rawSecond;
    const following = description.slice((match.index ?? 0) + match[0].length);
    // OTE, bonuses, FTE and pro-rata statements are not directly comparable.
    if (/^\s*(?:OTE|bonus|commission|FTE|pro[- ]?rata)\b/i.test(following)) continue;
    if (second !== undefined) {
      if (second >= first && (first !== min || second !== max)) return true;
    } else if (match[1]) {
      // A corroborating cap/floor is compatible with a genuine range.
      const cap = /^up/i.test(match[1]);
      if (min === max || (cap ? first !== max : first !== min)) return true;
    } else if (min === max && first !== min) {
      return true;
    }
  }
  return false;
}

// Only use an explicit, visible GBP salary supplied with the advert. Never
// estimate, annualise or use a commission/OTE/pro-rata-only figure in markup.
export function explicitBaseSalary(job: PublishedJob): Record<string, unknown> | undefined {
  const salary = formatSalary(job.salary_text);
  const match = salary.match(/^£\s*([\d,]+(?:\.\d+)?)\s*(?:[-–—]\s*£?\s*([\d,]+(?:\.\d+)?)\s*)?(?:per\s+(year|annum|hour|day|week|month)|\/\s*(year|hour|hr|day|week|month)|p\.?a\.?)$/i);
  if (!match) return undefined;
  const unit = (match[3] || match[4] || 'annum').toLowerCase();
  const unitText = ({year:'YEAR',annum:'YEAR',hour:'HOUR',hr:'HOUR',day:'DAY',week:'WEEK',month:'MONTH'} as Record<string,string>)[unit];
  const min = Number(match[1].replace(/,/g, ''));
  const max = match[2] ? Number(match[2].replace(/,/g, '')) : min;
  if (!unitText || !Number.isFinite(min) || !Number.isFinite(max) || min <= 0 || max < min) return undefined;
  const source = (value: string) => Number(value.replace(/[,£]/g, ''));
  if (job.salary_min && source(job.salary_min) !== min) return undefined;
  if (job.salary_max && source(job.salary_max) !== max) return undefined;
  const period = text(job.salary_period).toLowerCase();
  const sourceUnit = ({annual:'YEAR',annually:'YEAR',year:'YEAR',yearly:'YEAR',annum:'YEAR',hour:'HOUR',hourly:'HOUR',hr:'HOUR',day:'DAY',daily:'DAY',week:'WEEK',weekly:'WEEK',month:'MONTH',monthly:'MONTH'} as Record<string,string>)[period];
  if (period && sourceUnit !== unitText) return undefined;
  if (descriptionSalaryConflicts(text(job.description), min, max, unitText)) return undefined;
  return { '@type': 'MonetaryAmount', currency: 'GBP', value: {
    '@type': 'QuantitativeValue', unitText, ...(min === max ? {value:min} : {minValue:min,maxValue:max}),
  }};
}

export function explicitEmploymentType(job: PublishedJob): string[] {
  const values = new Set<string>();
  const hours = text(job.work_pattern).toLowerCase().replace(/[-_]/g, ' ');
  const contract = text(job.employment_type).toLowerCase().replace(/[-_]/g, ' ');
  const pattern = hours || contract;
  if (/\bfull time\b/.test(pattern)) values.add('FULL_TIME');
  if (/\bpart time\b/.test(pattern)) values.add('PART_TIME');
  if (/^(?:temporary|fixed term(?: contract)?|fixed term temporary)$/.test(contract)) values.add('TEMPORARY');
  if (/^(?:contractor|self employed|freelance)$/.test(contract)) values.add('CONTRACTOR');
  if (/^(?:intern|internship)$/.test(contract)) values.add('INTERN');
  return [...values];
}

export function buildJobPostingSchema(
  job: PublishedJob,
  canonicalUrl: string
): JobPostingSchema | null {
  if (!text(job.title) || !hasCompleteJobDescription(job.description)) return null;
  if (!/^https?:\/\//i.test(text(job.apply_url))) return null;

  const datePosted = postedDate(job);
  if (!datePosted) return null;

  const rawExpiry = text(job.closing_datetime) || text(job.closing_date);
  const expiry = validThrough(job);
  if (rawExpiry && !expiry) return null;

  const remote = isFullyRemoteJob(job);
  const location = remote ? null : physicalLocation(job);
  if (!remote && !location) return null;

  const baseSalary = explicitBaseSalary(job);
  const employmentType = explicitEmploymentType(job);
  return {
    '@context': 'https://schema.org',
    '@type': 'JobPosting',
    title: job.title,
    description: descriptionHtml(job.description),
    datePosted,
    ...(baseSalary ? { baseSalary } : {}),
    ...(employmentType.length ? { employmentType: employmentType.length === 1 ? employmentType[0] : employmentType } : {}),
    hiringOrganization: {
      '@type': 'Organization',
      name: hiringOrganizationName(job),
    },
    ...(remote
      ? {
          jobLocationType: 'TELECOMMUTE',
          applicantLocationRequirements: {
            '@type': 'Country',
            name: 'United Kingdom',
          },
        }
      : { jobLocation: location }),
    ...(expiry ? { validThrough: expiry } : {}),
    url: canonicalUrl,
  };
}

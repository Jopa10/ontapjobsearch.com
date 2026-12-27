// Derived views only: never feed these matches back into supplier eligibility.
const roles = [["accounts-assistant-jobs","Accounts Assistant","finance_accounts","Support everyday accounting, such as invoices, ledgers, reconciliation and payment records."],["receptionist-jobs","Receptionist","admin_service","Reception roles typically involve welcoming visitors, answering enquiries, handling calls and organising appointments."],["credit-controller-jobs","Credit Controller","finance_accounts","Credit control involves monitoring outstanding invoices, contacting customers about payments and keeping accurate account records. It can suit people who enjoy working with numbers and communicating with customers."],["finance-assistant-jobs","Finance Assistant","finance_accounts","Finance assistants typically help with invoices, payments, reconciliations and financial records. Entry-level and graduate roles are included when available."],["payroll-jobs","Payroll","finance_accounts","Payroll roles help keep employee pay, deductions and payroll records accurate and up to date."],["office-administrator-jobs","Office Administrator","admin_service","Office administrators support the day-to-day running of a workplace, including records, correspondence and coordination."],["bookkeeper-jobs","Bookkeeper","finance_accounts","Bookkeeping involves recording transactions, maintaining ledgers and reconciling accounts."],["paralegal-jobs","Paralegal","legal_assistant_paralegal","Paralegals support legal teams through work such as research, case preparation and document management."],["document-controller-jobs","Document Controller","admin_service","Document controllers organise, track and maintain project documents and version records."]] as const;
export type OccupationSlug = typeof roles[number][0];
export type OccupationPage = {
  slug: OccupationSlug; label: string; family: string; description: string;
  london: boolean; route: string; heading: string;
};

const londonTrial = new Set<OccupationSlug>(["receptionist-jobs", "document-controller-jobs", "paralegal-jobs"]);
export const occupationPages: OccupationPage[] = roles.flatMap(([slug, label, family, description]) => {
  const locations = slug === "document-controller-jobs" ? [true] : londonTrial.has(slug) ? [false, true] : [false];
  return locations.map(london => ({
    slug, label, family, description, london,
    route: `/${slug}${london ? "/london" : ""}`,
    heading: `${label} Jobs${london ? " in London" : " in the UK"}`,
  }));
});

export function getOccupationPage(slug: OccupationSlug, london = false): OccupationPage {
  const definition = occupationPages.find(page => page.slug === slug && page.london === london);
  if (!definition) throw new Error("Unregistered occupation page");
  return definition;
}

const patterns: Record<OccupationSlug, RegExp> = {
  "accounts-assistant-jobs": /\b(?:accounts?|accounting) assistants?\b/i,
  "receptionist-jobs": /\breceptionists?\b/i,
  "credit-controller-jobs": /\bcredit (?:controllers?|control (?:assistants?|administrators?|clerks?|officers?))\b/i,
  "finance-assistant-jobs": /\b(?:finance|financial) assistants?\b/i,
  "payroll-jobs": /\bpayroll (?:assistants?|administrators?|clerks?|officers?|advis[eo]rs?|coordinators?|specialists?|executives?|technicians?|processors?)\b/i,
  "office-administrator-jobs": /\boffice administrators?\b/i,
  "bookkeeper-jobs": /\bbook[ -]?keepers?\b|\bbook[ -]?keeping (?:assistants?|administrators?|clerks?|specialists?)\b/i,
  "paralegal-jobs": /\bparalegals?\b/i,
  "document-controller-jobs": /\bdocument controllers?\b/i,
};

type OccupationJob = {
  job_id: string; title: string; category: string; published_families?: string[];
  region: string; posted_date: string;
};

const coreCategories = new Set([
  "admin/service – office support", "finance / accounts", "legal assistant / paralegal", "marketing",
  "admin_service", "finance_accounts", "legal_assistant_paralegal",
]);

export function isOccupationJob(job: OccupationJob, definition: OccupationPage): boolean {
  if (!([job.category, ...(job.published_families ?? [])].some(category => coreCategories.has(category.trim().toLowerCase())))) return false;
  if (definition.london && job.region.trim().toLowerCase() !== "london") return false;
  const title = job.title.replace(/[–—-]/g, " ").replace(/\s+/g, " ").trim();
  if (/\b(?:receptionist|paralegal|bookkeeper|document controller|credit controller|finance assistant|accounts assistant|office administrator)\s+(?:trainer|training course)\b/i.test(title)) return false;
  return patterns[definition.slug].test(title);
}

export function selectOccupationJobs<T extends OccupationJob>(jobs: readonly T[], definition: OccupationPage): T[] {
  const seen = new Set<string>();
  return jobs.filter(job => {
    if (!isOccupationJob(job, definition) || seen.has(job.job_id)) return false;
    seen.add(job.job_id);
    return true;
  }).sort((a, b) => b.posted_date.localeCompare(a.posted_date) || a.job_id.localeCompare(b.job_id));
}

/** Same predicate as the occupation listings; links never change eligibility. */
export function getMatchingOccupationPages(job: OccupationJob): OccupationPage[] {
  return occupationPages.filter(page => isOccupationJob(job, page));
}

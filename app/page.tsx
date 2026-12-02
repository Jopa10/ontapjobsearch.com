import type { Metadata } from 'next';
import Link from 'next/link';
import SavedLocationJobs from '@/components/SavedLocationJobs';
import { getPublishedDynamicSlices } from '@/lib/configured-job-slices';
import { broadCityDefinitions } from '@/lib/broad-city-pages';
import { getJobPath } from '@/lib/job-path';
import { getJobSliceJobs } from '@/lib/job-slice-jobs';
import { isLondonJob } from '@/lib/london-job-area';
import { getPublishedJobs, type PublishedJob } from '@/lib/published-jobs';
import { formatHomepageSalary, selectHomepageRecentJobs } from '@/lib/homepage-recent-jobs';

export const metadata: Metadata = {
  title: 'Ontap Jobs – Specialist UK Office & Business Support Jobs',
  description: 'Find Admin & Business Support, Finance & Accounts, Legal Assistant & Paralegal and Marketing jobs across the UK. Updated daily. Apply direct, no registration required.',
  alternates: { canonical: 'https://www.ontapjobsearch.com/' },
};

type RegionLink = { label: string; href: string; count: number };

const adminRegionRoutes = [
  { label: 'North East', href: '/north-east/service-administrator-jobs' },
  { label: 'Hampshire', href: '/hampshire/service-administrator-jobs' },
  { label: 'Coventry & Warwickshire', href: '/coventry-warwickshire/service-administrator-jobs' },
  { label: 'Sussex', href: '/sussex/service-administrator-jobs' },
  { label: 'Surrey', href: '/surrey/service-administrator-jobs' },
  { label: 'Kent', href: '/kent/service-administrator-jobs' },
  { label: 'West Yorkshire', href: '/west-yorkshire/service-administrator-jobs' },
  { label: 'South Yorkshire', href: '/south-yorkshire/service-administrator-jobs' },
  { label: 'North Yorkshire', href: '/north-yorkshire/service-administrator-jobs' },
  { label: 'London', href: '/london/service-administrator-jobs' },
];


function withCounts(
  routes: Array<{ label: string; href: string; jsonPath?: string[] }>
): RegionLink[] {
  return routes
    .map((route) => ({ ...route, count: getJobSliceJobs(
      route.jsonPath ?? ['app', ...route.href.slice(1).split('/').slice(0, -1), `${route.href.split('/').at(-1)}.json`],
      route.label,
      route.href === '/london/service-administrator-jobs' ? isLondonJob : undefined
    ).length }))
    .filter((route) => route.count > 0);
}


const families = [
  { id: 'admin_service', label: 'Admin & Business Support', icon: 'briefcase' },
  { id: 'finance_accounts', label: 'Finance & Accounts', icon: 'coins' },
  { id: 'legal_assistant_paralegal', label: 'Legal Assistant & Paralegal', icon: 'scale' },
  { id: 'marketing', label: 'Marketing', icon: 'megaphone' },
] as const;

const popularCities = ['London', 'Manchester', 'Leeds', 'Newcastle', 'Birmingham', 'Bristol', 'Liverpool', 'Sheffield', 'Bradford', 'Stoke-on-Trent', 'Northampton'];
// Optional seasonal photo, supplied later. It occupies no additional layout space.
const seasonalHeroImage = '/assets/seasonal-hero.webp';

function FamilyIcon({ name }: { name: string }) {
  return (
    <svg aria-hidden="true" className="h-6 w-6 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">
      {name === 'briefcase' ? <><rect x="3" y="7" width="18" height="14" rx="2"/><path d="M8 7V4h8v3M3 13h18M10 13v2h4v-2"/></> :
        name === 'coins' ? <><ellipse cx="9" cy="6" rx="6" ry="3"/><path d="M3 6v4c0 4 12 4 12 0V6M3 10v4c0 4 12 4 12 0v-4M3 14v4c0 4 12 4 12 0v-4M17 10c5 0 5 4 0 5m0 0c5 0 5 4 0 5"/></> :
        name === 'scale' ? <><path d="M12 3v18M5 21h14M4 7h16M5 7l-3 8h6L5 7zm14 0-3 8h6l-3-8z"/></> :
        <><path d="M3 10v5h4l12 5V5L7 10H3zm4 5 2 6h3l-2-5M22 9v6"/></>}
    </svg>
  );
}

function SearchPanel() {
  return (
    <section
      aria-labelledby="homepage-search-heading"
      className="min-w-0"
    >
      <h2 id="homepage-search-heading" className="sr-only">
        Search by role or keyword
      </h2>

      <form id="homepage-job-search" method="get" action="/jobs/search" className="mt-1 grid gap-2">
        <label className="sr-only" htmlFor="homepage-job-query">
          Role or keyword
        </label>
        <div className="relative">
          <svg
            aria-hidden="true"
            className="pointer-events-none absolute left-3.5 top-1/2 h-5 w-5 -translate-y-1/2 text-gray-400"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M21 21l-4.35-4.35m1.35-5.15a6.5 6.5 0 11-13 0 6.5 6.5 0 0113 0z"
            />
          </svg>
          <input
            id="homepage-job-query"
            name="q"
            type="search"
            placeholder="Job title or keyword"
            className="w-full rounded-xl border border-gray-300 bg-white py-2.5 pl-11 pr-4 text-base text-gray-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          />
        </div>

        <label className="sr-only" htmlFor="homepage-job-location">
          Location
        </label>
        <div className="relative">
          <svg
            aria-hidden="true"
            className="pointer-events-none absolute left-3.5 top-1/2 h-5 w-5 -translate-y-1/2 text-gray-400"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M12 21s6-5.1 6-11a6 6 0 10-12 0c0 5.9 6 11 6 11z"
            />
            <circle cx="12" cy="10" r="2" strokeWidth={2} />
          </svg>
          <input
            id="homepage-job-location"
            name="location"
            type="search"
            placeholder="Town, city or region"
            className="w-full rounded-xl border border-gray-300 bg-white py-2.5 pl-11 pr-4 text-base text-gray-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          />
        </div>

      </form>

      <div className="mt-2 [&>section]:!mb-0">
        <SavedLocationJobs />
      </div>

      <button
        type="submit"
        form="homepage-job-search"
        className="mt-2 w-full rounded-xl bg-blue-600 px-5 py-2.5 font-semibold text-white transition hover:bg-blue-700"
      >
        Search jobs →
      </button>

      <p className="mt-2 text-center text-sm text-white">Apply direct. No registration required.</p>
    </section>
  );
}


function RecentJobCard({ job }: { job: PublishedJob }) {
  return (
    <Link href={getJobPath(job.job_id)} className="flex min-w-0 items-center justify-between gap-3 rounded-xl border border-gray-200 bg-white p-3 hover:border-blue-400">
      <div className="min-w-0">
        <h3 className="font-semibold leading-snug text-slate-950">{job.title}</h3>
        <p className="mt-1 text-sm text-slate-600">{job.location}{job.salary_text ? ' · ' + formatHomepageSalary(job.salary_text) : ''}</p>
      </div>
      <span className="shrink-0 text-xs font-semibold text-blue-700 sm:text-sm">View job →</span>
    </Link>
  );
}

export default function Page() {
  const jobs = getPublishedJobs();
  const slices = getPublishedDynamicSlices();
  const coreCategories = new Set(['admin/service – office support', 'finance / accounts', 'legal assistant / paralegal', 'marketing', 'admin_service', 'finance_accounts', 'legal_assistant_paralegal']);
  const coreJobs = jobs.filter((job) => coreCategories.has(job.category.trim().toLowerCase()) || /\/(service-administrator-jobs|finance-accounts-jobs|paralegal-jobs|marketing-jobs)$/.test(job.slice_path));
  const recent = selectHomepageRecentJobs(coreJobs, 4);
  const cities = popularCities.flatMap((name) => {
    const city = broadCityDefinitions.find((item) => item.display_name === name);
    return [{ label: name, href: city?.route ?? `/jobs/search?location=${encodeURIComponent(name)}` }];
  });
  const adminLinks = withCounts(adminRegionRoutes);

  return (
    <main data-homepage>
      <section className="relative isolate overflow-hidden rounded-b-[2rem] bg-gradient-to-br from-blue-950 via-blue-800 to-blue-600 text-white">
        {seasonalHeroImage ? <div aria-hidden="true" className="pointer-events-none absolute inset-0 -z-10 bg-cover bg-right lg:hidden" style={{ backgroundImage: `linear-gradient(90deg, rgba(8,30,75,.96) 0%, rgba(8,30,75,.76) 45%, rgba(8,30,75,.48) 100%), url("${seasonalHeroImage}")` }} /> : null}
        {seasonalHeroImage ? <div aria-hidden="true" className="pointer-events-none absolute inset-0 -z-10 hidden bg-cover bg-center lg:block" style={{ backgroundImage: `linear-gradient(90deg, rgba(8,30,75,.88) 0%, rgba(8,30,75,.57) 45%, rgba(8,30,75,.28) 100%), url("${seasonalHeroImage}")` }} /> : null}
        <div className="mx-auto grid max-w-[960px] lg:max-w-[1120px] gap-2 px-4 py-4 sm:px-6 lg:grid-cols-[1fr_380px] lg:items-center lg:gap-7 lg:py-5">
          <div>
            <p className="inline-flex items-center gap-2 rounded-full border border-white/40 px-3 py-1 text-xs font-semibold"><span aria-hidden="true" className="h-2 w-2 rounded-full bg-emerald-300"/>{jobs.length.toLocaleString('en-GB')} live vacancies · Updated daily</p>
            <h1 className="mt-3 text-3xl font-black tracking-tight sm:text-5xl">Find work that fits.</h1>
            <p className="mt-2 max-w-xl text-base leading-snug text-blue-50 sm:text-lg">Specialist UK office and business support jobs. Typically £25,000–£42,000.</p>
          </div>
          <SearchPanel />
        </div>
      </section>
      <div className="mx-auto max-w-[960px] lg:max-w-[1120px] space-y-4 px-4 py-4 sm:px-6">
        <section aria-labelledby="occupation-heading">
          <h2 id="occupation-heading" className="mb-2 text-xl font-bold text-slate-950 sm:text-2xl">Browse by occupation</h2>
          <div className="grid grid-cols-2 gap-2 sm:gap-3 lg:grid-cols-4">
            {families.map((family) => {
              const regional = slices.filter((slice) => slice.category === family.id).map((slice) => ({ label: slice.region, href: slice.route }));
              const links = [...new Map([...(family.id === 'admin_service' ? adminLinks : []), ...regional].map((link) => [link.href, link])).values()].sort((a,b) => a.label.localeCompare(b.label, 'en-GB'));
              return (
                <details key={family.id} id={family.id} className="group min-w-0 rounded-xl border border-gray-200 bg-white">
                  <summary className="flex min-h-20 cursor-pointer list-none items-start gap-2 p-2.5 marker:content-none sm:gap-3">
                    <span className="rounded-lg bg-blue-50 p-1.5 text-blue-700"><FamilyIcon name={family.icon}/></span>
                    <span className="min-w-0"><span className="block text-sm font-bold leading-snug text-slate-950 sm:text-base">{family.label}</span><span className="mt-1 block text-xs font-semibold text-blue-700 sm:text-sm">Browse jobs <span aria-hidden="true">↓</span></span></span>
                  </summary>
                  <ul className="space-y-1 border-t border-gray-100 p-3 text-sm">
                    {links.map((link) => <li key={link.href}><Link className="block rounded px-1 py-2 text-blue-700 hover:bg-blue-50" href={link.href}>{link.label} →</Link></li>)}
                    {links.length === 0 ? <li>No current regional pages. <Link href="/browse-jobs" className="underline">Browse all jobs</Link>.</li> : null}
                  </ul>
                </details>
              );
            })}
          </div>
        </section>
        <section aria-labelledby="location-heading">
          <h2 id="location-heading" className="mb-2 text-xl font-bold text-slate-950 sm:text-2xl">Browse by location</h2>
          <div className="grid grid-cols-3 gap-2 lg:grid-cols-6">
            {cities.map((city, index) => <Link key={city.href} href={city.href} className={`${index >= 6 ? "hidden lg:flex" : "flex"} min-h-11 items-center gap-2 rounded-xl border border-gray-200 px-3 py-2 text-sm font-semibold text-slate-900 hover:border-blue-400`}><svg aria-hidden="true" className="h-4 w-4 shrink-0 text-blue-700" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M12 22s7-7 7-13a7 7 0 1 0-14 0c0 6 7 13 7 13z"/><circle cx="12" cy="9" r="2"/></svg>{city.label}</Link>)}
            <Link href="/browse-jobs#town-city-jobs" className="hidden min-h-11 items-center justify-center rounded-lg bg-blue-50 px-2 py-2 text-center text-sm font-semibold text-blue-700 lg:flex">View all locations →</Link>
          </div>
          <Link href="/browse-jobs#town-city-jobs" className="mt-2 block rounded-lg bg-blue-50 p-3 text-center text-sm font-semibold text-blue-700 lg:hidden">View all locations →</Link>
        </section>
        {recent.length > 0 ? <section aria-labelledby="recent-jobs-heading">
          <h2 id="recent-jobs-heading" className="mb-2 text-xl font-bold text-slate-950 sm:text-2xl">Recently added jobs</h2>
          <div className="grid gap-2 sm:grid-cols-2">
            {recent.map((job, index) => <div key={job.job_id} className={index >= 2 ? 'hidden sm:block' : ''}><RecentJobCard job={job}/></div>)}
          </div>
        </section> : null}
        <section className="rounded-xl bg-blue-50 p-4 sm:p-5" aria-labelledby="about-heading">
          <h2 id="about-heading" className="text-xl font-bold text-slate-950">About Ontap Jobs</h2>
          <p className="mt-2 text-sm leading-relaxed text-slate-700">Independent UK job search. Carefully selected vacancies. Always free to jobseekers.</p>
          <Link href="/about" className="mt-2 inline-block text-sm font-semibold text-blue-700">About us →</Link>
        </section>
      </div>
    </main>
  );
}

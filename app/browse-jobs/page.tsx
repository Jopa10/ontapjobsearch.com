import type { Metadata } from 'next';
import SavedLocationJobs from '@/components/SavedLocationJobs';
import {
  cityPageDefinitions,
  getCityPageJobs,
  isCityPageActive,
} from '@/lib/city-page-data';
import { getPublishedDynamicSlices } from '@/lib/configured-job-slices';
import { broadCityDefinitions, getBroadCityJobs, getBroadCityPositioning } from '@/lib/broad-city-pages';

import { occupationPages, selectOccupationJobs } from '@/lib/occupation-pages';
import { getPublishedJobs } from '@/lib/published-jobs';
import { getJobPath } from '@/lib/job-path';
import type { FinanceTrial } from '@/lib/finance-discovery-trial';
import financeTrialData from '@/generated/finance-discovery-trial.json';

const canonicalUrl = 'https://www.ontapjobsearch.com/browse-jobs';

export const metadata: Metadata = {
  title: 'Browse UK Jobs by Role and Region | Ontap Jobs',
  description:
    'Browse current UK jobs in Admin & Business Support, Finance & Accounts, Legal Assistant & Paralegal and Marketing by role and location.',
  alternates: { canonical: canonicalUrl },
};

type BrowseCard = {
  title: string;
  href: string;
  description: string;
  status: string;
  statusClassName: string;
};

type BrowseCardGroup = {
  label: string;
  cards: BrowseCard[];
};

type BrowseSection = {
  id?: string;
  heading: string;
  intro: string;
  cards: BrowseCard[];
  groups?: BrowseCardGroup[];
  trailingCards?: BrowseCard[];
};

const activeStatusClassName = 'border-green-200 bg-green-50 text-green-700';
const pausedStatusClassName = 'border-amber-200 bg-amber-50 text-amber-700';

const coreFamilies = [
  { id: 'admin_service', label: 'Admin & Business Support' },
  { id: 'finance_accounts', label: 'Finance & Accounts' },
  { id: 'legal_assistant_paralegal', label: 'Legal Assistant & Paralegal' },
  { id: 'marketing', label: 'Marketing' },
];

const configuredSlices = getPublishedDynamicSlices();
const cardsForFamily = (family: typeof coreFamilies[number]): BrowseCard[] => configuredSlices
  .filter((slice) => slice.category === family.id)
  .map((slice) => ({
    title: `${slice.region} ${family.label} Jobs`,
    href: slice.route,
    description: `Current ${family.label.toLowerCase()} roles across ${slice.region}, with employer-site application links.`,
    status: 'Active current supply',
    statusClassName: activeStatusClassName,
  }));

const adminCityCards: BrowseCard[] = cityPageDefinitions
  .filter((definition) => isCityPageActive(definition) && definition.parentRoute.endsWith('/service-administrator-jobs'))
  .map((definition) => {
    const jobs = getCityPageJobs(definition);
    return {
      title: `${definition.displayName} Admin & Business Support Jobs`,
      href: definition.route,
      description: `Current admin and business support roles across ${definition.displayName}.`,
      status: `${jobs.length} current job${jobs.length === 1 ? '' : 's'}`,
      statusClassName: jobs.length > 0 ? activeStatusClassName : pausedStatusClassName,
    };
  })
  .sort((left, right) => left.title.localeCompare(right.title, 'en-GB'));

const broadCityCards: BrowseCard[] = broadCityDefinitions
  .map((city) => {
    const count = getBroadCityJobs(city).exact.length;
    return {
      title: getBroadCityPositioning(city.display_name).heading,
      href: city.route,
      description: getBroadCityPositioning(city.display_name).description,
      status: `${count} current job${count === 1 ? '' : 's'}`,
      statusClassName: count > 0 ? activeStatusClassName : pausedStatusClassName,
    };
  })
  .sort((left, right) => left.title.localeCompare(right.title, 'en-GB'));

const jobSections: BrowseSection[] = [
  {
    id: 'occupation-jobs',
    heading: 'Jobs by occupation',
    intro: 'Browse specific occupations across the UK and selected London job searches.',
    cards: occupationPages.map(page => {
      const count = selectOccupationJobs(getPublishedJobs(), page).length;
      return {
        title: page.heading, href: page.route, description: page.description,
        status: `${count} current job${count === 1 ? '' : 's'}`,
        statusClassName: count > 0 ? activeStatusClassName : pausedStatusClassName,
      };
    }),
  },
  {
    id: 'town-city-jobs',
    heading: 'Office jobs by town or city',
    intro: 'Browse local office, admin, reception, accounts, legal assistant and marketing vacancies, updated daily.',
    cards: broadCityCards,
  },
  {
    id: 'admin-service-jobs',
    heading: 'Admin & Business Support Jobs',
    intro: 'Browse current admin and business support jobs by region and city.',
    cards: [
      ...adminCityCards,
      ...cardsForFamily(coreFamilies[0]),
      {
        title: 'Hampshire Admin & Business Support Jobs',
        href: '/hampshire/service-administrator-jobs',
        description:
          'Administration, reception and business support roles across Hampshire.',
        status: 'Active current supply',
        statusClassName: activeStatusClassName,
      },
      {
        title: 'Coventry & Warwickshire Admin & Business Support Jobs',
        href: '/coventry-warwickshire/service-administrator-jobs',
        description:
          'Administration, reception and business support roles across Coventry and Warwickshire.',
        status: 'Active current supply',
        statusClassName: activeStatusClassName,
      },
      {
        title: 'North East Admin & Business Support Jobs',
        href: '/north-east/service-administrator-jobs',
        description:
          'Administration, reception and business support roles across Newcastle and the North East.',
        status: 'Active current supply',
        statusClassName: activeStatusClassName,
      },
    ],
    groups: [
      {
        label: 'South East admin & business support jobs',
        cards: [
          {
            title: 'Sussex Admin & Business Support Jobs',
            href: '/sussex/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across Brighton and Sussex.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
          {
            title: 'Surrey Admin & Business Support Jobs',
            href: '/surrey/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across Surrey.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
          {
            title: 'Kent Admin & Business Support Jobs',
            href: '/kent/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across Kent.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
        ],
      },
      {
        label: 'Yorkshire admin & business support jobs',
        cards: [
          {
            title: 'West Yorkshire Admin & Business Support Jobs',
            href: '/west-yorkshire/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across Leeds and West Yorkshire.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
          {
            title: 'South Yorkshire Admin & Business Support Jobs',
            href: '/south-yorkshire/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across Sheffield and South Yorkshire.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
          {
            title: 'North Yorkshire Admin & Business Support Jobs',
            href: '/north-yorkshire/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across York and North Yorkshire.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
        ],
      },
      {
        label: 'London admin & business support jobs',
        cards: [
          {
            title: 'London Admin & Business Support Jobs',
            href: '/london/service-administrator-jobs',
            description:
              'Administration, reception and business support roles across London, with area filters for Central, North, East, South and West London.',
            status: 'Active current supply',
            statusClassName: activeStatusClassName,
          },
        ],
      },
    ],
  },
  ...coreFamilies.slice(1).map((family) => ({
    id: family.id,
    heading: `${family.label} Jobs`,
    intro: `Browse current ${family.label.toLowerCase()} jobs by region and city.`,
    cards: [
      ...cityPageDefinitions
        .filter((definition) => isCityPageActive(definition) && definition.parentRoute.endsWith(
          family.id === "finance_accounts" ? "/finance-accounts-jobs" :
          family.id === "legal_assistant_paralegal" ? "/paralegal-jobs" : "/marketing-jobs"))
        .map((definition) => {
          const count = getCityPageJobs(definition).length;
          return {
            title: `${definition.displayName} ${family.label} Jobs`,
            href: definition.route,
            description: `Current ${family.label.toLowerCase()} vacancies in ${definition.displayName}.`,
            status: `${count} current job${count === 1 ? "" : "s"}`,
            statusClassName: count > 0 ? activeStatusClassName : pausedStatusClassName,
          };
        }),
      ...cardsForFamily(family),
    ],
  })),
];

function BrowseCardLink({ card }: { card: BrowseCard }) {
  return (
    <a
      href={card.href}
      className="block rounded-xl border border-gray-200 bg-white p-4 text-gray-900 transition hover:border-blue-300 hover:bg-blue-50"
    >
      <div className="mb-3 flex flex-wrap items-start justify-between gap-2">
        <h3 className="text-lg font-semibold leading-tight">{card.title}</h3>
        <span
          className={`rounded-full border px-2.5 py-1 text-xs font-semibold ${card.statusClassName}`}
        >
          {card.status}
        </span>
      </div>

      <p className="text-sm leading-6 text-gray-600">{card.description}</p>

      <div className="mt-3 text-sm font-medium text-blue-700">View page →</div>
    </a>
  );
}

export default function Page() {
  const financeTrial = financeTrialData as FinanceTrial;
  const publishedById = new Map(getPublishedJobs().map(job => [job.job_id, job]));
  const featuredJobs = financeTrial.pairs.flatMap(pair => {
    const job = publishedById.get(pair.featured.job_id);
    return job ? [job] : [];
  });
  return (
    <main className="mx-auto max-w-5xl px-4 py-10 sm:px-6 lg:px-8">
      <h1 className="mb-3 text-3xl font-bold tracking-tight text-gray-900">Browse Jobs</h1>

      <p className="mb-8 max-w-3xl text-base text-gray-600">
        Browse current UK jobs by town, city, region and our four core occupation families.
      </p>

      <SavedLocationJobs />

      {featuredJobs.length > 0 && (
        <section aria-labelledby="latest-finance-heading" className="mb-8 rounded-xl border border-gray-200 bg-white p-4">
          <h2 id="latest-finance-heading" className="text-xl font-semibold text-gray-900">New Finance &amp; Accounts jobs</h2>
          <p className="mt-1 text-sm text-gray-600">Newly added Accounts Assistant, Finance Assistant and Payroll vacancies.</p>
          <ul className="mt-3 grid gap-x-6 gap-y-2 sm:grid-cols-2">
            {featuredJobs.map(job => (
              <li key={job.job_id} className="border-b border-gray-100 py-1.5">
                <a href={getJobPath(job.job_id)} className="font-medium text-blue-700 hover:underline">{job.title}</a>
                <span className="block text-sm text-gray-600">{job.location}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      <div className="grid gap-8">
        {jobSections.map((section) => (
          <section key={section.heading} id={section.id}>
            <div className="mb-3">
              <h2 className="text-2xl font-semibold tracking-tight text-gray-900 sm:-ml-2 sm:text-3xl">
                {section.heading}
              </h2>
              <p className="mt-1 text-sm text-gray-600">{section.intro}</p>
            </div>

            <div className="grid gap-3 md:grid-cols-2">
              {section.cards.map((card) => (
                <BrowseCardLink key={card.href} card={card} />
              ))}
            </div>

            {section.groups?.map((group) => (
              <div
                key={group.label}
                className="mt-3 rounded-xl border border-gray-200 bg-gray-50 p-3"
              >
                <div className="mb-3 border-b border-gray-200 pb-2 text-center text-sm font-semibold text-gray-600">
                  {group.label}
                </div>
                <div className="grid gap-3 md:grid-cols-2">
                  {group.cards.map((card) => (
                    <BrowseCardLink key={card.href} card={card} />
                  ))}
                </div>
              </div>
            ))}

            {section.trailingCards ? (
              <div className="mt-3 grid gap-3 md:grid-cols-2">
                {section.trailingCards.map((card) => (
                  <BrowseCardLink key={card.href} card={card} />
                ))}
              </div>
            ) : null}
          </section>
        ))}
      </div>
    </main>
  );
}

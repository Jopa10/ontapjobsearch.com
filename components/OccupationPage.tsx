import type { Metadata } from "next";
import Link from "next/link";
import QuickJobList from "@/components/QuickJobList";
import { getPublishedJobs } from "@/lib/published-jobs";
import { getJobPath } from "@/lib/job-path";
import { getJobPageStatus } from "@/config/job-page-status";
import { occupationPages, selectOccupationJobs, type OccupationPage } from "@/lib/occupation-pages";

const siteUrl = "https://www.ontapjobsearch.com";

function description(definition: OccupationPage) {
  return `Browse current ${definition.label.toLowerCase()} vacancies ${definition.london ? "across London" : "across the UK"}. Updated daily. ${definition.description}`;
}

export function occupationMetadata(definition: OccupationPage): Metadata {
  return {
    title: definition.heading + " | Ontap",
    description: description(definition),
    alternates: { canonical: siteUrl + definition.route },
  };
}

export default function OccupationPageView({ definition }: { definition: OccupationPage }) {
  const jobs = selectOccupationJobs(getPublishedJobs(), definition);
  const related = occupationPages.filter(page => page.route !== definition.route && (page.slug === definition.slug || page.family === definition.family));
  const crumbs = [
    { name: "Home", item: siteUrl + "/" },
    { name: "Browse Jobs", item: siteUrl + "/browse-jobs" },
    { name: definition.heading, item: siteUrl + definition.route },
  ];
  const schema = [
    { "@context": "https://schema.org", "@type": "CollectionPage", name: definition.heading, url: siteUrl + definition.route, description: description(definition), isPartOf: { "@id": siteUrl + "/#website" } },
    { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: crumbs.map((crumb, index) => ({ "@type": "ListItem", position: index + 1, ...crumb })) },
    { "@context": "https://schema.org", "@type": "ItemList", itemListElement: jobs.map((job, index) => ({ "@type": "ListItem", position: index + 1, name: job.title, url: siteUrl + getJobPath(job.job_id) })) },
  ];
  return (
    <main className="mx-auto max-w-5xl px-4 py-8 sm:px-6 lg:px-8">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(schema).replace(/</g, "\\u003c") }} />
      <nav aria-label="Breadcrumb" className="mb-4 flex flex-wrap gap-2 text-sm text-gray-600">
        <Link className="text-blue-700 underline" href="/">Home</Link><span aria-hidden="true">›</span>
        <Link className="text-blue-700 underline" href="/browse-jobs">Browse Jobs</Link><span aria-hidden="true">›</span>
        <span aria-current="page">{definition.heading}</span>
      </nav>
      <h1 className="text-3xl font-bold tracking-tight text-gray-950 sm:text-4xl">{definition.heading}</h1>
      <p className="mt-3 max-w-3xl text-base leading-7 text-gray-600">{definition.description} Browse vacancies below and apply on the advertiser&apos;s site.</p>
      <p className="mt-2 text-sm text-gray-500">{getJobPageStatus(definition.route.slice(1))}</p>
      <section className="mt-6" aria-labelledby="occupation-jobs-heading">
        <h2 id="occupation-jobs-heading" className="mb-3 text-xl font-semibold text-gray-950">{jobs.length} current {jobs.length === 1 ? "vacancy" : "vacancies"}</h2>
        {jobs.length ? <QuickJobList jobs={jobs} /> : <p className="rounded-xl border border-gray-200 bg-gray-50 p-5 text-gray-700">There are no matching vacancies today. This page is updated daily as new jobs arrive.</p>}
      </section>
      <nav aria-label="Related jobs" className="mt-8 rounded-xl border border-gray-200 p-4">
        <h2 className="mb-3 text-lg font-semibold">Related job searches</h2>
        <ul className="grid gap-2 sm:grid-cols-2">
          {related.map(page => <li key={page.route}><Link className="text-blue-700 underline" href={page.route}>{page.heading}</Link></li>)}
          <li><Link className="text-blue-700 underline" href="/browse-jobs">Browse jobs by role and location</Link></li>
        </ul>
      </nav>
    </main>
  );
}

import type { Metadata } from "next";
import { notFound } from "next/navigation";
import JobSlicePage from "@/components/JobSlicePage";
import { getJobPageStatus } from "@/config/job-page-status";
import { getCityPageDefinitionByRoute, isCityPageActive } from "@/lib/city-page-data";

const route = "/nottingham/finance-accounts-jobs";
const title = "Finance and Accounts Jobs in Nottingham";
const intro = "Find current finance and accounts vacancies in Nottingham, including accounts assistant, payroll, bookkeeping, credit control and finance support roles when available.";
export const metadata: Metadata = {
  title: title + " | Ontap",
  description: intro,
  alternates: { canonical: "https://www.ontapjobsearch.com" + route },
};

export default function Page() {
  const definition = getCityPageDefinitionByRoute(route);
  if (!definition || !isCityPageActive(definition)) notFound();
  return (
    <JobSlicePage
      jsonPath={[...definition.jsonPath]}
      region="Nottingham"
      title={title}
      latestUpdate={getJobPageStatus(route.slice(1))}
      introText={intro}
      anchorTown="Nottingham"
      relatedPage={{ href: definition.parentRoute, prompt: "Looking across the wider region?", label: "View all regional jobs" }}
    />
  );
}

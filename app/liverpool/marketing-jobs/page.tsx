import type { Metadata } from "next";
import { notFound } from "next/navigation";
import JobSlicePage from "@/components/JobSlicePage";
import { getJobPageStatus } from "@/config/job-page-status";
import { getCityPageDefinitionByRoute, isCityPageActive } from "@/lib/city-page-data";

const route = "/liverpool/marketing-jobs";
const title = "Marketing Jobs in Liverpool";
const intro = "Find current marketing vacancies in Liverpool, including digital marketing, content, communications and campaign roles when available.";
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
      region="Liverpool"
      title={title}
      latestUpdate={getJobPageStatus(route.slice(1))}
      introText={intro}
      anchorTown="Liverpool"
      relatedPage={{ href: definition.parentRoute, prompt: "Looking across the wider region?", label: "View all regional jobs" }}
    />
  );
}

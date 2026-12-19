import type { Metadata } from "next";
import { notFound } from "next/navigation";
import JobSlicePage from "@/components/JobSlicePage";
import AiTipsCard from "@/components/AiTipsCard";
import { getAiTipsSourceForJsonPath } from "@/lib/ai-tips-sources";
import { getJobPageStatus } from "@/config/job-page-status";
import {
  getPublishedDynamicSlice,
  getPublishedDynamicSlices,
} from "@/lib/configured-job-slices";

const siteUrl = "https://www.ontapjobsearch.com";

const familyCopy: Record<string, { title: string; intro: string }> = {
  "finance-accounts-jobs": { title: "Finance and Accounts Jobs", intro: "Browse current finance and accounts vacancies, including accounts assistant, credit control, bookkeeping, payroll and purchase ledger roles when available." },
  "paralegal-jobs": { title: "Legal Assistant and Paralegal Jobs", intro: "Browse current legal assistant, paralegal, conveyancing support and legal administration vacancies when available." },
  "marketing-jobs": { title: "Marketing Jobs", intro: "Browse current marketing vacancies, including digital marketing, content, communications, campaign and social media roles when available." },
};

const londonOfficeTraining = [
  {
    title: "Microsoft 365 training",
    provider: "Microsoft Learn",
    description:
      "Refresh Excel, Outlook and everyday office-productivity skills used across many admin, finance, customer-service, HR and marketing roles.",
    link: "https://learn.microsoft.com/training/",
  },
];

type PageProps = {
  params: Promise<{ region: string; category: string }>;
};

export const dynamicParams = false;

export function generateStaticParams() {
  return getPublishedDynamicSlices().map((slice) => ({
    region: slice.regionSlug,
    category: slice.categorySlug,
  }));
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { region, category } = await params;
  const slice = getPublishedDynamicSlice(region, category);
  if (!slice) return {};
  const seoRegion = slice.region === "North East" ? "the North East" : slice.region;
  const canonical = `${siteUrl}${slice.route}`;
  const copy = familyCopy[slice.categorySlug];
  return {
    title: slice.categorySlug === "service-administrator-jobs"
      ? `Admin and Office Jobs in ${seoRegion} | Ontap`
      : copy ? `${copy.title} in ${seoRegion} | Ontap` : `${slice.title} | Ontap Job Search`,
    description: copy ? `${copy.title} in ${seoRegion}. ${copy.intro} Updated daily.` : `Browse current ${slice.displayLabel.toLowerCase()} jobs across ${slice.region}. Apply on employer sites.`,
    alternates: { canonical },
  };
}

export default async function Page({ params }: PageProps) {
  const { region, category } = await params;
  const slice = getPublishedDynamicSlice(region, category);
  if (!slice) notFound();

  const routeKey = `job-search/${slice.regionSlug}/${slice.categorySlug}`;
  const latestUpdate = getJobPageStatus(routeKey);
  const seoRegion = slice.region === "North East" ? "the North East" : slice.region;
  const isSupport = slice.category === "support_worker";
  const copy = familyCopy[slice.categorySlug];
  const aiTipsSource = getAiTipsSourceForJsonPath([
    "app",
    "_city-pages",
    "configured-slices",
    slice.regionSlug,
    `${slice.categorySlug}.json`,
  ]);

  return (
    <JobSlicePage
      jsonPath={[
        "app",
        "_city-pages",
        "configured-slices",
        slice.regionSlug,
        `${slice.categorySlug}.json`,
      ]}
      region={slice.region}
      title={slice.categorySlug === "service-administrator-jobs"
        ? `Admin, Office, Reception and Customer Service Jobs in ${seoRegion}`
        : copy ? `${copy.title} in ${seoRegion}` : slice.title}
      latestUpdate={latestUpdate}
      anchorTown={slice.anchorTown}
      introText={slice.categorySlug === "service-administrator-jobs"
        ? `Browse current administration, office support, reception and customer service jobs across ${seoRegion}, plus accounts and finance support roles with a substantial administrative element. Jobs are checked and updated daily. Latest update: ${latestUpdate} • Apply on employer sites`
        : copy ? `${copy.intro} Covers ${seoRegion}.` : `Updated daily • Latest update: ${latestUpdate} • Roles across ${slice.region} • Apply on employer sites`}
      pageIntro={
        slice.regionSlug === "london" && slice.categorySlug === "paralegal-jobs"
          ? "Browse London paralegal and legal assistant jobs. Listings can include roles in property, litigation, immigration, employment and family law. Use the search controls to narrow the results, then apply on the employer’s site."
          : undefined
      }
      {...(isSupport
        ? {}
        : {
            trainingHeading: "Useful office skills",
            trainingSubheading:
              "Practical digital skills used across many office-based roles",
          })}
      trainingItems={
        slice.regionSlug === "london" && !isSupport
          ? londonOfficeTraining
          : undefined
      }
      sidebarExtra={
        slice.regionSlug === "london" ? (
          <AiTipsCard regionSlug={slice.regionSlug} sourceSlug={aiTipsSource?.slug} />
        ) : undefined
      }
      hideSidebarOnMobile={slice.regionSlug !== "london"}
      trainingItemLimit={slice.regionSlug === "london" && isSupport ? 4 : 3}
    />
  );
}

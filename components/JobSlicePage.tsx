import Link from "next/link";
import { occupationPages } from "@/lib/occupation-pages";
import { getCoreRegionalFamilyLinks } from "@/lib/configured-job-slices";
import AiTipsCard from "@/components/AiTipsCard";
import { getAiTipsSourceForJsonPath } from "@/lib/ai-tips-sources";
import DetailedJobList from "@/components/DetailedJobList";
import JobPageSearch from "@/components/JobPageSearch";
import JobViewSwitcher from "@/components/JobViewSwitcher";
import QuickJobList from "@/components/QuickJobList";
import SavedLocationJobs from "@/components/SavedLocationJobs";
import { orderJobsForDisplay } from "@/lib/job-display-order";
import TrainingLink from "@/components/traininglink";
import styles from "@/components/JobSlicePage.module.css";
import { classifyJobSector } from "@/lib/job-sector";
import { getJobSliceJobs, type JobRow } from "@/lib/job-slice-jobs";
import {
  getActiveCityLinksForParentJsonPath,
  cityPageDefinitions,
  getCityPageBreadcrumb,
  type CityPageBreadcrumb,
} from "@/lib/city-page-data";
import type { ReactNode } from "react";

type TrainingItem = {
  title: string;
  provider: string;
  description: string;
  link: string;
};

type RelatedPage = {
  href: string;
  prompt: string;
  label: string;
};

type RelatedPages = {
  heading: string;
  prompt: string;
  links: Array<{
    href: string;
    label: string;
  }>;
};

type BrowseLinks = {
  heading: string;
  intro?: string;
  compact?: boolean;
  links: Array<{
    href: string;
    label: string;
  }>;
};

type JobSlicePageProps = {
  jsonPath: string[];
  region: string;
  title: string;
  latestUpdate: string;
  anchorTown?: string;
  introText?: string;
  pageIntro?: string;
  trainingHeading?: string;
  trainingSubheading?: string;
  trainingItems?: TrainingItem[];
  jobFilter?: (job: JobRow) => boolean;
  relatedPage?: RelatedPage;
  relatedPages?: RelatedPages;
  browseLinks?: BrowseLinks;
  sectorFilterEnabled?: boolean;
  compactPageSpacing?: boolean;
  softPageBackground?: boolean;
  sidebarExtra?: ReactNode;
  hideSidebarOnMobile?: boolean;
  trainingItemLimit?: number;
  promoteOccupationLinks?: boolean;
};

const careTraining: TrainingItem[] = [
  {
    title: "Care Certificate Online Course",
    provider: "SCIE",
    description:
      "Self-paced online training covering the Care Certificate standards for new care workers.",
    link: "https://www.scie.org.uk/e-learning/care-certificate/",
  },
  {
    title: "Moving and Handling Online Training",
    provider: "Caredemy",
    description:
      "Online moving and handling training for carers and support workers with downloadable certification.",
    link: "https://caredemy.co.uk/product/safe-moving-handling-online-training-course/",
  },
  {
    title: "Care Certificate Course",
    provider: "CPD Online College",
    description:
      "Flexible online Care Certificate course designed for entry-level health and social care roles.",
    link: "https://cpdonline.co.uk/course/care-certificate/",
  },
  {
    title: "Online Care Certificate Training",
    provider: "ProTrainings UK",
    description:
      "Complete the Care Certificate online with self-paced learning and instant course access.",
    link: "https://www.protrainings.uk/courses/216-care-certificate",
  },
];

const officeTraining: TrainingItem[] = [
  {
    title: "Microsoft 365 training",
    provider: "Microsoft Learn",
    description:
      "Refresh Excel, Outlook and everyday office-productivity skills used across many admin, finance, customer-service, HR and marketing roles.",
    link: "https://learn.microsoft.com/training/",
  },
  {
    title: "Customer Service Skills",
    provider: "Alison",
    description:
      "Practical customer service training useful for service-administrator and front-office roles.",
    link: "https://alison.com/course/customer-service-skills",
  },
  {
    title: "Excel for Administrative Work",
    provider: "Microsoft Learn",
    description:
      "Build spreadsheet and reporting skills commonly required in office support roles.",
    link: "https://learn.microsoft.com/training/",
  },
];

function RelatedPageLink({ relatedPage }: { relatedPage: RelatedPage }) {
  return (
    <div className={styles.relatedPanel}>
      <div className={styles.relatedCopy}>
        <div className={styles.relatedEyebrow}>More jobs nearby</div>
        <p className={styles.relatedPrompt}>{relatedPage.prompt}</p>
      </div>
      <Link href={relatedPage.href} className={styles.relatedLink}>
        {relatedPage.label} →
      </Link>
    </div>
  );
}

function RelatedPagesPanel({ relatedPages }: { relatedPages: RelatedPages }) {
  return (
    <nav
      className={`${styles.browsePanel} ${styles.compactBrowsePanel}`}
      aria-label={relatedPages.heading}
    >
      <div className={styles.compactBrowseHeading}>{relatedPages.heading}</div>
      <div className={styles.browseLinkList}>
        {relatedPages.links.map((link) => (
          <Link key={link.href} href={link.href} className={styles.relatedLink}>
            {link.label} →
          </Link>
        ))}
      </div>
    </nav>
  );
}

function BrowseLinksPanel({ browseLinks }: { browseLinks: BrowseLinks }) {
  if (!browseLinks.links.length) return null;

  return (
    <nav
      className={`${styles.browsePanel} ${browseLinks.compact ? styles.compactBrowsePanel : ""}`}
      aria-label={browseLinks.heading}
    >
      <div>
        <div
          className={
            browseLinks.compact ? styles.compactBrowseHeading : styles.relatedEyebrow
          }
        >
          {browseLinks.heading}
        </div>
        {browseLinks.intro && !browseLinks.compact ? (
          <p className={styles.relatedPrompt}>{browseLinks.intro}</p>
        ) : null}
      </div>
      <div className={styles.browseLinkList}>
        {browseLinks.links.map((link) => (
          <Link key={link.href} href={link.href} className={styles.relatedLink}>
            {link.label} →
          </Link>
        ))}
      </div>
    </nav>
  );
}

function CityBreadcrumbs({ breadcrumb }: { breadcrumb: CityPageBreadcrumb }) {
  const siteUrl = "https://www.ontapjobsearch.com";
  const schema = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: `${siteUrl}/` },
      {
        "@type": "ListItem",
        position: 2,
        name: breadcrumb.roleLabel,
        item: `${siteUrl}${breadcrumb.roleRoute}`,
      },
      {
        "@type": "ListItem",
        position: 3,
        name: breadcrumb.parentLabel,
        item: `${siteUrl}${breadcrumb.parentRoute}`,
      },
      {
        "@type": "ListItem",
        position: 4,
        name: breadcrumb.cityLabel,
        item: `${siteUrl}${breadcrumb.cityRoute}`,
      },
    ],
  };

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(schema).replace(/</g, "\\u003c") }}
      />
      <nav className={`${styles.breadcrumbs} ${breadcrumb.roleLabel === "Admin and office jobs" ? styles.compactMobileBreadcrumbs : ""}`} aria-label="Breadcrumb">
        <ol>
          <li><Link href="/">Home</Link></li>
          <li aria-hidden="true">›</li>
          <li><Link href={breadcrumb.roleRoute}>{breadcrumb.roleLabel}</Link></li>
          <li aria-hidden="true">›</li>
          <li><Link href={breadcrumb.parentRoute}>{breadcrumb.parentLabel}</Link></li>
          <li aria-hidden="true">›</li>
          <li aria-current="page">{breadcrumb.cityLabel}</li>
        </ol>
      </nav>
    </>
  );
}

function getListingIntro(introText: string | undefined, latestUpdate: string): string {
  const latestDate = latestUpdate.startsWith("Updated ")
    ? latestUpdate.slice("Updated ".length)
    : latestUpdate;
  if (!introText) return "Latest update: " + latestDate;

  return introText
    .split(" • ")
    .filter((part) => {
      const clean = part.trim().toLowerCase();
      return clean !== "updated daily" && clean !== "apply on employer sites" && !clean.startsWith("roles across ");
    })
    .map((part) => {
      const clean = part.trim();
      const prefix = "Latest update: Updated ";
      return clean.startsWith(prefix)
        ? "Latest update: " + clean.slice(prefix.length)
        : clean;
    })
    .join(" • ");
}

function EmptyJobs() {
  return (
    <div
      style={{
        border: "1px solid #dbe3ee",
        borderRadius: 12,
        padding: "14px 16px",
        background: "#fff",
        color: "#555",
      }}
    >
      <div style={{ fontWeight: 700, marginBottom: 6 }}>No current suitable jobs</div>
      <div style={{ fontSize: 14, color: "#666", lineHeight: 1.5 }}>
        We’ve paused this page while suitable roles are limited. Please check back soon,
        or browse current admin, service and customer-service roles.
      </div>
    </div>
  );
}

export default function JobSlicePage({
  jsonPath,
  region,
  title,
  latestUpdate,
  anchorTown,
  introText,
  pageIntro,
  trainingHeading,
  trainingSubheading,
  trainingItems,
  jobFilter,
  relatedPage,
  relatedPages,
  browseLinks,
  sectorFilterEnabled = false,
  compactPageSpacing = true,
  softPageBackground = false,
  sidebarExtra,
  hideSidebarOnMobile = true,
  trainingItemLimit = 3,
  promoteOccupationLinks = false,
}: JobSlicePageProps) {
  const jobs = orderJobsForDisplay(getJobSliceJobs(jsonPath, region, jobFilter));
  const isSupportPage = jsonPath.some((part) => part.includes("support-worker"));
  const resolvedSidebarItems =
    trainingItems || (isSupportPage ? careTraining : officeTraining);
  const sidebarItems = resolvedSidebarItems.slice(0, trainingItemLimit);
  const publicJobCount = jobs.filter(
    (job) => classifyJobSector(job).sector === "public"
  ).length;
  const sectorCounts = {
    all: jobs.length,
    business: jobs.length - publicJobCount,
    public: publicJobCount,
  };
  const aiTipsSource = getAiTipsSourceForJsonPath(jsonPath);
  const cityBreadcrumb = getCityPageBreadcrumb(jsonPath);
  const childCityLinks = getActiveCityLinksForParentJsonPath(jsonPath);
  const currentFamily = (jsonPath[jsonPath.length - 1] ?? "").replace(/\.json$/, "");
  const parentParts = cityBreadcrumb?.parentRoute.split("/").filter(Boolean);
  const regionalSlug = parentParts
    ? parentParts[parentParts.length - 2]
    : jsonPath[jsonPath.length - 2];
  const familyLinks = regionalSlug ? getCoreRegionalFamilyLinks(regionalSlug, currentFamily).map((peer) => {
    const cityPeer = cityBreadcrumb && cityPageDefinitions.find((candidate) =>
      candidate.active && candidate.displayName === cityBreadcrumb.cityLabel && candidate.parentRoute === peer.href);
    return { href: cityPeer ? cityPeer.route : peer.href, label: `${peer.label} jobs in ${cityPeer ? cityPeer.displayName : peer.region}` };
  }) : [];
  const isAdminServicePage = jsonPath.some((part) =>
    /(?:^|-)service-administrator-jobs\.json$/.test(part)
  );
  const occupationFamily = isAdminServicePage ? "admin_service" :
    currentFamily === "finance-accounts-jobs" ? "finance_accounts" :
    currentFamily === "paralegal-jobs" ? "legal_assistant_paralegal" : "";
  const occupationLinks = occupationPages
    .filter(page => page.family === occupationFamily && (!page.london || regionalSlug === "london"))
    .map(page => ({ href: page.route, label: page.heading }));
  // Explicitly enabled only on the four evidenced high-crawl Admin landing pages.
  const promotedOccupationLinks = promoteOccupationLinks
    ? [...occupationLinks, ...occupationPages
        .filter(page => !page.london && ["accounts-assistant-jobs", "finance-assistant-jobs", "payroll-jobs", "paralegal-jobs"].includes(page.slug))
        .map(page => ({ href: page.route, label: page.heading }))]
    : [];
  const adminLocation = title.split(" Jobs in ")[1] || region;
  const adminCoverage = cityBreadcrumb && /catchment|local employment market/i.test(introText || "")
    ? `${adminLocation} and nearby areas`
    : adminLocation;
  const listingIntro = isAdminServicePage
    ? `Also includes accounts and finance roles with a substantial administrative element. Covers ${adminCoverage}.`
    : getListingIntro(introText, latestUpdate);
  const mobileAiTips = () => (
    <div className={styles.mobileAiTips}>
      <AiTipsCard regionSlug={aiTipsSource?.regionSlug} sourceSlug={aiTipsSource?.slug} compact />
    </div>
  );

  return (
    <div className={softPageBackground ? styles.softPageBackground : undefined}>
    <main
      style={{
        maxWidth: 1180,
        margin: compactPageSpacing ? "16px auto 36px" : "36px auto",
        padding: "0 16px",
      }}
    >
      <div className={styles.layout}>
        <aside
          className={`${styles.sidebar} ${
            hideSidebarOnMobile ? styles.mobileHiddenSidebar : ""
          }`}
        >
          <div style={{ fontWeight: 800, marginBottom: 6 }}>
            {trainingHeading || "Get started faster"}
          </div>
          <p style={{ fontSize: 13, color: "#666", marginBottom: 10 }}>
            {trainingSubheading ||
              "Useful online courses commonly requested in care and support roles"}
          </p>

          <div style={{ display: "grid", gap: 8 }}>
            {sidebarItems.map((item) => (
              <div
                key={`${item.provider}-${item.title}`}
                style={{
                  border: "1px solid #e5e7eb",
                  borderRadius: 10,
                  padding: "10px 12px",
                  background: "#f9fafb",
                }}
              >
                <div style={{ fontWeight: 700, fontSize: 14 }}>{item.title}</div>
                <div style={{ fontSize: 12, color: "#666" }}>{item.provider}</div>
                <div style={{ fontSize: 12, color: "#666", margin: "6px 0" }}>
                  {item.description}
                </div>
                <TrainingLink
                  href={item.link}
                  title={item.title}
                  provider={item.provider}
                />
              </div>
            ))}
          </div>
          {sidebarExtra ?? (
            <AiTipsCard regionSlug={aiTipsSource?.regionSlug} sourceSlug={aiTipsSource?.slug} />
          )}
        </aside>

        <div className={`${styles.content} ${isAdminServicePage ? styles.mobileJobsFirst : ""}`}>
          {cityBreadcrumb ? <CityBreadcrumbs breadcrumb={cityBreadcrumb} /> : null}
          <div style={{ marginBottom: compactPageSpacing ? 8 : 14 }}>
            <h1
              className={isAdminServicePage ? styles.adminTitle : undefined}
              style={{
                fontSize: compactPageSpacing ? 26 : 28,
                fontWeight: 800,
                margin: compactPageSpacing ? "0 0 1px" : undefined,
                marginBottom: compactPageSpacing ? 1 : 6,
              }}
            >
              {title}
            </h1>
            <p
              style={{
                color: "#6b7280",
                fontSize: compactPageSpacing ? 13 : 14,
                lineHeight: compactPageSpacing ? 1.35 : undefined,
                margin: compactPageSpacing ? 0 : undefined,
              }}
            >
              {listingIntro}
            </p>
            {isAdminServicePage ? (
              <p style={{ color: "#6b7280", fontSize: 13, lineHeight: 1.35, margin: "4px 0 0" }}>
                {latestUpdate}
              </p>
            ) : null}
            {pageIntro ? (
              <p style={{ fontSize: 14, lineHeight: 1.5, margin: "8px 0 0" }}>
                {pageIntro}
              </p>
            ) : null}
          </div>

          <div className={isAdminServicePage ? styles.mobileLocationAfterJobs : undefined}>
            <SavedLocationJobs />
          </div>
          <JobPageSearch compactMobile={isAdminServicePage} />

          {childCityLinks.length ? (
            <div style={{ marginBottom: 8 }}>
              <BrowseLinksPanel
                browseLinks={{ heading: "Browse by city", compact: true, links: childCityLinks }}
              />
            </div>
          ) : null}

          {browseLinks ? (
            <div style={{ marginBottom: browseLinks.compact ? 8 : 12 }}>
              <BrowseLinksPanel browseLinks={browseLinks} />
            </div>
          ) : null}

          {relatedPages ? (
            <div style={{ marginBottom: 12 }}>
              <RelatedPagesPanel relatedPages={{ ...relatedPages, links: [...relatedPages.links, ...familyLinks.filter((link) => !relatedPages.links.some((existing) => existing.href === link.href))] }} />
            </div>
          ) : null}

          {promotedOccupationLinks.length > 0 && (
            <div style={{ marginBottom: 8 }}>
              <BrowseLinksPanel browseLinks={{ heading: "Browse specific office roles", compact: true, links: promotedOccupationLinks }} />
            </div>
          )}

          {jobs.length ? (
            <JobViewSwitcher
              sectorFilterEnabled={sectorFilterEnabled}
              sectorCounts={sectorCounts}
              quickView={
                <QuickJobList
                  jobs={jobs}
                  sectorFilterEnabled={sectorFilterEnabled}
                  afterThirdJob={mobileAiTips()}
                />
              }
              detailedView={
                <DetailedJobList
                  jobs={jobs}
                  anchorTown={anchorTown}
                  sectorFilterEnabled={sectorFilterEnabled}
                  afterThirdJob={mobileAiTips()}
                />
              }
            />
          ) : (
            <EmptyJobs />
          )}

          {!relatedPages && familyLinks.length ? (
            <div style={{ marginTop: 14 }}>
              <BrowseLinksPanel browseLinks={{ heading: "Other job types in this area", compact: true, links: familyLinks }} />
            </div>
          ) : null}

          {!promoteOccupationLinks && occupationLinks.length ? (
            <div style={{ marginTop: 14 }}>
              <BrowseLinksPanel browseLinks={{ heading: "Browse jobs by occupation", compact: true, links: occupationLinks }} />
            </div>
          ) : null}

          {relatedPage ? (
            <div style={{ marginTop: 14 }}>
              <RelatedPageLink relatedPage={relatedPage} />
            </div>
          ) : null}
        </div>
      </div>
    </main>
    </div>
  );
}

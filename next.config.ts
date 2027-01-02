import type { NextConfig } from "next";

// Keep pipeline-only archives and reports out of deployed route traces. These
// files are consumed by GitHub Actions workflows, not by the site's runtime.
const nextConfig: NextConfig = {
  outputFileTracingExcludes: {
    "/*": [
      // Runtime readers use only config, registers, city-page definitions
      // and the published-job history ledger. Other pipeline data is build-only.
      "./pipeline/!(config|registers|city_pages|reports-daily)",
      "./pipeline/!(config|registers|city_pages|reports-daily)/**/*",
      "./pipeline/reports-daily/!(published-job-first-seen-history.csv)",
      "./pipeline/reports-daily/*/**/*",
      "./database/shadow/**/*",
      "./tests/**/*",
      "./scripts/**/*",
      "./.github/**/*",
    ],
  },

  async redirects() {
    return [
      {
        source: "/jobs/all",
        destination: "https://www.ontapjobsearch.com/browse-jobs",
        permanent: true,
      },
      {
        source: "/:path*",
        has: [{ type: "host", value: "ontapjobsearch.com" }],
        destination: "https://www.ontapjobsearch.com/:path*",
        permanent: true,
      },
    ];
  },
};

export default nextConfig;

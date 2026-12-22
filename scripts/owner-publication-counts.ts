// Report only: read the exact deployed checkout, using the same functions as page rendering.
import fs from "node:fs";
import { broadCityDefinitions, getBroadCityJobs } from "../lib/broad-city-pages";
import { cityPageDefinitions, isCityPageActive } from "../lib/city-page-data";
import { getJobSliceJobs } from "../lib/job-slice-jobs";
import { getPublishedJobs } from "../lib/published-jobs";
import { occupationPages, selectOccupationJobs } from "../lib/occupation-pages";
import { getLondonJobAreas } from "../lib/london-job-area";

const jobs = getPublishedJobs();
const broad = Object.fromEntries(broadCityDefinitions.filter(city => city.lifecycle_state === "active").map(city => {
  const { exact, nearby } = getBroadCityJobs(city);
  return [city.route, new Set([...exact, ...nearby].map(job => job.job_id)).size];
}));
const dedicated = Object.fromEntries(cityPageDefinitions.filter(isCityPageActive).map(city => [
  city.route, getJobSliceJobs(city.jsonPath, city.displayName).length,
]));
const occupations = occupationPages.map(page => ({
  name: page.label, london: page.london, route: page.route,
  count: selectOccupationJobs(jobs, page).length,
}));
const areas = ["central", "north", "east", "south", "west"] as const;
const london = areas.map(area => ({
  name: "Admin: " + area.charAt(0).toUpperCase() + area.slice(1),
  count: getJobSliceJobs(["app", "london", "service-administrator-jobs.json"], "London",
    job => getLondonJobAreas(job).includes(area)).length,
}));
if (!process.argv[2]) throw new Error("Output JSON path required");
fs.writeFileSync(process.argv[2], JSON.stringify({ total: jobs.length, broad, dedicated, occupations, london }) + "\n");

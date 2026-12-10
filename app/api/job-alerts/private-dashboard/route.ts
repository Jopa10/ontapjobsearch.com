import { NextRequest, NextResponse } from "next/server";
import { privateBrowserAuthorized } from "@/lib/private-alert-browser";
import { PRIVATE_TEST_EMAIL } from "@/lib/private-job-alert-test";
import { privateAlertDashboard } from "@/lib/neon-email-alerts";
import { getPublishedJob, getPublishedJobs } from "@/lib/published-jobs";
import { isCpcJobAlertEligible } from "@/lib/cpc-job-alerts";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
const respond = (data: unknown, status = 200) => NextResponse.json(data, {status, headers: {"Cache-Control":"private, no-store"}});
const sha = () => process.env.VERCEL_GIT_COMMIT_SHA || process.env.VERCEL_DEPLOYMENT_SHA || "";
const eligible = (id: string) => {
  const j = getPublishedJob(id);
  return Boolean(j && j.job_id === id && isCpcJobAlertEligible(j.source,j.apply_url));
};
function card(id: string) {
  const j = getPublishedJob(id);
  return j && eligible(id) ? {id:j.job_id,title:j.title,employer:j.company || j.advertiser_name,location:j.location,region:j.region,salary:j.salary_text} : null;
}
async function state(ids: string[] | null) {
  const data = await privateAlertDashboard(PRIVATE_TEST_EMAIL,sha(),ids,process.env) as {automatic:string[]|null;manual:string[];[key:string]:unknown};
  return {...data,recipient:PRIVATE_TEST_EMAIL,automatic:data.automatic?.map(card).filter(Boolean) ?? null,manual:data.manual.map(card).filter(Boolean)};
}
export async function GET(request: NextRequest) {
  if (!privateBrowserAuthorized(request)) return respond({error:"Private access required."},403);
  try {
    const q = request.nextUrl.searchParams.get("q")?.trim().toLowerCase().slice(0,120);
    if (q !== undefined) {
      const words = q.split(/\s+/).filter(Boolean);
      if (!words.length) return respond({jobs:[]});
      const jobs = getPublishedJobs().filter(j=>isCpcJobAlertEligible(j.source,j.apply_url) && words.every(w=>[j.title,j.company,j.advertiser_name,j.location,j.region,j.salary_text].join(" ").toLowerCase().includes(w))).slice(0,100).map(j=>card(j.job_id));
      return respond({jobs});
    }
    return respond(await state(null));
  } catch { return respond({error:"Dashboard unavailable."},503); }
}
export async function POST(request: NextRequest) {
  if (!privateBrowserAuthorized(request) || request.headers.get("origin") !== new URL(request.url).origin) return respond({error:"Private access required."},403);
  try {
    const body = await request.json();
    const ids: unknown = body?.ids;
    if (!Array.isArray(ids) || ids.length>20 || ids.some(id=>typeof id!=="string" || !/^[A-Za-z0-9_-]{1,100}$/.test(id) || !eligible(id))) return respond({error:"Choose up to 20 current published jobs."},400);
    return respond(await state([...new Set(ids as string[])]));
  } catch { return respond({error:"Selections could not be saved. Check the window and refresh."},409); }
}

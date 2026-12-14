import { NextRequest, NextResponse } from "next/server";
import { productionAlertUnsubscribeEnabled } from "@/lib/leeds-alert-pilot";
import { productionPrivateAlertEnabled } from "@/lib/private-job-alert-test";
import { decodeRecommendation } from "@/lib/email-recommendation-token";
import { recordRecommendationActivity } from "@/lib/neon-email-alerts";

export const runtime = "nodejs";
export async function POST(request: NextRequest) {
  if ((!productionPrivateAlertEnabled(process.env) && !productionAlertUnsubscribeEnabled(process.env)) || request.headers.get("origin") !== new URL(request.url).origin) {
    return new NextResponse(null, { status: 403 });
  }
  const body = await request.json().catch(() => null);
  if (typeof body?.token !== "string" || typeof body?.job !== "string" ||
      !["email_job_click", "apply_click"].includes(body?.event)) return new NextResponse(null, { status: 400 });
  const decoded = decodeRecommendation(body.token, process.env.JOB_ALERTS_UNSUBSCRIBE_SECRET || "", body.job);
  if (!decoded) return new NextResponse(null, { status: 400 });
  try {
    await recordRecommendationActivity(decoded.send, decoded.job, body.event, process.env);
    return new NextResponse(null, { status: 204 });
  } catch { return new NextResponse(null, { status: 503 }); }
}

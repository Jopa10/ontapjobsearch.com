import { createHmac, timingSafeEqual } from "node:crypto";
import { NextRequest, NextResponse } from "next/server";
import { productionPrivateAlertEnabled } from "@/lib/private-job-alert-test";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

function matches(a: string, b: string): boolean {
  const left = Buffer.from(a);
  const right = Buffer.from(b);
  return left.length === right.length && timingSafeEqual(left, right);
}

function expectedToken(secret: string): string {
  return createHmac("sha256", secret).update("ontap-private-alert-browser-v1").digest("hex");
}

export function privateBrowserAuthorized(request: NextRequest): boolean {
  const secret = process.env.ONTAP_PRIVATE_ALERT_BROWSER_SECRET;
  const token = request.cookies.get("ontap_private_alert_test")?.value || "";
  const enabled = Boolean(productionPrivateAlertEnabled(process.env) && secret &&
    matches(token, expectedToken(secret)));
  return enabled;
}

export async function GET(request: NextRequest) {
  return NextResponse.json({ enabled: privateBrowserAuthorized(request) }, { headers: { "Cache-Control": "private, no-store" } });
}

export async function POST(request: NextRequest) {
  const secret = process.env.ONTAP_PRIVATE_ALERT_BROWSER_SECRET;
  if (!productionPrivateAlertEnabled(process.env) || !secret ||
      request.headers.get("origin") !== new URL(request.url).origin) {
    return NextResponse.json({ enabled: false }, { status: 403 });
  }
  const form = await request.json().catch(() => null);
  if (typeof form?.code !== "string" || !matches(form.code, secret)) {
    return NextResponse.json({ enabled: false }, { status: 403 });
  }
  const response = NextResponse.json({ enabled: true }, { headers: { "Cache-Control": "private, no-store" } });
  response.cookies.set("ontap_private_alert_test", expectedToken(secret), {
    httpOnly: true, secure: true, sameSite: "strict", path: "/", maxAge: 86400,
  });
  return response;
}

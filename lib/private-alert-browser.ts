import { createHmac, timingSafeEqual } from "node:crypto";
import type { NextRequest } from "next/server";
import { productionPrivateAlertEnabled } from "./private-job-alert-test";

export function matches(a: string, b: string): boolean {
  const left = Buffer.from(a);
  const right = Buffer.from(b);
  return left.length === right.length && timingSafeEqual(left, right);
}

export function expectedToken(secret: string): string {
  return createHmac("sha256", secret).update("ontap-private-alert-browser-v1").digest("hex");
}

export function privateBrowserAuthorized(request: NextRequest): boolean {
  const secret = process.env.ONTAP_PRIVATE_ALERT_BROWSER_SECRET;
  const token = request.cookies.get("ontap_private_alert_test")?.value || "";
  const enabled = Boolean(productionPrivateAlertEnabled(process.env) && secret &&
    matches(token, expectedToken(secret)));
  return enabled;
}


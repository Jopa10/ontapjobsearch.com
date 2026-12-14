import { createHmac, timingSafeEqual } from "node:crypto";
import { NextRequest, NextResponse } from "next/server";
import { unsubscribeJobAlertInNeon } from "@/lib/neon-email-alerts";
import { productionAlertUnsubscribeEnabled, leedsBrowserTestEnabled, leedsBrowserTestRecipient } from "@/lib/leeds-alert-pilot";
import { ALERT_SIGNUP_TEST_BRANCH, productionPrivateAlertEnabled, privateNeonRecipientAllowed } from "@/lib/private-job-alert-test";

export const runtime = "nodejs";

function decodeToken(token: string, secret: string): string | null {
  if (token.length > 2_000) return null;
  const [payload, signature, extra] = token.split(".");
  if (!payload || !signature || extra) return null;
  try {
    const expected = createHmac("sha256", secret).update(payload, "ascii").digest();
    const actual = Buffer.from(signature, "base64url");
    if (actual.length !== expected.length || !timingSafeEqual(actual, expected)) return null;
    const decoded = JSON.parse(Buffer.from(payload, "base64url").toString("utf8")) as { email?: unknown; version?: unknown };
    if (decoded.version !== 1 || typeof decoded.email !== "string") return null;
    const email = decoded.email.trim().toLowerCase();
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ? email : null;
  } catch {
    return null;
  }
}

function htmlResponse(message: string, status = 200, serverTiming?: string) {
  const safeMessage = message.replace(/[&<>"]/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;",
  })[character] || character);
  return new NextResponse(
    `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Job alert preferences</title><body style="font:16px/1.5 Arial,sans-serif;max-width:620px;margin:12vh auto;padding:24px;color:#171717"><h1>Job alert preferences</h1><p>${safeMessage}</p><p><a href="/">Return to Ontap</a></p></body></html>`,
    { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", ...(serverTiming ? { "Server-Timing": serverTiming } : {}) } }
  );
}

export async function POST(request: NextRequest) {
  const requestStarted = performance.now();
  const secret = process.env.JOB_ALERTS_UNSUBSCRIBE_SECRET;
  const apiKey = process.env.BREVO_API_KEY;
  const listId = Number(process.env.BREVO_JOB_ALERTS_LIST_ID);
  if (!secret || !apiKey || !Number.isInteger(listId) || listId <= 0) {
    return htmlResponse("Unsubscribe is temporarily unavailable. Please try again later.", 503);
  }

  let token = "";
  try {
    const form = await request.formData();
    token = String(form.get("token") || "");
  } catch {
    return htmlResponse("This unsubscribe link is invalid.", 400);
  }

  const email = decodeToken(token, secret);
  if (process.env.VERCEL_GIT_COMMIT_REF === "test/leeds-public-pilot-browser-dec14" && (!email || !leedsBrowserTestRecipient(process.env,email))) return htmlResponse("This test unsubscribe link is invalid.",400);
  if (!email || (process.env.VERCEL_ENV === "production" && !privateNeonRecipientAllowed(process.env, email) && !productionAlertUnsubscribeEnabled(process.env))) return htmlResponse("This unsubscribe link is invalid.", 400);

  const started = performance.now();
  let brevoMs = 0;
  let neonMs = 0;
  try {
    const response = await fetch(`https://api.brevo.com/v3/contacts/${encodeURIComponent(email)}`, {
      method: "PUT",
      headers: { "api-key": apiKey, "content-type": "application/json", accept: "application/json" },
      body: JSON.stringify({ unlinkListIds: [listId] }),
      signal: AbortSignal.timeout(8_000),
      cache: "no-store",
    });
    brevoMs = Math.round(performance.now() - started);
    if (!response.ok) {
      console.error("Brevo CPC alert unsubscribe failed", response.status);
      return htmlResponse("We couldn’t update your email preferences just now. Please try again.", 502);
    }
    if ((process.env.VERCEL_ENV === "preview" &&
        process.env.VERCEL_GIT_COMMIT_REF === ALERT_SIGNUP_TEST_BRANCH) || productionPrivateAlertEnabled(process.env) || productionAlertUnsubscribeEnabled(process.env) || leedsBrowserTestEnabled(process.env)) {
      const neonStarted = performance.now();
      await unsubscribeJobAlertInNeon(email, { env: process.env });
      neonMs = Math.round(performance.now() - neonStarted);
    }
    const validationMs = Math.round(started - requestStarted);
    const totalMs = Math.round(performance.now() - requestStarted);
    console.info("Job alert unsubscribe timing", { region: process.env.VERCEL_REGION || "unknown", validationMs, brevoMs, neonMs, totalMs });
    return htmlResponse("You’re unsubscribed from Ontap job alerts.", 200, `validation;dur=${validationMs}, brevo;dur=${brevoMs}, neon;dur=${neonMs}, total;dur=${totalMs}`);
  } catch (error) {
    console.error("CPC alert unsubscribe request failed", error);
    return htmlResponse("We couldn’t update your email preferences just now. Please try again.", 502);
  }
}

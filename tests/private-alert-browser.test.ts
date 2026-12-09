import assert from "node:assert/strict";
import test from "node:test";
import { NextRequest } from "next/server";
import { expectedToken, privateBrowserAuthorized } from "../lib/private-alert-browser";
test("production browser gate fails closed except for approved cookie", () => {
  const settings = { VERCEL_ENV: "production", CPC_JOB_ALERTS_PRIVATE_PRODUCTION_ENABLED: "true", CPC_JOB_ALERTS_LIVE_ENABLED: "false", BREVO_JOB_ALERTS_LIST_ID: "3", ONTAP_PRIVATE_ALERT_BROWSER_SECRET: "test-only-secret" };
  const previous = Object.fromEntries(Object.keys(settings).map(k => [k, process.env[k]]));
  Object.assign(process.env, settings);
  const req = (token: string) => new NextRequest("https://www.ontapjobsearch.com/api/job-alerts/private-browser", {headers: {cookie: "ontap_private_alert_test=" + token}});
  try {
    assert.equal(privateBrowserAuthorized(req("")), false);
    assert.equal(privateBrowserAuthorized(req("wrong")), false);
    assert.equal(privateBrowserAuthorized(req(expectedToken(settings.ONTAP_PRIVATE_ALERT_BROWSER_SECRET))), true);
    process.env.CPC_JOB_ALERTS_PRIVATE_PRODUCTION_ENABLED = "false";
    assert.equal(privateBrowserAuthorized(req(expectedToken(settings.ONTAP_PRIVATE_ALERT_BROWSER_SECRET))), false);
  } finally {
    for (const [k,v] of Object.entries(previous)) { if (v === undefined) delete process.env[k]; else process.env[k] = v; }
  }
});

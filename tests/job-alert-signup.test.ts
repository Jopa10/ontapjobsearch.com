import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import test from "node:test";
import { AlertLimitError, activateBrevoJobAlertDelivery, confirmationContent, savedAlerts, saveJobAlert } from "../lib/job-alert-signup";

const env = {
  VERCEL_ENV: "preview", VERCEL_GIT_COMMIT_REF: "feat/email-integration-dec09",
  VERCEL_URL: "ontap-test.vercel.app", CPC_JOB_ALERTS_ENABLED: "true",
  BREVO_JOB_ALERTS_LIST_ID: "3", BREVO_API_KEY: "fake",
  JOB_ALERTS_UNSUBSCRIBE_SECRET: "fake", BREVO_SENDER_EMAIL: "jobs@ontapjobsearch.com",
};
const signup = {
  email: "jpbt801@gmail.com", role: "Accounts Assistant", location: "London", salary: "£27000 - £30000 per year",
  jobId: "2074737", source: "JobG8",
};
type Contact = { email: string; listIds: number[]; listUnsubscribed?: number[]; emailBlacklisted?: boolean;
  attributes: Record<string, unknown> };
const existing = (): Contact => ({
  email: signup.email, listIds: [3], attributes: {
    ALERT_ROLE: signup.role, ALERT_LOCATION: signup.location, ALERT_SALARY: signup.salary,
    ALERT_JOB_ID: signup.jobId, ALERT_CONSENT_AT: "2026-10-25T10:00:00.000Z", ALERT_CONSENT_VERSION: "v1",
    ALERT_LAST_SENT_DATE: "2026-10-24",
  },
});
function fake(initial: Contact | undefined, failure = "") {
  let contact = initial ? structuredClone(initial) : undefined;
  const calls: { url: string; method: string; body: any }[] = [];
  const fetcher: typeof fetch = async (input, init) => {
    const url = String(input);
    const method = init?.method || "GET";
    const body = init?.body ? JSON.parse(String(init.body)) : undefined;
    calls.push({ url, method, body });
    if (url.endsWith("/smtp/email")) {
      if (failure === "throw") throw new Error("timeout");
      if (failure === "send") return Response.json({}, { status: 500 });
      return Response.json({ messageId: "fake-id" });
    }
    if (method === "GET") return contact ? Response.json(contact) : Response.json({}, { status: 404 });
    if (method === "POST" && failure === "save") return Response.json({}, { status: 500 });
    if (method === "POST") {
      contact = { email: body.email, listIds: body.listIds, attributes: { ...contact?.attributes, ...body.attributes } };
      if (failure === "marker") delete contact.attributes.ALERT_CONFIRMATION_STATE;
      return Response.json({}, { status: 201 });
    }
    if (method === "PUT") {
      if (contact) Object.assign(contact.attributes, body.attributes);
      return Response.json({});
    }
    throw new Error("Unexpected request");
  };
  return { fetcher, calls, get contact() { return contact; } };
}

test("first signup sends a saved confirmation only after preferences and marker persist", async () => {
  const f = fake(undefined);
  const result = await saveJobAlert(signup, { env, fetcher: f.fetcher });
  assert.equal(result.confirmationSent, true);
  assert.deepEqual(f.calls.map(c => c.method), ["GET", "POST", "GET", "POST", "PUT"]);
  const sent = f.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  assert.equal(sent.subject, "Your Ontap job alert is saved");
  assert.deepEqual(sent.to, [{ email: signup.email }]);
  assert.match(sent.textContent, /Accounts Assistant/);
  assert.match(sent.textContent, /London/);
  assert.match(sent.textContent, /£27000/);
  assert.match(sent.textContent, /No new matches means no email/);
  const unsubscribe = new URL(sent.textContent.split("Unsubscribe: ")[1]);
  const [payload, signature] = unsubscribe.searchParams.get("token")!.split(".");
  assert.equal(createHmac("sha256", "fake").update(payload, "ascii").digest("base64url"), signature);
  assert.equal(unsubscribe.origin, "https://ontap-test.vercel.app");
  assert.match(String(f.contact?.attributes.ALERT_CONFIRMATION_STATE), /^sent:/);
});

test("existing signup without a marker can use the same job and address for its first confirmation", async () => {
  const f = fake(existing());
  assert.equal((await saveJobAlert(signup, { env, fetcher: f.fetcher })).confirmationSent, true);
  assert.equal(f.calls.find(c => c.url.endsWith("/smtp/email"))!.body.subject, "Your Ontap job alert is saved");
  assert.equal(f.contact?.attributes.ALERT_LAST_SENT_DATE, "2026-10-24");
});

test("identical repeat signup sends no email and makes no writes", async () => {
  const f = fake(existing());
  await saveJobAlert(signup, { env, fetcher: f.fetcher });
  const before = f.calls.length;
  const result = await saveJobAlert(signup, { env, fetcher: f.fetcher });
  assert.equal(result.unchanged, true);
  assert.equal(result.confirmationSent, false);
  assert.deepEqual(f.calls.slice(before).map(c => c.method), ["GET"]);
});

test("changed preferences send an updated confirmation with a different key", async () => {
  const f = fake(existing());
  await saveJobAlert(signup, { env, fetcher: f.fetcher });
  await saveJobAlert({ ...signup, salary: "" }, { env, fetcher: f.fetcher });
  const mails = f.calls.filter(c => c.url.endsWith("/smtp/email"));
  assert.equal(mails.length, 2);
  assert.equal(mails[1].body.subject, "Your Ontap job alert is updated");
  assert.match(mails[1].body.textContent, /No salary filter/);
  assert.notEqual(mails[1].body.headers.idempotencyKey, mails[0].body.headers.idempotencyKey);
  assert.equal(f.contact?.attributes.ALERT_LAST_SENT_DATE, "2026-10-24");
});

test("failed email preserves signup and pending marker; retry uses the same key", async () => {
  const failed = fake(existing(), "send");
  const result = await saveJobAlert({ ...signup, salary: "" }, { env, fetcher: failed.fetcher });
  assert.equal(result.ok, true);
  assert.equal(result.confirmationSent, false);
  assert.match(String(failed.contact?.attributes.ALERT_CONFIRMATION_STATE), /^pending-updated:/);
  const retry = fake(failed.contact);
  await saveJobAlert({ ...signup, salary: "" }, { env, fetcher: retry.fetcher });
  const first = failed.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  const second = retry.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  assert.equal(first.headers.idempotencyKey, second.headers.idempotencyKey);
  assert.equal(second.subject, "Your Ontap job alert is updated");
});

test("save failure or missing provider marker never sends mail", async () => {
  for (const failure of ["save", "marker"]) {
    const f = fake(existing(), failure);
    if (failure === "save") await assert.rejects(saveJobAlert(signup, { env, fetcher: f.fetcher }));
    else assert.equal((await saveJobAlert(signup, { env, fetcher: f.fetcher })).confirmationSent, false);
    assert.equal(f.calls.filter(c => c.url.endsWith("/smtp/email")).length, 0);
  }
});

test("production, wrong branch, wrong list and other email addresses fail before API", async () => {
  for (const overrides of [{ VERCEL_ENV: "production" }, { VERCEL_GIT_COMMIT_REF: "main" },
    { BREVO_JOB_ALERTS_LIST_ID: "2" }, { CPC_JOB_ALERTS_ENABLED: "false" }]) {
    const f = fake(existing());
    await assert.rejects(saveJobAlert(signup, { env: { ...env, ...overrides }, fetcher: f.fetcher }));
    assert.equal(f.calls.length, 0);
  }
  const f = fake(existing());
  await assert.rejects(saveJobAlert({ ...signup, email: "other@example.com" }, { env, fetcher: f.fetcher }));
  assert.equal(f.calls.length, 0);
});

test("globally blocked addresses are not silently reactivated", async () => {
  const f = fake({ ...existing(), emailBlacklisted: true });
  await assert.rejects(saveJobAlert(signup, { env, fetcher: f.fetcher }));
  assert.equal(f.calls.length, 1);
});

test("email content escapes user input and clearly labels an absent salary preference", () => {
  const content = confirmationContent({ role: "<script>", location: "A&B", salary: "" }, "https://example.com/?a=1&b=2", false);
  assert.match(content.htmlContent, /&lt;script&gt;/);
  assert.match(content.htmlContent, /A&amp;B/);
  assert.match(content.htmlContent, /No salary filter/);
  assert.doesNotMatch(content.htmlContent, /<script>/);
});

test("different signups retain legacy and new preferences; repeats do not add another", async () => {
  const f = fake(existing());
  const extra = { ...signup, role: "Receptionist", location: "Leeds", salary: "" };
  assert.equal((await saveJobAlert(extra, { env, fetcher: f.fetcher })).alertCount, 2);
  assert.deepEqual(savedAlerts(f.contact!.attributes), [
    { role: signup.role, location: signup.location, salary: signup.salary },
    { role: extra.role, location: extra.location, salary: extra.salary },
  ]);
  const before = f.calls.length;
  assert.equal((await saveJobAlert({ ...signup, role: "accounts assistant", location: " LONDON " }, { env, fetcher: f.fetcher })).alertCount, 2);
  assert.deepEqual(f.calls.slice(before).map(c => c.method), ["GET"]);
  assert.equal(f.contact!.attributes.ALERT_LAST_SENT_DATE, "2026-10-24");
});
test("ten alerts are accepted, eleventh is rejected without writes or losing alerts", async () => {
  const f = fake(existing());
  for (let n = 2; n <= 10; n++) {
    assert.equal((await saveJobAlert({ ...signup, location: "Town " + n }, { env, fetcher: f.fetcher })).alertCount, n);
  }
  const before = f.calls.length;
  const stored = f.contact!.attributes.ALERT_PREFERENCES;
  await assert.rejects(saveJobAlert({ ...signup, location: "Town 11" }, { env, fetcher: f.fetcher }), AlertLimitError);
  assert.deepEqual(f.calls.slice(before).map(c => c.method), ["GET"]);
  assert.equal(f.contact!.attributes.ALERT_PREFERENCES, stored);
  assert.equal((await saveJobAlert(signup, { env, fetcher: f.fetcher })).unchanged, true);
});
test("malformed multi-alert storage fails closed before saving", async () => {
  for (const value of ["not json", "{}", '[{"role":"Receptionist"}]']) {
    const f = fake(existing());
    f.contact!.attributes.ALERT_PREFERENCES = value;
    await assert.rejects(saveJobAlert(signup, { env, fetcher: f.fetcher }));
    assert.equal(f.calls.length, 1);
  }
});

test("a city alert can be upgraded in place to include its wider region", async () => {
  const f = fake(existing());
  f.contact!.attributes.ALERT_PREFERENCES = JSON.stringify([
    { role: "Accounts Assistant", location: "Leeds", salary: "" },
  ]);
  const result = await saveJobAlert({ ...signup, location: "Leeds", salary: "", region: "Yorkshire - West" }, { env, fetcher: f.fetcher });
  assert.equal(result.alertCount, 1);
  const saved = JSON.parse(String(f.contact!.attributes.ALERT_PREFERENCES));
  assert.deepEqual(saved, [{ role: "Accounts Assistant", location: "Leeds", salary: "", region: "Yorkshire - West" }]);
  const mail = f.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  assert.match(mail.textContent, /Leeds \+ Yorkshire - West/);
});


test("Neon-first delivery activates Brevo without copying preferences or consent", async () => {
  const f = fake(undefined);
  const result = await activateBrevoJobAlertDelivery({ ...signup, signupAttemptId: "fd58c6ba-1a46-4eba-9b17-f907d026e22a" },
    { env, alertCount: 1, unchanged: false, fetcher: f.fetcher });
  assert.equal(result.subscriptionActive, true);
  assert.equal(result.confirmationSent, true);
  const contactWrite = f.calls.find(c => c.method === "POST" && c.url.endsWith("/contacts"))!;
  assert.deepEqual(contactWrite.body.listIds, [3]);
  assert.deepEqual(Object.keys(contactWrite.body.attributes), ["ALERT_CONFIRMATION_STATE"]);
  assert.equal(contactWrite.body.attributes.ALERT_PREFERENCES, undefined);
  assert.equal(contactWrite.body.attributes.ALERT_CONSENT_AT, undefined);
  const sent = f.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  assert.equal(sent.to[0].email, "jpbt801@gmail.com");
  assert.match(sent.textContent, /Accounts Assistant/);
});

test("identical signup with a new attempt does not send a second confirmation", async () => {
  const first = fake(undefined);
  await activateBrevoJobAlertDelivery({ ...signup, signupAttemptId: "fd58c6ba-1a46-4eba-9b17-f907d026e22a" },
    { env, alertCount: 1, unchanged: false, fetcher: first.fetcher });
  const repeat = fake(first.contact);
  const result = await activateBrevoJobAlertDelivery({ ...signup, signupAttemptId: "b4b5f9d3-9237-4a14-92fc-aab18c1d5a6e" },
    { env, alertCount: 1, unchanged: true, fetcher: repeat.fetcher });
  assert.equal(result.unchanged, true);
  assert.equal(result.confirmationSent, false);
  assert.deepEqual(repeat.calls.map(c => c.method), ["GET"]);
});

test("same Neon preference and signup attempt reuse confirmation idempotency", async () => {
  const attempt = "fd58c6ba-1a46-4eba-9b17-f907d026e22a";
  const first = fake(undefined);
  await activateBrevoJobAlertDelivery({ ...signup, signupAttemptId: attempt },
    { env, alertCount: 1, unchanged: false, fetcher: first.fetcher });
  const retry = fake(first.contact);
  const result = await activateBrevoJobAlertDelivery({ ...signup, signupAttemptId: attempt },
    { env, alertCount: 1, unchanged: true, fetcher: retry.fetcher });
  assert.equal(result.unchanged, true);
  assert.equal(result.confirmationSent, false);
  assert.deepEqual(retry.calls.map(c => c.method), ["GET"]);
  assert.equal(retry.contact?.attributes.ALERT_PREFERENCES, undefined);
});


test("Production Neon-first delivery is private, explicitly enabled and uses the public canonical unsubscribe origin", async () => {
  const prod = { ...env, VERCEL_ENV: "production", CPC_JOB_ALERTS_PRIVATE_PRODUCTION_ENABLED: "true" };
  const attempt = { ...signup, signupAttemptId: "fd58c6ba-1a46-4eba-9b17-f907d026e22a" };
  const f = fake(undefined);
  await activateBrevoJobAlertDelivery(attempt, { env: prod, alertCount: 1, unchanged: false, fetcher: f.fetcher });
  const sent = f.calls.find(c => c.url.endsWith("/smtp/email"))!.body;
  assert.equal(sent.to[0].email, "jpbt801@gmail.com");
  assert.match(sent.textContent, /https:\/\/www\.ontapjobsearch\.com\/job-alerts\/unsubscribe/);
  for (const overrides of [{ CPC_JOB_ALERTS_PRIVATE_PRODUCTION_ENABLED: "false" }, { CPC_JOB_ALERTS_LIVE_ENABLED: "true" }]) {
    const blocked = fake(undefined);
    await assert.rejects(activateBrevoJobAlertDelivery(attempt, { env: { ...prod, ...overrides }, alertCount: 1, unchanged: false, fetcher: blocked.fetcher }));
    assert.equal(blocked.calls.length, 0);
  }
  const blocked = fake(undefined);
  await assert.rejects(activateBrevoJobAlertDelivery({ ...attempt, email: "jnabon1108@gmail.com" }, { env: prod, alertCount: 1, unchanged: false, fetcher: blocked.fetcher }));
  assert.equal(blocked.calls.length, 0);
});


test("only the signup and unsubscribe API functions are pinned to the London database region", async () => {
  const { readFile } = await import("node:fs/promises");
  const config = JSON.parse(await readFile("vercel.json", "utf8"));
  assert.deepEqual(config.functions, {
    "app/api/job-alerts/route.ts": { regions: ["lhr1"] },
    "app/api/job-alerts/unsubscribe/route.ts": { regions: ["lhr1"] },
  });
  assert.equal(config.git.deploymentEnabled, false);
});

test("compact signup lookup exactly matches the canonical published inventory", async () => {
  const { getPublishedJobs, getPublishedJob } = await import("../lib/published-jobs");
  const { getPublishedSignupJob } = await import("../lib/job-alert-published-jobs");
  const { isCpcJobAlertEligible } = await import("../lib/cpc-job-alerts");
  const { readFile } = await import("node:fs/promises");
  const compact = JSON.parse(await readFile("generated/job-alert-published-jobs.json", "utf8"));
  const full = getPublishedJobs();
  assert.equal(Object.keys(compact).length, full.length);
  assert.ok(full.length > 0);
  for (const { job_id, source, region, location, apply_url } of full) {
    const expected = { job_id, source, region, location, apply_url };
    const actual = getPublishedSignupJob(encodeURIComponent(job_id));
    assert.deepEqual(actual, expected);
    const original = getPublishedJob(encodeURIComponent(job_id))!;
    assert.equal(isCpcJobAlertEligible(actual!.source, actual!.apply_url),
      isCpcJobAlertEligible(original.source, original.apply_url));
  }
  for (const id of ["__proto__", "constructor", "toString", "%E0%A4%A", "nonexistent-job-alert-test"]) {
    assert.equal(getPublishedSignupJob(id), getPublishedJob(id));
  }
  const compactBytes = Buffer.byteLength(JSON.stringify(compact));
  const fullBytes = Buffer.byteLength(JSON.stringify(full));
  assert.ok(compactBytes < fullBytes, "compact lookup must be smaller than full inventory");
  console.log("Signup inventory bytes:", compactBytes, "full inventory bytes:", fullBytes);
  const route = await readFile("app/api/job-alerts/route.ts", "utf8");
  assert.match(route, /getPublishedSignupJob\(jobId\)/);
  assert.doesNotMatch(route, /@\/lib\/published-jobs["']/);
});

test("public Leeds pilot policy is geographically restricted and disabled by default", async () => {
  const { leedsPilotJob, leedsPilotLocation, publicLeedsPilotEnabled } = await import("../lib/leeds-alert-pilot");
  const job = { location: "Leeds", source: "JobG8", apply_url: "https://www.jobg8.com/Traffic.aspx?test=1" };
  assert.equal(leedsPilotJob(job), true);
  assert.equal(leedsPilotJob({ ...job, location: " leeds " }), true);
  for (const location of ["Bradford", "Manchester", "West Yorkshire", "Leeds, Kent", ""]) {
    assert.equal(leedsPilotLocation(location), false);
    assert.equal(leedsPilotJob({ ...job, location }), false);
  }
  assert.equal(leedsPilotJob({ ...job, source: "NHS" }), false);
  assert.equal(leedsPilotJob({ ...job, apply_url: "https://example.com/apply" }), false);
  const env = { VERCEL_ENV: "production", BREVO_JOB_ALERTS_LIST_ID: "3" };
  assert.equal(publicLeedsPilotEnabled(env), false);
  const enabled = { ...env, CPC_JOB_ALERTS_LEEDS_PILOT_ENABLED: "true", CPC_JOB_ALERTS_LEEDS_SENDER_READY: "true" };
  assert.equal(publicLeedsPilotEnabled({ ...enabled, CPC_JOB_ALERTS_LEEDS_SENDER_READY: "false" }), false);
  assert.equal(publicLeedsPilotEnabled(enabled), true);
  assert.equal(publicLeedsPilotEnabled({ ...enabled, CPC_JOB_ALERTS_LIVE_ENABLED: "true" }), false);
  assert.equal(publicLeedsPilotEnabled({ ...enabled, VERCEL_ENV: "preview" }), false);
  assert.equal(publicLeedsPilotEnabled({ ...enabled, BREVO_JOB_ALERTS_LIST_ID: "2" }), false);
});

test("public Leeds verification keeps consent and provider activation behind the one-time confirmation", async () => {
  const { readFile } = await import("node:fs/promises");
  const signup = await readFile("app/api/job-alerts/route.ts","utf8");
  const verify = await readFile("app/api/job-alerts/leeds-confirm/route.ts","utf8");
  const pending = await readFile("lib/leeds-pilot-signup.ts","utf8");
  assert.ok(signup.indexOf("await requestLeedsSignup(") < signup.indexOf("await saveJobAlertSignupToNeon("));
  assert.match(signup,/verificationRequired:true/);
  assert.match(verify,/export async function GET/);
  assert.doesNotMatch(verify.split("export async function POST")[0],/await claimLeedsSignup/);
  assert.ok(verify.indexOf("await claimLeedsSignup") < verify.indexOf("await saveJobAlertSignupToNeon"));
  assert.match(pending,/claimed_at IS NULL AND expires_at>now\(\)/);
  assert.match(pending,/FOR UPDATE/);
  assert.match(pending,/pg_advisory_xact_lock/);
  assert.match(pending,/address_count\) >= 3/);
  assert.match(pending,/client_count\) >= 15/);
  assert.match(pending,/total\) >= 100/);
});

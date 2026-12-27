import assert from "node:assert/strict";
import test from "node:test";
import { buildSessionReferralParameters, googleAiUkDiagnosticEventName, initializeSessionReferral, isGoogleAiUkLanding, sessionReferralForApplyClick, touchSessionReferral } from "../lib/session-referral";

function memoryStorage() {
  const values = new Map<string, string>();
  return { getItem: (key: string) => values.get(key) ?? null, setItem: (key: string, value: string) => values.set(key, value) };
}

test("captures hostname and UTM source without retaining the referrer URL", () => {
  assert.deepEqual(buildSessionReferralParameters("https://www.chatgpt.com/c/private", "?utm_source=ChatGPT"), {
    entry_referrer_host: "chatgpt.com", entry_utm_source: "ChatGPT", entry_source_type: "chatgpt",
  });
});

test("keeps the referral for an active session and resets it after the timeout", () => {
  const storage = memoryStorage();
  initializeSessionReferral(storage, "https://chatgpt.com/", "", 1000);
  assert.equal(sessionReferralForApplyClick(storage, "", "", 2000).entry_referrer_host, "chatgpt.com");
  assert.equal(initializeSessionReferral(storage, "", "", 31 * 60 * 1000).entry_referrer_host, "(direct)");
});

test("detects only the exact UK Google AI query parameter", () => {
  for (const search of ["?googsrc=ai-uk", "?a=1&googsrc=ai-uk"]) assert.equal(isGoogleAiUkLanding(search), true);
  for (const search of ["", "?googsrc=ai-us", "?googsrc=ai-uk-other", "?utm_source=google_ai_uk", "?x=googsrc%3Dai-uk"]) assert.equal(isGoogleAiUkLanding(search), false);
});

test("preserves Google AI landing attribution through navigation and expires stale tabs", () => {
  const storage = memoryStorage();
  initializeSessionReferral(storage, "https://google.com/", "?googsrc=ai-uk", 1000);
  touchSessionReferral(storage, 2000);
  const referral = sessionReferralForApplyClick(storage, "https://www.ontapjobsearch.com/jobs", "", 3000);
  assert.equal(referral.entry_google_ai_uk, 1);
  assert.equal(referral.entry_source_type, "google_ai_uk");
  assert.equal(googleAiUkDiagnosticEventName("apply_click", referral), "google_ai_uk_apply_click");
  assert.equal(googleAiUkDiagnosticEventName("apply_onward_click", referral), "google_ai_uk_apply_onward_click");
  assert.equal(googleAiUkDiagnosticEventName("alert_box_shown", referral), undefined);
  const expired = sessionReferralForApplyClick(storage, "", "", 32 * 60 * 1000);
  assert.equal(expired.entry_google_ai_uk, undefined);
  assert.equal(googleAiUkDiagnosticEventName("apply_click", expired), undefined);
});

test("a new tagged arrival takes priority over an earlier untagged entry; no UTM-only false match", () => {
  const storage = memoryStorage();
  initializeSessionReferral(storage, "https://chatgpt.com/", "", 1000);
  const tagged = initializeSessionReferral(storage, "https://google.com/", "?googsrc=ai-uk", 2000);
  assert.equal(tagged.entry_google_ai_uk, 1);
  assert.equal(tagged.entry_source_type, "google_ai_uk");
  const untagged = buildSessionReferralParameters("https://google.com/", "?utm_source=google_ai_uk");
  assert.equal(googleAiUkDiagnosticEventName("apply_click", untagged), undefined);
});

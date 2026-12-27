import assert from "node:assert/strict";
import test from "node:test";
import { getOccupationPage, occupationPages, selectOccupationJobs, getMatchingOccupationPages } from "../lib/occupation-pages";

const job = (title: string, region = "London", category = "Admin/Service – Office Support", job_id = title) => ({ title, region, category, job_id, posted_date: "2026-12-21" });

test("only approved national and London routes are defined", () => {
  assert.equal(occupationPages.length, 11);
  assert.equal(new Set(occupationPages.map(page => page.route)).size, 11);
  assert.deepEqual(occupationPages.filter(page => page.london).map(page => page.slug).sort(), ["document-controller-jobs", "paralegal-jobs", "receptionist-jobs"]);
  assert.throws(() => getOccupationPage("document-controller-jobs"));
});

test("specific title variants, canonical ID, and core membership", () => {
  const rows = [job("Credit Controller"), job("Credit Control Assistant", "Kent"), job("Financial Controller"), job("Credit Controller", "London", "Admin/Service – Office Support", "Credit Controller"), job("Credit Controller", "London", "Support Worker", "non-core")];
  assert.deepEqual(selectOccupationJobs(rows, getOccupationPage("credit-controller-jobs")).map(j => j.title).sort(), ["Credit Control Assistant", "Credit Controller"]);
  assert.equal(selectOccupationJobs([job("Graduate Finance Assistant")], getOccupationPage("finance-assistant-jobs")).length, 1);
});

test("London is the governed region, not a title or description mention", () => {
  const rows = [job("Medical Receptionist"), job("Receptionist", "Surrey"), job("Paralegal"), job("Receptionist / Administrator")];
  assert.equal(selectOccupationJobs(rows, getOccupationPage("receptionist-jobs", true)).length, 2);
  assert.equal(selectOccupationJobs(rows, getOccupationPage("receptionist-jobs")).length, 3);
  assert.equal(selectOccupationJobs([job("Document Controller"), job("Document Controller", "Kent", undefined, "kent")], getOccupationPage("document-controller-jobs", true)).length, 1);
});

test("deduplicated rows posted newest first and memberships respected", () => {
  const old = {...job("Accounts Assistant", "Kent", "Support Worker"), published_families: ["Finance / Accounts"], posted_date: "2026-12-19"};
  const recent = job("Junior Accounts Assistant", "Kent");
  assert.deepEqual(selectOccupationJobs([old, recent], getOccupationPage("accounts-assistant-jobs")).map(j => j.job_id), [recent.job_id, old.job_id]);
});

import { buildFinanceTrial, deriveNewJobIds, readNewJobIds, selectFinanceTrial } from "../lib/finance-discovery-trial";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("reciprocal links use exactly the occupation listing predicates", () => {
  assert.deepEqual(getMatchingOccupationPages(job("Junior Accounts Assistant", "Kent")).map(p => p.route), ["/accounts-assistant-jobs"]);
  assert.deepEqual(getMatchingOccupationPages(job("Receptionist")).map(p => p.route), ["/receptionist-jobs", "/receptionist-jobs/london"]);
  assert.equal(getMatchingOccupationPages(job("Document Controller", "Kent")).length, 0);
});

const trialDate = "2026-12-28";
const trialJob = (id: string, title = "Junior Accounts Assistant", region = "Kent") => ({
  ...job(title, region, "Finance / Accounts", id),
  source: "JobG8", apply_url: "https://www.jobg8.com/Traffic.aspx?test",
});

test("trial has matched, disjoint, deterministic capped arms and no older or non-CPC jobs", () => {
  const rows = Array.from({ length: 50 }, (_, i) => trialJob("id" + i, i < 26 ? "Junior Accounts Assistant" : "Payroll Administrator"));
  const newIds = new Set(rows.map(row => row.job_id));
  rows.push(trialJob("old"), { ...trialJob("noncpc"), source: "NHS Jobs" }, { ...trialJob("wrongurl"), apply_url: "https://example.com/apply" }, trialJob("notfinance", "Office Administrator"));
  for (const id of ["noncpc", "wrongurl", "notfinance"]) newIds.add(id);
  const first = selectFinanceTrial(rows, newIds, trialDate);
  assert.equal(first.pairs.length, 20);
  assert.deepEqual(first, selectFinanceTrial([...rows].reverse(), newIds, trialDate));
  const ids = first.pairs.flatMap(pair => [pair.featured.job_id, pair.control.job_id]);
  assert.equal(new Set(ids).size, 40);
  assert.ok(ids.every(id => /^id\d+$/.test(id)));
  for (const pair of first.pairs) assert.equal(pair.featured.region, pair.control.region);
  assert.equal(selectFinanceTrial(rows.slice(0, 3), newIds, trialDate).pairs.length, 1);
  assert.equal(selectFinanceTrial(rows, newIds, "2027-01-04").status, "inactive");
});

test("only genuine first-published rows for the exact day enter the trial; invalid or missing ledger is isolated", () => {
  const csv = 'first_seen_date,tracking_kind,source,job_id,title\r\n' +
    '2026-12-28,newly_published,JobG8,123,"Accounts Assistant, part time"\r\n' +
    '2026-12-28,baseline_existing,JobG8,456,Accounts Assistant\r\n' +
    '2026-12-27,newly_published,JobG8,789,Accounts Assistant\r\n' +
    '2026-12-28,newly_published,WhatJobs,999,Accounts Assistant\r\n';
  assert.deepEqual([...readNewJobIds(csv, trialDate)], ["123"]);
  assert.throws(() => readNewJobIds("invalid", trialDate));
  const root = mkdtempSync(join(tmpdir(), "ontap-trial-"));
  try {
    assert.deepEqual(buildFinanceTrial([trialJob("123")], trialDate, root), { date: trialDate, status: "unavailable", pairs: [] });
  } finally { rmSync(root, { recursive: true, force: true }); }
});

test("pre-publication cohort uses prior history, not today's downstream report", () => {
  const ledger = "first_seen_date,tracking_kind,source,job_id\n2026-12-27,newly_published,JobG8,old\n2026-12-28,newly_published,JobG8,today\n";
  assert.deepEqual([...deriveNewJobIds(ledger, trialDate, [trialJob("old"), trialJob("today"), trialJob("new")])], ["today", "new"]);
});

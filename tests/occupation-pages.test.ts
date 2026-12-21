import assert from "node:assert/strict";
import test from "node:test";
import { getOccupationPage, occupationPages, selectOccupationJobs } from "../lib/occupation-pages";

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

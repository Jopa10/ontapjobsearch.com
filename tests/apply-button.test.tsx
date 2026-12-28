import assert from 'node:assert/strict';
import test from 'node:test';
import { readFileSync } from 'node:fs';
import { renderToStaticMarkup } from 'react-dom/server';
import ApplyButton from '../components/ApplyButton';

test('apply control exposes a normal crawlable destination', () => {
  const markup = renderToStaticMarkup(
    <ApplyButton
      apply_url="https://example.com/apply/job-1"
      job_id="job-1"
      title="Administrator"
      employer="Example Employer"
      location="Leeds"
      region="Yorkshire - West"
      source="JobG8"
      slice_path="/job-search/west-yorkshire/service-administrator-jobs"
    />
  );

  assert.match(markup, /^<a /);
  assert.match(markup, /href="https:\/\/example\.com\/apply\/job-1"/);
  assert.match(markup, /target="_blank"/);
  assert.match(markup, /rel="noopener noreferrer"/);
  assert.match(markup, />Apply Now<\/a>$/);
});


test('alert signup stays closed on initial render, with required unchecked consent when opened', () => {
  const original = process.env.NEXT_PUBLIC_CPC_JOB_ALERTS_ENABLED;
  process.env.NEXT_PUBLIC_CPC_JOB_ALERTS_ENABLED = 'true';
  try {
    const markup = renderToStaticMarkup(
      <ApplyButton
        apply_url="https://www.jobg8.com/traffic.aspx?id=job-1"
        job_id="job-1"
        title="Administrator"
        employer="Example Employer"
        location="Leeds"
        region="Yorkshire - West"
        source="JobG8"
        slice_path="/job-search/west-yorkshire/service-administrator-jobs"
      />
    );
    assert.match(markup, /^<a /);
    assert.doesNotMatch(markup, /role="dialog"/);
    // The dialog is deliberately rendered only after a browser click; static
    // server rendering cannot exercise that interaction.
    const source = readFileSync(new URL('../components/ApplyButton.tsx', import.meta.url), 'utf8');
    assert.match(source, /const \[consent, setConsent\] = useState\(false\)/);
    assert.match(source, /type="checkbox" required checked=\{consent\}/);
    assert.match(source, /<span>\{JOB_ALERT_CONSENT_TEXT\}<\/span>/);
    assert.match(source, /disabled=\{state === "saving" \|\| !consent\}/);
  } finally {
    if (original === undefined) delete process.env.NEXT_PUBLIC_CPC_JOB_ALERTS_ENABLED;
    else process.env.NEXT_PUBLIC_CPC_JOB_ALERTS_ENABLED = original;
  }
});

import { handleWhatJobsApply, publicApplyUrl } from '../lib/whatjobs-apply';

const whatJobsId = 'whatjobs-' + 'a'.repeat(64);
const commercial = 'https://uk.whatjobs.com/fixture-only?test=not-a-real-click';
const fixture = { job_id: whatJobsId, source: 'WhatJobs', apply_url: commercial };
const lookup = (id: string) => id === whatJobsId ? fixture : undefined;

test('WhatJobs renders one native submit, with no commercial URL in the public props or markup', () => {
  const safe = publicApplyUrl('WhatJobs', commercial);
  assert.equal(safe, '');
  assert.equal(publicApplyUrl('JobG8', 'https://example.com/apply'), 'https://example.com/apply');
  const markup = renderToStaticMarkup(<ApplyButton apply_url={safe} job_id={whatJobsId}
    title="Administrator" employer="Example" location="Leeds" region="Yorkshire - West" source="WhatJobs" />);
  assert.match(markup, /<form[^>]+action="\/api\/whatjobs\/apply"/);
  assert.match(markup, /method="post"/i);
  assert.match(markup, /target="_blank"/);
  assert.match(markup, /<button[^>]+type="submit"/);
  assert.match(markup, /Apply Now/);
  assert.ok(markup.includes(whatJobsId));
  assert.doesNotMatch(markup, /whatjobs\.com|href=|role="dialog"/i);
  for (const file of ['../app/jobs/[id]/page.tsx', '../components/DetailedJobList.tsx']) {
    const source = readFileSync(new URL(file, import.meta.url), 'utf8');
    assert.doesNotMatch(source, /apply_url=\{job\.apply_url\}/);
    assert.match(source, /apply_url=\{publicApplyUrl\(job\.source, job\.apply_url\)\}/);
  }
});

function submit(id = whatJobsId, headers: Record<string, string> = {}) {
  return new Request('https://www.ontapjobsearch.com/api/whatjobs/apply', {
    method: 'POST', body: new URLSearchParams({ job_id: id }),
    headers: { 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'navigate', ...headers },
  });
}

test('WhatJobs submits directly to the unchanged provider URL via 303, without contacting supplier in the test', async () => {
  let released = '';
  const result = await handleWhatJobsApply(submit(), lookup, id => { released = id; });
  assert.equal(result.status, 303);
  assert.equal(result.headers.get('location'), commercial);
  assert.match(result.headers.get('cache-control') || '', /no-store/);
  assert.equal(released, whatJobsId);
  const privacyBrowser = new Request('https://www.ontapjobsearch.com/api/whatjobs/apply', {
    method: 'POST', body: new URLSearchParams({ job_id: whatJobsId }),
  });
  assert.equal((await handleWhatJobsApply(privacyBrowser, lookup)).status, 303);
});

test('WhatJobs rejects passive GET, cross-site submissions, missing IDs and non-provider redirects', async () => {
  const get = new Request('https://www.ontapjobsearch.com/api/whatjobs/apply?job_id=' + whatJobsId);
  const cases = [
    await handleWhatJobsApply(get, lookup),
    await handleWhatJobsApply(submit(whatJobsId, { 'sec-fetch-site': 'cross-site' }), lookup),
    await handleWhatJobsApply(submit(whatJobsId, { 'sec-fetch-mode': 'cors' }), lookup),
    await handleWhatJobsApply(submit('whatjobs-' + 'b'.repeat(64)), lookup),
    await handleWhatJobsApply(submit(), () => ({ ...fixture, source: 'JobG8' })),
    await handleWhatJobsApply(submit(), () => ({ ...fixture, apply_url: 'https://whatjobs.com.evil.example/' })),
    await handleWhatJobsApply(submit(), () => ({ ...fixture, apply_url: 'https://someone@uk.whatjobs.com/' })),
  ];
  assert.deepEqual(cases.map(r => r.status), [405, 403, 403, 404, 404, 502, 502]);
  for (const response of cases) assert.equal(response.headers.get('location'), null);
});

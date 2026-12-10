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

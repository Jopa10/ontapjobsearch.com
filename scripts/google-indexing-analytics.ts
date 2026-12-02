import fs from 'node:fs';
import { Pool } from 'pg';

async function main() {
  const journal = process.env.GOOGLE_INDEXING_ANALYTICS_PATH;
  if (!journal || !fs.existsSync(journal)) {
    throw new Error('Expected indexing journal is missing');
  }
  const url = process.env.ONTAP_NEON_PROD_DAILY_WRITE_URL;
  if (!url) throw new Error('Production Neon writer is unavailable');
  const records = new Map<string, Record<string, any>>();
  for (const line of fs.readFileSync(journal, 'utf8').split('\n').filter(Boolean)) {
    const row = JSON.parse(line);
    if (!row.pacificDate || !row.url || !row.type || !row.attemptedAt) throw new Error('Invalid indexing analytics row');
    records.set(JSON.stringify([row.pacificDate, row.url, row.type, row.attemptedAt]), row);
  }
  const pool = new Pool({ connectionString: url, max: 1, connectionTimeoutMillis: 10000, statement_timeout: 30000 });
  try {
    await pool.query(`CREATE TABLE IF NOT EXISTS ontap_shadow.google_indexing_submissions (
      pacific_date date NOT NULL, page_url text NOT NULL, notification_type text NOT NULL,
      attempted_at timestamptz NOT NULL, job_id text NOT NULL, title text, family text, region text,
      supplier text, source_group text NOT NULL, employment_type text, work_pattern text, part_time boolean,
      part_time_priority boolean, posted_date text, first_seen_date text, lane text NOT NULL,
      outcome text NOT NULL, http_status integer, workflow_run_id text,
      PRIMARY KEY (pacific_date, page_url, notification_type, attempted_at)
    )`);
    await pool.query(`CREATE INDEX IF NOT EXISTS google_indexing_submissions_page_date_idx
      ON ontap_shadow.google_indexing_submissions (page_url, pacific_date)`);
    const rows = [...records.values()].map(r => ({
      pacific_date: r.pacificDate, page_url: r.url, notification_type: r.type, attempted_at: r.attemptedAt,
      job_id: r.jobId, title: r.title, family: r.family, region: r.region, supplier: r.supplier,
      source_group: r.source, employment_type: r.employmentType, work_pattern: r.workPattern,
      part_time: r.partTime, part_time_priority: r.partTimeJobG8Priority, posted_date: r.postedDate,
      first_seen_date: r.firstSeenDate, lane: r.lane, outcome: r.status,
      http_status: r.httpStatus ?? null, workflow_run_id: r.runId
    }));
    const result = await pool.query(`INSERT INTO ontap_shadow.google_indexing_submissions
      SELECT * FROM jsonb_populate_recordset(NULL::ontap_shadow.google_indexing_submissions, $1::jsonb)
      ON CONFLICT (pacific_date, page_url, notification_type, attempted_at) DO UPDATE SET
      outcome = EXCLUDED.outcome, http_status = EXCLUDED.http_status
      WHERE google_indexing_submissions.outcome = 'started' OR EXCLUDED.outcome <> 'started'`, [JSON.stringify(rows)]);
    const verified = await pool.query(`SELECT count(*)::int AS matched
      FROM ontap_shadow.google_indexing_submissions t
      JOIN jsonb_populate_recordset(NULL::ontap_shadow.google_indexing_submissions, $1::jsonb) r
      USING (pacific_date, page_url, notification_type, attempted_at)
      WHERE t.outcome = r.outcome OR r.outcome = 'started'`, [JSON.stringify(rows)]);
    if (verified.rows[0]?.matched !== rows.length) throw new Error('Neon analytics readback mismatch');
    console.log('Verified Neon analytics readback: ' + verified.rows[0].matched + ' attempts.');
    console.log('Neon indexing analytics: ' + rows.length + ' unique attempts; ' + result.rowCount + ' rows written or updated.');
    const summary = new Map<string, number>();
    for (const row of rows) {
      const key = [row.notification_type, row.family || 'Unknown', row.title || 'Unknown', row.outcome].join(' | ');
      summary.set(key, (summary.get(key) || 0) + 1);
    }
    for (const [key, count] of summary) console.log(count + ' | ' + key);
  } finally { await pool.end(); }
}
main().catch((error: unknown) => {
  // Never print a connection string, SQL parameter, or arbitrary driver detail.
  const code = typeof error === 'object' && error !== null && 'code' in error
    ? String(error.code) : '';
  const safeCode = /^[A-Z0-9_]{2,20}$/.test(code) ? code : 'unavailable';
  const known = ['Expected indexing journal is missing', 'Production Neon writer is unavailable', 'Invalid indexing analytics row', 'Neon analytics readback mismatch'];
  const reason = error instanceof Error && known.includes(error.message) ? error.message : 'Database, journal parsing or archive error';
  console.error('Production Neon indexing analytics write failed: ' + reason + ' (code: ' + safeCode + '). Replay the saved journal artifact.');
  process.exitCode = 1;
});

-- Run as the Production database owner, not the restricted daily writer.
BEGIN;
CREATE TABLE IF NOT EXISTS ontap_shadow.google_indexing_submissions (
  pacific_date date NOT NULL, page_url text NOT NULL, notification_type text NOT NULL,
  attempted_at timestamptz NOT NULL, job_id text NOT NULL, title text, family text, region text,
  supplier text, source_group text NOT NULL, employment_type text, work_pattern text, part_time boolean,
  part_time_priority boolean, posted_date text, first_seen_date text, lane text NOT NULL,
  outcome text NOT NULL, http_status integer, workflow_run_id text,
  PRIMARY KEY (pacific_date, page_url, notification_type, attempted_at)
);
CREATE INDEX IF NOT EXISTS google_indexing_submissions_page_date_idx
  ON ontap_shadow.google_indexing_submissions (page_url, pacific_date);
GRANT SELECT, INSERT, UPDATE ON TABLE ontap_shadow.google_indexing_submissions TO ontap_prod_daily_writer;
COMMIT;

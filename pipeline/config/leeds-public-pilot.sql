-- Leeds public pilot; review and test on an isolated database before applying to production.
BEGIN;
CREATE TABLE IF NOT EXISTS ontap_shadow.leeds_pilot_pending_signup (
  token_hash text PRIMARY KEY CHECK (length(token_hash)=64),
  email_hash text NOT NULL CHECK (length(email_hash)=64),
  client_hash text NOT NULL CHECK (length(client_hash)=64),
  payload jsonb NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  claimed_at timestamptz
);
CREATE INDEX IF NOT EXISTS leeds_pending_email_created ON ontap_shadow.leeds_pilot_pending_signup(email_hash,created_at);
CREATE INDEX IF NOT EXISTS leeds_pending_client_created ON ontap_shadow.leeds_pilot_pending_signup(client_hash,created_at);
CREATE TABLE IF NOT EXISTS ontap_shadow.leeds_pilot_windows (
  report_date date PRIMARY KEY,
  inventory_sha text NOT NULL CHECK (inventory_sha ~ '^[0-9a-f]{40}$'),
  opened_at timestamptz NOT NULL DEFAULT now(),
  closed_at timestamptz,
  status text NOT NULL DEFAULT 'open' CHECK (status IN ('open','closed'))
);
CREATE TABLE IF NOT EXISTS ontap_shadow.leeds_pilot_manual_selections (
  report_date date NOT NULL REFERENCES ontap_shadow.leeds_pilot_windows(report_date),
  user_email_id uuid NOT NULL REFERENCES ontap_shadow.user_emails(id),
  public_job_id text NOT NULL REFERENCES ontap_shadow.jobs(public_id),
  PRIMARY KEY(report_date,user_email_id,public_job_id)
);
REVOKE ALL ON ontap_shadow.leeds_pilot_pending_signup,ontap_shadow.leeds_pilot_windows,ontap_shadow.leeds_pilot_manual_selections FROM PUBLIC;
GRANT SELECT,INSERT,UPDATE,DELETE ON ontap_shadow.leeds_pilot_pending_signup TO ontap_prod_email_web;
GRANT SELECT ON ontap_shadow.leeds_pilot_windows TO ontap_prod_email_web;
GRANT SELECT,INSERT,DELETE ON ontap_shadow.leeds_pilot_manual_selections TO ontap_prod_email_web;
GRANT SELECT,INSERT,UPDATE ON ontap_shadow.leeds_pilot_windows TO ontap_prod_email_sender;
GRANT SELECT ON ontap_shadow.leeds_pilot_manual_selections TO ontap_prod_email_sender;
COMMIT;

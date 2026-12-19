\set ON_ERROR_STOP on
CREATE ROLE ontap_prod_email_web NOLOGIN;
CREATE ROLE ontap_prod_email_sender NOLOGIN;
CREATE SCHEMA ontap_shadow;
GRANT USAGE ON SCHEMA ontap_shadow TO ontap_prod_email_web,ontap_prod_email_sender;
CREATE TABLE ontap_shadow.user_emails(id uuid PRIMARY KEY);
CREATE TABLE ontap_shadow.jobs(id uuid PRIMARY KEY,public_id text UNIQUE NOT NULL);
INSERT INTO ontap_shadow.user_emails VALUES ('00000000-0000-4000-8000-000000000001'),('00000000-0000-4000-8000-000000000002');
INSERT INTO ontap_shadow.jobs VALUES ('00000000-0000-4000-8000-000000000003','job-a'),('00000000-0000-4000-8000-000000000004','job-b');
\ir ../config/leeds-public-pilot.sql

SET ROLE ontap_prod_email_web;
INSERT INTO ontap_shadow.leeds_pilot_pending_signup(token_hash,email_hash,client_hash,payload,expires_at)
VALUES (repeat('a',64),repeat('b',64),repeat('c',64),'{"email":"first@example.test"}',now()+interval '2 hours'),
       (repeat('d',64),repeat('b',64),repeat('c',64),'{"email":"expired@example.test"}',now()-interval '1 minute');
PREPARE claim(text) AS
WITH candidate AS MATERIALIZED (
 SELECT token_hash,payload FROM ontap_shadow.leeds_pilot_pending_signup
 WHERE token_hash=$1 AND claimed_at IS NULL AND expires_at>now() FOR UPDATE
), claimed AS (
 UPDATE ontap_shadow.leeds_pilot_pending_signup p SET claimed_at=now(),payload='{}'::jsonb
 FROM candidate c WHERE p.token_hash=c.token_hash RETURNING p.token_hash
)
SELECT c.payload FROM candidate c JOIN claimed ON claimed.token_hash=c.token_hash;

-- Assert the same query used by claimLeedsSignup: first claim returns original payload and clears it.
DO $$
DECLARE result jsonb; second_result jsonb; expired_result jsonb;
BEGIN
 EXECUTE 'EXECUTE claim('''||repeat('a',64)||''')' INTO result;
 IF result IS DISTINCT FROM '{"email":"first@example.test"}'::jsonb THEN RAISE EXCEPTION 'first claim lost payload'; END IF;
 EXECUTE 'EXECUTE claim('''||repeat('a',64)||''')' INTO second_result;
 IF second_result IS NOT NULL THEN RAISE EXCEPTION 'token reused'; END IF;
 EXECUTE 'EXECUTE claim('''||repeat('d',64)||''')' INTO expired_result;
 IF expired_result IS NOT NULL THEN RAISE EXCEPTION 'expired token accepted'; END IF;
 IF EXISTS(SELECT 1 FROM ontap_shadow.leeds_pilot_pending_signup WHERE token_hash=repeat('a',64) AND (payload<>'{}'::jsonb OR claimed_at IS NULL)) THEN RAISE EXCEPTION 'consumed payload retained'; END IF;
END $$;
RESET ROLE;

SET ROLE ontap_prod_email_sender;
INSERT INTO ontap_shadow.leeds_pilot_windows(report_date,inventory_sha,opened_at) VALUES ('2026-12-14',repeat('e',40),now()-interval '61 minutes');
RESET ROLE;
SET ROLE ontap_prod_email_web;
INSERT INTO ontap_shadow.leeds_pilot_manual_selections VALUES
 ('2026-12-14','00000000-0000-4000-8000-000000000001','job-a'),
 ('2026-12-14','00000000-0000-4000-8000-000000000002','job-b');
DELETE FROM ontap_shadow.leeds_pilot_manual_selections WHERE report_date='2026-12-14' AND user_email_id='00000000-0000-4000-8000-000000000001';
DO $$
BEGIN
 IF (SELECT count(*) FROM ontap_shadow.leeds_pilot_manual_selections)<>1 OR NOT EXISTS(SELECT 1 FROM ontap_shadow.leeds_pilot_manual_selections WHERE user_email_id='00000000-0000-4000-8000-000000000002' AND public_job_id='job-b') THEN RAISE EXCEPTION 'recipient selections crossed'; END IF;
 IF has_table_privilege(current_user,'ontap_shadow.leeds_pilot_windows','UPDATE') THEN RAISE EXCEPTION 'web may close sender windows'; END IF;
END $$;
RESET ROLE;
SET ROLE ontap_prod_email_sender;
UPDATE ontap_shadow.leeds_pilot_windows SET status='closed',closed_at=now() WHERE report_date='2026-12-14' AND opened_at+interval '1 hour'<=now();
DO $$
BEGIN
 IF (SELECT status FROM ontap_shadow.leeds_pilot_windows WHERE report_date='2026-12-14')<>'closed' THEN RAISE EXCEPTION 'window not closed'; END IF;
 IF has_table_privilege(current_user,'ontap_shadow.leeds_pilot_manual_selections','INSERT') THEN RAISE EXCEPTION 'sender may edit manual choices'; END IF;
 IF has_table_privilege(current_user,'ontap_shadow.leeds_pilot_pending_signup','SELECT') THEN RAISE EXCEPTION 'sender may read unconfirmed signup'; END IF;
END $$;
RESET ROLE;

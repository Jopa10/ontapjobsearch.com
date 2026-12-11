BEGIN;
ALTER TABLE ontap_shadow.private_email_send_windows ADD COLUMN IF NOT EXISTS inventory_sha text, ADD COLUMN IF NOT EXISTS automatic_ids jsonb;
CREATE OR REPLACE FUNCTION ontap_shadow.private_alert_dashboard(p_sha text, p_ids text[] DEFAULT NULL)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog AS $$
DECLARE
  d date := (now() AT TIME ZONE 'UTC')::date;
  w ontap_shadow.private_email_send_windows%ROWTYPE;
  uid uuid;
  prefs jsonb;
  selected jsonb;
  editable boolean;
BEGIN
  IF p_sha IS NULL OR p_sha !~ '^[0-9a-f]{40}$' THEN RAISE EXCEPTION 'Invalid deployment'; END IF;
  SELECT * INTO w FROM ontap_shadow.private_email_send_windows WHERE report_date=d FOR UPDATE;
  SELECT e.id INTO uid FROM ontap_shadow.user_emails e JOIN ontap_shadow.subscribers s ON s.user_email_id=e.id AND s.user_id=e.user_id
   WHERE e.email_key='jpbt801@gmail.com' AND e.alert_status='active' AND s.status='active'
   AND (SELECT action FROM ontap_shadow.consent_history WHERE user_email_id=e.id AND purpose='cpc_job_alerts' ORDER BY occurred_at DESC,id DESC LIMIT 1)='granted';
  SELECT coalesce(jsonb_agg(p.criteria || jsonb_build_object('signupDate',p.created_at,'signupEmployer',j.employer,'signupJobPublicId',p.signup_job_public_id) ORDER BY p.created_at,p.id),'[]'::jsonb) INTO prefs
   FROM ontap_shadow.subscriber_preferences p JOIN ontap_shadow.subscribers s ON s.id=p.subscriber_id LEFT JOIN ontap_shadow.jobs j ON j.id=p.signup_job_id WHERE s.user_email_id=uid AND p.active;
  editable := coalesce(w.status='open' AND w.inventory_sha=p_sha AND w.opened_at+interval '1 hour'>clock_timestamp() AND uid IS NOT NULL AND jsonb_array_length(prefs)>0,false);
  IF p_ids IS NOT NULL THEN
    IF NOT editable THEN RAISE EXCEPTION 'Selection window is not editable'; END IF;
    IF cardinality(p_ids)>20 OR EXISTS (SELECT 1 FROM unnest(p_ids) x WHERE x IS NULL OR x !~ '^[A-Za-z0-9_-]{1,100}$') THEN RAISE EXCEPTION 'Invalid selections'; END IF;
    IF EXISTS (SELECT 1 FROM unnest(p_ids) x WHERE NOT EXISTS (SELECT 1 FROM ontap_shadow.jobs j WHERE j.public_id=x AND j.publication_status='published')) THEN RAISE EXCEPTION 'Job is not published'; END IF;
    DELETE FROM ontap_shadow.private_email_manual_selections WHERE report_date=d AND user_email_id=uid AND NOT(public_job_id=ANY(p_ids));
    INSERT INTO ontap_shadow.private_email_manual_selections(report_date,user_email_id,public_job_id)
      SELECT d,uid,x FROM unnest(p_ids) x ON CONFLICT DO NOTHING;
  END IF;
  SELECT coalesce(jsonb_agg(public_job_id ORDER BY selected_at,public_job_id),'[]'::jsonb) INTO selected FROM ontap_shadow.private_email_manual_selections WHERE report_date=d AND user_email_id=uid;
  RETURN jsonb_build_object('date',d,'status',coalesce(w.status,'not_started'),'closesAt',w.opened_at+interval '1 hour','editable',editable,'active',uid IS NOT NULL,'preferences',prefs,'automatic',CASE WHEN w.inventory_sha=p_sha THEN w.automatic_ids ELSE NULL END,'manual',selected);
END $$;
REVOKE ALL ON FUNCTION ontap_shadow.private_alert_dashboard(text,text[]) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION ontap_shadow.private_alert_dashboard(text,text[]) TO ontap_prod_email_web;
COMMIT;

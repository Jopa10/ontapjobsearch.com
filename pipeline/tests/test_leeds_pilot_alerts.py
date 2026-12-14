import unittest
from unittest.mock import patch
from scripts.send_leeds_pilot_alerts import recipient_matches, daily_key, deliver

class LeedsPilotTests(unittest.TestCase):
    def setUp(self):
        self.base = {"source":"JobG8","apply_url":"https://www.jobg8.com/Traffic.aspx?token=abc","location":"Leeds","region":"Yorkshire - West","salary_text":"£25,000 per year"}
        self.jobs = [
            {**self.base,"job_id":"reception","title":"Receptionist"},
            {**self.base,"job_id":"accounts","title":"Accounts Assistant"},
            {**self.base,"job_id":"outside","title":"Receptionist","location":"Bradford"},
            {**self.base,"job_id":"noncpc","title":"Receptionist","source":"NHS"},
        ]
        self.a = {"email":"a@example.test","userEmailId":"a","preferences":[{"role":"Receptionist","location":"Leeds","salary":"","preferenceId":"p1"}]}
        self.b = {"email":"b@example.test","userEmailId":"b","preferences":[{"role":"Accounts Assistant","location":"Leeds","salary":"","preferenceId":"p2"}]}

    def test_independent_preferences_and_geography(self):
        self.assertEqual([(j["job_id"],p) for j,p in recipient_matches(self.a,self.jobs)],[("reception","p1")])
        self.assertEqual([(j["job_id"],p) for j,p in recipient_matches(self.b,self.jobs)],[("accounts","p2")])
        self.assertEqual(recipient_matches({**self.a,"email":"jpbt801@gmail.com"},self.jobs),[])
        self.assertEqual(recipient_matches({**self.a,"preferences":[{**self.a["preferences"][0],"region":"Yorkshire - West"}]},self.jobs),[])
        self.assertEqual(recipient_matches({**self.a,"preferences":[]},self.jobs),[])

    def test_manual_only_and_subscriber_isolation(self):
        inventory={j["job_id"]:j for j in self.jobs}
        a={**self.a,"manualIds":["accounts","outside","noncpc"]}
        b={**self.b,"manualIds":[]}
        selected=recipient_matches(a,[],inventory)
        self.assertEqual([(j["job_id"],p) for j,p in selected],[("accounts",None)])
        self.assertTrue(selected[0][0]["_alert_manual_addition"])
        self.assertEqual(recipient_matches(b,[],inventory),[])
        # Manual addition of an automatically matched vacancy takes precedence without duplication.
        both=recipient_matches({**self.a,"manualIds":["reception"]},self.jobs,inventory)
        self.assertEqual([(j["job_id"],p) for j,p in both],[("reception",None)])
        self.assertEqual(recipient_matches({**a,"preferences":[]},[],inventory),[])

    def test_daily_key_is_per_address_and_date(self):
        self.assertNotEqual(daily_key(self.a,"2026-12-14"),daily_key(self.b,"2026-12-14"))
        self.assertNotEqual(daily_key(self.a,"2026-12-14"),daily_key(self.a,"2026-12-15"))
        self.assertEqual(daily_key(self.a,"2026-12-14"),daily_key(self.a,"2026-12-14"))

    @patch("scripts.send_leeds_pilot_alerts._brevo_request")
    @patch("scripts.send_leeds_pilot_alerts.db", return_value="already-reserved")
    @patch("scripts.send_leeds_pilot_alerts.verify_live")
    @patch("scripts.send_leeds_pilot_alerts.contact_active", return_value=True)
    def test_reserved_digest_never_sent_twice(self, active, live, db, send):
        self.assertFalse(deliver(self.a,recipient_matches(self.a,self.jobs),"2026-12-14","sha","key","secret","jobs@example.test"))
        send.assert_not_called()

    @patch("scripts.send_leeds_pilot_alerts._brevo_request")
    @patch("scripts.send_leeds_pilot_alerts.db")
    @patch("scripts.send_leeds_pilot_alerts.verify_live")
    @patch("scripts.send_leeds_pilot_alerts.contact_active", side_effect=[True,False])
    def test_suppression_rechecked_after_reserve(self, active, live, db, send):
        db.side_effect=["reserved","recorded"]
        self.assertFalse(deliver(self.a,recipient_matches(self.a,self.jobs),"2026-12-14","sha","key","secret","jobs@example.test"))
        self.assertEqual(db.call_args_list[-1].args[0],"failed")
        send.assert_not_called()

    @patch("scripts.send_leeds_pilot_alerts._brevo_request", return_value={"messageId":"provider-id"})
    @patch("scripts.send_leeds_pilot_alerts.db", side_effect=["reserved","recorded"])
    @patch("scripts.send_leeds_pilot_alerts.verify_live")
    @patch("scripts.send_leeds_pilot_alerts.contact_active", return_value=True)
    def test_each_digest_contains_only_its_own_jobs(self, active, live, db, send):
        self.assertTrue(deliver(self.a,recipient_matches(self.a,self.jobs),"2026-12-14","sha","key","secret","jobs@example.test"))
        payload=send.call_args.args[3]
        self.assertEqual(payload["to"],[{"email":"a@example.test"}])
        self.assertIn("Receptionist",payload["htmlContent"])
        self.assertNotIn("Accounts Assistant",payload["htmlContent"])
        self.assertIn("Unsubscribe",payload["htmlContent"])
        self.assertEqual(db.call_args_list[-1].args[0],"sent")

if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Leeds-only pilot. Separate from legacy and private senders; Neon owns consent."""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.send_cpc_job_alerts import (
    BrevoNotFound, DeliveryError, MAX_JOBS_PER_EMAIL, _brevo_request, _email_html,
    _unsubscribe_token, is_cpc_job, matching_jobs, new_cpc_jobs, all_published_cpc_jobs,
)

ORIGIN = "https://www.ontapjobsearch.com"
PRIVATE_EMAIL = "jpbt801@gmail.com"


def leeds_job(job):
    return (str(job.get("location") or "").strip().casefold() == "leeds"
            and is_cpc_job(str(job.get("source") or ""), str(job.get("apply_url") or "")))


def recipient_matches(recipient, jobs, published=None):
    if str(recipient.get("email") or "").casefold() == PRIVATE_EMAIL:
        return []
    preferences = recipient.get("preferences")
    if not isinstance(preferences, list) or not 1 <= len(preferences) <= 10:
        return []
    eligible = [p for p in preferences if isinstance(p, dict)
                and isinstance(p.get("role"), str) and p["role"].strip()
                and isinstance(p.get("salary"), str)
                and str(p.get("location") or "").strip().casefold() == "leeds"
                and not p.get("region") and p.get("preferenceId")]
    matches = {}
    if not eligible:
        return []
    for job_id in recipient.get('manualIds', []):
        job = (published or {}).get(job_id)
        if job and leeds_job(job):
            matches[job_id] = ({**job, '_alert_manual_addition': True}, None)
    for p in eligible:
        attributes = {"ALERT_ROLE": p["role"], "ALERT_LOCATION": "Leeds", "ALERT_SALARY": p["salary"]}
        for job in matching_jobs(attributes, [j for j in jobs if leeds_job(j)]):
            matches.setdefault(str(job["job_id"]), (job, p["preferenceId"]))
    return list(matches.values())[:MAX_JOBS_PER_EMAIL]


def daily_key(recipient, date):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "ontap-leeds-public:" + recipient["userEmailId"] + ":" + date))


def db(action, **payload):
    result = subprocess.run(
        ["node", str(Path(__file__).with_name("leeds_pilot_neon.mjs"))],
        input=json.dumps({"action": action, **payload}), text=True, capture_output=True,
    )
    if result.returncode:
        raise DeliveryError("Neon pilot operation failed; delivery withheld.")
    return result.stdout.strip()


def verify_live(sha):
    request = urllib.request.Request(ORIGIN + "/api/deployment-version?leeds-pilot=" + os.environ["GITHUB_RUN_ID"],
                                     headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=20) as response:
        if json.load(response).get("version") != sha:
            raise DeliveryError("Production changed; delivery withheld.")


def contact_active(email, api_key):
    try:
        c = _brevo_request("GET", "/contacts/" + urllib.parse.quote(email, safe=""), api_key)
    except BrevoNotFound:
        return False
    return (str(c.get("email") or "").casefold() == email.casefold()
            and not c.get("emailBlacklisted") and 3 in c.get("listIds", [])
            and 3 not in c.get("listUnsubscribed", []))


def deliver(recipient, matches, date, sha, api_key, secret, sender):
    email = recipient["email"]
    if not matches or not contact_active(email, api_key):
        return False
    verify_live(sha)
    key = daily_key(recipient, date)
    recommendations = [{"publicId": str(job["job_id"]), "preferenceId": p, "manual": p is None} for job, p in matches]
    if db("reserve", recipient=recipient, key=key, matches=recommendations, date=date, sha=sha) != "reserved":
        return False
    try:
        verify_live(sha)
        if not contact_active(email, api_key):
            db("failed", recipient=recipient, key=key)
            return False
        # Signed link follows the existing recommendation event protocol.
        jobs = []
        for job, _ in matches:
            payload = base64.urlsafe_b64encode(json.dumps(
                {"v": 1, "send": key, "job": str(job["job_id"])},
                separators=(",", ":")).encode()).decode().rstrip("=")
            signature = hmac.new(secret.encode(), ("recommendation:" + payload).encode(), hashlib.sha256).hexdigest()
            url = ORIGIN + "/jobs/" + urllib.parse.quote(str(job["job_id"]), safe="") + "#ontap-rec=" + payload + "." + signature
            jobs.append({**job, "ontap_url": url})
        unsubscribe = ORIGIN + "/job-alerts/unsubscribe?token=" + _unsubscribe_token(email, secret)
        html_body, text_body = _email_html(jobs, unsubscribe)
        result = _brevo_request("POST", "/smtp/email", api_key, {
            "headers": {"idempotencyKey": key},
            "sender": {"name": "Ontap Jobs", "email": sender}, "to": [{"email": email}],
            "subject": f"{len(jobs)} job{'s' if len(jobs) != 1 else ''} matching your alert",
            "htmlContent": html_body, "textContent": text_body,
        })
        message_id = result.get("messageId")
        if not isinstance(message_id, str) or not message_id.strip():
            raise DeliveryError("Unconfirmed provider response.")
    except Exception:
        db("uncertain", recipient=recipient, key=key)
        raise
    db("sent", recipient=recipient, key=key, messageId=message_id)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True)
    parser.add_argument("--app-dir", type=Path, required=True)
    parser.add_argument("--reports-dir", type=Path, required=True)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--deliver", action="store_true")
    args = parser.parse_args()
    env = os.environ
    if (env.get("GITHUB_REF") != "refs/heads/main"
            or env.get("GITHUB_WORKFLOW") != "Send Leeds public pilot alerts"
            or env.get("CPC_JOB_ALERTS_LEEDS_PILOT_ENABLED") != "true"
            or env.get("CPC_JOB_ALERTS_LEEDS_SENDER_READY") != "true"
            or env.get("CPC_JOB_ALERTS_LIVE_ENABLED") == "true"
            or env.get("BREVO_JOB_ALERTS_LIST_ID") != "3"):
        raise DeliveryError("Public pilot disabled or wrong environment.")
    from scripts.jobg8_daily_cycle import load_state, london_now, valid_morning_marker
    if args.date != london_now().date().isoformat() or not valid_morning_marker(
            load_state(args.reports_dir / "jobg8-daily-cycle-state.json"), args.date):
        raise DeliveryError("Valid morning feed receipt required.")
    verify_live(args.sha)
    jobs = new_cpc_jobs(args.reports_dir / f"newly-published-jobs-{args.date}.csv", args.app_dir, args.date)
    if args.deliver:
        window = json.loads(db("window", date=args.date, sha=args.sha))
        if window["status"] == "open":
            deadline = datetime.fromisoformat(window["deadline"].replace("Z", "+00:00"))
            print("Leeds manual selection window closes at " + deadline.isoformat(), flush=True)
            if window.get("newWindow"):
                roster_at_open = json.loads(db("read"))
                if roster_at_open:
                    try:
                        count = sum(len(recipient_matches(r, jobs)) for r in roster_at_open)
                        local = deadline.astimezone(ZoneInfo("Europe/London"))
                        _brevo_request("POST", "/smtp/email", env["BREVO_API_KEY"], {
                            "headers": {"idempotencyKey": str(uuid.uuid5(uuid.NAMESPACE_URL, "ontap-leeds-operator:" + args.date))},
                            "sender": {"name": "Ontap Jobs", "email": env["BREVO_SENDER_EMAIL"]},
                            "to": [{"email": "john@ontapcreative.co.uk"}],
                            "subject": "Ontap – Leeds public selection window open",
                            "textContent": f"Confirmed subscribers: {len(roster_at_open)}. Automatic recommendations: {count}. Deadline: {local:%H:%M %Z}. Open https://www.ontapjobsearch.com/leeds-alert-dashboard and save any manual selections before the deadline.",
                        })
                    except Exception:
                        print("Warning: Leeds operator notification unconfirmed; delivery window remains active.", flush=True)
            time.sleep(max(0, (deadline - datetime.now(timezone.utc)).total_seconds()) + 1)
        verify_live(args.sha)
        db("close", date=args.date, sha=args.sha)
    roster = json.loads(db("read", date=args.date, sha=args.sha))
    published = all_published_cpc_jobs(args.app_dir)
    sent = errors = eligible = 0
    for recipient in roster:
        try:
            matches = recipient_matches(recipient, jobs, published)
            eligible += bool(matches)
            if matches and args.deliver:
                sent += deliver(recipient, matches, args.date, args.sha,
                                env["BREVO_API_KEY"], env["JOB_ALERTS_UNSUBSCRIBE_SECRET"], env["BREVO_SENDER_EMAIL"])
        except Exception:
            errors += 1
    print(f"Leeds pilot: {len(roster)} recipients; {eligible} matched; {sent} sent; {errors} errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

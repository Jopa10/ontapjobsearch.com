"""Private operator notification, not a subscriber digest."""
import datetime as dt
import json
import os
import re
import sys
import urllib.request
import uuid
from zoneinfo import ZoneInfo

def message(date, count, deadline):
    end = dt.datetime.fromisoformat(deadline)
    if end.tzinfo is None or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) or not 0 <= count <= 20:
        raise ValueError("Invalid window details")
    local = end.astimezone(ZoneInfo("Europe/London"))
    opened = (end - dt.timedelta(hours=1)).astimezone(ZoneInfo("Europe/London"))
    return (
        "Ontap – Today's email selection window is open",
        f"Verified publication; selection window opened: {opened:%H:%M %Z}\n"
        f"Active subscribers: 1 (private trial)\nAutomatic recommendations: {count}\n"
        f"Selection deadline: {local:%H:%M %Z}\n\n"
        "Open your dashboard: https://www.ontapjobsearch.com/private-alert-dashboard\n"
        "Save any manual additions before the deadline. If you do nothing, only automatic matches are considered for delivery."
    )

def main():
    env = os.environ
    if not (env.get("GITHUB_REF") == "refs/heads/main"
            and env.get("GITHUB_WORKFLOW") == "Send private CPC job alerts after publish"
            and env.get("CPC_JOB_ALERTS_PRIVATE_PRODUCTION_ENABLED") == "true"
            and env.get("CPC_JOB_ALERTS_LIVE_ENABLED") == "false"
            and env.get("BREVO_JOB_ALERTS_LIST_ID") == "3"):
        raise RuntimeError("Private notification not authorised")
    date, count, deadline = sys.argv[1:]
    subject, body = message(date, int(count), deadline)
    key = str(uuid.uuid5(uuid.NAMESPACE_URL, "ontap-private-operator-window:" + date))
    payload = {"sender":{"name":"Ontap Jobs","email":env["BREVO_SENDER_EMAIL"]},
               "to":[{"email":"john@ontapcreative.co.uk"}],"subject":subject,"textContent":body,
               "headers":{"idempotencyKey":key}}
    req = urllib.request.Request("https://api.brevo.com/v3/smtp/email",data=json.dumps(payload).encode(),
                                 headers={"api-key":env["BREVO_API_KEY"],"content-type":"application/json"},method="POST")
    with urllib.request.urlopen(req,timeout=10) as response:
        if not json.load(response).get("messageId"):
            raise RuntimeError("Notification acceptance unconfirmed")
    print("Private operator notification accepted.")

if __name__ == "__main__":
    main()

"""Send a single owner-only PDF; the workflow reserves the date before calling."""
import argparse
import base64
from datetime import date
import json
import os
from pathlib import Path
import urllib.request
import uuid

RECIPIENT = "john@ontapcreative.co.uk"
SENDER = "jobs@ontapjobsearch.com"

def payload(pdf: Path, day: date):
    if not pdf.is_file() or pdf.stat().st_size > 2_000_000 or not pdf.read_bytes().startswith(b"%PDF-"):
        raise ValueError("Expected a small generated PDF")
    return {
        "sender": {"email": SENDER, "name": "Ontap Jobs"},
        "to": [{"email": RECIPIENT}],
        "subject": f"Ontap daily publication overview - {day:%d %B %Y}",
        "textContent": "Today's verified publication overview is attached (one landscape A4 page).",
        "attachment": [{"name": pdf.name, "content": base64.b64encode(pdf.read_bytes()).decode("ascii")}],
        "headers": {"idempotencyKey": str(uuid.uuid5(uuid.NAMESPACE_URL, f"ontap-owner-publication-dashboard:{day}:{RECIPIENT}"))},
    }

def main():
    p=argparse.ArgumentParser();p.add_argument("--pdf",type=Path,required=True);p.add_argument("--date",type=date.fromisoformat,required=True)
    p.add_argument("--dry-run",action="store_true");a=p.parse_args()
    body=payload(a.pdf,a.date)
    if a.dry_run:
        print("Owner PDF payload validated; no email sent.")
        return
    api_key=os.environ["BREVO_API_KEY"]
    if not api_key: raise ValueError("Brevo key missing")
    # One attempt only. Ambiguous network failure must not generate a second email.
    req=urllib.request.Request("https://api.brevo.com/v3/smtp/email",data=json.dumps(body).encode(),
        headers={"api-key":api_key,"Content-Type":"application/json","Accept":"application/json"},method="POST")
    with urllib.request.urlopen(req,timeout=30) as response:
        result=json.load(response)
    if not result.get("messageId"): raise RuntimeError("No Brevo acceptance receipt")
    print("Owner PDF accepted by Brevo.")
if __name__=="__main__": main()

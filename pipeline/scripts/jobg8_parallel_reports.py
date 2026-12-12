"""Same-run report handoff. Raw JobG8 files remain on private S3/local runners.

All untrusted/absent report receipts fall back to the original local reporter.
Only exact governed report files and metadata are uploaded to GitHub.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

FILES = {
    "duplicate": ("potential-jobg8-duplicates.csv",),
    "coverage": ("daily-family-coverage.csv", "daily-family-coverage-history.json"),
}
BUCKET = "ontap-jobg8-archive-179402568934-eu-west-2-an"
HEX = re.compile(r"[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, sort_keys=True) + "\n", encoding="utf-8")

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def output(name, value):
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
        f.write(f"{name}={'true' if value else 'false'}\n")

def identity():
    return os.environ["GITHUB_RUN_ID"], os.environ["GITHUB_RUN_ATTEMPT"]

def validate(receipt, date, source_sha, run_id, attempt):
    if not isinstance(receipt, dict) or set(receipt) != {"date","source_sha","run_id","attempt","archive_sha","archive_ok"}:
        raise ValueError("invalid source receipt")
    if (receipt["date"], receipt["source_sha"], receipt["run_id"], receipt["attempt"]) != (date,source_sha,run_id,attempt):
        raise ValueError("wrong source/run identity")
    if not DATE.fullmatch(date) or not COMMIT.fullmatch(source_sha) or not HEX.fullmatch(receipt["archive_sha"]) or type(receipt["archive_ok"]) is not bool:
        raise ValueError("invalid archive identity")
    return receipt

def current(receipt):
    return validate(receipt, receipt["date"], receipt["source_sha"], *identity())

def download(name, directory):
    directory.mkdir(parents=True, exist_ok=True)
    # gh run download restricts retrieval to this run and this artifact name.
    p = subprocess.run(["gh","run","download",identity()[0],"--name",name,"--dir",str(directory)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    return p.returncode == 0

def package(stage, receipt, reports, directory):
    directory.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for name in FILES[stage]:
        source = reports/name
        if not source.is_file() or not source.stat().st_size:
            raise ValueError(f"missing report {name}")
        shutil.copyfile(source,directory/name)
        hashes[name] = sha(directory/name)
    write(directory/"manifest.json", {"receipt":receipt,"stage":stage,"files":hashes})

def accept(stage, receipt, directory, destination):
    m=load(directory/"manifest.json")
    if m.get("receipt") != receipt or m.get("stage") != stage or set(m.get("files",{})) != set(FILES[stage]):
        raise ValueError("report identity or filenames mismatch")
    if {p.name for p in directory.iterdir()} != {"manifest.json",*FILES[stage]}:
        raise ValueError("unexpected artifact content")
    for name in FILES[stage]:
        p=directory/name
        if not p.is_file() or not p.stat().st_size or sha(p)!=m["files"][name]:
            raise ValueError("report content checksum mismatch")
    # Verify all files before any copy. A partial copy is also overwritten by fallback.
    for name in FILES[stage]:
        target=destination/name
        tmp=target.with_name(target.name+".parallel-tmp")
        try:
            shutil.copyfile(directory/name,tmp)
            os.replace(tmp,target)
        finally:
            tmp.unlink(missing_ok=True)

def worker_states():
    p=subprocess.run(["gh","api",f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{identity()[0]}/attempts/{identity()[1]}/jobs"],
                     capture_output=True,text=True,timeout=20)
    if p.returncode:
        return {}
    return {j["name"]:j["status"] for j in json.loads(p.stdout)["jobs"]}

def wait_source(a):
    run,attempt=identity()
    name=f"jobg8-report-source-{attempt}"
    end=time.monotonic()+a.wait_seconds
    while True:
        try:
            if download(name,a.directory):
                r=validate(load(a.directory/"receipt.json"),a.date,a.source_sha,run,attempt)
                output("ready",r["archive_ok"])
                return
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
            pass
        if time.monotonic()>=end:
            print("No validated archive receipt; main runner will use local fallback.")
            output("ready",False)
            return
        time.sleep(10)

def collect(a):
    receipt=current(load(a.receipt))
    pending=set(FILES)
    done=set()
    end=time.monotonic()+a.wait_seconds
    with tempfile.TemporaryDirectory(prefix="jobg8-report-") as temp:
        while pending:
            try:
                states=worker_states()
            except (OSError, ValueError, KeyError, subprocess.SubprocessError):
                states={}
            for stage in sorted(pending):
                directory=Path(temp)/stage
                shutil.rmtree(directory,ignore_errors=True)
                try:
                    if download(f"jobg8-report-{stage}-{identity()[1]}",directory):
                        accept(stage,receipt,directory,a.destination)
                        print(f"Accepted verified same-run {stage} report")
                        done.add(stage)
                        pending.remove(stage)
                        continue
                except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
                    print(f"{stage} artifact missing or invalid; retry or local fallback")
                if states.get(f"Independent JobG8 report ({stage})")=="completed":
                    pending.remove(stage)
            if not pending or time.monotonic()>=end:
                break
            time.sleep(15)
    for stage in FILES:
        output(stage,stage in done)
        if stage not in done:
            print(f"Using original local {stage} report fallback")

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("source")
    s.add_argument("--archive",type=Path,required=True)
    s.add_argument("--date",required=True)
    s.add_argument("--source-sha",required=True)
    s.add_argument("--archive-outcome",required=True)
    s.add_argument("--directory",type=Path,required=True)
    s=sub.add_parser("wait-source")
    s.add_argument("--date",required=True)
    s.add_argument("--source-sha",required=True)
    s.add_argument("--directory",type=Path,required=True)
    s.add_argument("--wait-seconds",type=int,required=True)
    s=sub.add_parser("restore")
    s.add_argument("--receipt",type=Path,required=True)
    s.add_argument("--archive",type=Path,required=True)
    s=sub.add_parser("package")
    s.add_argument("--stage",choices=FILES,required=True)
    s.add_argument("--receipt",type=Path,required=True)
    s.add_argument("--reports",type=Path,required=True)
    s.add_argument("--directory",type=Path,required=True)
    s=sub.add_parser("collect")
    s.add_argument("--receipt",type=Path,required=True)
    s.add_argument("--destination",type=Path,required=True)
    s.add_argument("--wait-seconds",type=int,required=True)
    a=p.parse_args()
    if a.cmd=="source":
        run,attempt=identity()
        r={"date":a.date,"source_sha":a.source_sha,"run_id":run,"attempt":attempt,
           "archive_sha":sha(a.archive),"archive_ok":a.archive_outcome=="success"}
        write(a.directory/"receipt.json",validate(r,a.date,a.source_sha,run,attempt))
    elif a.cmd=="wait-source":
        wait_source(a)
    elif a.cmd=="restore":
        r=current(load(a.receipt))
        if not r["archive_ok"]:
            raise SystemExit("Archive was not confirmed")
        key=f"jobg8/raw/{r['date']}.zip"
        subprocess.run(["aws","s3api","get-object","--bucket",BUCKET,"--key",key,str(a.archive)],
                       check=True,stdout=subprocess.DEVNULL,timeout=180)
        if sha(a.archive)!=r["archive_sha"]:
            a.archive.unlink(missing_ok=True)
            raise SystemExit("Private archive checksum mismatch; refusing replay")
    elif a.cmd=="package":
        package(a.stage,current(load(a.receipt)),a.reports,a.directory)
    else:
        collect(a)
if __name__=="__main__":
    main()

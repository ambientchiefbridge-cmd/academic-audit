"""Refresh public, content-addressed evidence for a local archive replay.

Only identical bytes count as original evidence. Mismatches stay separate.
"""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import time
import re
from verify_audit import _load_canonical_source


def fetch(task):
    folder, entry = task
    cache = Path(".desk/cache") / folder.name
    cache.mkdir(exist_ok=True, parents=True)
    if not re.fullmatch(r"[a-f0-9]{64}", entry["sha256"]) or not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*",entry["id"]):
        return "invalid"
    dest = cache / "verified" / entry["sha256"]
    if dest.is_file() and hashlib.sha256(dest.read_bytes()).hexdigest() == dest.name:
        return "cached"
    try:
        data, errors = _load_canonical_source({"sources": [entry]}, cache_dir=cache, bundle_dir=folder)
        if errors and entry["kind"]=="repo_code_file":
            import requests
            from urllib.parse import quote
            if re.fullmatch(r"[\w.-]+/[\w.-]+",entry.get("repo","")) and re.fullmatch("[0-9a-f]{40}",entry.get("commit_sha","")):
                path = quote(entry["file_path"])
                r=requests.get(f"https://api.github.com/repos/{entry['repo']}/contents/{path}",
                               params={"ref":entry["commit_sha"]},headers={"Accept":"application/vnd.github.raw+json"},timeout=20)
                if r.ok:
                    data[entry["id"]]=r.content
                    errors=[]
        if errors:
            print(folder.name, entry["id"], errors[0][:120], flush=True)
            return "unavailable"
        raw = data[entry["id"]]
        if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            return "changed"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        return "verified"
    except Exception as exc:
        print(folder.name, entry["id"], type(exc).__name__, flush=True)
        return "unavailable"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--other-only", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    tasks = []
    for path in sorted(Path("audits").glob("*/source_snapshot.json")):
        for entry in json.loads(path.read_bytes())["sources"]:
            if args.other_only and entry["kind"] in ("jats_xml", "clinicaltrials_json"):
                continue
            if entry["kind"] == "linked_external_source" or not entry.get("sha256"):
                continue
            tasks.append((path.parent, entry))
    from collections import Counter
    count = Counter()
    print("Fetching", len(tasks), flush=True)
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        pending = []
        for task in tasks:
            pending.append(pool.submit(fetch, task))
            if task[1]["kind"] in ("jats_xml", "clinicaltrials_json"):
                time.sleep(.45)
        for job in concurrent.futures.as_completed(pending):
            count[job.result()] += 1
            if sum(count.values()) % 50 == 0:
                print(count, flush=True)
    print(count)


if __name__ == "__main__":
    main()

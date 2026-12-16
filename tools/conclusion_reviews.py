"""Publish claim-level follow-ups without changing the sealed or historical decisions."""
import argparse
import csv
import html
import io
import json
from pathlib import Path
import re

from assessment import CONCLUSIONS, conclusions, headlines
from review_ledger import require


def verify(root, export=False):
    data = root / "docs" / "data"
    pointer = json.loads((data / "replay.json").read_bytes())
    ledger = conclusions(data, pointer)
    if not ledger:
        return {}
    first = headlines(data, pointer)
    require(ledger["completed_at_utc"] > first["completed_at_utc"], "Conclusion history out of order")
    entries = ledger["entries"]
    require(set(entries) == {w for w, r in first["entries"].items() if r["status"] == "affects_headline"},
            "Conclusion review must cover the original affected cohort")
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    fields = ["title", "conclusion", "claim", "reason", "materials", "basis"]
    writer.writerow(["work_id", *fields, "sources", "audit_url"])
    for w, r in entries.items():
        old = first["entries"][w]
        require(r["prior_status"] == old["status"] and r["payload_sha256"] == old["payload_sha256"], w+" stale review")
        require(r["conclusion"] in CONCLUSIONS and all(r[k].strip() for k in fields), w+" incomplete decision")
        status = "does_not_affect_headline" if r["conclusion"] == "intact" else "affects_headline"
        require(status == r["status"], w+" inconsistent decision")
        require(old["findings"] == {k:v["result"] for k,v in r["checks"].items()}, w+" changed findings")
        require(r["sources"][0]["sha256"] == old["source_sha256"], w+" changed article")
        for s in r["sources"]:
            require(s["url"].startswith("https://") and s["label"].strip(), w+" invalid source")
            if "sha256" in s:
                require(re.fullmatch("[a-f0-9]{64}",s["sha256"]), w+" invalid digest")
        writer.writerow([w, *[r[k] for k in fields], " ".join(s["url"] for s in r["sources"]),
                         "https://academicaudit.site/audits/"+w+"/#headline-review"])
    path = data / ("conclusions-"+ledger["edition"]) / "reviews.csv"
    if export:
        path.write_bytes(output.getvalue().encode())
    require(path.read_bytes() == output.getvalue().encode(), "Stale conclusions CSV")
    return entries


def render(entries, edition):
    parts = []
    for k, label in CONCLUSIONS.items():
        rows = []
        for w, r in entries.items():
            if r["conclusion"] == k:
                rows.append(f'<li><a href="../audits/{html.escape(w)}/#headline-review">{html.escape(r["title"])}</a>'
                            f'<p><strong>{html.escape(r["claim"])}</strong></p><p>{html.escape(r["reason"])}</p>'
                            f'<p>{html.escape(r["materials"])}</p></li>')
        parts.append(f'<details><summary>{label} ({len(rows)})</summary><ol>{"".join(rows)}</ol></details>')
    direct = sum(r["basis"] != "reported_results" for r in entries.values())
    return f"""
    <section id="conclusions"><h3>What changed after checking original sources</h3>
    <p>OpenAI Codex revisited the <a href="../audits/?filter=conclusion:all">{len(entries)} papers initially flagged for headline impact</a>.
    Original records, source tables or released data files informed {direct} reviews. The remaining {len(entries)-direct} rely on reported results and available supporting materials.
    We checked the article, DataCite, Figshare and linked repositories for data, code and corrections. Access limits are recorded for each paper.</p>
    <p><strong>Claim overturned</strong> means the evidence contradicts a specific reported conclusion, including a statistical decision under its stated method.
    Losing significance does not establish an opposite effect. <strong>Claim weakened</strong> means the result needs narrower wording or remains uncertain.
    <strong>Headline intact</strong> means the discrepancy concerns a different result. No decision invalidates a paper in full.</p>
    {"".join(parts)}
    <p><a href="../data/conclusions-{edition}/reviews.csv">Download decisions (CSV)</a> &middot;
    <a href="../data/conclusions-{edition}/index.json">Check results and sources (JSON)</a></p></section>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true")
    print(len(verify(Path(__file__).resolve().parents[1], parser.parse_args().export)), "conclusion reviews verified")

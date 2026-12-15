"""Validate a dated headline review against the previous edition and export its CSV."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

from assessment import FIND, PASS, effective, headlines, reviews
from headline_impact import resolve_headline_impact
from review_ledger import require


def verify_article(root, wid, snapshot, entry):
    from reassess import load_sources
    from lxml import etree

    data, _ = load_sources(root / ".desk" / "cache" / wid, snapshot)
    raw = data[entry["source_id"]]
    require(hashlib.sha256(raw).hexdigest() == entry["source_sha256"], wid + " changed article")
    if raw.startswith(b"%PDF"):
        from pypdf import PdfReader
        pages = PdfReader(io.BytesIO(raw)).pages
        text = " ".join(p.extract_text(extraction_mode="layout") for p in pages[:2])
    else:
        article = etree.fromstring(raw, etree.XMLParser(resolve_entities=False, no_network=True))
        section = article.find(".//article-meta/abstract")
        if section is None:
            section = article.find(".//abstract")
        if section is None:
            section = article.find(".//body")
        text = " ".join(section.itertext())
    text = " ".join(text.split())
    require(text, wid + " missing study text")
    if entry["status"] == "affects_headline":
        require(entry["verbatim_quote"] in text, wid + " missing abstract quotation")


def validate_entry(wid, entry, replay, snapshot, findings):
    require(entry["payload_sha256"] == replay["payload_sha256"] and replay["seal_matches"], wid + " stale seal")
    require(entry["previous"] == "unclear" and entry["reason"].strip(), wid + " missing decision")
    require(entry["findings"] == findings and findings, wid + " changed findings")
    require(entry["new_finding"] == (replay["original"] == PASS), wid + " inconsistent history")
    sid = entry["source_id"]
    src = next(s for s in snapshot["sources"] if s["id"] == sid)
    status = replay["sources"][sid]
    if status == "matched":
        require(entry["source_version"] == "matched" and src["sha256"] == entry["source_sha256"],
                wid + " article digest mismatch")
    else:
        require(entry["source_version"] == "refreshed" and status == "changed:" + entry["source_sha256"],
                wid + " missing updated source")
    require(entry["source_url"].startswith("https://") and entry["location"] == "Abstract", wid + " missing source")
    if entry["status"] == "affects_headline":
        require(entry["impact_type"] in {"decision", "qualification", "magnitude"}, wid + " unknown consequence")
        require(entry["check_id"] in findings and entry["primary_claim"].strip()
                and entry["primary_claim"] in entry["verbatim_quote"] and entry["corrected_result"].strip(),
                wid + " missing check, source passage or consequence")
    else:
        require(entry["status"] == "does_not_affect_headline" and entry["impact_type"] == "contained",
                wid + " invalid impact")


def verify(root, sources=False, export=False):
    data = root / "docs" / "data"
    pointer = json.loads((data / "replay.json").read_bytes())
    ledger = headlines(data, pointer)
    if not ledger:
        return {}
    edition = ledger["edition"]
    base = data / ("replay-" + edition)
    review = reviews(data, pointer)
    entries = ledger["entries"]
    require(ledger["completed_at_utc"] > review["completed_at_utc"] and ledger["reviewed_by"].strip(),
            "Invalid headline review history")
    # Reconstruct eligibility before the new decisions. Later rebuttals cannot change this historical cohort.
    expected = {}
    for wid, record in json.loads((base / "index.json").read_bytes())["entries"].items():
        if review["entries"].get(wid, record)["effective"] != FIND:
            continue
        folder = root / "audits" / wid
        proof = json.loads((folder / "proof.json").read_bytes())
        manifest = json.loads((folder / "manifest.json").read_bytes())
        before, _, _ = effective(root, wid, proof, manifest, [], include_headline=False)
        if resolve_headline_impact(before, manifest)["status"] == "unclear":
            expected[wid] = {c["id"]:c["claimed_verdict"] for c in before["checks"] if c["claimed_verdict"] != PASS}
    require(set(entries) == set(expected), "Wrong headline cohort " + str(set(entries) ^ set(expected)))
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["work_id", "title", "previously_passed", "previous_impact", "impact", "impact_type",
                     "reason", "finding_ids", "source_version", "source_url", "audit_url", "completed_at_utc"])
    for wid, entry in entries.items():
        raw = (base / (wid + ".json")).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == entry["replay_sha256"], wid + " replay changed")
        snapshot = json.loads((root / "audits" / wid / "source_snapshot.json").read_bytes())
        validate_entry(wid, entry, json.loads(raw), snapshot, expected[wid])
        if sources:
            verify_article(root, wid, snapshot, entry)
        writer.writerow([wid, entry["title"], entry["new_finding"], entry["previous"], entry["status"],
                         entry["impact_type"], entry["reason"], " ".join(entry["findings"]), entry["source_version"],
                         entry["source_url"], f"https://academicaudit.site/audits/{wid}/#headline-review",
                         ledger["completed_at_utc"]])
    path = data / ("headline-" + edition) / "impacts.csv"
    if export:
        path.write_bytes(output.getvalue().encode())
    require(path.read_bytes() == output.getvalue().encode(), "Stale headline CSV")
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true", help="Check cached article versions and source quotations")
    parser.add_argument("--export", action="store_true", help="Write CSV for this edition")
    args = parser.parse_args()
    print(len(verify(Path(__file__).resolve().parents[1], args.sources, args.export)), "headline reviews verified")

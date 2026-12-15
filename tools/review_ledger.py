"""Validate the dated decisions, optionally recheck cached passages and export a reader CSV."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

from assessment import FIND, PASS, REVIEW, reviews


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_entry(wid, entry, replay):
    def check(condition, reason):
        require(condition, wid + " " + reason)

    check(replay["work_id"] == wid and replay["effective"] == REVIEW, "ineligible replay")
    check(entry["payload_sha256"] == replay["payload_sha256"] and replay["seal_matches"], "payload mismatch")
    check(entry["original"] == replay["original"] and entry["summary"].strip(), "missing history or explanation")
    decisions = entry["decisions"]
    expected = {c["id"] for c in replay["checks"] if c["status"] != "reproduced"}
    check(set(decisions) == expected, "incomplete decisions")
    results = {c["id"]: c["result"] for c in replay["checks"] if c["status"] == "reproduced"}
    for cid, decision in decisions.items():
        code = decision["result"]
        check((code is None) == (decision["disposition"] == "excluded"), cid + " inconsistent exclusion")
        if code is not None:
            check(decision["passage"] == "matched" or
                  (decision["passage"] == "publisher_copy" and entry.get("publisher_url")), cid + " missing passage")
            check(code and code not in {REVIEW, "INCONCLUSIVE", "REJECTED"}, cid + " invalid result")
            results[cid] = code
    for c in replay["additions"] + entry["additions"]:
        check(c["id"] not in results and c["id"] not in decisions, "duplicate additional check")
        results[c["id"]] = c["result"]
    check(results == entry["accepted"], "unsupported or missing checks")
    verdict = entry["effective"]
    check(verdict in {FIND, PASS, "INCONCLUSIVE"}, "unknown outcome")
    check(bool(set(results.values()) - {PASS}) == (verdict == FIND), "inconsistent finding")
    check(verdict != PASS or len(results) >= 2, "insufficient comparisons for pass")


def verify_sources(root, wid, entry, replay):
    """Check the particular source version used for the review, including updated files."""
    from lxml import etree
    from reassess import load_sources
    from forensics.source_anchor import verify_quote_anchor

    folder = root / "audits" / wid
    proof = json.loads((folder / "proof.json").read_bytes())
    data, status = load_sources(root / ".desk" / "cache" / wid, json.loads((folder / "source_snapshot.json").read_bytes()))
    require(status == replay["sources"], wid + " cached versions differ")
    for c in proof["checks"]:
        d = entry["decisions"].get(c["id"])
        if not d or d["passage"] == "publisher_copy":
            continue
        # This checks the complete passage. It does not validate the old numeric
        # fragments or automatically endorse the reviewed interpretation.
        loc = dict(c["source_locator"], anchored_numbers=[])
        require(d["source_id"] == loc["source_id"], wid + " source mismatch")
        ok, _ = verify_quote_anchor(data[d["source_id"]], loc)
        require(ok == (d["passage"] == "matched"), wid + " " + c["id"] + " passage status changed")
    for c in entry["additions"]:
        raw = data[c["source_id"]]
        if raw.startswith(b"%PDF"):
            from pypdf import PdfReader
            page = int(c["location"].split()[-1])
            passage = PdfReader(io.BytesIO(raw)).pages[page - 1].extract_text()
        else:
            passage = " ".join(etree.fromstring(raw, etree.XMLParser(resolve_entities=False)).itertext())
        passage = " ".join(passage.split()).replace("−", "-")
        for token in c["anchors"]:
            require(token in passage, wid + " missing " + token)


def verify(root, sources=False, export=False):
    data = root / "docs" / "data"
    pointer = json.loads((data / "replay.json").read_bytes())
    ledger = reviews(data, pointer)
    if not ledger:
        return {}
    edition = ledger["edition"]
    base = data / ("replay-" + edition)
    raw_index = (base / "index.json").read_bytes()
    require(hashlib.sha256(raw_index).hexdigest() == ledger["replay_index_sha256"], "Replay digest mismatch")
    index = json.loads(raw_index)["entries"]
    entries = ledger["entries"]
    require(set(entries) == {w for w, r in index.items() if r["effective"] == REVIEW}, "Incomplete review edition")
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["work_id", "original", "replay", "reviewed", "completed_at_utc", "flagged_checks",
                     "excluded_checks", "additional_checks", "summary", "article"])
    for wid, entry in entries.items():
        raw = (base / (wid + ".json")).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == entry["replay_sha256"], wid + " changed replay")
        replay = json.loads(raw)
        validate_entry(wid, entry, replay)
        if sources:
            verify_sources(root, wid, entry, replay)
        writer.writerow([wid, entry["original"], REVIEW, entry["effective"], ledger["completed_at_utc"],
                         len(entry["decisions"]), sum(d["result"] is None for d in entry["decisions"].values()),
                         len(entry["additions"]), entry["summary"], f"https://academicaudit.site/audits/{wid}/"])
    path = data / ("reviews-" + edition) / "reviews.csv"
    if export:
        path.write_bytes(output.getvalue().encode())
    require(output.getvalue().encode() == path.read_bytes(), "Stale review CSV")
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true", help="Require the reviewed cache versions")
    parser.add_argument("--export", action="store_true", help="Write the public CSV")
    args = parser.parse_args()
    print(len(verify(Path(__file__).resolve().parents[1], args.sources, args.export)), "reviews validated")

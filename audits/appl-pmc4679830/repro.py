#!/usr/bin/env python3
"""Deterministic standalone reproduction script for appl-pmc4679830."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _find_cached_xml(bundle_dir: Path, filename: str) -> Path | None:
    repo_root = bundle_dir.parent.parent
    cands = [
        repo_root / ".desk" / "cache" / "appl-pmc4679830" / filename,
        bundle_dir / "sources" / filename,
        Path(filename),
    ]
    for cand in cands:
        if cand.is_file():
            return cand
    return None


def main() -> int:
    bundle_dir = Path(__file__).resolve().parent
    snap = json.loads((bundle_dir / "source_snapshot.json").read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in snap["sources"]}

    # 1. Verify pinned NIH RePORTER public-domain JSON snapshots
    report = {
        "work_id": "appl-pmc4679830",
        "declared_methods_run": [
            "grant_and_ethics_forensics",
            "citation_forensics",
            "version_diff",
            "llm_and_reference_forensics",
        ],
        "grants": {},
        "xml_verified": False,
    }

    for sid, expected_total in [
        ("nih_a122590_reporter", 0),
        ("nih_a123240_reporter", 0),
        ("nih_u01ai034989_reporter", 100),
    ]:
        entry = by_id[sid]
        p = bundle_dir / entry["bundle_file"]
        actual_sha = _sha256_file(p)
        if actual_sha != entry["sha256"]:
            raise AssertionError(f"SHA-256 mismatch for {sid}: {actual_sha} != {entry['sha256']}")
        obj = json.loads(p.read_text(encoding="utf-8"))
        rows = obj.get("results") or []
        if expected_total == 0 and len(rows) != 0:
            raise AssertionError(f"Expected 0 NIH RePORTER hits for {sid}, got {len(rows)}")
        if expected_total > 0:
            pis = sorted({
                pi.get("full_name", "")
                for r in rows
                for pi in (r.get("principal_investigators") or [])
                if pi.get("full_name")
            })
            assert any("GREENBLATT" in pi.upper() for pi in pis), "Greenblatt missing in control grant"
        report["grants"][sid] = {"sha256": actual_sha, "records_returned": len(rows)}

    # 2. Verify canonical JATS XML quote + funding string if present locally
    xml_path = _find_cached_xml(bundle_dir, "PMC4679830_fullText.xml")
    if xml_path is not None:
        x_sha = _sha256_file(xml_path)
        exp_x = by_id["pmc_pmc4679830"]["sha256"]
        if x_sha != exp_x:
            raise AssertionError(f"XML SHA-256 mismatch: {x_sha} != {exp_x}")
        root = ET.fromstring(xml_path.read_text(encoding="utf-8"))
        funding_txt = " ".join(
            " ".join(fg.itertext()) for fg in root.findall(".//funding-group")
        )
        funding_txt = " ".join(funding_txt.split())
        assert "R01-A122590" in funding_txt and "R01-A123240" in funding_txt
        assert "U01AI034989" in funding_txt
        report["xml_verified"] = True

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

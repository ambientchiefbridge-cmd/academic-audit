#!/usr/bin/env python3
"""Archive-wide fabricated/synthetic-data indicator screener over open-access JATS XML works.

Fetches canonical JATS XML for high-detection-surface unaudited PMCID works across tracks,
runs `extract_jats_table_forensic_leads` (Simonsohn variance hyper-uniformity, cloned
multi-decimal (mean, SD) tuples, terminal-digit uniformity, Carlisle-Stouffer baseline
uniformity, bounded-scale Popoviciu/Bhatia-Davis violations, and GRIM/GRIMMER leads),
and outputs ranked candidate anomalies for mandatory falsification review.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.fabrication_indicators import extract_jats_table_forensic_leads  # noqa: E402
from forensics.source_anchor import fetch_jats_xml  # noqa: E402

TABLE_RICH_TITLE_RE = re.compile(
    r"\b(?:randomized|randomised|trial|placebo|double-blind|likert|questionnaire|survey|"
    r"scale|intervention|experiment|effect of|comparison of|efficacy|crossover|cohort)\b",
    re.IGNORECASE,
)


def _select_candidates(root: Path, per_track: dict[str, int]) -> list[dict[str, Any]]:
    works = json.loads((root / "catalog" / "works.json").read_text(encoding="utf-8")).get("works") or []
    audited = {d.name for d in (root / "audits").iterdir() if d.is_dir() and (d / "proof.json").is_file()}
    selected: list[dict[str, Any]] = []
    for trk, lim in per_track.items():
        pool = [
            w
            for w in works
            if w.get("track") == trk
            and w.get("pmcid")
            and w.get("id") not in audited
        ]
        # Prefer table-rich empirical titles and higher scores/citations
        pool.sort(
            key=lambda w: (
                0 if TABLE_RICH_TITLE_RE.search(str(w.get("title") or "")) else 1,
                -int(w.get("score") or 0),
                -int(w.get("cited_by_count") or 0),
                str(w.get("id") or ""),
            )
        )
        selected.extend(pool[:lim])
    return selected


def _scan_one(root: Path, work: dict[str, Any]) -> dict[str, Any] | None:
    wid = str(work["id"])
    pmcid = str(work["pmcid"])
    cdir = root / ".desk" / "cache" / wid
    try:
        raw, _, sha, url = fetch_jats_xml(pmcid, cdir)
        leads = extract_jats_table_forensic_leads(raw)
    except Exception:
        return None
    if leads["total_flagged"] <= 0:
        return {
            "work_id": wid,
            "track": work.get("track"),
            "pmcid": pmcid,
            "total_flagged": 0,
            "tables_parsed": leads["tables_parsed"],
            "tokens": leads["summary_decimal_tokens_count"],
        }
    return {
        "work_id": wid,
        "track": work.get("track"),
        "pmcid": pmcid,
        "doi": work.get("doi") or "",
        "pub_year": work.get("pub_year"),
        "journal_name": work.get("journal_name") or "",
        "title": work.get("title") or "",
        "sha256": sha,
        "url": url,
        "total_flagged": leads["total_flagged"],
        "leads": leads,
    }


def scan_fabricated_data(root: Path, limit_per_track: int = 25) -> dict[str, Any]:
    quotas = {
        "clinical-trials": limit_per_track,
        "psych-behavior": limit_per_track,
        "nutrition-epi": max(10, limit_per_track // 2),
        "preclinical-bio": max(10, limit_per_track // 2),
        "humanities": max(10, limit_per_track // 2),
    }
    candidates = _select_candidates(root, quotas)
    print(f"Scanning {len(candidates)} unaudited JATS XML works for fabricated/synthetic data leads...", flush=True)

    scanned = 0
    flagged: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(_scan_one, root, w) for w in candidates]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            if res is None:
                continue
            scanned += 1
            if res["total_flagged"] > 0:
                flagged.append(res)
                ld = res["leads"]
                print(
                    f"  LEAD {res['work_id']:22s} ({res['track']:15s}, {res['pub_year']}) | "
                    f"var={len(ld['variance_hyper_uniformity_leads'])} clone={len(ld['cloned_tuple_leads'])} "
                    f"td={len(ld['terminal_digit_leads'])} carl={len(ld['carlisle_baseline_leads'])} "
                    f"bnd={len(ld['bounded_scale_leads'])} grim={len(ld['grim_grimmer_leads'])} | "
                    f"{res['title'][:58]}",
                    flush=True,
                )

    def _priority_key(r: dict[str, Any]) -> tuple[int, int, int, int, int]:
        ld = r["leads"]
        return (
            -(len(ld["carlisle_baseline_leads"]) * 10 + len(ld["variance_hyper_uniformity_leads"]) * 8 + len(ld["cloned_tuple_leads"]) * 8),
            -(len(ld["bounded_scale_leads"]) * 6 + len(ld["terminal_digit_leads"]) * 5),
            -len(ld["grim_grimmer_leads"]),
            -r["total_flagged"],
            str(r["work_id"]),
        )

    flagged.sort(key=_priority_key)
    out = {
        "candidates_attempted": len(candidates),
        "scanned_ok": scanned,
        "flagged_works_count": len(flagged),
        "flagged_works": flagged,
    }
    out_path = root / ".desk" / "cache" / "fabricated_data_scan_results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Scan complete: scanned={scanned}/{len(candidates)}, flagged={len(flagged)}; saved to {out_path}", flush=True)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan unaudited JATS XML works for fabricated/synthetic data leads.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--per-track", type=int, default=25)
    args = parser.parse_args(argv)
    scan_fabricated_data(root=Path(args.root), limit_per_track=args.per_track)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

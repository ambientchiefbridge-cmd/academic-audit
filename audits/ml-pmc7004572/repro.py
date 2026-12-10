#!/usr/bin/env python3
"""Verify deposited CC-BY-4.0 global GRN matrix (elife-51254-code3-v3.tsv) offline."""
import csv
import json
from pathlib import Path

NITROGEN_DELETED_TFS = {
    "DAL80": "YKR034W",
    "DAL81": "YIR023W",
    "DAL82": "YNL314W",
    "GAT1": "YFL021W",
    "GCN4": "YEL009C",
    "GLN3": "YER040W",
    "GZF3": "YJL110C",
    "RTG1": "YOL067C",
    "RTG3": "YBL103C",
    "STP1": "YDR463W",
    "STP2": "YHR006W",
}


def main() -> None:
    tsv_path = Path("data/elife-51254-code3-v3.tsv")
    with tsv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        tf_cols = [c for c in (reader.fieldnames or []) if c != "target"]
        rows = list(reader)

    active_tfs = set()
    pos_edges = 0
    neg_edges = 0
    tf_counts = {tf: 0 for tf in tf_cols}

    for row in rows:
        for tf in tf_cols:
            val = float(row[tf])
            if val > 0.0:
                pos_edges += 1
                active_tfs.add(tf)
                tf_counts[tf] += 1
            elif val < 0.0:
                neg_edges += 1
                active_tfs.add(tf)
                tf_counts[tf] += 1

    total_edges = pos_edges + neg_edges
    nitrogen_subnetwork_edges = sum(tf_counts.get(orf, 0) for orf in NITROGEN_DELETED_TFS.values())
    max_delta = float(
        max(
            abs(total_edges - 12228),
            abs(len(active_tfs) - 129),
            abs(nitrogen_subnetwork_edges - 885),
        )
    )

    out = {
        "declared_methods_run": {
            "target_genes": len(rows),
            "active_tfs": len(active_tfs),
            "total_edges": total_edges,
            "activating_edges": pos_edges,
            "repressing_edges": neg_edges,
            "activating_pct": round(100.0 * pos_edges / max(1, total_edges), 2),
            "nitrogen_11_tf_edges": nitrogen_subnetwork_edges,
            "max_abs_count_delta": max_delta,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()

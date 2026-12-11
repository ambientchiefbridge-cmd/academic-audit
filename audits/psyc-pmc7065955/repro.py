# SPDX-License-Identifier: Apache-2.0
"""Network-free verification script for Phan et al. (2020) SFARI and Velmeshev summaries."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from scipy import stats


def _resolve_data(rel_path: str) -> Path:
    candidates = [
        Path(rel_path),
        Path(__file__).resolve().parent / rel_path,
        Path(Path(rel_path).name),
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    raise FileNotFoundError(f"Missing required CSV input: {rel_path}")


def main() -> None:
    # 1. Inspect SFARI Animal Model 2017 vs 2019 species filtering counts
    rel_rows: dict[str, dict[str, int]] = {}
    trailing_space_symbols: list[str] = []
    with _resolve_data("data/sfari_animal_release_counts.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            tag = row["release_tag"]
            bucket = rel_rows.setdefault(tag, {"total_rows": 0, "exact_mus_musculus": 0, "trimmed_mus_musculus": 0})
            bucket["total_rows"] += 1
            ex = int(row["species_exact_mus_musculus"])
            tr = int(row["species_trimmed_mus_musculus"])
            bucket["exact_mus_musculus"] += ex
            bucket["trimmed_mus_musculus"] += tr
            if tag == "2019-08-06" and tr == 1 and ex == 0:
                trailing_space_symbols.append(row["gene_symbol"])

    # 2. Recompute exact 2x2 enrichment tables using N=16123 expressed homologs and 1711 adult DEGs
    enrichment: dict[str, dict[str, object]] = {}
    with _resolve_data("data/sfari_enrichment_tables.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            aid = row["analysis_id"]
            n_set = int(row["gene_set_count"])
            k_ov = int(row["overlap_degs"])
            n_bg = int(row["background_expressed"])
            k_deg = int(row["total_adult_degs"])
            table = [
                [k_ov, n_set - k_ov],
                [k_deg - k_ov, n_bg - n_set - (k_deg - k_ov)],
            ]
            odds_ratio, fisher_p = stats.fisher_exact(table, alternative="two-sided")
            hyper_p = float(stats.hypergeom.sf(k_ov - 1, n_bg, n_set, k_deg))
            enrichment[aid] = {
                "table_2x2": table,
                "gene_set_count": n_set,
                "overlap_degs": k_ov,
                "exact_pct_over_255_or_set": round(100.0 * k_ov / n_set, 4),
                "published_text_n": int(row["published_text_n"]),
                "exact_pct_over_published_n": round(100.0 * k_ov / int(row["published_text_n"]), 4),
                "fisher_odds_ratio": round(float(odds_ratio), 6),
                "fisher_exact_p": float(fisher_p),
                "hypergeom_p": hyper_p,
                "published_text_or": float(row["published_text_or"]),
                "published_text_p": float(row["published_text_p"]),
            }

    # 3. Recompute Velmeshev et al. 2019 single-nuclei proportion linear-model t-tests (df = 38)
    snrna: dict[str, dict[str, float]] = {}
    with _resolve_data("data/velmeshev2019_snrna_summary.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            ctype = row["cell_type"]
            t_stat = float(row["t_stat"])
            rep_p = float(row["p_value"])
            recomp_p = float(2.0 * stats.t.sf(abs(t_stat), df=38))
            snrna[ctype] = {
                "prop_diff": round(float(row["prop_diff"]), 6),
                "se": round(float(row["se"]), 6),
                "t_stat": round(t_stat, 6),
                "reported_p": round(rep_p, 8),
                "recomputed_p_df38": round(recomp_p, 8),
                "abs_p_diff": round(abs(rep_p - recomp_p), 10),
            }

    sfari_anim = enrichment["sfari_animal_mouse_2019"]
    sfari_hum = enrichment["sfari_human_2019"]
    sanders = enrichment["sanders_2015"]
    satter = enrichment["satterstrom_2019"]

    payload = {
        "declared_methods_run": {
            "sfari_human_odds_ratio": round(float(sfari_hum["fisher_odds_ratio"]), 4),
            "sfari_human_fisher_p": sfari_hum["fisher_exact_p"],
            "sanders_odds_ratio": round(float(sanders["fisher_odds_ratio"]), 4),
            "sanders_fisher_p": sanders["fisher_exact_p"],
            "satterstrom_odds_ratio": round(float(satter["fisher_odds_ratio"]), 4),
            "satterstrom_fisher_p": satter["fisher_exact_p"],
            "velmeshev_oligo_t_stat": snrna["Oligodendrocytes"]["t_stat"],
            "velmeshev_oligo_p": snrna["Oligodendrocytes"]["recomputed_p_df38"],
            "velmeshev_ast_pp_t_stat": snrna["AST-PP"]["t_stat"],
            "velmeshev_ast_pp_p": snrna["AST-PP"]["recomputed_p_df38"],
        },
        "mechanism_counterfactual_run": {
            "sfari_animal_2019_n": sfari_anim["gene_set_count"],
            "sfari_animal_2019_overlap_k": sfari_anim["overlap_degs"],
            "sfari_animal_2019_pct": sfari_anim["exact_pct_over_255_or_set"],
            "sfari_animal_2019_or": sfari_anim["fisher_odds_ratio"],
            "sfari_animal_2019_fisher_p": sfari_anim["fisher_exact_p"],
            "sfari_animal_2019_hypergeom_p": sfari_anim["hypergeom_p"],
            "sfari_animal_published_234_pct": sfari_anim["exact_pct_over_published_n"],
            "sfari_animal_published_or": sfari_anim["published_text_or"],
            "sfari_animal_published_p": sfari_anim["published_text_p"],
            "sfari_animal_release_row_counts": rel_rows,
            "sfari_2019_trailing_space_symbols": sorted(trailing_space_symbols),
            "satterstrom_published_p": satter["published_text_p"],
            "satterstrom_exact_p": satter["fisher_exact_p"],
        },
        "enrichment_summary": enrichment,
        "velmeshev_top2": {
            "Oligodendrocytes": snrna["Oligodendrocytes"],
            "AST-PP": snrna["AST-PP"],
        },
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

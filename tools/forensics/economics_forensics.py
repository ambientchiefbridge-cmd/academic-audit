#!/usr/bin/env python3
"""Deterministic economics panel/DiD invariants and historical/administrative ground-truth verifier."""
from __future__ import annotations

from collections import defaultdict
import math
import re
from typing import Any

import numpy as np
from scipy import stats

from forensics.spreadsheet_forensics import FLOAT_RE, extract_tabular_rows

EXCLUSION_DISCLOSURE_RE = re.compile(
    r"\b(?:missing\s+(?:values?|observations?|data|controls?)|dropped\s+(?:due\s+to|observations?|firms?|singletons?)|"
    r"restricted\s+to|balanced\s+panel|subsample|trimmed|winsorized|singleton\s+observations?)\b",
    re.IGNORECASE,
)


def _norm_unit(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def verify_event_study_pretrend_uniformity(
    pretrend_estimates: list[dict[str, Any]],
    alpha_hyper: float = 0.0005,
    rhos: tuple[float, ...] = (0.0, 0.25, 0.50),
) -> dict[str, Any]:
    """Rounding-guarded Carlisle-Stouffer hyper-uniformity test on pre-treatment event-study coefficients.

    Flags only when >= 4 pre-treatment lead coefficients lie impossibly close to zero across all
    plausible inter-period correlations (rho up to 0.50), after conservatively inflating each |beta|
    by half a rounding unit so coarse table rounding cannot produce false positives.
    """
    if len(pretrend_estimates) < 4:
        raise ValueError("event_study_pretrend_uniformity requires at least 4 pre-treatment period estimates")

    z_components: list[float] = []
    details: list[dict[str, Any]] = []
    for idx, item in enumerate(pretrend_estimates):
        beta = float(item["beta"])
        se = float(item["se"])
        if se <= 0.0:
            raise ValueError(f"Pre-trend entry {idx} has non-positive standard error: {se}")
        dec = int(item.get("decimals", 3))
        round_half = 0.5 * (10.0 ** (-max(1, dec)))
        # Conservatively shift |beta| AWAY from zero by one rounding half-unit and shrink se by half-unit
        eff_beta = abs(beta) + round_half
        eff_se = max(1e-9, se - round_half)
        t_abs = eff_beta / eff_se
        p_two = float(2.0 * stats.norm.sf(t_abs))
        p_clamped = min(1.0 - 1e-12, max(1e-12, p_two))
        # Negative Z when p_two > 0.5 (coefficient closer to zero than Uniform[0,1] expectation)
        z_i = float(stats.norm.isf(p_clamped))
        z_components.append(z_i)
        details.append(
            {
                "period": item.get("period", -(idx + 1)),
                "beta": beta,
                "se": se,
                "decimals": dec,
                "conservative_p_two_sided": round(p_two, 5),
                "stouffer_z_component": round(z_i, 4),
            }
        )

    k = len(z_components)
    z_sum = float(sum(z_components))
    rho_results: list[dict[str, Any]] = []
    max_left_p = 0.0
    for rho in rhos:
        denom = math.sqrt(k + k * (k - 1) * float(rho))
        z_corr = z_sum / max(1e-9, denom)
        # Left tail: z_corr << 0 means hyper-uniformly close to zero
        p_left = float(stats.norm.cdf(z_corr))
        max_left_p = max(max_left_p, p_left)
        rho_results.append(
            {
                "rho": float(rho),
                "stouffer_z": round(z_corr, 4),
                "left_tail_p_hyper_uniform": float(f"{p_left:.3e}"),
            }
        )

    confirmed = max_left_p < float(alpha_hyper)
    return {
        "check_type": "economics_forensics",
        "mode": "event_study_pretrend_uniformity",
        "pretrend_periods": k,
        "estimates": details,
        "correlation_sensitivity": rho_results,
        "worst_case_hyper_uniform_p": float(f"{max_left_p:.3e}"),
        "alpha_hyper": float(alpha_hyper),
        "feasible": not confirmed,
        "verdict_code": "PANEL_OR_DID_DATA_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_synthetic_panel_trajectory(
    raw_bytes: bytes,
    filename: str = "panel.dta",
    entity_col: str | int = 0,
    time_col: str | int = 1,
    value_col: str | int = 2,
    min_entities_constant_growth: int = 5,
    min_cloned_entity_pairs: int = 4,
    min_periods: int = 4,
) -> dict[str, Any]:
    """Audit raw panel microdata (.dta/.csv/.xlsx) for deterministic constant-growth or cloned/offset entity trajectories."""
    rows = extract_tabular_rows(raw_bytes, filename=filename)
    if len(rows) < 10:
        raise ValueError("Panel dataset must contain at least 10 rows including header")

    header = [str(c).strip() for c in rows[0]]
    data_rows = rows[1:]

    def _resolve_col(spec: str | int) -> int:
        if isinstance(spec, int):
            return spec
        s = str(spec).strip()
        if s.isdigit():
            return int(s)
        low_map = {h.lower(): i for i, h in enumerate(header)}
        if s.lower() in low_map:
            return low_map[s.lower()]
        raise ValueError(f"Column {spec!r} not found in panel header {header!r}")

    e_idx = _resolve_col(entity_col)
    t_idx = _resolve_col(time_col)
    v_idx = _resolve_col(value_col)

    series_by_entity: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for r in data_rows:
        if max(e_idx, t_idx, v_idx) >= len(r):
            continue
        ent = str(r[e_idx]).strip()
        ts = str(r[t_idx]).strip()
        vs = str(r[v_idx]).strip()
        if not ent or not FLOAT_RE.match(ts) or not FLOAT_RE.match(vs):
            continue
        series_by_entity[ent].append((float(ts), float(vs)))

    constant_growth_entities: list[dict[str, Any]] = []
    entity_vecs: list[tuple[str, dict[float, float]]] = []

    for ent, pts in sorted(series_by_entity.items()):
        pts.sort(key=lambda x: x[0])
        dedup_map: dict[float, float] = {}
        for t, v in pts:
            dedup_map[t] = v
        if len(dedup_map) < int(min_periods):
            continue
        t_sorted = sorted(dedup_map)
        vals = np.array([dedup_map[t] for t in t_sorted], dtype=float)
        if float(np.std(vals)) < 1e-9:
            continue
        entity_vecs.append((ent, dedup_map))

        # Check exact deterministic multiplicative growth across >= min_periods non-zero positive values
        if len(vals) >= max(4, int(min_periods)) and bool(np.all(vals > 1e-6)):
            ratios = vals[1:] / vals[:-1]
            mean_r = float(np.mean(ratios))
            std_r = float(np.std(ratios))
            # Exclude trivial exact integer counters (1, 2, 3, ...) or flat constant series (mean_r == 1.0)
            if abs(mean_r - 1.0) > 1e-4 and std_r < 1e-6:
                constant_growth_entities.append(
                    {
                        "entity": ent,
                        "periods": len(vals),
                        "growth_ratio": round(mean_r, 6),
                        "growth_ratio_sd": float(f"{std_r:.3e}"),
                    }
                )

    # Check cloned or constant-offset entity trajectories across shared time periods (bounded scan)
    cloned_pairs: list[dict[str, Any]] = []
    scan_limit = min(len(entity_vecs), 400)
    for i in range(scan_limit):
        ent_a, map_a = entity_vecs[i]
        keys_a = set(map_a.keys())
        for j in range(i + 1, scan_limit):
            ent_b, map_b = entity_vecs[j]
            shared_t = sorted(keys_a & set(map_b.keys()))
            if len(shared_t) < max(5, int(min_periods)):
                continue
            va = np.array([map_a[t] for t in shared_t], dtype=float)
            vb = np.array([map_b[t] for t in shared_t], dtype=float)
            if float(np.std(va)) < 1e-6 or float(np.std(vb)) < 1e-6:
                continue
            diffs = vb - va
            if float(np.max(np.abs(diffs - np.mean(diffs)))) < 1e-5:
                # Require non-trivial decimal precision (at least 4 distinct values in trajectory)
                if len({round(float(x), 4) for x in va}) >= 4:
                    cloned_pairs.append(
                        {
                            "entity_a": ent_a,
                            "entity_b": ent_b,
                            "shared_periods": len(shared_t),
                            "constant_offset": round(float(np.mean(diffs)), 6),
                        }
                    )
                    if len(cloned_pairs) >= 25:
                        break
        if len(cloned_pairs) >= 25:
            break

    confirmed = (
        len(constant_growth_entities) >= int(min_entities_constant_growth)
        or len(cloned_pairs) >= int(min_cloned_entity_pairs)
    )
    return {
        "check_type": "economics_forensics",
        "mode": "synthetic_panel_trajectory",
        "filename": filename,
        "entities_scanned": len(entity_vecs),
        "constant_growth_entities": constant_growth_entities[:15],
        "constant_growth_count": len(constant_growth_entities),
        "cloned_or_offset_entity_pairs": cloned_pairs[:15],
        "cloned_pair_count": len(cloned_pairs),
        "feasible": not confirmed,
        "verdict_code": "PANEL_OR_DID_DATA_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_cross_table_or_historical_contradiction(
    submode: str = "historical_or_administrative_ground_truth",
    paper_quote: str = "",
    paper_full_text: str = "",
    # Cross-table sample conservation params
    table_a_n: int | None = None,
    table_b_n: int | None = None,
    table_a_label: str = "Table 1",
    table_b_label: str = "Table 2",
    discloses_sample_restriction: bool = False,
    # External historical/administrative ground-truth params
    canonical_record_text: str = "",
    canonical_quote: str = "",
    claimed_count: int | None = None,
    canonical_ceiling_count: int | None = None,
    claimed_effective_year: int | None = None,
    canonical_effective_year: int | None = None,
    claimed_eligible_units: list[str] | None = None,
    canonical_eligible_units: list[str] | None = None,
) -> dict[str, Any]:
    """Verify internal cross-table sample-size conservation or external historical/administrative ground-truth contradiction."""
    sm = str(submode or "historical_or_administrative_ground_truth").strip().lower()

    if sm == "cross_table_sample_conservation":
        if table_a_n is None or table_b_n is None or int(table_a_n) <= 0 or int(table_b_n) <= 0:
            raise ValueError("cross_table_sample_conservation requires positive table_a_n and table_b_n")
        na, nb = int(table_a_n), int(table_b_n)
        rel_diff = abs(nb - na) / max(na, nb)
        disclosed = bool(discloses_sample_restriction) or bool(
            paper_full_text and EXCLUSION_DISCLOSURE_RE.search(paper_full_text)
        )
        confirmed = rel_diff > 0.15 and (not disclosed)
        return {
            "check_type": "economics_forensics",
            "mode": "cross_table_sample_conservation",
            "table_a_label": table_a_label,
            "table_b_label": table_b_label,
            "table_a_n": na,
            "table_b_n": nb,
            "relative_difference": round(rel_diff, 4),
            "sample_restriction_disclosed": disclosed,
            "feasible": not confirmed,
            "verdict_code": "PANEL_OR_DID_DATA_ANOMALY" if confirmed else "REPRODUCED_CLEAN",
        }

    if sm != "historical_or_administrative_ground_truth":
        raise ValueError(f"Unsupported economics_forensics submode: {submode!r}")

    norm_canon = " ".join(str(canonical_record_text or "").split()).lower()
    canon_quote_clean = " ".join(str(canonical_quote or "").split()).strip()
    canon_anchored = (not canon_quote_clean) or (canon_quote_clean.lower() in norm_canon)

    contradictions: list[dict[str, Any]] = []
    if claimed_count is not None and canonical_ceiling_count is not None:
        cc, ceil_c = int(claimed_count), int(canonical_ceiling_count)
        if ceil_c > 0 and cc > ceil_c:
            contradictions.append(
                {
                    "kind": "claimed_count_exceeds_canonical_ceiling",
                    "claimed_count": cc,
                    "canonical_ceiling_count": ceil_c,
                    "excess_ratio": round(cc / ceil_c, 4),
                }
            )

    if claimed_effective_year is not None and canonical_effective_year is not None:
        cy, ky = int(claimed_effective_year), int(canonical_effective_year)
        if abs(cy - ky) >= 2:
            contradictions.append(
                {
                    "kind": "effective_year_contradiction",
                    "claimed_effective_year": cy,
                    "canonical_effective_year": ky,
                    "year_gap": abs(cy - ky),
                }
            )

    if claimed_eligible_units and canonical_eligible_units:
        c_set = {_norm_unit(x) for x in claimed_eligible_units if _norm_unit(x)}
        k_set = {_norm_unit(x) for x in canonical_eligible_units if _norm_unit(x)}
        outside = sorted(c_set - k_set)
        if c_set and k_set and len(outside) / len(c_set) >= 0.25:
            contradictions.append(
                {
                    "kind": "geographic_or_eligibility_boundary_contradiction",
                    "claimed_units_outside_canonical": outside,
                    "outside_fraction": round(len(outside) / len(c_set), 4),
                }
            )

    confirmed = bool(contradictions) and canon_anchored
    return {
        "check_type": "economics_forensics",
        "mode": "historical_or_administrative_ground_truth",
        "canonical_quote_anchored": canon_anchored,
        "contradictions": contradictions,
        "paper_quote_excerpt": str(paper_quote or "")[:200],
        "feasible": not confirmed,
        "verdict_code": "HISTORICAL_OR_ADMINISTRATIVE_CONTRADICTION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_economics_forensics(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for economics_forensics kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "event_study_pretrend_uniformity":
        return verify_event_study_pretrend_uniformity(**params)
    if m == "synthetic_panel_trajectory":
        return verify_synthetic_panel_trajectory(**params)
    if m in ("cross_table_sample_conservation", "historical_or_administrative_ground_truth"):
        return verify_cross_table_or_historical_contradiction(submode=m, **params)
    raise ValueError(f"Unsupported economics_forensics mode: {mode!r}")

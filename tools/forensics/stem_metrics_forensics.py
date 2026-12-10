#!/usr/bin/env python3
"""Deterministic ML/CS metric, notebook/split leakage, baseline drift, chemistry/CIF, and physical-law forensics."""
from __future__ import annotations

import hashlib
import json
import math
import re
from typing import Any

import numpy as np

from forensics.spreadsheet_forensics import extract_tabular_rows

# Standard IUPAC atomic weights (g/mol) and monoisotopic masses (Da)
ATOMIC_WEIGHTS: dict[str, tuple[float, float]] = {
    "H": (1.00794, 1.007825032),
    "Li": (6.941, 7.01600455),
    "B": (10.811, 11.0093054),
    "C": (12.0107, 12.0000000),
    "N": (14.0067, 14.003074004),
    "O": (15.9994, 15.994914619),
    "F": (18.998403, 18.99840322),
    "Na": (22.989769, 22.98976928),
    "Mg": (24.3050, 23.98504170),
    "Al": (26.981539, 26.98153863),
    "Si": (28.0855, 27.97692653),
    "P": (30.973762, 30.97376163),
    "S": (32.065, 31.97207100),
    "Cl": (35.453, 34.96885268),
    "K": (39.0983, 38.96370668),
    "Ca": (40.078, 39.96259098),
    "Ti": (47.867, 47.9479463),
    "Mn": (54.938045, 54.9380451),
    "Fe": (55.845, 55.9349375),
    "Co": (58.933195, 58.9331950),
    "Ni": (58.6934, 57.9353429),
    "Cu": (63.546, 62.9295975),
    "Zn": (65.38, 63.9291422),
    "Br": (79.904, 78.9183371),
    "Pd": (106.42, 105.903486),
    "Ag": (107.8682, 106.905097),
    "Sn": (118.710, 119.9021947),
    "I": (126.90447, 126.904473),
    "Pt": (195.084, 194.9647911),
    "Au": (196.966569, 196.9665687),
    "Pb": (207.2, 207.9766521),
}
ELECTRON_MASS = 0.00054858
FARADAY_C_MOL = 96485.33212


def _norm_metric_01(val: float | None, is_percent: bool) -> float | None:
    if val is None:
        return None
    v = float(val)
    return v / 100.0 if is_percent else v


def verify_classification_metric_algebra(
    tp: int | None = None,
    fp: int | None = None,
    tn: int | None = None,
    fn: int | None = None,
    reported_accuracy: float | None = None,
    reported_precision: float | None = None,
    reported_recall: float | None = None,
    reported_f1: float | None = None,
    reported_specificity: float | None = None,
    n_positive: int | None = None,
    n_negative: int | None = None,
    is_percent: bool = False,
    decimals: int = 3,
) -> dict[str, Any]:
    """Verify exact confusion-matrix, Precision/Recall/F1, and prevalence-accuracy algebraic consistency."""
    scale = 100.0 if is_percent else 1.0
    tol = max(0.008, 0.6 * (10.0 ** (-max(1, int(decimals)))) / (100.0 if is_percent else 1.0) * (100.0 if is_percent else 1.0))
    if is_percent:
        tol = max(0.008, (0.6 * (10.0 ** (-max(1, int(decimals))))) / 100.0)

    acc = _norm_metric_01(reported_accuracy, is_percent)
    prec = _norm_metric_01(reported_precision, is_percent)
    rec = _norm_metric_01(reported_recall, is_percent)
    f1 = _norm_metric_01(reported_f1, is_percent)
    spec = _norm_metric_01(reported_specificity, is_percent)

    issues: list[dict[str, Any]] = []

    # 1. Exact confusion matrix recomputation when TP/FP/TN/FN are supplied
    if tp is not None and fp is not None and tn is not None and fn is not None:
        tp_i, fp_i, tn_i, fn_i = int(tp), int(fp), int(tn), int(fn)
        tot = tp_i + fp_i + tn_i + fn_i
        if tot <= 0:
            raise ValueError("Confusion matrix total must be positive")
        c_acc = (tp_i + tn_i) / tot
        c_prec = tp_i / (tp_i + fp_i) if (tp_i + fp_i) > 0 else 0.0
        c_rec = tp_i / (tp_i + fn_i) if (tp_i + fn_i) > 0 else 0.0
        c_spec = tn_i / (tn_i + fp_i) if (tn_i + fp_i) > 0 else 0.0
        c_f1 = (2.0 * c_prec * c_rec / (c_prec + c_rec)) if (c_prec + c_rec) > 0 else 0.0
        for name, rep_v, comp_v in (
            ("accuracy", acc, c_acc),
            ("precision", prec, c_prec),
            ("recall", rec, c_rec),
            ("specificity", spec, c_spec),
            ("f1", f1, c_f1),
        ):
            if rep_v is not None and abs(rep_v - comp_v) > tol:
                issues.append(
                    {
                        "kind": f"confusion_matrix_{name}_mismatch",
                        "reported": round(rep_v * scale, 4),
                        "recomputed": round(comp_v * scale, 4),
                        "abs_diff": round(abs(rep_v - comp_v) * scale, 4),
                    }
                )

    # 2. F1 = 2 * P * R / (P + R)
    if prec is not None and rec is not None and f1 is not None and (prec + rec) > 1e-9:
        exp_f1 = 2.0 * prec * rec / (prec + rec)
        if abs(f1 - exp_f1) > tol:
            issues.append(
                {
                    "kind": "f1_harmonic_mean_contradiction",
                    "reported_f1": round(f1 * scale, 4),
                    "expected_f1_from_p_r": round(exp_f1 * scale, 4),
                    "reported_precision": round(prec * scale, 4),
                    "reported_recall": round(rec * scale, 4),
                }
            )

    # 3. Accuracy = p * Recall + (1 - p) * Specificity
    if acc is not None and rec is not None and spec is not None:
        if n_positive is not None and n_negative is not None and (int(n_positive) + int(n_negative)) > 0:
            p_pos = int(n_positive) / (int(n_positive) + int(n_negative))
            exp_acc = p_pos * rec + (1.0 - p_pos) * spec
            if abs(acc - exp_acc) > tol:
                issues.append(
                    {
                        "kind": "accuracy_prevalence_weighted_contradiction",
                        "reported_accuracy": round(acc * scale, 4),
                        "expected_accuracy": round(exp_acc * scale, 4),
                    }
                )
        else:
            lo, hi = min(rec, spec), max(rec, spec)
            if acc < lo - tol or acc > hi + tol:
                issues.append(
                    {
                        "kind": "accuracy_outside_recall_specificity_bounds",
                        "reported_accuracy": round(acc * scale, 4),
                        "valid_interval": [round(lo * scale, 4), round(hi * scale, 4)],
                    }
                )

    confirmed = bool(issues)
    return {
        "check_type": "stem_metrics_forensics",
        "mode": "classification_metric_algebra",
        "is_percent": is_percent,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def _extract_rows_for_split(raw_bytes: bytes, filename: str) -> list[str]:
    ext = ("." + filename.rsplit(".", 1)[-1].lower()) if "." in filename else ""
    if ext == ".jsonl":
        out: list[str] = []
        for ln in raw_bytes.decode("utf-8", errors="replace").splitlines():
            s = ln.strip()
            if s:
                out.append(" ".join(s.split()).lower())
        return out
    rows = extract_tabular_rows(raw_bytes, filename=filename)
    if len(rows) < 2:
        return []
    return ["|".join(str(c).strip().lower() for c in r) for r in rows[1:] if any(str(c).strip() for c in r)]


def verify_notebook_and_split_integrity(
    ipynb_bytes: bytes | None = None,
    train_bytes: bytes | None = None,
    test_bytes: bytes | None = None,
    train_filename: str = "train.csv",
    test_filename: str = "test.csv",
    min_overlap_rows: int = 5,
    min_overlap_fraction: float = 0.01,
) -> dict[str, Any]:
    """Audit Jupyter .ipynb execution-order integrity and train/test split row overlap leakage."""
    issues: list[dict[str, Any]] = []
    nb_summary: dict[str, Any] | None = None
    split_summary: dict[str, Any] | None = None

    if ipynb_bytes:
        nb = json.loads(ipynb_bytes.decode("utf-8"))
        cells = nb.get("cells") or []
        exec_counts: list[int] = []
        unexecuted_with_output = 0
        out_of_order_jumps = 0
        prev_ec: int | None = None
        for idx, cell in enumerate(cells):
            if not isinstance(cell, dict) or cell.get("cell_type") != "code":
                continue
            ec = cell.get("execution_count")
            outputs = cell.get("outputs") or []
            if ec is None and outputs:
                unexecuted_with_output += 1
            elif isinstance(ec, int):
                exec_counts.append(ec)
                if prev_ec is not None and ec < prev_ec:
                    out_of_order_jumps += 1
                prev_ec = ec
        nb_summary = {
            "code_cells": sum(1 for c in cells if isinstance(c, dict) and c.get("cell_type") == "code"),
            "executed_cells": len(exec_counts),
            "unexecuted_cells_with_output": unexecuted_with_output,
            "out_of_order_execution_jumps": out_of_order_jumps,
        }
        if unexecuted_with_output > 0:
            issues.append(
                {
                    "kind": "ipynb_output_without_execution_count",
                    "count": unexecuted_with_output,
                }
            )
        if out_of_order_jumps >= 2:
            issues.append(
                {
                    "kind": "ipynb_non_monotonic_execution_order",
                    "out_of_order_jumps": out_of_order_jumps,
                }
            )

    if train_bytes and test_bytes:
        tr_rows = _extract_rows_for_split(train_bytes, train_filename)
        te_rows = _extract_rows_for_split(test_bytes, test_filename)
        tr_hashes = {hashlib.sha256(r.encode("utf-8")).hexdigest() for r in tr_rows}
        te_hashes = [hashlib.sha256(r.encode("utf-8")).hexdigest() for r in te_rows]
        overlap_n = sum(1 for h in te_hashes if h in tr_hashes)
        overlap_frac = overlap_n / max(1, len(te_hashes))
        split_summary = {
            "train_rows": len(tr_rows),
            "test_rows": len(te_rows),
            "exact_overlap_test_rows": overlap_n,
            "overlap_fraction": round(overlap_frac, 5),
        }
        if overlap_n >= int(min_overlap_rows) and overlap_frac >= float(min_overlap_fraction):
            issues.append(
                {
                    "kind": "train_test_split_exact_row_leakage",
                    **split_summary,
                }
            )

    confirmed = bool(issues)
    return {
        "check_type": "stem_metrics_forensics",
        "mode": "notebook_and_split_integrity",
        "notebook_summary": nb_summary,
        "split_summary": split_summary,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_copied_baseline_table_drift(
    prior_paper_text: str,
    comparisons: list[dict[str, Any]],
    score_tol: float = 0.5,
    discloses_reimplementation: bool = False,
) -> dict[str, Any]:
    """Compare baseline scores cited from a prior paper against anchored values in that prior paper's canonical text."""
    norm_prior = " ".join(str(prior_paper_text or "").split())
    divergences: list[dict[str, Any]] = []
    for item in comparisons:
        label = str(item.get("metric") or "metric")
        claimed = float(item["target_reported_baseline"])
        actual = float(item["prior_canonical_score"])
        tok_candidates = {f"{actual:g}", f"{actual:.1f}", f"{actual:.2f}", f"{actual:.3f}"}
        anchored = (not norm_prior) or any(tok in norm_prior for tok in tok_candidates)
        if anchored and abs(claimed - actual) > float(score_tol):
            divergences.append(
                {
                    "metric": label,
                    "target_reported_baseline": claimed,
                    "prior_canonical_score": actual,
                    "abs_diff": round(abs(claimed - actual), 4),
                    "anchored_in_prior_text": anchored,
                }
            )
    confirmed = bool(divergences) and (not bool(discloses_reimplementation))
    return {
        "check_type": "stem_metrics_forensics",
        "mode": "copied_baseline_table_drift",
        "comparisons_checked": len(comparisons),
        "discloses_reimplementation": bool(discloses_reimplementation),
        "divergences": divergences,
        "feasible": not confirmed,
        "verdict_code": "ML_METRIC_OR_NOTEBOOK_IMPOSSIBILITY" if confirmed else "REPRODUCED_CLEAN",
    }


def parse_chemical_formula(formula: str) -> dict[str, int]:
    """Parse standard chemical formula (including parenthesized groups like Fe(C5H5)2) into element counts."""
    tokens = re.findall(r"([A-Z][a-z]?|\(|\)|\d+)", str(formula or "").strip())
    stack: list[dict[str, int]] = [{}]
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok == "(":
            stack.append({})
            i += 1
        elif tok == ")":
            group = stack.pop() if len(stack) > 1 else {}
            mult = 1
            if i + 1 < len(tokens) and tokens[i + 1].isdigit():
                mult = int(tokens[i + 1])
                i += 2
            else:
                i += 1
            for el, cnt in group.items():
                stack[-1][el] = stack[-1].get(el, 0) + cnt * mult
        elif re.fullmatch(r"[A-Z][a-z]?", tok):
            cnt = 1
            if i + 1 < len(tokens) and tokens[i + 1].isdigit():
                cnt = int(tokens[i + 1])
                i += 2
            else:
                i += 1
            stack[-1][tok] = stack[-1].get(tok, 0) + cnt
        else:
            i += 1
    return stack[0]


def _inspect_cif_bytes(cif_bytes: bytes) -> dict[str, Any]:
    text = cif_bytes.decode("latin-1", errors="replace")
    cell: dict[str, float] = {}
    for k in ("a", "b", "c"):
        m = re.search(rf"_cell_length_{k}\s+([0-9.]+)", text)
        if m:
            cell[k] = float(m.group(1))
    r_factor: float | None = None
    m_r = re.search(r"_refine_ls_R_factor_gt\s+([0-9.]+)", text)
    if m_r:
        r_factor = float(m_r.group(1))

    # Extract fractional atom coordinates from _atom_site loop
    lines = text.splitlines()
    coords: list[tuple[str, float, float, float]] = []
    in_atom_loop = False
    headers: list[str] = []
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        if s.lower() == "loop_":
            in_atom_loop = False
            headers = []
            continue
        if s.startswith("_atom_site_"):
            in_atom_loop = True
            headers.append(s.split()[0].lower())
            continue
        if in_atom_loop:
            if s.startswith("_") or s.lower().startswith("data_"):
                in_atom_loop = False
                continue
            parts = s.split()
            try:
                ix = headers.index("_atom_site_fract_x")
                iy = headers.index("_atom_site_fract_y")
                iz = headers.index("_atom_site_fract_z")
                il = headers.index("_atom_site_label") if "_atom_site_label" in headers else 0
                if max(ix, iy, iz, il) < len(parts):
                    fx = float(re.sub(r"\([^)]*\)", "", parts[ix]))
                    fy = float(re.sub(r"\([^)]*\)", "", parts[iy]))
                    fz = float(re.sub(r"\([^)]*\)", "", parts[iz]))
                    coords.append((parts[il], fx, fy, fz))
            except ValueError:
                in_atom_loop = False

    clashes: list[dict[str, Any]] = []
    ca, cb, cc = cell.get("a", 10.0), cell.get("b", 10.0), cell.get("c", 10.0)
    for i in range(min(len(coords), 300)):
        l1, x1, y1, z1 = coords[i]
        for j in range(i + 1, min(len(coords), 300)):
            l2, x2, y2, z2 = coords[j]
            dx = abs(x1 - x2)
            dy = abs(y1 - y2)
            dz = abs(z1 - z2)
            dx = min(dx, 1.0 - dx) * ca
            dy = min(dy, 1.0 - dy) * cb
            dz = min(dz, 1.0 - dz) * cc
            dist = math.sqrt(dx * dx + dy * dy + dz * dz)
            if dist < 0.55:
                clashes.append({"atom_a": l1, "atom_b": l2, "approx_dist_angstrom": round(dist, 4)})
                if len(clashes) >= 10:
                    break
        if len(clashes) >= 10:
            break
    return {"atom_count": len(coords), "r_factor_gt": r_factor, "impossible_clashes": clashes}


def verify_chemical_stoichiometry_and_hrms(
    formula: str = "",
    reported_elemental_pct: dict[str, float] | None = None,
    elemental_tol_pct: float = 0.45,
    hrms_ion: str = "[M+H]+",
    reported_hrms_mz: float | None = None,
    hrms_tol_ppm: float = 10.0,
    cif_bytes: bytes | None = None,
    reported_cif_r_factor: float | None = None,
) -> dict[str, Any]:
    """Verify elemental analysis percentages, HRMS exact mass (ppm), and crystallographic .cif invariants."""
    issues: list[dict[str, Any]] = []
    elem_report: dict[str, Any] | None = None
    hrms_report: dict[str, Any] | None = None
    cif_report: dict[str, Any] | None = None

    counts = parse_chemical_formula(formula) if formula else {}
    if counts:
        missing = [el for el in counts if el not in ATOMIC_WEIGHTS]
        if missing:
            raise ValueError(f"Unsupported elements in formula {formula!r}: {missing}")
        mw_avg = sum(ATOMIC_WEIGHTS[el][0] * cnt for el, cnt in counts.items())
        mw_mono = sum(ATOMIC_WEIGHTS[el][1] * cnt for el, cnt in counts.items())

        if reported_elemental_pct:
            theo = {el: (ATOMIC_WEIGHTS[el][0] * cnt / mw_avg) * 100.0 for el, cnt in counts.items()}
            elem_diffs: dict[str, dict[str, float]] = {}
            for el, rep_p in reported_elemental_pct.items():
                exp_p = theo.get(el, 0.0)
                diff = abs(float(rep_p) - exp_p)
                elem_diffs[el] = {"reported_pct": float(rep_p), "theoretical_pct": round(exp_p, 3), "abs_diff_pct": round(diff, 3)}
                if diff > float(elemental_tol_pct):
                    issues.append(
                        {
                            "kind": "elemental_analysis_violation",
                            "element": el,
                            "reported_pct": float(rep_p),
                            "theoretical_pct": round(exp_p, 3),
                            "abs_diff_pct": round(diff, 3),
                        }
                    )
            elem_report = {"molecular_weight": round(mw_avg, 4), "elements": elem_diffs}

        if reported_hrms_mz is not None:
            ion_key = str(hrms_ion or "[M+H]+").replace(" ", "")
            adducts = {
                "[M+H]+": (mw_mono + ATOMIC_WEIGHTS["H"][1] - ELECTRON_MASS, 1),
                "[M+Na]+": (mw_mono + ATOMIC_WEIGHTS["Na"][1] - ELECTRON_MASS, 1),
                "[M+K]+": (mw_mono + ATOMIC_WEIGHTS["K"][1] - ELECTRON_MASS, 1),
                "[M-H]-": (mw_mono - ATOMIC_WEIGHTS["H"][1] + ELECTRON_MASS, 1),
                "[M]+": (mw_mono - ELECTRON_MASS, 1),
                "[M+2H]2+": (mw_mono + 2.0 * ATOMIC_WEIGHTS["H"][1] - 2.0 * ELECTRON_MASS, 2),
            }
            if ion_key not in adducts:
                raise ValueError(f"Unsupported hrms_ion {hrms_ion!r}; supported: {sorted(adducts)}")
            mass_val, charge = adducts[ion_key]
            theo_mz = mass_val / charge
            ppm_err = abs(float(reported_hrms_mz) - theo_mz) / theo_mz * 1e6
            hrms_report = {
                "ion": ion_key,
                "theoretical_mz": round(theo_mz, 5),
                "reported_mz": float(reported_hrms_mz),
                "error_ppm": round(ppm_err, 2),
            }
            if ppm_err > float(hrms_tol_ppm):
                issues.append({"kind": "hrms_exact_mass_violation", **hrms_report})

    if cif_bytes:
        cif_report = _inspect_cif_bytes(cif_bytes)
        if cif_report["impossible_clashes"]:
            issues.append(
                {
                    "kind": "cif_impossible_interatomic_clash",
                    "clashes": cif_report["impossible_clashes"],
                }
            )
        if reported_cif_r_factor is not None and cif_report["r_factor_gt"] is not None:
            if abs(float(reported_cif_r_factor) - float(cif_report["r_factor_gt"])) > 0.015:
                issues.append(
                    {
                        "kind": "cif_r_factor_mismatch",
                        "reported_r_factor": float(reported_cif_r_factor),
                        "cif_r_factor_gt": float(cif_report["r_factor_gt"]),
                    }
                )

    confirmed = bool(issues)
    return {
        "check_type": "stem_metrics_forensics",
        "mode": "chemical_stoichiometry_and_hrms",
        "formula": formula,
        "elemental_report": elem_report,
        "hrms_report": hrms_report,
        "cif_report": cif_report,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_physical_device_bounds(
    # Solar cell PCE = Jsc * Voc * FF / Pin * 100
    jsc_ma_cm2: float | None = None,
    voc_v: float | None = None,
    ff: float | None = None,
    reported_pce_pct: float | None = None,
    pin_mw_cm2: float = 100.0,
    # Electrochemistry / catalysis
    reported_faradaic_efficiency_pct: float | None = None,
    # Battery specific capacity vs Faraday theoretical limit
    reported_capacity_mah_g: float | None = None,
    electrons_transferred: float | None = None,
    active_molar_mass_g_mol: float | None = None,
) -> dict[str, Any]:
    """Verify exact physical device identities (solar PCE, Faradaic efficiency <= 100%, theoretical battery capacity)."""
    issues: list[dict[str, Any]] = []
    computed: dict[str, Any] = {}

    if jsc_ma_cm2 is not None and voc_v is not None and ff is not None and reported_pce_pct is not None:
        ff_frac = float(ff) / 100.0 if float(ff) > 1.05 else float(ff)
        exp_pce = (float(jsc_ma_cm2) * float(voc_v) * ff_frac / float(pin_mw_cm2)) * 100.0
        computed["expected_pce_pct"] = round(exp_pce, 4)
        if abs(float(reported_pce_pct) - exp_pce) > max(0.5, 0.03 * exp_pce):
            issues.append(
                {
                    "kind": "solar_pce_identity_violation",
                    "reported_pce_pct": float(reported_pce_pct),
                    "expected_pce_pct": round(exp_pce, 4),
                    "jsc_ma_cm2": float(jsc_ma_cm2),
                    "voc_v": float(voc_v),
                    "ff_fraction": round(ff_frac, 4),
                }
            )

    if reported_faradaic_efficiency_pct is not None:
        fe = float(reported_faradaic_efficiency_pct)
        computed["reported_faradaic_efficiency_pct"] = fe
        if fe > 102.0:
            issues.append(
                {
                    "kind": "faradaic_efficiency_exceeds_100pct",
                    "reported_faradaic_efficiency_pct": fe,
                }
            )

    if reported_capacity_mah_g is not None and electrons_transferred is not None and active_molar_mass_g_mol is not None:
        n_e = float(electrons_transferred)
        m_g = float(active_molar_mass_g_mol)
        if n_e > 0 and m_g > 0:
            theo_cap = (n_e * FARADAY_C_MOL) / (3.6 * m_g)
            computed["theoretical_capacity_mah_g"] = round(theo_cap, 2)
            if float(reported_capacity_mah_g) > 1.05 * theo_cap:
                issues.append(
                    {
                        "kind": "battery_capacity_exceeds_faraday_limit",
                        "reported_capacity_mah_g": float(reported_capacity_mah_g),
                        "theoretical_max_mah_g": round(theo_cap, 2),
                        "excess_ratio": round(float(reported_capacity_mah_g) / theo_cap, 4),
                    }
                )

    confirmed = bool(issues)
    return {
        "check_type": "stem_metrics_forensics",
        "mode": "physical_device_bounds",
        "computed": computed,
        "issues": issues,
        "feasible": not confirmed,
        "verdict_code": "PHYSICAL_OR_CHEMICAL_CONSERVATION_VIOLATION" if confirmed else "REPRODUCED_CLEAN",
    }


def verify_stem_metrics_forensics(mode: str, **params: Any) -> dict[str, Any]:
    """Unified dispatcher for stem_metrics_forensics kernel checks."""
    m = str(mode or "").strip().lower()
    if m == "classification_metric_algebra":
        return verify_classification_metric_algebra(**params)
    if m == "notebook_and_split_integrity":
        return verify_notebook_and_split_integrity(**params)
    if m == "copied_baseline_table_drift":
        return verify_copied_baseline_table_drift(**params)
    if m == "chemical_stoichiometry_and_hrms":
        return verify_chemical_stoichiometry_and_hrms(**params)
    if m == "physical_device_bounds":
        return verify_physical_device_bounds(**params)
    raise ValueError(f"Unsupported stem_metrics_forensics mode: {mode!r}")

#!/usr/bin/env python3
"""Deterministic synthetic/fabricated-data and phantom-citation forensic verifiers.

Implements peer-reviewed mathematical indicators of invented or cloned tabular data
and mismatched bibliography DOIs without alleging personal intent:
  1. `variance_hyper_uniformity`: Simonsohn (2013) left-tail Bartlett dispersion check
     with exact adversarial rounding-corner guard across K >= 3 independent groups.
  2. `cloned_summary_tuples`: Multi-decimal (mean, SD) exact cell duplication check
     with conservative Gaussian rounding-bin Poisson collision bound and Bernoulli filter.
  3. `terminal_digit_anomaly`: Mosimann/Simonsohn/Hartgerink terminal-digit uniformity
     Pearson chi-square + G-test on M >= 40 exact string decimal representations.
  4. `verify_citation_forensics`: Verifies whether an anchored bibliography DOI resolves
     in canonical OpenAlex metadata to completely disjoint authors and an unrelated title.
  5. `extract_jats_table_forensic_leads`: Automated JATS XML <table-wrap> parser feeding
     `desk.py precheck` and archive-wide fabricated-data sweeps.
"""
from __future__ import annotations

from collections import Counter
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import itertools
import math
import re
from typing import Any
import unicodedata

from lxml import etree
from scipy import stats

try:
    from .baseline_and_figures import verify_baseline_table_carlisle
    from .stat_consistency import verify_grim, verify_grimmer
except ImportError:
    from forensics.baseline_and_figures import verify_baseline_table_carlisle
    from forensics.stat_consistency import verify_grim, verify_grimmer

MEAN_SD_PM_RE = re.compile(
    r"(?<![A-Za-z0-9.])(-?\d+\.\d+)\s*(?:\u00b1|\+/-|\+-)\s*(\d+\.\d+)(?!\d)"
)
MEAN_SD_PAREN_RE = re.compile(
    r"(?<![A-Za-z0-9.])(-?\d+\.\d+)\s*\(\s*(\d+\.\d+)\s*\)(?!\s*%)"
)
HEADER_N_RE = re.compile(r"\b[nN]\s*=\s*(\d{1,3}(?:,\d{3})+|\d{1,7})\b")
SCALE_BOUNDS_RE = re.compile(
    r"(?:(?:scale|score|range|Likert|from)\s*(?:of\s*)?(\d+)\s*(?:to|-|\u2013)\s*(\d+)|\b(\d+)-point\b)",
    re.IGNORECASE,
)
DECIMAL_TOKEN_RE = re.compile(r"^-?\d+\.(\d+)$")
TITLE_STOPWORDS: set[str] = {
    "about", "after", "among", "between", "during", "from", "into", "over", "study",
    "their", "there", "these", "this", "those", "through", "under", "using", "with",
    "within", "without", "analysis", "effect", "effects", "evidence", "review",
}


def _strip_accents(text: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKD", str(text or "")) if not unicodedata.combining(ch))


def _norm_doi(doi: str) -> str:
    s = str(doi or "").strip()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s, flags=re.IGNORECASE)
    s = re.sub(r"^doi:\s*", "", s, flags=re.IGNORECASE).strip()
    return s.lower()


def _bartlett_stat(dfs: list[int], sds: list[float]) -> float:
    k = len(dfs)
    df_tot = sum(dfs)
    var_pool = sum(d * (s * s) for d, s in zip(dfs, sds)) / df_tot
    if var_pool <= 0.0:
        return 0.0
    c_corr = 1.0 + (sum(1.0 / d for d in dfs) - 1.0 / df_tot) / (3.0 * (k - 1))
    num = df_tot * math.log(var_pool) - sum(d * math.log(max(1e-30, s * s)) for d, s in zip(dfs, sds))
    return max(0.0, num / c_corr)


def _verify_variance_hyper_uniformity(
    groups: list[dict[str, Any]],
    sd_decimals: int = 2,
    independent_groups: bool = True,
    alpha_tail: float = 0.0005,
) -> dict[str, Any]:
    if len(groups) < 3:
        raise ValueError("variance_hyper_uniformity requires at least 3 independent groups")
    if sd_decimals < 1 or sd_decimals > 6:
        raise ValueError("sd_decimals must be between 1 and 6")

    dfs: list[int] = []
    sds: list[float] = []
    labels: list[str] = []
    for idx, g in enumerate(groups):
        n = int(g["n"])
        sd = float(g["sd"])
        if n < 4:
            raise ValueError(f"Group {idx + 1} has n={n} < 4")
        if sd <= 0.0:
            raise ValueError(f"Group {idx + 1} has non-positive sd={sd}")
        dfs.append(n - 1)
        sds.append(sd)
        labels.append(str(g.get("label") or f"group_{idx + 1}"))

    k = len(dfs)
    b_rep = _bartlett_stat(dfs, sds)
    p_left_rep = float(stats.chi2.cdf(b_rep, k - 1))

    # Adversarial rounding-corner upper bound on Bartlett B
    half_ulp = 0.5 * (10.0 ** (-sd_decimals))
    b_max = b_rep
    if k <= 12:
        for signs in itertools.product((-1.0, 1.0), repeat=k):
            adj = [max(1e-6, s + sg * half_ulp) for s, sg in zip(sds, signs)]
            b_val = _bartlett_stat(dfs, adj)
            if b_val > b_max:
                b_max = b_val
    else:
        order = sorted(range(k), key=lambda i: sds[i])
        for split in range(1, k):
            adj = list(sds)
            for idx_pos, orig_i in enumerate(order):
                delta = -half_ulp if idx_pos < split else half_ulp
                adj[orig_i] = max(1e-6, sds[orig_i] + delta)
            b_val = _bartlett_stat(dfs, adj)
            if b_val > b_max:
                b_max = b_val

    p_left_guarded = float(stats.chi2.cdf(b_max, k - 1))
    anomaly = bool(independent_groups) and (p_left_guarded < alpha_tail)

    return {
        "check_type": "synthetic_data_forensics",
        "mode": "variance_hyper_uniformity",
        "group_count": k,
        "labels": labels,
        "sd_decimals": sd_decimals,
        "independent_groups": bool(independent_groups),
        "bartlett_b_reported": round(b_rep, 6),
        "p_left_reported": round(p_left_rep, 8),
        "bartlett_b_max_rounding": round(b_max, 6),
        "p_left_rounding_guarded": round(p_left_guarded, 8),
        "alpha_tail": alpha_tail,
        "feasible": not anomaly,
        "verdict_code": "SYNTHETIC_DATA_DISPERSION_ANOMALY" if anomaly else "REPRODUCED_CLEAN",
    }


def _is_bernoulli_sd(mean_v: float, sd_v: float, sd_decimals: int) -> bool:
    tol = 1.5 * (10.0 ** (-sd_decimals))
    if 0.0 < mean_v < 1.0:
        if abs(sd_v - math.sqrt(mean_v * (1.0 - mean_v))) <= tol:
            return True
    if 0.0 < mean_v < 100.0:
        p = mean_v / 100.0
        if abs(sd_v - 100.0 * math.sqrt(p * (1.0 - p))) <= max(tol, 0.05):
            return True
    return False


def _verify_cloned_summary_tuples(
    cells: list[dict[str, Any]],
    mean_decimals: int = 2,
    sd_decimals: int = 2,
    alpha_tail: float = 0.0001,
) -> dict[str, Any]:
    if len(cells) < 4:
        raise ValueError("cloned_summary_tuples requires at least 4 cells")
    if mean_decimals < 2 or sd_decimals < 2:
        raise ValueError("cloned_summary_tuples requires mean_decimals >= 2 and sd_decimals >= 2")

    q_m = Decimal(f"1e-{mean_decimals}")
    q_s = Decimal(f"1e-{sd_decimals}")
    w_m = 10.0 ** (-mean_decimals)
    w_s = 10.0 ** (-sd_decimals)

    valid_cells: list[dict[str, Any]] = []
    skipped_bernoulli = 0
    for idx, c in enumerate(cells):
        n = int(c["n"])
        if n < 3:
            continue
        try:
            m_dec = Decimal(str(c["mean"])).quantize(q_m, rounding=ROUND_HALF_UP)
            s_dec = Decimal(str(c["sd"])).quantize(q_s, rounding=ROUND_HALF_UP)
        except InvalidOperation as exc:
            raise ValueError(f"Invalid decimal in cell {idx + 1}: {exc}") from exc
        mf, sf = float(m_dec), float(s_dec)
        if sf <= 0.0:
            continue
        if _is_bernoulli_sd(mf, sf, sd_decimals):
            skipped_bernoulli += 1
            continue
        valid_cells.append(
            {
                "label": str(c.get("label") or f"cell_{idx + 1}"),
                "n": n,
                "mean_q": str(m_dec),
                "sd_q": str(s_dec),
                "mean_f": mf,
                "sd_f": sf,
            }
        )

    m_count = len(valid_cells)
    if m_count < 4:
        return {
            "check_type": "synthetic_data_forensics",
            "mode": "cloned_summary_tuples",
            "valid_cell_count": m_count,
            "skipped_bernoulli": skipped_bernoulli,
            "excess_duplicates": 0,
            "duplicate_groups": [],
            "p_collision_upper": 1.0,
            "feasible": True,
            "verdict_code": "REPRODUCED_CLEAN",
        }

    by_tuple: dict[tuple[str, str], list[str]] = {}
    p_cells: list[float] = []
    for vc in valid_cells:
        key = (vc["mean_q"], vc["sd_q"])
        by_tuple.setdefault(key, []).append(vc["label"])
        se_m = vc["sd_f"] / math.sqrt(vc["n"])
        se_s = vc["sd_f"] / math.sqrt(2.0 * max(1, vc["n"] - 1))
        pm = min(0.25, w_m / max(1e-9, math.sqrt(2.0 * math.pi) * se_m))
        ps = min(0.25, w_s / max(1e-9, math.sqrt(2.0 * math.pi) * se_s))
        p_cells.append(pm * ps)

    dup_groups = [
        {"mean": k[0], "sd": k[1], "count": len(lbls), "labels": lbls}
        for k, lbls in sorted(by_tuple.items())
        if len(lbls) >= 2
    ]
    excess_dups = sum(g["count"] - 1 for g in dup_groups)

    # Exact mathematical upper bound on expected pairwise collisions:
    # For independent discrete variables X_i, X_j, P(X_i = X_j) <= min(max_b P(X_i=b), max_b P(X_j=b)).
    p_capped = [min(0.05, p) for p in p_cells]
    p_max = max(p_capped)
    lam = 0.0
    for i in range(m_count):
        pi = p_capped[i]
        for j in range(i + 1, m_count):
            pj = p_capped[j]
            lam += pi if pi <= pj else pj
    p_upper = float(stats.poisson.sf(excess_dups - 1, lam)) if excess_dups >= 1 else 1.0
    p_upper = min(1.0, max(0.0, p_upper))

    min_req = 1 if (mean_decimals >= 3 and sd_decimals >= 3) else 2
    anomaly = (excess_dups >= min_req) and (p_upper < alpha_tail)

    return {
        "check_type": "synthetic_data_forensics",
        "mode": "cloned_summary_tuples",
        "valid_cell_count": m_count,
        "skipped_bernoulli": skipped_bernoulli,
        "mean_decimals": mean_decimals,
        "sd_decimals": sd_decimals,
        "excess_duplicates": excess_dups,
        "duplicate_groups": dup_groups,
        "p_cell_max_upper": round(p_max, 8),
        "expected_collisions_upper": round(lam, 6),
        "p_collision_upper": round(p_upper, 10),
        "alpha_tail": alpha_tail,
        "feasible": not anomaly,
        "verdict_code": "SYNTHETIC_DATA_DISPERSION_ANOMALY" if anomaly else "REPRODUCED_CLEAN",
    }


def _verify_terminal_digit_anomaly(
    values: list[str],
    min_decimals: int = 2,
    alpha_tail: float = 0.0005,
) -> dict[str, Any]:
    if min_decimals < 2 or min_decimals > 6:
        raise ValueError("min_decimals must be between 2 and 6")

    valid_tokens: list[str] = []
    for raw in values:
        tok = str(raw).strip()
        m = DECIMAL_TOKEN_RE.fullmatch(tok)
        if m and len(m.group(1)) >= min_decimals:
            # Require at least 3 significant digits (e.g. 1.23, 12.34, 0.123) so 1-sig-fig
            # standard errors like 0.04/0.05/0.06 cannot falsely trigger terminal-digit tests.
            sig = tok.lstrip("-0.").replace(".", "")
            if len(sig) >= 3:
                valid_tokens.append(tok)

    m_count = len(valid_tokens)
    if m_count < 40:
        raise ValueError(f"terminal_digit_anomaly requires at least 40 qualifying decimal strings, got {m_count}")

    counts = [0] * 10
    for tok in valid_tokens:
        counts[int(tok[-1])] += 1

    expected = m_count / 10.0
    chi2_stat = sum(((c - expected) ** 2) / expected for c in counts)
    g_stat = 2.0 * sum(c * math.log(c / expected) for c in counts if c > 0)
    p_chi2 = float(stats.chi2.sf(chi2_stat, 9))
    p_g = float(stats.chi2.sf(g_stat, 9))
    anomaly = max(p_chi2, p_g) < alpha_tail

    return {
        "check_type": "synthetic_data_forensics",
        "mode": "terminal_digit_anomaly",
        "sample_size": m_count,
        "min_decimals": min_decimals,
        "digit_counts": {str(d): counts[d] for d in range(10)},
        "expected_per_digit": round(expected, 2),
        "chi2_stat": round(chi2_stat, 4),
        "p_chi2": round(p_chi2, 10),
        "g_stat": round(g_stat, 4),
        "p_g": round(p_g, 10),
        "alpha_tail": alpha_tail,
        "feasible": not anomaly,
        "verdict_code": "SYNTHETIC_DATA_DISPERSION_ANOMALY" if anomaly else "REPRODUCED_CLEAN",
    }


def verify_synthetic_data_forensics(mode: str, **kwargs: Any) -> dict[str, Any]:
    """Dispatch deterministic synthetic/fabricated tabular data forensics checks."""
    clean_mode = str(mode or "").strip().lower()
    if clean_mode == "variance_hyper_uniformity":
        return _verify_variance_hyper_uniformity(**kwargs)
    if clean_mode == "cloned_summary_tuples":
        return _verify_cloned_summary_tuples(**kwargs)
    if clean_mode == "terminal_digit_anomaly":
        return _verify_terminal_digit_anomaly(**kwargs)
    raise ValueError(f"Unsupported synthetic_data_forensics mode: {mode!r}")


def _content_words(text: str) -> set[str]:
    toks = re.findall(r"[a-z0-9]+", _strip_accents(text).lower())
    return {t for t in toks if len(t) >= 4 and t not in TITLE_STOPWORDS}


def verify_citation_forensics(
    cited_entry_quote: str,
    cited_doi: str,
    claimed_author_surnames: list[str],
    claimed_title: str,
    canonical_openalex_obj: dict[str, Any],
) -> dict[str, Any]:
    """Deterministically verify whether a cited DOI resolves to disjoint authors and an unrelated title."""
    norm_cited = _norm_doi(cited_doi)
    if not norm_cited or norm_cited not in cited_entry_quote.lower():
        raise ValueError(f"cited_doi {norm_cited!r} not found verbatim inside cited_entry_quote")

    actual_doi = _norm_doi(str(canonical_openalex_obj.get("doi") or ""))
    if actual_doi != norm_cited:
        raise ValueError(f"Canonical OpenAlex snapshot DOI {actual_doi!r} != cited_doi {norm_cited!r}")

    claimed_surs = {
        re.sub(r"[^a-z]", "", _strip_accents(s).lower())
        for s in claimed_author_surnames
        if str(s or "").strip()
    }
    claimed_surs.discard("")
    if not claimed_surs:
        raise ValueError("claimed_author_surnames must contain at least one surname")

    actual_authors = canonical_openalex_obj.get("authors") or []
    actual_surs: set[str] = set()
    for a in actual_authors:
        name = str(a.get("name") or "") if isinstance(a, dict) else str(a or "")
        parts = re.findall(r"[a-z]+", _strip_accents(name).lower())
        if parts:
            actual_surs.add(parts[-1])

    actual_title = str(canonical_openalex_obj.get("title") or "").strip()
    shared_surs = sorted(claimed_surs & actual_surs)

    w_claimed = _content_words(claimed_title)
    w_actual = _content_words(actual_title)
    union = w_claimed | w_actual
    jaccard = round(len(w_claimed & w_actual) / len(union), 4) if union else 0.0

    mismatch_confirmed = (
        len(actual_title) >= 10
        and len(actual_surs) >= 1
        and len(shared_surs) == 0
        and jaccard < 0.10
    )

    return {
        "check_type": "citation_forensics",
        "cited_doi": norm_cited,
        "claimed_surnames": sorted(claimed_surs),
        "actual_surnames": sorted(actual_surs),
        "shared_surnames": shared_surs,
        "claimed_title": claimed_title,
        "actual_title": actual_title,
        "title_jaccard": jaccard,
        "feasible": not mismatch_confirmed,
        "verdict_code": "PHANTOM_OR_MISMATCHED_CITATION" if mismatch_confirmed else "REPRODUCED_CLEAN",
    }


def _extract_cell_mean_sd(cell_text: str) -> tuple[str, str] | None:
    txt = cell_text.replace("\u2212", "-").replace("\u2013", "-").strip()
    m = MEAN_SD_PM_RE.search(txt)
    if m:
        return m.group(1), m.group(2)
    m2 = MEAN_SD_PAREN_RE.search(txt)
    if m2:
        # Exclude likely count (%) or median (IQR)
        if "%" not in txt and "-" not in m2.group(2):
            return m2.group(1), m2.group(2)
    return None


def _decimals_of(s: str) -> int:
    return len(s.split(".", 1)[1]) if "." in s else 0


def extract_jats_table_forensic_leads(xml_bytes: bytes) -> dict[str, Any]:
    """Parse all JATS XML <table-wrap> elements and screen for synthetic/impossible tabular data leads."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    full_text = " ".join(" ".join(root.itertext()).split())
    is_rct = bool(re.search(r"\b(?:randomi[sz]ed|allocation|placebo|control group|intervention group)\b", full_text, re.IGNORECASE))

    variance_leads: list[dict[str, Any]] = []
    cloned_leads: list[dict[str, Any]] = []
    carlisle_leads: list[dict[str, Any]] = []
    bounded_leads: list[dict[str, Any]] = []
    grim_leads: list[dict[str, Any]] = []
    all_summary_tokens: list[str] = []
    tables_parsed = 0

    for tw in root.xpath(".//table-wrap"):
        tables_parsed += 1
        tid = str(tw.get("id") or f"table_{tables_parsed}")
        label = " ".join(" ".join(n.itertext()) for n in tw.xpath("./label")).strip() or tid
        caption = " ".join(" ".join(n.itertext()) for n in tw.xpath("./caption")).strip()
        foot = " ".join(" ".join(n.itertext()) for n in tw.xpath(".//table-wrap-foot")).strip()
        table_ctx = f"{label} {caption} {foot}"

        # Extract column header sample sizes n = ... and detect separate Mean / SD column pairs
        col_ns: dict[int, int] = {}
        header_labels: dict[int, str] = {}
        mean_col_idxs: list[int] = []
        sd_col_idxs: list[int] = []
        for tr in tw.xpath(".//thead//tr"):
            cells = tr.xpath("./th|./td")
            for ci, cell in enumerate(cells):
                ctxt = " ".join(" ".join(cell.itertext()).split())
                if ctxt:
                    header_labels[ci] = f"{header_labels.get(ci, '')} {ctxt}".strip()[:64]
                m_n = HEADER_N_RE.search(ctxt)
                if m_n:
                    nv = int(m_n.group(1).replace(",", ""))
                    if 4 <= nv <= 10000000:
                        col_ns[ci] = nv
                cl = ctxt.lower().strip(" .()")
                if cl in ("m", "mean", "means") or re.fullmatch(r"mean\s*\([^)]*\)", cl):
                    if ci not in mean_col_idxs:
                        mean_col_idxs.append(ci)
                elif cl in ("sd", "s.d.", "std", "std.", "std dev", "standard deviation"):
                    if ci not in sd_col_idxs:
                        sd_col_idxs.append(ci)

        # Pair adjacent (Mean, SD) columns when tables split Mean and SD into separate <td> cells
        paired_mean_sd_cols: list[tuple[int, int]] = []
        for mc in mean_col_idxs:
            if (mc + 1) in sd_col_idxs:
                paired_mean_sd_cols.append((mc, mc + 1))

        # Global table N fallback from caption/footnotes when Mean/SD columns lack per-column n=
        table_global_n: int | None = None
        m_gn = HEADER_N_RE.search(table_ctx)
        if m_gn:
            gnv = int(m_gn.group(1).replace(",", ""))
            if 4 <= gnv <= 10000000:
                table_global_n = gnv

        # Also check first 2 tbody rows if they look like sample-size rows
        body_rows = tw.xpath(".//tbody//tr")
        for tr in body_rows[:2]:
            cells = tr.xpath("./th|./td")
            if not cells:
                continue
            r0 = " ".join(" ".join(cells[0].itertext()).split()).lower()
            if r0 in ("n", "n", "sample size", "participants", "subjects"):
                for ci, cell in enumerate(cells[1:], start=1):
                    ctxt = " ".join(" ".join(cell.itertext()).split()).replace(",", "")
                    if ctxt.isdigit() and 4 <= int(ctxt) <= 10000000:
                        col_ns[ci] = int(ctxt)

        # Detect explicit bounded scale cues in table context
        scale_bounds: tuple[int, int] | None = None
        m_sc = SCALE_BOUNDS_RE.search(table_ctx)
        if m_sc:
            if m_sc.group(3):
                scale_bounds = (1, int(m_sc.group(3)))
            elif m_sc.group(1) and m_sc.group(2):
                lo, hi = int(m_sc.group(1)), int(m_sc.group(2))
                if 0 <= lo < hi <= 100:
                    scale_bounds = (lo, hi)

        integer_cue = bool(
            re.search(r"\b(?:Likert|single[- ]item|integer|number of|count|days|episodes|score\s*\(\d)\b", table_ctx, re.IGNORECASE)
        )

        table_cells_2dec: list[dict[str, Any]] = []
        carlisle_vars: list[dict[str, Any]] = []

        for ri, tr in enumerate(body_rows):
            cells = tr.xpath("./th|./td")
            if len(cells) < 2:
                continue
            row_lbl = " ".join(" ".join(cells[0].itertext()).split())[:64]
            row_groups: list[dict[str, Any]] = []
            # Check explicit row-level n if table has an 'N' column or '(n=...)' in row label
            row_n: int | None = None
            m_rn = HEADER_N_RE.search(row_lbl)
            if m_rn:
                rnv = int(m_rn.group(1).replace(",", ""))
                if 4 <= rnv <= 10000000:
                    row_n = rnv

            # 1. Single-cell 'mean ± SD' or 'mean (SD)' extraction
            extracted_pairs: list[tuple[int, str, str]] = []
            for ci, cell in enumerate(cells[1:], start=1):
                hl_lc = header_labels.get(ci, "").lower()
                if re.search(r"\b(?:total|overall|all patients|all participants)\b", hl_lc):
                    continue
                ctxt = " ".join(" ".join(cell.itertext()).split())
                pair = _extract_cell_mean_sd(ctxt)
                if pair:
                    extracted_pairs.append((ci, pair[0], pair[1]))

            # 2. Split-column (Mean, SD) extraction when single-cell regex found none
            if not extracted_pairs and paired_mean_sd_cols:
                for mc, sc in paired_mean_sd_cols:
                    if mc < len(cells) and sc < len(cells):
                        mt = " ".join(" ".join(cells[mc].itertext()).split()).replace("\u2212", "-")
                        st = " ".join(" ".join(cells[sc].itertext()).split()).replace("\u2212", "-")
                        if DECIMAL_TOKEN_RE.fullmatch(mt) and DECIMAL_TOKEN_RE.fullmatch(st):
                            extracted_pairs.append((mc, mt, st))

            for ci, m_s, sd_s in extracted_pairs:
                md, sdd = _decimals_of(m_s), _decimals_of(sd_s)
                mf, sf = float(m_s), float(sd_s)
                if sf <= 0.0:
                    continue
                if md >= 2:
                    all_summary_tokens.append(m_s)
                if sdd >= 2:
                    all_summary_tokens.append(sd_s)
                n_val = col_ns.get(ci) or row_n or table_global_n
                if n_val is not None:
                    g_lbl = f"{row_lbl} | {header_labels.get(ci, f'col_{ci}')}"
                    row_groups.append({"label": g_lbl, "n": n_val, "mean": m_s, "sd": sd_s, "md": md, "sdd": sdd})
                    if md >= 2 and sdd >= 2:
                        table_cells_2dec.append({"label": g_lbl, "n": n_val, "mean": m_s, "sd": sd_s, "md": md, "sdd": sdd})

                    # Bounded scale Popoviciu / Bhatia-Davis hard upper bound check
                    if scale_bounds is not None and scale_bounds[0] < mf < scale_bounds[1]:
                        lo, hi = scale_bounds
                        max_sd = math.sqrt((hi - mf) * (mf - lo) * n_val / max(1, n_val - 1))
                        if sf > max_sd + 0.5 * (10.0 ** (-sdd)) + 1e-6:
                            bounded_leads.append(
                                {
                                    "table_id": tid,
                                    "label": g_lbl,
                                    "n": n_val,
                                    "mean": m_s,
                                    "sd": sd_s,
                                    "scale": [lo, hi],
                                    "max_possible_sd": round(max_sd, 4),
                                }
                            )

                    # GRIM/GRIMMER lead screening on small-N integer/single-item tables
                    if integer_cue and 5 <= n_val <= 80 and md == 2:
                        gr = verify_grim(n=n_val, reported_mean=m_s, decimals=md, items_per_score=1)
                        if not gr["feasible"]:
                            grim_leads.append(
                                {
                                    "table_id": tid,
                                    "label": g_lbl,
                                    "n": n_val,
                                    "mean": m_s,
                                    "sd": sd_s,
                                    "check": "grim",
                                }
                            )
                        elif sdd == 2 and n_val <= 60:
                            gmr = verify_grimmer(n=n_val, reported_mean=m_s, reported_sd=sd_s, mean_decimals=md, sd_decimals=sdd, items_per_score=1)
                            if not gmr["feasible"]:
                                grim_leads.append(
                                    {
                                        "table_id": tid,
                                        "label": g_lbl,
                                        "n": n_val,
                                        "mean": m_s,
                                        "sd": sd_s,
                                        "check": "grimmer",
                                    }
                                )

            # Variance hyper-uniformity across K >= 3 columns in the same row
            if len(row_groups) >= 3:
                min_sdd = min(g["sdd"] for g in row_groups)
                if min_sdd >= 2:
                    try:
                        vres = _verify_variance_hyper_uniformity(
                            [{"label": g["label"], "n": g["n"], "mean": g["mean"], "sd": g["sd"]} for g in row_groups],
                            sd_decimals=min_sdd,
                            independent_groups=True,
                        )
                        if vres["verdict_code"] != "REPRODUCED_CLEAN":
                            variance_leads.append({"table_id": tid, "row": row_lbl, **vres})
                    except Exception:
                        pass

            # Collect 2-arm continuous baseline rows for Carlisle check
            if len(row_groups) == 2 and is_rct and re.search(r"\b(?:baseline|table\s*1|demographic|characteristic)\b", table_ctx, re.IGNORECASE):
                g1, g2 = row_groups[0], row_groups[1]
                carlisle_vars.append(
                    {
                        "name": row_lbl or f"row_{ri + 1}",
                        "type": "continuous",
                        "n1": g1["n"],
                        "mean1": float(g1["mean"]),
                        "sd1": float(g1["sd"]),
                        "n2": g2["n"],
                        "mean2": float(g2["mean"]),
                        "sd2": float(g2["sd"]),
                    }
                )

        # Cloned multi-decimal (mean, SD) tuples inside this table
        if len(table_cells_2dec) >= 4:
            min_md = min(c["md"] for c in table_cells_2dec)
            min_sdd = min(c["sdd"] for c in table_cells_2dec)
            if min_md >= 2 and min_sdd >= 2:
                try:
                    cres = _verify_cloned_summary_tuples(
                        table_cells_2dec,
                        mean_decimals=min_md,
                        sd_decimals=min_sdd,
                    )
                    if cres["verdict_code"] != "REPRODUCED_CLEAN":
                        cloned_leads.append({"table_id": tid, "caption": caption[:120], **cres})
                except Exception:
                    pass

        # Carlisle-Stouffer baseline check on Table 1
        if len(carlisle_vars) >= 4:
            try:
                bl = verify_baseline_table_carlisle(carlisle_vars)
                if bl["verdict_code"] != "REPRODUCED_CLEAN":
                    carlisle_leads.append({"table_id": tid, "caption": caption[:120], **bl})
            except Exception:
                pass

    terminal_digit_leads: list[dict[str, Any]] = []
    if len(all_summary_tokens) >= 40:
        try:
            td = _verify_terminal_digit_anomaly(all_summary_tokens, min_decimals=2)
            if td["verdict_code"] != "REPRODUCED_CLEAN":
                terminal_digit_leads.append(td)
        except Exception:
            pass

    total_flagged = (
        len(variance_leads)
        + len(cloned_leads)
        + len(terminal_digit_leads)
        + len(carlisle_leads)
        + len(bounded_leads)
        + len(grim_leads)
    )
    return {
        "tables_parsed": tables_parsed,
        "summary_decimal_tokens_count": len(all_summary_tokens),
        "total_flagged": total_flagged,
        "variance_hyper_uniformity_leads": variance_leads[:10],
        "cloned_tuple_leads": cloned_leads[:10],
        "terminal_digit_leads": terminal_digit_leads[:5],
        "carlisle_baseline_leads": carlisle_leads[:5],
        "bounded_scale_leads": bounded_leads[:10],
        "grim_grimmer_leads": grim_leads[:15],
    }

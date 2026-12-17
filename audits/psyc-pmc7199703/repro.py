import json
import math
import os
import re
from pathlib import Path
from lxml import etree
from scipy import stats


def _find_file(fname: str) -> Path:
    candidates = [Path.cwd() / fname]
    env_dir = os.environ.get("AUDIT_CACHE_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / fname)
    here = Path(__file__).resolve()
    cand_wt = here.parents[2] / ".desk" / "cache" / "psyc-pmc7199703" / fname
    candidates.append(cand_wt)
    for p in candidates:
        if p.is_file():
            return p
    raise FileNotFoundError(f"Could not find {fname} in {candidates}")


def _audit_regression_table(xml_path: Path) -> dict:
    root = etree.fromstring(xml_path.read_bytes(), parser=etree.XMLParser(recover=True))
    tw = root.xpath(".//table-wrap[@id='t0005']")[0]
    total_cells = 0
    out_of_ci = []
    asymmetric_ci = []
    star_ci_mismatch = []
    max_sym_asym = 0.0

    for r_idx, tr in enumerate(tw.xpath(".//tbody/tr"), 1):
        cells = [" ".join(" ".join(td.itertext()).split()) for td in tr.xpath("./th|./td")]
        row_lbl = cells[0] if cells else f"row_{r_idx}"
        for c_idx, cell in enumerate(cells):
            m = re.match(r"([−-]?\d+\.\d+)(\*?)\s*\(\s*([−-]?\d+\.\d+)\s*;\s*([−-]?\d+\.\d+)\s*\)", cell)
            if not m:
                continue
            total_cells += 1
            b = float(m.group(1).replace("−", "-"))
            star = m.group(2) == "*"
            lo = float(m.group(3).replace("−", "-"))
            hi = float(m.group(4).replace("−", "-"))
            mid = 0.5 * (lo + hi)
            asym = abs(mid - b)
            zero_in_ci = (lo <= 0.0 <= hi)

            if not (lo - 1e-9 <= b <= hi + 1e-9):
                out_of_ci.append({"row": row_lbl, "col": c_idx, "beta": b, "ci": [lo, hi]})
            if asym > 0.005:
                asymmetric_ci.append({"row": row_lbl, "col": c_idx, "beta": b, "mid": round(mid, 4), "asym": round(asym, 4)})
            else:
                max_sym_asym = max(max_sym_asym, asym)
            if star == zero_in_ci:
                star_ci_mismatch.append({"row": row_lbl, "col": c_idx, "cell": cell, "star": star, "zero_in_ci": zero_in_ci})

    # Remaining 45 symmetric cells (48 total minus 3 asymmetric cells)
    return {
        "total_cells": total_cells,
        "out_of_ci_count": len(out_of_ci),
        "asymmetric_ci_count": len(asymmetric_ci),
        "star_ci_mismatch_count": len(star_ci_mismatch),
        "remaining_max_asym": round(max_sym_asym, 4),
    }


def _welch_t(m1: float, sd1: float, n1: int, m2: float, sd2: float, n2: int) -> tuple[float, float, float]:
    se = math.sqrt((sd1 ** 2) / n1 + (sd2 ** 2) / n2)
    tval = (m1 - m2) / se
    df = ((sd1 ** 2) / n1 + (sd2 ** 2) / n2) ** 2 / (
        ((sd1 ** 2) / n1) ** 2 / (n1 - 1) + ((sd2 ** 2) / n2) ** 2 / (n2 - 1)
    )
    pval = float(2.0 * stats.t.sf(abs(tval), df=df))
    return round(tval, 3), round(df, 1), pval


def main() -> None:
    p_main = _find_file("PMC7199703_fullText.xml")
    p_corr = _find_file("PMC7700008_fullText.xml")

    t_main = _audit_regression_table(p_main)
    t_corr = _audit_regression_table(p_corr)

    # Demographic and PPE count/percentage arithmetic in Table 1
    marital_counts = [114, 57, 61, 69, 3]
    ppe_counts = [14, 45, 89, 78, 66]

    # Welch t-tests against published Iranian SF-12 comparator samples
    # Montazeri 2009 (PMC2749829): N=5587, PCS=50.1 (8.5), MCS=46.3 (10.4)
    # Montazeri 2011 (PMC3063185): N=3685, PCS=42.3 (11.4), MCS=44.6 (11.9)
    t09_p, df09_p, p09_p = _welch_t(40.7, 7.0, 304, 50.1, 8.5, 5587)
    t09_m, df09_m, p09_m = _welch_t(26.3, 7.5, 304, 46.3, 10.4, 5587)
    t11_p, df11_p, p11_p = _welch_t(40.7, 7.0, 304, 42.3, 11.4, 3685)
    t11_m, df11_m, p11_m = _welch_t(26.3, 7.5, 304, 44.6, 11.9, 3685)

    out = {
        "table1_total_regression_cells": t_main["total_cells"],
        "table1_out_of_ci_cells": t_main["out_of_ci_count"],
        "table1_ci_asymmetric_cells": t_main["asymmetric_ci_count"],
        "table1_star_ci_mismatch_cells": t_main["star_ci_mismatch_count"],
        "table1_remaining_45_max_asym": t_main["remaining_max_asym"],
        "corrigendum_total_regression_cells": t_corr["total_cells"],
        "corrigendum_out_of_ci_cells": t_corr["out_of_ci_count"],
        "corrigendum_ci_asymmetric_cells": t_corr["asymmetric_ci_count"],
        "corrigendum_star_ci_mismatch_cells": t_corr["star_ci_mismatch_count"],
        "marital_n_sum": sum(marital_counts),
        "marital_57_exact_pct": round(100.0 * 57 / 304, 4),
        "marital_61_exact_pct": round(100.0 * 61 / 304, 4),
        "ppe_n_sum": sum(ppe_counts),
        "ppe_missing_from_304": 304 - sum(ppe_counts),
        "welch_montazeri2009_pcs_t": t09_p,
        "welch_montazeri2009_mcs_t": t09_m,
        "welch_montazeri2011_pcs_t": t11_p,
        "welch_montazeri2011_pcs_p": round(p11_p, 6),
        "welch_montazeri2011_mcs_t": t11_m,
    }
    print(json.dumps({"declared_methods_run": out}, indent=2))


if __name__ == "__main__":
    main()

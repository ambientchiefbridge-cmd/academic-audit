#!/usr/bin/env python3
"""Deterministic reproduction script for ml-pmc7410828 (PMC7410828) over canonical JATS XML."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET


def _txt(el: ET.Element | None) -> str:
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def main() -> None:
    tree = ET.parse("PMC7410828_fullText.xml")
    root = tree.getroot()
    body_text = _txt(root.find(".//body"))
    full_text = _txt(root)
    abstract_text = _txt(root.find(".//abstract"))

    # 1. Table 1 non-control experiment counts across 23 assay rows
    tab1 = root.find(".//table-wrap[@id='Tab1']")
    table1_exp_counts: list[int] = []
    if tab1 is not None:
        for tr in tab1.findall(".//tbody/tr"):
            cells = [_txt(td) for td in tr.findall("td")]
            # Rows with numeric No. of experiments have an integer token in cells[-3]
            if len(cells) >= 3:
                cand = cells[-3].replace(",", "").strip()
                if cand.isdigit():
                    table1_exp_counts.append(int(cand))
    table1_exp_sum = sum(table1_exp_counts)

    # 2. Abstract / Main dataset counts: 4,834 human + 1,158 mouse = 5,992
    m_hm = re.search(r"\((\d[\d,]*)\s+using human tissues or cells and\s+(\d[\d,]*)\s+using mouse", body_text)
    human_exp = int(m_hm.group(1).replace(",", "")) if m_hm else 0
    mouse_exp = int(m_hm.group(2).replace(",", "")) if m_hm else 0
    m_abs = re.search(r"produced\s+(\d[\d,]*)\s+new experimental datasets", abstract_text)
    reported_total_exp = int(m_abs.group(1).replace(",", "")) if m_abs else 0

    # 3. Human cCRE group percentages: 15.3 + 72.1 + 3.7 + 6.1 + 2.8 = 100.0
    m_pcts = re.search(
        r"proximal and distal,\s*([\d.]+)%\s*and\s*([\d.]+)%\s*of human cCREs\).*?([\d.]+)%\s*of human cCREs.*?"
        r"([\d.]+)%\s*of human cCREs.*?([\d.]+)%\s*of human cCREs",
        body_text,
    )
    pct_values = [float(m_pcts.group(i)) for i in range(1, 6)] if m_pcts else []
    pct_sum = round(sum(pct_values), 4)

    # 4. Extended Data Fig. 2d GM12878 7-group cCRE partition sum vs 926,535
    m_gm = re.search(
        r"PLS,\s*red,\s*N\s*=\s*([\d,]+);\s*pELS,\s*orange,\s*N\s*=\s*([\d,]+);\s*"
        r"dELS,\s*yellow,\s*N\s*=\s*([\d,]+);\s*DNase[-–]H3K4me3,\s*pink,\s*N\s*=\s*([\d,]+);\s*"
        r"CTCF[-–]only,\s*blue,\s*N\s*=\s*([\d,]+);\s*DNase[-–]only,\s*green,\s*N\s*=\s*([\d,]+);\s*"
        r"low[-–]DNase,\s*grey,\s*N\s*=\s*([\d,]+)",
        full_text,
    )
    gm_counts = [int(m_gm.group(i).replace(",", "")) for i in range(1, 8)] if m_gm else []
    gm_sum = sum(gm_counts)

    m_tot = re.search(r"total of\s+([\d,]+)\s+cCREs in the human genome", full_text)
    reported_human_ccres = int(m_tot.group(1).replace(",", "")) if m_tot else 0

    # 5. Extended Data Fig. 4 dELS count 667,599 / 926,535 -> 72.0533%
    m_dels = re.search(r"cCRE[-–]dELSs\s*\(human:\s*([\d,]+)\s+and mouse:\s*([\d,]+)\)", full_text)
    human_dels = int(m_dels.group(1).replace(",", "")) if m_dels else 0
    dels_pct = round(100.0 * human_dels / reported_human_ccres, 4) if reported_human_ccres else 0.0

    # 6. Transgenic mouse assays: 51 + 50 + 50 = 151, 67/151 active
    m_tx = re.search(r"(\d+)\s+fragments for midbrain,\s*(\d+)\s+for hindbrain,\s*(\d+)\s+for limb", body_text)
    tx_counts = [int(m_tx.group(i)) for i in range(1, 4)] if m_tx else []
    m_tx_pos = re.search(r"Overall,\s*(\d+)\s+of the\s+(\d+)\s+tested cCREs", body_text)
    tx_pos = int(m_tx_pos.group(1)) if m_tx_pos else 0
    tx_den = int(m_tx_pos.group(2)) if m_tx_pos else 0

    # 7. Gaussian 95th percentile check: Phi(1.64)
    phi_164 = 0.5 * (1.0 + math.erf(1.64 / math.sqrt(2.0)))

    out = {
        "declared_methods_run": {
            "gm12878_ccre_total": gm_sum,
            "reported_human_ccres": reported_human_ccres,
            "gm12878_group_counts": gm_counts,
            "human_ccre_pct_sum": pct_sum,
            "human_dels_count": human_dels,
            "human_dels_pct": dels_pct,
            "table1_assay_rows": len(table1_exp_counts),
            "table1_noncontrol_exp_sum": table1_exp_sum,
            "human_plus_mouse_exp": human_exp + mouse_exp,
            "reported_total_exp": reported_total_exp,
            "transgenic_fragments_sum": sum(tx_counts),
            "transgenic_positive": tx_pos,
            "transgenic_tested": tx_den,
            "transgenic_positive_rate": round(tx_pos / tx_den, 6) if tx_den else 0.0,
            "gaussian_cdf_at_1_64": round(phi_164, 6),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()

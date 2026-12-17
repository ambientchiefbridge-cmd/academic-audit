#!/usr/bin/env python3
"""Deterministic verification of monomer stoichiometry, photopolymerization depth, Eq. (S2) scaling, and Table S1 cross-linking density."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader


def main() -> None:
    xml_path = Path("PMC6499595_fullText.xml")
    sm_path = Path("supp_sm_pdf.pdf")
    root = ET.parse(xml_path).getroot()
    xml_text = " ".join(" ".join(root.itertext()).split())

    reader = PdfReader(str(sm_path))
    sm_pages = [" ".join((pg.extract_text() or "").split()) for pg in reader.pages]

    # 1. Monomer weight-to-molar conversion (BPADA Mn=468, GMA=142.15 g/mol, BA=128.17 g/mol)
    mix_m = re.search(r"BPADA\s*\(\s*M\s*n\s*=\s*(\d+)\s*\).*?weight ratio of\s*(\d+):(\d+):(\d+)\s*or molar ratio of\s*(\d+):(\d+):(\d+)", xml_text)
    if not mix_m:
        raise RuntimeError("Could not parse monomer recipe from JATS XML")
    mn_bpada = float(mix_m.group(1))
    w_b, w_g, w_a = float(mix_m.group(2)), float(mix_m.group(3)), float(mix_m.group(4))
    rep_mol = (float(mix_m.group(5)), float(mix_m.group(6)), float(mix_m.group(7)))
    mols = [w_b / mn_bpada, w_g / 142.15, w_a / 128.17]
    tot_mol = sum(mols)
    calc_mol = [round(100.0 * m / tot_mol, 2) for m in mols]
    max_stoich_diff = max(abs(c - r) for c, r in zip(calc_mol, rep_mol))

    # 2. Beer-Lambert curing depth from JATS + SM Fig S4B parameters
    kin_m = re.search(r"K\s*and\s*\u03bc\s*0\s*values were determined to be\s*([0-9.]+)\s*cm\s*2.*?and\s*([0-9.]+)\s*mm\s*[\u2212\-]1", xml_text)
    if not kin_m:
        raise RuntimeError("Could not parse K and mu0 from JATS XML")
    k_val = float(kin_m.group(1))
    mu0_val = float(kin_m.group(2))
    sm_p7 = sm_pages[6]
    i0_m = re.search(r"G50\s*\(\s*([0-9.]+)\s*mW/cm\s*2\s*\)", sm_p7)
    if not i0_m:
        raise RuntimeError("Could not parse G50 intensity I0 from SM Fig. S4B")
    i0_g50 = float(i0_m.group(1))
    pc = 0.15
    cd_6s = (1.0 / mu0_val) * math.log((k_val * i0_g50 * 6.0) / (-math.log(1.0 - pc)))
    cd_40s = (1.0 / mu0_val) * math.log((k_val * i0_g50 * 40.0) / (-math.log(1.0 - pc)))

    # 3. Empirical Eq. (S2) evaluated on fractional grayscale g in [0, 1]
    s2_m = re.search(r"Brightness\s*=\s*([0-9.]+)\s*\u00d7\s*sin\(G\)\s*\+\s*([0-9.]+)\s*\u00d7\s*\(G\s*-\s*([0-9.]+)\)\s*2\s*-\s*([0-9.]+)", sm_pages[1])
    if not s2_m:
        raise RuntimeError("Could not parse Eq. (S2) from SM page 2")
    a_s2, b_s2, c_s2, d_s2 = map(float, s2_m.groups())
    rgb_g50_frac = 255.0 * (a_s2 * math.sin(0.50) + b_s2 * ((0.50 - c_s2) ** 2) - d_s2)
    bright_g50_pct = a_s2 * math.sin(50.0) + b_s2 * ((50.0 - c_s2) ** 2) - d_s2

    # 4. Table S1 modulus extraction + rubber-elasticity cross-linking density nu = Er / (3 R T) at T = 40 C (313.15 K)
    sm_p13 = sm_pages[12]
    g0_m = re.search(r"G0\s+1st\s+([0-9.]+)\u00b1[0-9.]+\s+[0-9.]+\u00b1\s*[0-9.]+\s+[0-9.]+\u00b1\s*[0-9.]+\s+2nd\s+([0-9.]+)\u00b1\s*[0-9.]+", sm_p13)
    g80_m = re.search(r"G80\s+1st\s+([0-9.]+)\u00b1[0-9.]+\s+[0-9.]+\u00b1\s*[0-9.]+\s+[0-9.]+\u00b1\s*[0-9.]+\s+2nd\s+([0-9.]+)\u00b1\s*[0-9.]+", sm_p13)
    g93_m = re.search(r"G93\s+2nd\s+([0-9.]+)\u00b1\s*[0-9.]+", sm_p13)
    if not (g0_m and g80_m and g93_m):
        raise RuntimeError("Could not parse G0/G80/G93 rows from Table S1")

    e1_g0 = float(g0_m.group(1))
    e2_g0 = float(g0_m.group(2))
    e1_g80 = float(g80_m.group(1))
    e2_g80 = float(g80_m.group(2))
    e2_g93 = float(g93_m.group(1))

    r_gas = 8.314462618
    t_rubbery = 313.15
    nu_g0_1st_k = (e1_g0 * 1e6) / (3.0 * r_gas * t_rubbery) / 1000.0
    nu_g80_1st_k = (e1_g80 * 1e6) / (3.0 * r_gas * t_rubbery) / 1000.0

    out = {
        "declared_methods_run": {
            "nu_g0_1st_stage_k_mol_m3": round(nu_g0_1st_k, 4),
            "nu_g80_1st_stage_k_mol_m3": round(nu_g80_1st_k, 4),
            "e1_g0_mpa": e1_g0,
            "e1_g80_mpa": e1_g80,
            "e2_g0_mpa": e2_g0,
            "e2_g80_mpa": e2_g80,
            "e2_g93_mpa": e2_g93,
            "molar_pct_calc": calc_mol,
            "max_stoich_diff_pct": round(max_stoich_diff, 3),
            "cure_depth_6s_mm": round(cd_6s, 4),
            "cure_depth_40s_mm": round(cd_40s, 4),
            "eq_s2_rgb_g50_frac": round(rgb_g50_frac, 1),
            "eq_s2_bright_g50_pct_literal": round(bright_g50_pct, 1),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()

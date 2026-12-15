# Audit Report: Subnational mapping of under-5 and neonatal mortality trends in India: the Global Burden of Disease Study 2000–17

- Work ID: `nutr-pmc7262604`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30471-2`
- PMCID: `PMC7262604`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the India State-Level Disease Burden Initiative systematic analysis of subnational under-5 mortality rate (U5MR) and neonatal mortality rate (NMR) trends in India from 2000 to 2017, published in The Lancet (DOI `10.1016/s0140-6736(20)30471-2`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7262604`), hashed via SHA-256 in `source_snapshot.json`.

All numerical values reported below are printed values unless labelled as derived. The paper analyses 31 geographical units in India (29 states, Delhi, and other union territories combined) grouped into low, middle, and high Socio-demographic Index (SDI) strata, alongside 723 districts aggregated from 5 x 5 km grids. The JATS file contains one table (`tbl1`) and five figure entries. No figure image was digitized, and no supplementary appendix file was audited.

## Audited Claims & Verbatim Quotes

Four printed claims in the Results section (`.//sec[@id='cesec100']`) were anchored verbatim in `proof.json`. First, the state-level correlation statement reads: "A significant inverse correlation was observed between the SDI of states and U5MR ( r = -0·77; p<0·0001) and NMR ( r = -0·76; p<0·0001) in 2017." Second, the district U5MR threshold summary reads: "U5MR was 40 or more per 1000 livebirths in 275 (88%) of the 312 districts in the low SDI states, in 41 (18%) of the 233 districts in the middle SDI states, and in four (2%) of the 176 districts in the high SDI states ( appendix pp 101-109 )." Third, the district NMR threshold summary reads: "NMR was 20 or more in 291 (93%) of the 312 districts in the low SDI states, in 81 (35%) of the 233 districts in the middle SDI states, and in 23 (13%) of the 176 districts in the high SDI states ( appendix pp 109-118 )." The Methods section (`.//sec[@id='cesec20']`) specifies Pearson correlation across continuous state distributions and defines the three SDI strata.

## Deterministic Forensic Verification

Four checks were executed with the repository's deterministic forensic kernel.

1. `chk-nhst-sdi-u5mr` (`nhst`, Pearson `r`). With 31 state and union-territory units (`df1 = 29`, `tails = 2`), `r = -0.77` yields a derived `t` statistic of `-6.50` and an exact two-sided `p = 4.07e-7`, matching the printed `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-nhst-sdi-nmr` (`nhst`, Pearson `r`). With 31 units (`df1 = 29`, `tails = 2`), `r = -0.76` yields a derived `t` statistic of `-6.30` and an exact two-sided `p = 7.05e-7`, matching the printed `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-districts-u5mr-40` (`contingency`). Across the three SDI strata (`312`, `233`, and `176` districts; sum `721`), the counts `275`, `41`, and `4` reproduce the printed integer percentages (`88.1% -> 88%`, `17.6% -> 18%`, and `2.3% -> 2%`) at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-districts-nmr-20` (`contingency`). Across the same strata (`312`, `233`, and `176`), the counts `291`, `81`, and `23` reproduce the printed integer percentages (`93.3% -> 93%`, `34.8% -> 35%`, and `13.1% -> 13%`) at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the four kernel checks alongside the Table 1 rate-of-change audit conducted outside the kernel. For the two Pearson correlations, any `|r| >= 0.640` at `df = 29` satisfies `p < 0.0001`, so the printed `r = -0.77` and `r = -0.76` sit well inside the threshold. For the district percentages, each stratum denominator (`312`, `233`, `176`) uniquely reproduces the printed integer rates within a `±0.5` percentage-point rounding window.

## Falsification Checks & Alternative Explanations

Discrepancy observed outside kernel scope (Table 1 annual rate of change column): In Table 1 (`tbl1`), the column `U5MR per 1000 livebirths — Annual rate of change, 2000–10` exhibits a 14-state permutation mismatch across an alphabetical subset of geographical units (`Andhra Pradesh`, `Arunachal Pradesh`, `Assam`, `Bihar`, `Chhattisgarh`, `Delhi`, `Odisha`, `Punjab`, `Rajasthan`, `Sikkim`, `Tamil Nadu`, `Telangana`, `Tripura`, and `Union Territories other than Delhi`). In each of these 14 rows, the printed 2000–10 U5MR annual rate of change does not match the compound annual rate derived from that row's printed 2000 and 2010 U5MR values, and instead matches the derived rate of the preceding unit in that alphabetical subset. For example, Bihar reports 2000 U5MR `88.8` and 2010 U5MR `60.3` (derived annual rate `-3.80%`), whereas Table 1 prints `-1.95%` (Assam's derived rate of `-1.96%` from `87.6` to `71.9`); Assam prints `-5.82%` (Arunachal Pradesh's derived rate of `-5.81%`); and Odisha prints `-5.75%` (Delhi's derived rate of `-5.75%`). By contrast, the `U5MR 2010–17`, `U5MR 2000–17`, and `NMR 2000–10` rate-of-change columns reproduce cleanly across all 31 units, while Goa's `NMR 2010–17` rate prints `-3.50%` against `-3.29%` derived from rounded `8.3` to `6.6`. In addition, the three SDI-group district denominators (`312 + 233 + 176 = 721`) fall 2 short of the `723` total districts stated elsewhere in Results, without an explicit explanation of the two-district difference in the main text. Because the repository's trusted kernel has no compound-annual-rate-of-change module, these observations are documented outside the counted kernel checks.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the four deterministic checks recorded in `proof.json`. It does not validate the underlying Bayesian geospatial GBD 2017 mortality models, the 95% uncertainty intervals, or the supplementary appendix tables. Because the 14-state column misalignment in Table 1 (`U5MR 2000–10` annual rate of change) falls outside the 41 built-in kernel check types, it is reported here as an uncounted discrepancy rather than a kernel-confirmed defect.

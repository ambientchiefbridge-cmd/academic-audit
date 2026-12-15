# Audit Report: Risk of myocarditis and pericarditis after the COVID-19 mRNA vaccination in the USA: a cohort study in claims databases

- Work ID: `nutr-pmc9183215`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00791-7`
- PMCID: `PMC9183215`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2022 retrospective cohort study by Wong and colleagues published in The Lancet (DOI `10.1016/s0140-6736(22)00791-7`, PMCID `PMC9183215`, 193 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc9183215`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed in the XML unless marked as derived. The study evaluates myocarditis or pericarditis events occurring 1–7 days after BNT162b2 or mRNA-1273 vaccination among 15,148,369 insured individuals aged 18–64 years across four US commercial claims databases (DP1–DP4), using multivariate Poisson regression and random-effects meta-analysis. The XML contains two tables (`tbl1` and `tbl2`) and two figures. No figure image was read; all audited quantities come from printed prose and XML table text.

## Audited Claims & Verbatim Quotes

Six claims from Table 1 (`tbl1`) and Table 2 (`tbl2`) were audited:

1. Data partner event totals (`chk-t1-dp-event-totals`, `tbl1`): `"Total myocarditis or pericarditis events 154 100% 64 100% 94 100% 99 100%"` compared with the 411 total observed events in Results (`cesec70`).
2. Sex counts and percentages by data partner (`chk-t1-sex-by-dp`, `tbl1`): `"Sex Female 43 28% 27 42% 25 27% 32 32% Male 111 72% 37 58% 69 73% 67 68%"`.
3. Pooled any-dose IRR for mRNA-1273 versus BNT162b2 in men aged 18–25 years (`chk-t2-meta-irr-any-dose`, `tbl2`): `"Meta-analysis Any dose 1 080 464 68 0·88 (0·67 to 1·15) 542 410 46 1·27 (0·88 to 1·84) 1·43 (0·88 to 2·34)"`.
4. Pooled dose-1 IRR (`chk-t2-meta-irr-dose1`, `tbl2`): `"Dose 1 600 057 12 0·30 (0·17 to 0·53) 302 990 12 0·62 (0·35 to 1·10) 2·07 (0·91 to 4·71)"`.
5. Pooled dose-2 IRR (`chk-t2-meta-irr-dose2`, `tbl2`): `"Dose 2 480 407 56 1·71 (1·31 to 2·23) 239 420 34 2·17 (1·55 to 3·04) 1·25 (0·80 to 1·94)"`.
6. Pooled dose-2 adjusted incidence rate for mRNA-1273 (`chk-t2-meta-ir-mod-dose2`, `tbl2`): `"239 420 34 2·17 (1·55 to 3·04)"` per 100,000 person-days.

## Deterministic Forensic Verification

Six deterministic checks were executed via the repository's forensic kernel:

1. `chk-t1-dp-event-totals` (`contingency`): Tested `[154, 64, 94, 99]` against `411`. The four database counts sum exactly to `411`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sex-by-dp` (`contingency`): Tested the 4x2 sex-by-database table (`[43, 111]`, `[27, 37]`, `[25, 69]`, `[32, 67]`) against row totals `[154, 64, 94, 99]` and total `411`. All row margins sum cleanly and all eight printed percentages (`28, 72, 42, 58, 27, 73, 32, 68`) reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-meta-irr-any-dose` (`table_ratio_and_subgroup`): Checked `1.43` against `95% CI (0.88 to 2.34)`. The derived geometric midpoint is `1.435`, overlapping the rounding interval `[1.425, 1.435]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-meta-irr-dose1` (`table_ratio_and_subgroup`): Checked `2.07` against `95% CI (0.91 to 4.71)`. The derived geometric midpoint is `2.0703`, matching `2.07`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-meta-irr-dose2` (`table_ratio_and_subgroup`): Checked `1.25` against `95% CI (0.80 to 1.94)`. The derived geometric midpoint is `1.2458`, within bound-rounding tolerance of `1.25`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t2-meta-ir-mod-dose2` (`table_ratio_and_subgroup`): Checked `2.17` against `95% CI (1.55 to 3.04)`. The derived geometric midpoint is `2.1707`, matching `2.17`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the six deterministic checks across Table 1 and Table 2. All Table 1 age-group and urban/rural partitions not included in the six kernel checks were also checked independently: DP1–DP4 age counts sum to `154`, `64`, `94`, and `99`, and DP2–DP4 urban/rural counts sum to `64`, `94`, and `99`, with all integer percentages matching standard rounding. In Table 2, Dose 1 and Dose 2 vaccine-dose and event counts sum exactly to the Any-dose totals for every data partner and in the pooled meta-analysis (`600,057 + 480,407 = 1,080,464` BNT162b2 doses with `12 + 56 = 68` events; `302,990 + 239,420 = 542,410` mRNA-1273 doses with `12 + 34 = 46` events). Across the 15 rows of Table 2, every printed IRR lies within `0.015` of its 95% CI geometric midpoint.

## Falsification Checks & Alternative Explanations

We tested whether the any-dose meta-analytic heterogeneity statistics reported in section `cesec70` (`I2 = 30%`, Cochran's Q `p = 0.23`) are consistent with the four data-partner any-dose IRRs (`1.31`, `0.89`, `1.09`, `2.88`). Using inverse-variance weights derived from the printed 95% CIs yields a derived `Q = 4.31` (df = 3, `p = 0.230`) and `I2 = 30.4%`, matching the printed values. We also verified that log-scale Poisson confidence intervals are the paper's stated estimation framework in `cesec20`, validating the log-midpoint check assumptions.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the Table 1 event and sex margins, Table 1 percentages, and the audited Table 2 pooled IRR and incidence-rate log-scale confidence intervals. Observed-versus-expected (O/E) ratios in Figure 1 and supplementary tables (appendix pp 4–15) were not part of the JATS XML source snapshot and were not recomputed from raw claims records. No discrepancy was found in the audited values.

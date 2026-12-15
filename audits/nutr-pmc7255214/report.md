# Audit Report: Use of renin-angiotensin-aldosterone system inhibitors and risk of COVID-19 requiring admission to hospital: a case-population study

- Work ID: `nutr-pmc7255214`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31030-8`
- PMCID: `PMC7255214`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2020 case-population study by de Abajo and colleagues published in The Lancet (DOI `10.1016/s0140-6736(20)31030-8`, PMCID `PMC7255214`, 430 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc7255214`), recorded with its SHA-256 digest in `source_snapshot.json`.

All numerical values reported in this section are printed in the JATS XML unless labelled as derived. The study included 1139 adult cases admitted to seven hospitals in Madrid with PCR-confirmed COVID-19 and 11 390 population controls matched 10:1 by age, sex, and hospital catchment area from the BIFAP primary-care database. The XML contains three tables (Tables 1, 2, and 3) and two figures. No figure images were read; all checked values derive from printed prose and XML tables. Although a ClinicalTrials.gov identifier (`NCT04287686`) appears in the Introduction, the sentence refers to an unrelated ongoing clinical trial of recombinant human ACE2 rather than a registration of this observational case-population study.

## Audited Claims & Verbatim Quotes

Six primary claims were audited against the canonical XML:

1. Table 2 mutually exclusive exposure counts and percentages (`tbl2`): `"Current use of other antihypertensive drugs 155 (13·6%) 1129 (9·9%) 1 (ref) 1 (ref) Current use of RAAS inhibitors 497 (43·6%) 3822 (33·6%)"` along with non-use (`487 [42.8%]` cases; `6439 [56.5%]` controls).
2. Table 3 and Results sex counts by COVID-19 severity (`tbl3`): `"Most severe cases n 393 3930 .. Sex Male 264/393 (67·2%) 2640/3930 (67·2%) .. Female 129/393 (32·8%) 1290/3930 (32·8%)"`, paired with less severe cases (`431/746 [57.8%]` male, `315/746 [42.2%]` female) and printed `p=0·001`.
3. Table 3 and Results age subgroup summary statistics (`cesec80`): `"patients with the most severe COVID-19 were older (mean age 75·3 years [SD 12·3]"` compared with less severe cases (`65.8 years [SD 15.9]`) and Table 1 total (`69.1 [15.4]`).
4. Main adjusted odds ratio for RAAS inhibitors (`abstract`): `"0·77-1·15)"` around `0·94`.
5. Main adjusted odds ratio for ACE inhibitors (`abstract`): `"adjusted OR 0·80, 0·64-1·00"`.
6. Main adjusted odds ratio for angiotensin-receptor blockers (`abstract`): `"1·10, 0·88-1·37"`.

## Deterministic Forensic Verification

Six deterministic checks were executed using the repository's forensic kernel:

1. `chk-t2-exposure-distribution` (`contingency`): Verified the 2x3 Table 2 contingency array `[[155, 497, 487], [1129, 3822, 6439]]`. Row sums equal 1139 cases and 11 390 controls, and all six printed percentages (`13.6%`, `43.6%`, `42.8%`, `9.9%`, `33.6%`, `56.5%`) match exact ratios at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-severity-sex` (`contingency`): Verified the 2x2 severity-by-sex table `[[264, 129], [431, 315]]`. Row totals equal 393 and 746 (sum 1139), column totals equal 695 male and 444 female (matching Table 1), all four percentages reproduce at one decimal place, and recomputed `p` values (`0.00198` uncorrected chi-squared, `0.00215` two-sided Fisher exact) lie within kernel tolerance of printed `p=0.001` with no decision reversal. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-age-conservation` (`table_ratio_and_subgroup`): Verified weighted mean and ANOVA within-plus-between SD conservation for the two severity subgroups (`n=393`, mean `75.3`, SD `12.3`; `n=746`, mean `65.8`, SD `15.9`). Derived weighted mean is `69.078` (printed `69.1`), and the feasible pooled SD interval is `[15.367, 15.490]`, which contains the printed Table 1 SD of `15.4`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-main-raas` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified adjusted OR `0.94 (95% CI 0.77–1.15)`. Derived geometric midpoint is `0.9410`, consistent with `0.94` at two decimal places. Verdict: `REPRODUCED_CLEAN`.
5. `chk-or-main-acei` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified adjusted OR `0.80 (95% CI 0.64–1.00)`. Derived geometric midpoint is `0.8000`, matching `0.80` exactly. Verdict: `REPRODUCED_CLEAN`.
6. `chk-or-main-arb` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Verified adjusted OR `1.10 (95% CI 0.88–1.37)`. Derived geometric midpoint is `1.0980`, consistent with `1.10` at two decimal places. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram maps the three checked input families—Table 2 mutually exclusive drug exposure counts, Table 3 severity-stratified sex and age statistics, and the main conditional logistic regression odds ratios—to their deterministic recomputations. All checked proportions, subgroup pooled moments, and log-scale midpoints remain invariant under Lancet decimal-dot and space-separator conventions. For the severity-by-sex comparison, exact two-sided chi-squared (`0.00198`) and Fisher exact (`0.00215`) p values round to `0.002` at three decimal places rather than the printed `0.001`, which would be consistent with a one-sided Fisher p (`0.0011`) or truncation; because both values lie well below `0.05` and within the kernel's `0.002` tolerance, no inferential reversal occurs.

## Falsification Checks & Alternative Explanations

Three falsification checks were evaluated. First, Table 1 current medication rows sum to more than 100% because footnote `§` explicitly permits patients taking multiple antihypertensive classes to appear in multiple rows, whereas Tables 2 and 3 apply mutually exclusive hierarchy rules verified here. Second, the `NCT04287686` link in the JATS metadata was inspected and confirmed to be an external citation in the Introduction (`trials are underway in patients with COVID-19`), eliminating trial-registration divergence as an applicable check. Third, all 69 crude and adjusted odds ratios with 95% CIs across the text and Tables 1–3 were screened on the log scale, with a maximum relative midpoint deviation of `1.8%` (`1.04 [0.13–8.62]`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies strictly to the six audited contingency, subgroup-moment, and log-ratio checks on printed Table 1, Table 2, Table 3, and Abstract/Results estimates. Individual participant-level BIFAP and HORUS records were not accessed, so multivariable conditional logistic regression coefficients, secular-trend adjustments, and appendix sensitivity models were not re-estimated from individual-level records.

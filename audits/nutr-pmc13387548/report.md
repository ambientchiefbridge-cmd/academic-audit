# Audit Report: nutr-pmc13387548

Verdict: FINDING_CONFIRMED (RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, CONTINGENCY_MARGIN_IMPOSSIBILITY).

Audited on 2026-12-23 at 18:27 CST (America/Chicago) against the canonical NCBI PMC JATS XML retrieved for PMC13387548.

## Target Work & Canonical Source Anchors

Target work: Arjun Chaturvedi, Saad Mallick, Nguyen K. Le, Kevin Tabibian, Jeffrey Balian, Dariush Yalzadeh, Barzin Badiee, Radoslav I. Zinoviev, and Peyman Benharash, "Association of care fragmentation with financial and clinical outcomes of transcatheter aortic valve replacement in the US: A retrospective cohort study," PLoS ONE (2026), DOI 10.1371/journal.pone.0353361, PMCID PMC13387548, PMID 42479695, OpenAlex W7169865895.

JATS XML `<contrib-group>` verification confirms nine authors in `contrib-group[1]` (all `contrib-type="author"`, affiliated with David Geffen School of Medicine, University of California, Los Angeles, ROR 046rm7j60). A separate `contrib-group[2]/contrib` carries `contrib-type="editor"` and `role="Editor"`, identifying Kuo-Cherh Huang (Taipei Medical University, Taiwan) as the handling editor. Review dates recorded in XML history metadata are received 2025-03-07, accepted 2026-06-23, and published 2026-07-21 (473 calendar days from receipt to acceptance).

Canonical source pinned in `source_snapshot.json`:
- `pmc_pmc13387548`: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13387548&retmode=xml` (121,735 bytes, SHA-256 `a50770098749cfb8b7a990751a821bee6e172620a41f1c9a086c204ad708dd3d`).

The funding group states that the authors received no specific funding for this work. The competing-interest footnote (`coi001`) discloses that Peyman Benharash received proctoring fees from AtriCure and notes that the study does not analyze products or services from AtriCure. No ClinicalTrials.gov NCT identifiers or public raw-data repositories appear in the XML. The data availability statement directs readers to AHRQ HCUP Nationwide Readmissions Database (NRD) access under a data use agreement.

Priority metadata in `priority_profile.json` links this article by journal (`PloS one`) to prior confirmed audits sharing the same discrepancy classes verified here: `appl-pmc9140236` (2022, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`), `clin-pmc7808620` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`), `nutr-pmc13390837` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`), `clin-pmc5884496` (2018, `CONTINGENCY_MARGIN_IMPOSSIBILITY`), and `nutr-pmc6157824` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). No shared authors, co-author teams, handling editors, funders, or institutions link `nutr-pmc13387548` to those prior audits.

## Audited Claims & Verbatim Quotes

All quoted text below comes verbatim from `PMC13387548_fullText.xml`.

- Table 6, row 10 (`//table-wrap[@id='pone.0353361.t006']//tbody/tr[10]`): "Non-home discharge (AOR) 0.86 0.65–1.13 <0.001 1.09 0.73–1.78 0.88 0.88 0.73–0.94 <0.01".
- Table 6, row 3 (`//table-wrap[@id='pone.0353361.t006']//tbody/tr[3]`): "Thromboembolic 0.91 0.55–1.51 0.72 1.88 0.37–2.92 0.45 0.92 0.55–1.55 0.75".
- Table 6, row 5 (`//table-wrap[@id='pone.0353361.t006']//tbody/tr[5]`): "Respiratory 1.11 0.86–1.44 0.42 0.52 0.24–1.62 0.23 1.31 1.01–1.71 0.04".
- Table 6, row 6 (`//table-wrap[@id='pone.0353361.t006']//tbody/tr[6]`): "Gastrointestinal 1.36 0.85–2.17 0.21 1.09 0.78–1.45 0.91 1.67 1.23–2.70 0.01".
- Table 5, row 7 (`//table-wrap[@id='pone.0353361.t005']//tbody/tr[7]`): "Gastrointestinal 1.16 [1.06–1.39] <0.01".
- Table 4, row 12 (`//table-wrap[@id='pone.0353361.t004']//tbody/tr[12]`): "Nonhome discharge (AOR) 1.13 [1.03 - 1.25] <0.01".
- Results paragraph 1 (`//body/sec[3]/p[1]`): "Of an estimated 300,842 TAVR hospitalizations performed during the study period, 55,891 (17.6%) entailed a nonelective readmission within 90 days of index discharge, 37.4% of which (n = 20,903) were at a non-index facility (CF)."
- Results paragraph 8 (`//body/sec[3]/p[8]`): "Additionally, the LL cohort experienced prolonged LOS (β: + 2.75 days, 95% CI [+0.42 – + 5.07], P = 0.02) while both the LL (β: + $7,787, 95% CI [+4,298 – + 11,275], P < 0.01) and HL (β: + $5,895, 95% CI [+2,945 – + 8,846], P < 0.01) cohorts were associated with greater hospital expenditure compared to their HH counterparts. Non-home discharge rates remained similar across all cohorts."
- Methods (`//body/sec[2]`): "Regression outputs are reported as adjusted odds ratio (AOR) or beta coefficients (β) for logistic and linear models with 95% confidence intervals (CI), respectively. An α of 0.05 was set for statistical significance. All statistical analysis was performed on Stata 16.1 software (StataCorp, LLC, College Station, TX)."

## Deterministic Forensic Verification

Nine kernel checks execute against `PMC13387548_fullText.xml` via `tools/verify_audit.py`. Seven checks confirm objective log-ratio CI, p-value, or percentage contradictions, and two control checks (`c8_t4_nonhome_clean_control`, `c9_t6_hl_thrombo_clean_control`) confirm symmetric Table 4 and Table 6 rows pass cleanly.

1. `c1_t6_hl_nonhome_ci_p_contradiction` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 6 HL Non-home discharge (AOR 0.86, 95% CI [0.65, 1.13], printed P < 0.001), the CI is log-symmetric (geometric midpoint `0.857`, asymmetry z = `0.0245`) and strictly includes `1.0`. The implied two-sided Wald p-value is `0.285`, contradicting printed P < 0.001 and Results paragraph 8 ("Non-home discharge rates remained similar across all cohorts.").
2. `c2_t6_lh_thrombo_log_ci_asymmetry` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 6 LH Thromboembolic (AOR 1.88 [0.37, 2.92], p = 0.45), the geometric midpoint is `1.039` rather than `1.88` (asymmetry z = `1.1245`). Log distances are `1.6255` below and `0.4403` above.
3. `c3_t6_ll_nonhome_log_ci_asymmetry` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 6 LL Non-home discharge (AOR 0.88 [0.73, 0.94], p < 0.01), the geometric midpoint is `0.828` (asymmetry z = `0.9374`), with implied Wald p = `0.04749` rather than <0.01.
4. `c4_t5_gi_log_ci_asymmetry` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 5 Gastrointestinal (age >=80 subgroup, AOR 1.16 [1.06, 1.39], p < 0.01), the geometric midpoint is `1.214` (asymmetry z = `0.6561`), with implied Wald p = `0.03183` rather than <0.01.
5. `c5_t6_ll_gi_log_ci_asymmetry` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 6 LL Gastrointestinal (AOR 1.67 [1.23, 2.70], p = 0.01), the geometric midpoint is `1.822` (asymmetry z = `0.4353`).
6. `c6_t6_lh_resp_log_ci_asymmetry` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In Table 6 LH Respiratory (AOR 0.52 [0.24, 1.62], p = 0.23), the geometric midpoint is `0.624` (asymmetry z = `0.3728`).
7. `c7_cohort_readmission_pct_mismatch` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Results paragraph 1, `55,891 / 300,842 = 18.578%` (rounds to `18.6%`), not `17.6%`. The ratio `20,903 / 55,891 = 37.400%` matches printed `37.4%`. Tables 1 and 3 column headers sum to `33,112 + 20,903 = 54,015`, which is `1,876` below `55,891` and gives `54,015 / 300,842 = 17.95%` (still unequal to `17.6%`).
8. `c8_t4_nonhome_clean_control` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): Table 4 Non-home discharge (`1.13 [1.03, 1.25]`, p < `0.01`) yields geometric midpoint `1.135`, asymmetry z = `0.0837`, and implied Wald p = `0.01333`.
9. `c9_t6_hl_thrombo_clean_control` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): Table 6 HL Thromboembolic (`0.91 [0.55, 1.51]`, p = `0.72`) yields geometric midpoint `0.911`, asymmetry z = `0.0056`, and implied Wald p = `0.7143`.

Analytical prose-versus-table discrepancies observed during XML inspection (recorded as untested in `examination_inventory` because Table 6 omits explicit SE/df columns or because primary ratio checks already cover the core defects) include: Table 6 LL Length of stay (`+2.75 [+0.92, +10.75]`, p = `0.02`, midpoint `+5.835`) versus Results paragraph 8 (`+2.75 [+0.42, +5.07]`, p = `0.02`); Table 6 LL Costs (`+7.79 [-2.35, +12.45]`, p = `0.38`) versus Results paragraph 8 (`+$7,787 [+$4,298, +$11,275]`, p < `0.01`); Table 6 HL Costs (`+5.9 [-0.91, +9.83]`, p = `0.27`) versus Results paragraph 8 (`+$5,895 [+$2,945, +$8,846]`, p < `0.01`); Results paragraph 6 printing `[-1240, +35]` for Table 4 Costs instead of `[-1,240, +590]`; Results paragraph 2 stating CF patients were "slightly older (80.0 ± 8.5 vs 79.0 ± 8.4 years)" whereas Table 1 places `80.0 ± 8.5` under Non-CF and `79.0 ± 8.4` under CF; Table 5 Thromboembolic (`0.89 [0.75–1.06], p = 0.20`) matching Table 4 identically; minor Table 1 and Table 3 text mismatches (Female 46.4% vs 46.5%, CORE IQR `[29–58]` vs `[28–58]`, CAD 64.7% p = 0.02 vs 64.4% p < 0.01, Thromboembolic p = 0.04 vs 0.05, GI p = 0.02 vs <0.001, LOS p < 0.01 vs 0.004); and Table 1 footnote `t001fn002` defining CF as receipt of TAVR rather than readmission at a different hospital.

![Comparison of Table 6 printed confidence intervals, symmetric Wald confidence intervals, and Results prose intervals](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Rounding and finite degrees of freedom cannot explain `c1_t6_hl_nonhome_ci_p_contradiction`. Exhaustive grid evaluation across all rounded values (`AOR` in `[0.855, 0.865]`, lower bound in `[0.645, 0.655]`, upper bound in `[1.125, 1.135]`) gives a minimum possible normal-approximation p-value of `0.2563`. Replacing the normal quantile with a t-distribution at `df = 100` to `50,000` yields p-values between `0.2818` and `0.2850`. Even a one-sided test gives `p = 0.1425`.

For the continuous Table 6 outcomes analyzed descriptively above, comparing the table against Results paragraph 8 isolates a clear divergence: the prose intervals for LL LOS (`[+0.42, +5.07]`), LL Costs (`[+$4,298, +$11,275]`), and HL Costs (`[+$2,945, +$8,846]`) are each symmetric to within `$1` or `0.01` days around the printed point estimates and match the prose p-values. By contrast, Table 6 prints asymmetric bounds and conflicting p-values, showing that the prose and Table 6 do not come from the same exported regression output.

In Table 6 LL LOS, any two-sided p-value rounding to `0.02` (range `0.015` to `0.0249`) requires an expected 95% CI between `[+0.53, +4.97]` and `[+0.35, +5.15]`, never `[+0.92, +10.75]`. In Table 6 LL Costs, a two-sided p-value of `0.38` around `+7.79` requires symmetric 95% bounds `[-9.60, +25.18]`, whereas the table prints `[-2.35, +12.45]`. In Table 6 HL Costs, a two-sided p-value of `0.27` around `+5.9` requires `[-4.58, +16.38]`, whereas the table prints `[-0.91, +9.83]`.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the Methods section and all six table footnotes:

1. Survey-weighted variance adjustment: NRD analyses in Stata use `svy:` design-adjusted Rao-Scott F-tests and Taylor-linearized standard errors. Survey weighting makes unadjusted chi-square p-values appear smaller than design-adjusted Table 3 p-values (for example, Table 3 Gastrointestinal reports p = `0.02` while unweighted `3.5%` vs `4.1%` yields p = `0.00034`). For this reason, no Table 1 or Table 3 p-values are flagged as contingency defects. Survey weights do not alter log-OR Wald symmetry of a parameter CI around its own coefficient or the arithmetic identity `55,891 / 300,842 = 18.58%`.
2. Non-Wald, bootstrap, or profile-likelihood CIs: Neither Methods nor any table footnote mentions profile-likelihood CIs, Firth logistic regression, percentile bootstrap intervals, or exact logistic methods. Adjacent cells in the same Table 6 rows (HL Thromboembolic `0.91 [0.55, 1.51]`, LL Thromboembolic `0.92 [0.55, 1.55]`, HL Gastrointestinal `1.36 [0.85, 2.17]`, HL Respiratory `1.11 [0.86, 1.44]`, HL Non-home discharge `0.86 [0.65, 1.13]`) and Table 4 Non-home discharge (`1.13 [1.03, 1.25]`) are log-symmetric.
3. Hidden exclusions in Figure 1: Because Figure 1 is embedded as a raster graphic, its box counts are not machine-readable inside JATS XML. Even if `1,876` observations were excluded between the `55,891` readmitted patients cited in the Abstract and Results paragraph 1 and the `33,112 + 20,903 = 54,015` sum in Tables 1 and 3, the resulting ratio `54,015 / 300,842 = 17.95%` still does not round to `17.6%`.

## Limitations & Scope of Verdict

This audit checks only internal arithmetic, log-OR CI symmetry, p-value consistency, and text-versus-table alignment within the canonical JATS XML of `PMC13387548`. Because the AHRQ Nationwide Readmissions Database requires a data use agreement and no analytic code or raw output logs were deposited, the underlying regression estimates could not be re-estimated from microdata. The verdict records objective numerical contradictions present in the published tables and text without inferring their origin.

Figure 1 (CONSORT diagram) and Figure 2/3 plots were not parsed from raster images, so numerical labels appearing only inside figures were not audited. All determinations rely exclusively on deterministic formulas executed by `tools/verify_audit.py`.

## License & AI-Assistance Disclosure

This audit record, `report.md`, `proof.json`, `source_snapshot.json`, `manifest.json`, and `diagrams/mechanism.svg` are dedicated to the public domain under CC0-1.0. Any verification or reproduction code used to validate this bundle in the repository is licensed under Apache-2.0.

This audit was drafted with assistance from the `antigravity-hourly` AI workflow running automated extraction, anchor checks, and deterministic verification scripts under `tools/verify_audit.py`. All reported numbers, quotes, hashes, and verdict codes were checked directly against the canonical XML and base-branch forensic kernels.

# Audit Report: COVID-19 mortality in patients with cancer on chemotherapy or other anticancer treatments: a prospective cohort study

- Work ID: `nutr-pmc7255715`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31173-9`
- PMCID: `PMC7255715`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the UK Coronavirus Cancer Monitoring Project (UKCCMP) prospective cohort study published in The Lancet in May 2020 (DOI `10.1016/S0140-6736(20)31173-9`, PMCID `PMC7255715`). The canonical source anchor is the NCBI PMC JATS XML full text (`pmc_pmc7255715`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study reports clinical outcomes for 800 patients with active cancer and RT-PCR-confirmed COVID-19 across 55 UK cancer centres, of whom 226 (28%) died and 574 (72%) survived. Table 1 prints demographic, comorbidity, cancer type, cancer stage, treatment, and severity counts by survival status. Table 2 prints univariate regression results and Bonferroni-adjusted p values. Table 3 prints multivariable logistic regression odds ratios adjusted for age, sex, and comorbidities. No supplementary binary file or figure image was digitized in this audit; all checks use printed XML tables and Results text.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact XML XPaths in `proof.json`. In Table 2 (`tbl2`), the Age row under column `Odds ratio (95% CI)` reads `9·42 (6·56–10·02)` (`p<0·0001`). In the Results text (`cesec80`), the sex mortality sentence reads `more were male (146 [33%] of 449) than female (80 [20%] of 349)`. Control checks cover Table 1 sex counts (`Male 449 (56%) 146 (65%) 303 (53%) Female 349 (44%) 80 (35%) 269 (47%) Other * 2 (0%) 0 (0%) 2 (0%)`), Table 2 univariate sex OR `1·67 (1·19–2·34)`, Table 3 multivariable chemotherapy OR `1·18 (0·81–1·72)`, and Table 3 multivariable immunotherapy OR `0·59 (0·27–1·27)`.

## Deterministic Forensic Verification

1. `chk-t2-age-or-ci-mismatch` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `9.42 (6.56–10.02)` at two decimals, the implied geometric midpoint is `sqrt(6.56 * 10.02) = 8.107` (asymmetry `z = 1.3885`). The rounding interval for `9.42` (`[9.415, 9.425]`) does not overlap the bound-implied midpoint interval. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-results-sex-mortality-pct` (`contingency`): Testing `[[146, 303], [80, 269]]` against printed row totals `449` and `349` confirms `146/449 = 32.52%` (`33%`), whereas `80/349 = 22.92%` (`23%` rounded), contradicting the printed `20%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-sex-counts` (`contingency`): Table 1 sex counts sum to `449`, `349`, and `2` across rows and `226` and `574` across columns (`N=800`), with all six printed column percentages (`56%`, `44%`, `65%`, `35%`, `53%`, `47%`) reproducing at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-sex-or` (`table_ratio_and_subgroup`): Table 2 sex OR `1.67 (1.19–2.34)` gives geometric midpoint `1.669` (`z = 0.0045`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-chemo-or` (`table_ratio_and_subgroup`): Table 3 chemotherapy OR `1.18 (0.81–1.72)` gives geometric midpoint `1.180` (`z = 0.0015`). Verdict: `REPRODUCED_CLEAN`.
6. `chk-t3-immuno-or` (`table_ratio_and_subgroup`): Table 3 immunotherapy OR `0.59 (0.27–1.27)` gives geometric midpoint `0.586` (`z = 0.0191`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every remaining printed ratio in Table 2 (28 of 29 rows) and Table 3 (9 of 9 rows) passes log-scale midpoint symmetry with asymmetry `z <= 0.23`. Only the Age row in Table 2 violates interval symmetry. For `9.42` to be the geometric midpoint of `(6.56, hi)`, the upper bound would need to be `9.42^2 / 6.56 = 13.53` rather than `10.02`; conversely, the printed bounds `(6.56, 10.02)` imply a ratio of `8.11` on a log scale or `8.29` on a linear scale. For the Results sentence `80 [20%] of 349`, `80/349` equals `22.92%` (`23%`), whereas `20%` of `349` would be `70` deaths, and `80` deaths would correspond to `20%` only if the female denominator were `400`.

## Falsification Checks & Alternative Explanations

We checked whether the Table 2 Age entry could reflect a Welch's t-test difference in mean age (which Methods state was used for continuous data) placed under the `Odds ratio (95% CI)` column. However, a t-test 95% confidence interval (`mean_diff ± t * SE`) is symmetric on the linear scale around `(6.56 + 10.02) / 2 = 8.29`, which still disagrees with `9.42` by `1.13` units. No asymmetric bootstrap or profile-likelihood method is stated for Age in Methods or Table 2 footnotes.

For the Results sex percentage, Table 1 footnote `*` discloses two patients identifying as `Other` sex (both survived), accounting for `449 + 349 = 798` versus `800`. That footnote does not change the female denominator (`349`) or the female death count (`80`), leaving `20%` vs `22.92%` (`23%`) unexplained. Note also that Table 1 Cancer stage `No information` prints `205 (25%)` out of `800` (`25.625%`, which truncates to `25%` rather than rounding to `26%`), recorded here as an uncounted rounding observation.

## Limitations & Scope of Verdict

This audit evaluates deterministic internal consistency of printed Table 1, Table 2, Table 3, and Results quantities in `PMC7255715`. It does not re-analyze patient-level UKCCMP REDCap records, verify external clinical registry linkages, or inspect the supplementary appendix PDF. All remaining Table 2 and Table 3 effect estimates reproduce cleanly, so the two localized arithmetic discrepancies do not overturn the study's main adjusted findings on recent anticancer treatments.

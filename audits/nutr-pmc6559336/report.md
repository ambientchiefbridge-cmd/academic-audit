# Audit Report: Association of changes in red meat consumption with total and cause specific mortality among US women and men: two prospective cohort studies.

- Work ID: `nutr-pmc6559336`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.l2110`
- PMCID: `PMC6559336`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6559336` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6559336&retmode=xml` (SHA-256: `6f1f07f414e8cfb5c94f3d8ae57449ec537b8f1c48773d7da838086fdf7cecf3`)

The target is a 2019 BMJ report of two prospective US cohorts, the Nurses' Health Study (NHS) and the Health Professionals Follow-up Study (HPFS), relating eight-year changes in red, processed and unprocessed meat intake to subsequent all-cause and cause-specific mortality. The canonical source is the JATS XML of PMC6559336 listed above. The paper contains four tables and one figure; the figure was not used in any check.

Cohort sizes are printed in Table 3 as NHS n = 53,553 and HPFS n = 27,916. The Table 2 group sizes sum to the same totals (NHS: 17,809 + 13,571 + 12,270 + 6,372 + 3,531 = 53,553; HPFS: 7,480 + 5,878 + 6,633 + 4,321 + 3,604 = 27,916). Across the three exposure partitions in Table 3, the deaths sum to 8,426 in the NHS and 5,593 in the HPFS, and the person-years sum to 804,685 (NHS) and 409,073 or 409,072 (HPFS, where the three partitions differ by one person-year because of rounding). These counts are derived sums. They are reported as conservation observations and are not counted as checks, because no printed percentage is reproduced by them.

The publication timeline in the source metadata is accepted 2019-04-25 and published 2019-06-12. No trial registration numbers or retracted references were found by precheck. The precheck found one supplement file, which was not retrieved or analyzed.

## Audited Claims & Verbatim Quotes

The methods state that the two cohorts were combined "by using an inverse variance weighted meta-analysis with the fixed effects model." This sentence is the basis for the model choice in every pooled check. The audited claims are the pooled hazard ratios and 95% confidence intervals printed in Table 3 (red, processed and unprocessed meat, Models 1 and 2, four non-reference exposure categories) and in the red meat row of Table 4 (eight substitution columns). Each printed pooled cell was extracted with `desk.py quote` and is the `source_locator` of its check in `proof.json`. The cohort-level hazard ratios that feed each pooled cell are printed in the same table rows and were entered as inputs.

Pooled cells are quoted from the table text as printed, for example the Table 3 red meat Model 1 cell reading 0.90 (0.85 to 0.95). Every pooled value in the audit is one of these table cells. Text statements of pooled values in the Results section (for example the pooled hazard ratio of 1.10 with 95% CI 1.04 to 1.17) match the Table 3 cells and were not checked separately.

## Deterministic Forensic Verification

Rows run: 32. Rows sealed: 32. Each row is a `clinical_psych_algebra` check with mode `meta_analysis_recalculation`. Inputs are the two cohort-level hazard ratios and their CIs, entered on the log scale (natural logarithms, six decimals). The model is `fixed`, matching the methods sentence. The kernel's point-estimate tolerance was set to 0.01 on the HR scale divided by the printed pooled HR, which is twice the half-unit of a two-decimal value (0.005) and is the flagging threshold used here. Under this setting the kernel returned REPRODUCED_CLEAN for all 32 rows.

Printed values are the pooled HRs and CIs in the table cells. Derived values are the fixed-effect pooled HR and CI recomputed from the printed cohort-level values, and the feasible pooled-HR range. That range comes from a rounding-box analysis. For each row, all six printed inputs (two HRs and two CI bounds per cohort, two cohorts) were allowed to vary within plus or minus 0.005, sampled on a nine-point grid per input (531,441 combinations). The grid reports the minimum and maximum of the recomputed pooled HR, and whether one combination reproduces the printed pooled HR and both printed CI bounds at two decimals jointly. All 32 rows were jointly feasible under this analysis, so every printed pooled cell is consistent with its printed cohort-level inputs after rounding.

The kernel checks only the point estimate against the tolerance, not the CI bounds. The CI bounds were therefore assessed by the rounding-box analysis above. The kernel's significance-flip test, which fires only when the printed CI excludes the null and the recomputed CI does not, did not fire on any row.

The largest absolute gap between the central recomputed HR and the printed pooled HR across the 32 rows is 0.0082, in the Table 3 processed meat Model 2 decrease 0.15 to 0.5 row (central 0.9818, printed 0.99). This is below the 0.01 flagging threshold, so no row is flagged on the point estimate. Eight rows are not reproduced at the central value after rounding to two decimals, but each lies inside its feasible range: Table 3 red meat Model 1 decrease over 0.5 (central 0.8946 prints as 0.89; printed 0.90); red meat Model 2 increase over 0.5 (central 1.10503 prints as 1.11; printed 1.10); processed meat Model 1 increase over 0.5 (central 1.1967 prints as 1.20; printed 1.19; I-squared computed from the printed cohort values is 88.1 percent); processed meat Model 2 decrease 0.15 to 0.5 (central 0.9818; printed 0.99); unprocessed meat Model 1 decrease 0.15 to 0.5 (central 0.9535; printed 0.96); Table 4 nuts (central 0.8162; printed 0.81); Table 4 poultry without skin (central 0.9080; printed 0.90); Table 4 fish (central 0.8353; printed 0.83).

| Table | Row | Printed pooled HR (CI) | Recomputed fixed-effect HR (CI) | Feasible pooled HR range under rounding | Central value rounds to printed | Kernel verdict |
|---|---|---|---|---|---|---|
| T3 Red meat M1 | dec>0.5 | 0.90 (0.85 to 0.95) | 0.8946 (0.8458 to 0.9463) | 0.8869 to 0.9022 | no | REPRODUCED_CLEAN |
| T3 Red meat M1 | dec0.15-0.5 | 0.92 (0.88 to 0.97) | 0.9200 (0.8769 to 0.9653) | 0.9150 to 0.9250 | yes | REPRODUCED_CLEAN |
| T3 Red meat M1 | inc0.15-0.5 | 1.00 (0.95 to 1.06) | 1.0015 (0.9500 to 1.0557) | 0.9919 to 1.0109 | yes | REPRODUCED_CLEAN |
| T3 Red meat M1 | inc>0.5 | 1.08 (1.02 to 1.14) | 1.0774 (1.0157 to 1.1429) | 1.0674 to 1.0874 | yes | REPRODUCED_CLEAN |
| T3 Red meat M2 | dec>0.5 | 0.97 (0.91 to 1.03) | 0.9700 (0.9152 to 1.0280) | 0.9650 to 0.9750 | yes | REPRODUCED_CLEAN |
| T3 Red meat M2 | dec0.15-0.5 | 0.99 (0.94 to 1.04) | 0.9903 (0.9425 to 1.0406) | 0.9835 to 0.9973 | yes | REPRODUCED_CLEAN |
| T3 Red meat M2 | inc0.15-0.5 | 1.05 (1.00 to 1.11) | 1.0519 (0.9961 to 1.1108) | 1.0457 to 1.0581 | yes | REPRODUCED_CLEAN |
| T3 Red meat M2 | inc>0.5 | 1.10 (1.04 to 1.17) | 1.1050 (1.0400 to 1.1741) | 1.0995 to 1.1106 | no | REPRODUCED_CLEAN |
| T3 Processed meat M1 | dec>0.5 | 0.95 (0.86 to 1.04) | 0.9482 (0.8622 to 1.0426) | 0.9404 to 0.9559 | yes | REPRODUCED_CLEAN |
| T3 Processed meat M1 | dec0.15-0.5 | 0.92 (0.87 to 0.98) | 0.9225 (0.8700 to 0.9782) | 0.9157 to 0.9295 | yes | REPRODUCED_CLEAN |
| T3 Processed meat M1 | inc0.15-0.5 | 1.13 (1.07 to 1.19) | 1.1261 (1.0694 to 1.1859) | 1.1193 to 1.1329 | yes | REPRODUCED_CLEAN |
| T3 Processed meat M1 | inc>0.5 | 1.19 (1.10 to 1.30) | 1.1967 (1.1010 to 1.3007) | 1.1812 to 1.2123 | no | REPRODUCED_CLEAN |
| T3 Processed meat M2 | dec>0.5 | 0.98 (0.90 to 1.08) | 0.9834 (0.8961 to 1.0792) | 0.9761 to 0.9907 | yes | REPRODUCED_CLEAN |
| T3 Processed meat M2 | dec0.15-0.5 | 0.99 (0.93 to 1.05) | 0.9818 (0.9248 to 1.0423) | 0.9751 to 0.9886 | no | REPRODUCED_CLEAN |
| T3 Processed meat M2 | inc0.15-0.5 | 1.12 (1.06 to 1.18) | 1.1212 (1.0650 to 1.1803) | 1.1132 to 1.1292 | yes | REPRODUCED_CLEAN |
| T3 Processed meat M2 | inc>0.5 | 1.13 (1.04 to 1.23) | 1.1318 (1.0384 to 1.2336) | 1.1210 to 1.1426 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M1 | dec>0.5 | 0.94 (0.89 to 1.00) | 0.9450 (0.8868 to 1.0069) | 0.9364 to 0.9534 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M1 | dec0.15-0.5 | 0.96 (0.91 to 1.00) | 0.9535 (0.9104 to 0.9988) | 0.9478 to 0.9593 | no | REPRODUCED_CLEAN |
| T3 Unprocessed meat M1 | inc0.15-0.5 | 1.00 (0.95 to 1.05) | 1.0021 (0.9541 to 1.0526) | 0.9922 to 1.0118 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M1 | inc>0.5 | 1.08 (1.01 to 1.15) | 1.0801 (1.0115 to 1.1534) | 1.0741 to 1.0861 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M2 | dec>0.5 | 1.00 (0.94 to 1.07) | 1.0000 (0.9383 to 1.0658) | 0.9950 to 1.0050 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M2 | dec0.15-0.5 | 1.02 (0.98 to 1.08) | 1.0239 (0.9760 to 1.0741) | 1.0164 to 1.0315 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M2 | inc0.15-0.5 | 1.04 (0.99 to 1.10) | 1.0406 (0.9879 to 1.0960) | 1.0324 to 1.0486 | yes | REPRODUCED_CLEAN |
| T3 Unprocessed meat M2 | inc>0.5 | 1.09 (1.02 to 1.17) | 1.0949 (1.0214 to 1.1737) | 1.0866 to 1.1032 | yes | REPRODUCED_CLEAN |
| T4 red meat | Nuts | 0.81 (0.79 to 0.84) | 0.8162 (0.7883 to 0.8450) | 0.8049 to 0.8272 | no | REPRODUCED_CLEAN |
| T4 red meat | Poultry without skin | 0.90 (0.86 to 0.95) | 0.9080 (0.8645 to 0.9537) | 0.8909 to 0.9249 | no | REPRODUCED_CLEAN |
| T4 red meat | Fish | 0.83 (0.76 to 0.91) | 0.8353 (0.7625 to 0.9150) | 0.8298 to 0.8408 | no | REPRODUCED_CLEAN |
| T4 red meat | Dairy | 0.92 (0.86 to 0.99) | 0.9191 (0.8550 to 0.9880) | 0.9131 to 0.9252 | yes | REPRODUCED_CLEAN |
| T4 red meat | Eggs | 0.92 (0.89 to 0.96) | 0.9184 (0.8856 to 0.9524) | 0.9093 to 0.9276 | yes | REPRODUCED_CLEAN |
| T4 red meat | Legumes | 0.94 (0.90 to 0.99) | 0.9423 (0.8954 to 0.9916) | 0.9368 to 0.9479 | yes | REPRODUCED_CLEAN |
| T4 red meat | Whole grains | 0.88 (0.83 to 0.94) | 0.8782 (0.8238 to 0.9361) | 0.8707 to 0.8857 | yes | REPRODUCED_CLEAN |
| T4 red meat | Vegetables without legumes | 0.90 (0.87 to 0.93) | 0.9007 (0.8659 to 0.9368) | 0.8917 to 0.9096 | yes | REPRODUCED_CLEAN |

Heterogeneity was computed from the printed cohort-level values only. It is zero for most Table 3 rows, but it reaches 88.1 percent for processed meat Model 1 increase over 0.5 and 90.8 percent for the Table 4 poultry column. These are computed I-squared values, not printed values, and they do not change the fixed-effect estimate that the methods specify. They are reported so that a reader can see where the pooled estimate rests on heterogeneous cohorts.

Review correction: in an earlier version of this bundle, chk-6 (Table 3 red meat Model 2, decrease 0.15 to 0.5) took its HPFS input from the adjacent processed meat row, 1.00 (0.91 to 1.10). The HPFS red meat Model 2 cell is printed as 1.01 (0.93 to 1.10), and chk-6 now uses that value. With the corrected input the recomputed pooled HR is 0.9903 (0.9425 to 1.0406), which rounds to the printed 0.99 (0.94 to 1.04).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual tested here is the model choice. If the pooled estimates had been produced with a DerSimonian-Laird random-effects model, the red meat Model 1 increase over 0.5 row would read HR 1.0758 with 95% CI 0.9911 to 1.1678, which does not reproduce the printed CI of 1.02 to 1.14. The fixed-effect recomputation reproduces that printed CI (1.0157 to 1.1429). The printed values therefore discriminate between the two models for rows with nonzero heterogeneity, and the fixed-effect model is the one consistent with the printed intervals.

For rows with computed I-squared of zero (23 of the 32 rows), the fixed and random results coincide because the estimated between-cohort variance is zero, so model choice does not change those rows. Red meat Model 1 decrease over 0.5 is one such row.

Rounding sensitivity: for red meat Model 1 decrease over 0.5, the printed pooled HR 0.90 requires the recomputed value to lie in [0.895, 0.905). The central recomputed value of 0.8946 sits 0.0004 below that interval. The rounding box allows a range of 0.8869 to 0.9022, so the printed value is reachable by input rounding alone, with a shift of less than one ten-thousandth in the pooled estimate at the centre. No input outside its printed rounding half-unit is needed.

## Falsification Checks & Alternative Explanations

The principal alternative explanation is that the pooled estimates were computed from individual-level data or from unrounded cohort estimates. The recomputation cannot exclude this, but the methods sentence describes inverse-variance pooling of the two cohort-level results, and all 32 printed pooled cells are jointly consistent with their printed cohort inputs under that description. A second alternative is a random-effects model. The Table 3 red meat Model 1 increase row shows that the printed interval rules this out.

Retraction counterfactuals are not applicable: precheck found zero retracted references. Reproduction of the Table 1 and Table 2 means and standard deviations was not attempted, because no individual data are available and the means are not recomputable from the printed summaries. P-for-trend values were not recomputed for the same reason.

The check set is limited to the pooled cells. Cohort-level hazard ratios in Table 3 are inputs to the pooled checks and were not themselves recomputed. Their consistency with the printed model descriptions (adjustment sets listed in the table footnotes) was not tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the 32 pooled hazard-ratio cells listed above under the fixed-effect model stated in the methods. It does not assess the cohort-level analyses, the adjustment strategy, the P-for-trend values, or the substitution model in Table 4 beyond the printed pooled cells. The supplement file flagged by precheck was not retrieved or analyzed, so no statement is made about supplementary tables. The rounding-box analysis samples a grid rather than the full continuous box, so the feasible ranges are grid-resolution estimates, not exact bounds. Where a central value lies outside its printed rounding interval, this audit records that fact and does not treat it as a discrepancy, because each such row is feasible under the printed rounding.

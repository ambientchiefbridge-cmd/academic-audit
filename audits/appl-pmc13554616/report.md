# Audit Report: Telemedicine Use Amongst US Children and Young Adults With Autism: Utilization, Costs and Common Conditions.

- Work ID: `appl-pmc13554616`
- Track: `applied-econ`
- DOI: `10.1177/11786329261487536`
- PMCID: `PMC13554616`
- Journal: Health services insights

## Target Work & Canonical Source Anchors

- `pmc_pmc13554616` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13554616&retmode=xml` (SHA-256: `938c518bec81465964168f8e797b534f8972ee15be6bddb7660e9156839e466c`)

The paper reports a cohort of 189 children and young adults with autism aged 1 to 21 years, drawn from four years of pooled Medical Expenditure Panel Survey data (2020 to 2023). Its JATS record lists a published date of 2026-09-08. The paper has two tables and one figure. This audit used Table 1 Part 1, which gives unweighted counts and percentages by telemedicine use, and Table 2 Model 1, which gives the exponentiated coefficient, the standard error on the log scale, and the 95 percent interval. Table 1 Part 2 (survey-weighted costs and utilization) and Table 2 Model 2 were not checked. Part 2 is a weighted mean, and the standard-error scale for Model 2 is not stated in the table. Figure 1 was not used, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The paper states: "Among 189 patients with autism, 62 (32.8%) children and young adults used telemedicine." The Table 1 telemedicine rows read "Use Telemedicine None 127 67.2 Yes 62 32.8." The Table 1 sleep-disorder rows read "Autism with Sleep Disorder Yes 36 19.0 13 (21.0) 23 (18.1) No 155 82.0 49 (79.0) 106 (83.5)." The text repeats the sleep percentages as "sleep disorders (21.0% vs. 18.1%; p < 0.01)." The Table 2 Model 1 telemedicine row reads "Yes 1.30 0.17 0.93 1.82," and the No Medicaid row reads "No Medicaid 15.91*** 0.26 9.42 26.79."

## Deterministic Forensic Verification

Three checks were run and all three were sealed as REPRODUCED_CLEAN. Every input is a printed value from the paper or a count derived from one. A fourth row, the Table 1 sleep-disorder row, was examined and is reported below as an uncounted discrepancy.

1. `chk-table1-telemedicine-split-denominator` (supplement_conservation, denominator_conservation): verdict REPRODUCED_CLEAN. The counts 62 and 127 sum to 189 with zero gap, and 62 of 189 gives 32.8 percent and 127 of 189 gives 67.2 percent.
2. `chk-table2-use-telemedicine-ci-se` (regression_consistency): verdict REPRODUCED_CLEAN. Beta is the natural log of 1.30 and the endpoints are the natural logs of 0.93 and 1.82, with S.E. 0.17. The implied interval is 0.929 to 1.819 at 160 residual degrees of freedom and 0.930 to 1.816 at 300. The degrees of freedom are not printed, so both values are shown.
3. `chk-table2-no-medicaid-ci-se` (regression_consistency): verdict REPRODUCED_CLEAN. Beta is the natural log of 15.91 with S.E. 0.26 and endpoints 9.42 and 26.79. The implied interval is 9.52 to 26.59 at 160 degrees of freedom and 9.54 to 26.54 at 300. Both differ from the printed endpoints by less than 0.011 on the log scale.

Rows run: 3. Rows sealed: 3. The two regression checks are algebraic checks on printed values, not re-estimations. The weighted model cannot be re-estimated from printed values alone. The split check is simple header arithmetic and is the weakest of the three; the verdict rests mainly on the two interval and standard-error checks.

Rows that miss or sit near a rounding bound, not counted as findings: the Table 1 sleep-disorder row. Its Yes counts (36 total, 13 users, 23 non-users) and their percentages reproduce against 189, 62 and 127. Its No counts do not: 155 and 106 make the total and non-user columns sum to 191 and 129, two more than the column sizes, and the printed No percentages (82.0 and 83.5) are computed from those inflated counts, so the column percentages sum to 101.0 and 101.6. The user-column No count (49) is consistent. The complement of the Yes counts gives No counts of 153 and 104, and 104 (81.9 percent) is the value printed in the neighbouring asthma and anxiety non-user cells. The most economical explanation is a single miscounted or mistyped non-user No cell (106 for 104) that was carried into the total cell and both percentages. That is a typo-level transcription discrepancy contradicted by the other cells in the row and by the column sizes, so under the audit rules it is not counted as a finding. The "Both parents" row prints 69.9 percent for telemedicine users, where 39 of 62 gives 62.9 percent; the sibling cell 37.1 percent (23 of 62) and the 100.0 percent pair sum show a single transcription discrepancy, also not counted. The "Midwest" total prints 19.1 percent where 36 of 189 gives 19.05 percent, the "Anxiety" total prints 23.4 percent where 44 of 189 gives 23.28 percent, and the "South" non-user cell prints 34.7 percent where 44 of 127 gives 34.65 percent. These miss by less than the 0.2-point limit and are not counted.

Not checked: the Table 1 p-values. The table note states that the weighted chi-square test is used for all variables, so unweighted counts cannot reproduce those p-values deterministically. The Table 1 Part 2 weighted costs and utilization, and the Table 2 Model 2 adjusted odds ratios, were excluded as described above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The regression rounding bounds were computed on the log scale. A tolerance of 0.03 on the log scale is applied by the kernel. The telemedicine-row endpoint differences are 0.0008 and 0.0007 at 160 degrees of freedom. The No Medicaid endpoint differences are 0.011 and 0.008, which fall within the tolerance and are consistent with the two-decimal rounding of the printed S.E. The No Medicaid row is the more sensitive of the two: the half-width of the printed interval on the log scale is 0.5226, which implies an S.E. of 0.2646 at a critical value of 1.975 (rounds to the printed 0.26) but 0.2666 at the normal value of 1.96 (rounds to 0.27). The row therefore reproduces cleanly under a t reference with moderate design degrees of freedom and sits just past the S.E. rounding edge under a pure normal reference, while staying inside the kernel tolerance on the interval endpoints. Survey-weighted MEPS models usually use design-based degrees of freedom, so a t reference is plausible, but the degrees of freedom are not printed. The printed significance marks are consistent with the normal-approximation z values of 1.54 (telemedicine row, p 0.12) and 10.64 (No Medicaid row, p below 0.001).

For the uncounted sleep-disorder row, replacing the non-user No count 106 with 104 and the total No count 155 with 153 would make every column in the row sum to its printed size; the printed No percentages would then be 83.5 to 81.9 and 82.0 to 81.0. No value in the Yes row would change, and the paper's text uses only the Yes percentages (19.0 percent overall; 21.0 against 18.1 percent by telemedicine use).

## Falsification Checks & Alternative Explanations

For the split check, the alternative of a different analytic denominator was tested. The table note discloses three observations with a weight of zero that were removed; 62 and 127 sum to 189, the post-removal sample, so the split is consistent with that note. For the sleep-disorder row, imputation does not explain the excess, because the paper states that missing categorical values were filled by high-frequency category replacement, which assigns values to cases already in the sample and cannot add cases. The three removed weight-zero observations do not close the gap either: 191 against 192 leaves a gap of 1 in the total column and the non-user gap stays at 2. The remaining explanation, a counting or transcription slip in one non-user cell propagated to its derived cells, is a benign typo-level explanation and is why the row is not counted.

Benign explanations for the regression rows are limited to rounding of the printed S.E. and the unprinted residual degrees of freedom. Both were tested at 160 and 300 degrees of freedom, and neither changes the result. The normal-reference sensitivity of the No Medicaid row is described above.

## Limitations & Scope of Verdict

This verdict covers the printed content of Table 1 Part 1 and Table 2 Model 1 in the cached JATS record. It does not re-estimate any model, because the MEPS microdata and the survey weights are not part of this audit. The clean verdict concerns internal arithmetic in printed values only. The uncounted sleep-disorder discrepancy concerns a complement row that the text does not use. The verdict does not bear on the causal interpretation of the cost or telemedicine models. The paper's weighted chi-square p-values, its Part 2 weighted costs, and its Model 2 odds ratios were not verified. The supplement file was not examined. The verdict does not describe the paper's conclusions about telemedicine access or cost.

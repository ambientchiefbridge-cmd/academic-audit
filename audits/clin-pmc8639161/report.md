# Audit Report: Safety and immunogenicity of seven COVID-19 vaccines as a third dose (booster) following two doses of ChAdOx1 nCov-19 or BNT162b2 in the UK (COV-BOOST): a blinded, multicentre, randomised, controlled, phase 2 trial

- Work ID: `clin-pmc8639161`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02717-3`
- PMCID: `PMC8639161`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8639161, retrieved with SHA-256 `28b64bed077d22a7eb7bfd2766fca2adc180a489aa54270b5f3d048a4c6cacd3`. The trial is a multicentre, randomised, phase 2 study of third-dose COVID-19 booster vaccines given after two doses of ChAdOx1 nCov-19 or BNT162b2. It ran at 18 UK sites split into three site groups (A, B and C). Participants were randomised within each site group to an experimental vaccine or to a control vaccine, and the control was a quadrivalent meningococcal conjugate vaccine. The text reports that 2883 participants were recruited and that 2878 received a third-dose vaccine after five withdrew before vaccination.

The audited material is the baseline characteristics in Tables 2 to 4, one table per site group. Each table gives, for every arm, the arm size in its header, and counts with percentages for age group, sex, occupation and ethnicity, along with comorbidity counts. The audit checks whether the printed counts in each arm sum to the printed arm size and whether the printed percentages reproduce from those counts. It also checks whether the group totals sum to the recruited count in the text.

The immunogenicity tables (Tables 5 to 10) report geometric means, geometric mean ratios and 95 percent confidence intervals. They were not recomputed in this pass. The GMR and CI values depend on model-based adjustment that the bundle does not reproduce, so they are outside the scope of this audit.

## Audited Claims & Verbatim Quotes

The text states that 3498 people were screened, that 2883 were recruited, and that five participants withdrew before vaccination, leaving 2878 who received a third dose. The audit uses the recruited count of 2883 as the denominator for the group totals.

The text also gives sex counts for the two priming cohorts. It reports 676 (46.7 percent) female participants in the ChAd/ChAd cohort and 770 (53.6 percent) in the BNT/BNT cohort, along with 1380 (95.4 percent) White participants in the ChAd/ChAd cohort and 1321 (91.9 percent) in the BNT/BNT cohort. The first two sex totals reproduce from the table cells, as described below. The 1321 total does not reproduce exactly from the cells, for the reason given in the discrepancy section.

The table footnotes state that data are median (IQR) or n (%) unless otherwise stated, and they record missing occupation and ethnicity responses. The audit uses those footnote statements to interpret the arm-level shortfalls described below.

## Deterministic Forensic Verification

Four checks were run with the repository kernel for denominator conservation and all four return REPRODUCED_CLEAN. Three of them are sex-split checks for one arm each, where the printed percentage reproduces from the printed count and the arm size. The fourth is a group-level conservation check on the recruited total.

Check chk-1 uses the Table 2 control arm in the ChAd/ChAd cohort, with arm size 109. The female count is 54 and the male count is 55. The sum is 109, with zero gap. The printed percentages are 49.5 and 50.5. The derived percentages are 49.54 and 50.46, which round to the printed values. Check chk-2 uses the Table 2 control arm in the BNT/BNT cohort, with arm size 118. The female count is 69 and the male count is 49. The sum is 118. The derived percentages are 58.47 and 41.53, which round to the printed 58.5 and 41.5. Check chk-3 uses the Table 3 control arm in the BNT/BNT cohort, with arm size 109. The female count is 52 and the male count is 57. The sum is 109. The derived percentages are 47.71 and 52.29, which round to the printed 47.7 and 52.3.

Check chk-4 sums the arm sizes in each site group. Group A totals 896 (443 in the ChAd/ChAd cohort and 453 in the BNT/BNT cohort). Group B totals 1086 (541 and 545). Group C totals 901 (462 and 439). The three totals sum to 2883, which equals the recruited count in the text with zero gap.

Across all 26 arm columns in Tables 2 to 4, the age-group and sex rows sum exactly to the printed arm size in every arm. Every printed age-group and sex percentage reproduces to one decimal from its count. The occupation and ethnicity rows show shortfalls and one surplus, which are described below and in the discrepancy section.

The occupation rows sum to the arm size in every arm except three, each short by one: the Table 3 VLA half arm in the ChAd/ChAd cohort (110 of 111), the Table 4 m1273 arm in the ChAd/ChAd cohort (111 of 112), and the Table 4 CVn arm in the ChAd/ChAd cohort (118 of 119). The three shortfalls total three, which matches the footnote figure of three participants missing on occupation.

The ethnicity rows show five shortfalls of one each: the Table 3 VLA half arm (ChAd/ChAd), the Table 4 control, m1273 and CVn arms (ChAd/ChAd), and the Table 4 m1273 arm (BNT/BNT). These total five, which matches the footnote figure of five participants missing on ethnicity. The Table 4 control arm in the BNT/BNT cohort has an ethnicity row that sums to 113 against an arm size of 112, which is the one row that does not reconcile. It is recorded in the discrepancy section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a count-level reconciliation. For each arm, the sex counts either sum to the printed arm size and reproduce the printed percentages, or they do not. The percentages were compared at one decimal place, which corresponds to a rounding half-unit of 0.05 percentage points. A count with an implied denominator that differs from the printed arm size would fail that comparison. The counts used by the four checks were all consistent with the printed arm sizes.

The Table 4 control arm in the BNT/BNT cohort shows what a single-cell change would do. The printed White count is 105 with a printed percentage of 92.9. Divided by the printed arm size of 112, 105 gives 93.8 percent, which does not reproduce. The same cell at 104 gives 92.9 percent, and 104 also brings the row to 112, matching the arm size. Replacing 105 with 104 would also bring the cohort White total to 1321, which matches the text. This is the value that reproduces the printed percentage and the text total together. The audit records the single cell as a discrepancy and does not count it as a finding.

Printed values are the arm sizes, counts, percentages and text totals. Derived values are the sums, the recomputed percentages and the cohort totals. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Each check's required falsification field is the Table 2 to 4 footnote sentence that states the reporting convention for the counts, or, for chk-4, the sentence on withdrawals before vaccination. The footnote sentence supports the reading that counts are n (%) and that the three and five missing responses are excluded from the occupation and ethnicity rows.

Several alternative explanations were considered for the shortfalls. The missing-response footnote explains the occupation and ethnicity shortfalls in the arms named above, and the totals of three and five match the footnote exactly once the single surplus cell is corrected. A second explanation is that the five withdrawals before vaccination were excluded from the baseline tables. The table arm sizes sum to the recruited count of 2883 rather than to the vaccinated count of 2878, which is consistent with the baseline tables including participants who withdrew before vaccination. This matches the sum in chk-4 and the text.

A third explanation for the Table 4 cell is a transcription difference between the printed cell and the printed percentage. The text total of 1321 for the BNT/BNT White count only reproduces with 104 in that cell, which makes a single-cell transcription difference the most consistent explanation. Other explanations, such as an excluded participant who was counted in the printed total, do not fit the footnote, which accounts for missing ethnicity responses as a count of five. The cell is therefore recorded, not counted.

## Limitations & Scope of Verdict

This verdict covers the arithmetic of the baseline tables (Tables 2 to 4) and the sex and recruitment totals in the text. It does not cover the immunogenicity results in Tables 5 to 10, the geometric mean ratios, the confidence intervals, the comparisons against the control arm, or the neutralisation and T-cell assays. Those values depend on model-based estimates and assay data that the bundle does not contain.

The verdict is REPRODUCED_CLEAN for four checks, all of which are denominator conservation checks. Three of them carry a printed percentage that reproduces from the count and the arm size. The fourth reconciles the recruited total from the arm sizes. The bundle rules require at least two substantive verified checks for REPRODUCED_CLEAN, and this bundle has three checks that carry printed percentages.

The verdict is limited to the version of the JATS XML fixed by the source hash recorded above. The Table 4 cell discrepancy would need to be confirmed against the published PDF before any conclusion about it could be drawn, which this audit did not do.

## Discrepancies Recorded But Not Counted

The Table 4 control arm in the BNT/BNT cohort lists a White count of 105 with a printed percentage of 92.9 and an arm size of 112. The ethnicity row sums to 113, and the text total of 1321 White participants in the BNT/BNT cohort reproduces when this cell is 104. This is a single-cell discrepancy that the other cells and the text contradict, so it is not a finding under the audit rules.

The text reports 2883 recruited and 2878 vaccinated. The baseline tables sum to 2883, and the five withdrawals are not subtracted from them. This is consistent with the baseline tables being reported at recruitment and is not a discrepancy.

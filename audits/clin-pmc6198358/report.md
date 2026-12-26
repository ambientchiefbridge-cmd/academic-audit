# Audit Report: Effects of yoga on oxidative stress, motor function, and non-motor symptoms in Parkinson's disease: a pilot randomized controlled trial.

- Work ID: `clin-pmc6198358`
- Track: `clinical-trials`
- DOI: `10.1186/s40814-018-0355-8`
- PMCID: `PMC6198358`
- Journal: Pilot and feasibility studies

## Target Work & Canonical Source Anchors

- `pmc_pmc6198358` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6198358&retmode=xml` (SHA-256: `35e8d502a727ae9d048512e0913d37efe10dc72bb8e9733dbe4b55e95dbf8d6c`)

The target is a pilot randomized controlled trial of a 12-week Hatha yoga programme in adults with Parkinson's disease. Twenty participants were randomized to an immediate yoga group (n = 10) or a wait-list control group (n = 10). Outcomes were measured at baseline, at 12 weeks and at 6 months. The analysis uses the JATS XML full text. Precheck found three tables, one figure (a CONSORT flow diagram) and no supplementary file. It flagged no retraction, expression of concern or prior public scrutiny, and the lead scan returned no count, percentage, or estimate-against-CI leads. The flow diagram was not read as a numeric source, so participant-flow statements are assessed from the text only. Raw participant data are stated to be available on reasonable request and were not retrieved.

## Audited Claims & Verbatim Quotes

The audit examined five groups of printed quantities. The first is the mean age of all participants, printed in the Abstract and the Results as "The participants had a mean age of 63 years ± 8 (49-75)" and set against the Table 1 arm columns. The second is the categorical blocks of Table 1 (education, disease duration, comorbidities and the White count), each printed with counts and percentages for two arms of ten. The third is the baseline Total GSH mean for the yoga arm, which Table 1 prints as "Total GSH (μg/ml) 214.9 (38.3)" and Table 3 prints as "Total GSH (μg/ml) 214.1 (38.3) 207.5 (35.4) - 7.4 (38.4)". The fourth is the adjusted between-group differences and CIs in Table 2, and the fifth is the within-group differences and CIs in Table 3. Sentences in the Results that restate these values as mean differences with 95% CIs were compared with the tables; the restatements agree with the tables in every case checked.

## Deterministic Forensic Verification

Six checks were sealed. Two are findings: a text mean age that does not reproduce from the Table 1 arm means (chk-age-text-vs-table1, subgroup weighted-mean conservation, raw arm means), and a Total GSH baseline that differs between Table 1 and Table 3 (chk-gsh-baseline-table1-vs-table3, matched claim). Four are clean reproductions of Table 1 count blocks against the printed arm size of 10: education, disease duration, comorbidities and White (chk-t1-education-block, chk-t1-duration-block, chk-t1-comorbidity-block, chk-t1-white-row). Each block's counts sum to 10 in both arms, and every printed percentage equals the count over 10.

For the age check, the printed arm means are 63.5 (SD 8.5) for yoga and 65.8 (SD 6.6) for control, with ten participants each. The pooled mean is (63.5 + 65.8) / 2 = 64.65, and across the rounding bounds of the arm means it lies between 64.6 and 64.7. The text prints 63. The half unit for a whole-year figure is 0.5, so the gap of at least 1.1 years is far outside rounding. The pooled SD is 7.50 at the centre of the rounding bounds, with a range of 7.44 to 7.56, which straddles the boundary for printing as 7 or 8. The SD claim is therefore inconclusive and was not included in the sealed check.

For the GSH check, the printed Table 3 row gives a 12-week mean of 207.5 and a printed difference of -7.4. The Table 3 baseline of 214.1 implies a difference of 207.5 - 214.1 = -6.6, which misses the printed value by 0.8. The Table 1 yoga baseline of 214.9 implies 207.5 - 214.9 = -7.4, which matches exactly. Both printed means carry one decimal, so the combined half unit is 0.1, and a gap of 0.8 is outside it. The other 19 Table 3 baseline cells that have a Table 1 counterpart match Table 1 exactly.

Rows run by hand. Table 2 has 20 rows (seven oxidative, two motor, three non-motor, eight PDQUALIF domains). For each, the printed difference was compared with the control adjusted mean minus the yoga adjusted mean, and the printed CI was checked for centre and width. Nineteen rows reproduce within the rounding bounds. The MoCA row does not: the printed adjusted means (28.1 yoga, 27.5 control) give -0.5 to -0.7, while the printed difference is -0.8 with CI -2.1 to 0.5. No kernel check tests a difference of adjusted means, so this row is not sealed. Table 3 has 20 rows. For each, the printed difference was compared with 12-week minus baseline, and the printed CI was compared with the difference plus or minus t(9) = 2.262 times the printed SD of change divided by the square root of 10. All 20 CIs reproduce within rounding. Differences reproduce within rounding in 19 rows; Total GSH is the exception, as described above.

Summary counts: rows run were 20 in Table 2, 20 in Table 3, 4 Table 1 categorical blocks containing 17 printed percentages, and one text-to-table age claim. Sealed checks: 6 (2 FINDING_CONFIRMED, 4 REPRODUCED_CLEAN). Not sealed: the Table 2 MoCA row, the Table 1 continuous rows with no printed total, the Table 3 CIs (CI containment only), the SD of the age claim, and the participant-flow and method statements listed in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the two findings. In the age finding, the two printed arm means average to 64.65, which the text reports as 63, and removing any one participant cannot close the gap, since that participant would need to be 86.5 to 105.5 years old. In the GSH finding, the printed change of -7.4 reproduces from the Table 1 baseline of 214.9 and not from the Table 3 baseline of 214.1. The sensitivity bounds are the rounding bounds of the printed values. Only the value of 214.9 reproduces the printed change within the stated precision, so 214.9 is the value consistent with the printed change. Neither finding changes a between-group or within-group comparison that the paper uses for its conclusions, so both are recorded with headline impact does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Age alternatives. The text calls 63 a mean, not a median, so the mean is tested as printed. The check assumed that all 20 participants contribute to the baseline table, which the text states (n = 20, and 10 per arm in Table 1). If one participant were excluded, the 19-person mean could equal 63 only if the excluded person were 86.5 to 105.5 years old, which is outside the printed range of 49 to 75. The rounding of the arm means cannot account for a gap of at least 1.1 years.

GSH alternatives. The Methods state that within-group analyses used the wait-list control's second baseline (12 to 24 weeks), while Table 3 is headed with yoga-arm baseline and 12-week columns. The baseline cells of Table 3 match the Table 1 yoga column in 19 of 20 comparable rows, and the Table 3 change reproduces from 214.9. If Table 3 described a different arm or time point, the Total GSH cell would not be expected to reproduce the printed change from the Table 1 yoga baseline, and it does. The Methods description of Table 3 is therefore noted as unclear, and it was not sealed as a separate check.

Table 1 blocks. Each categorical block reproduces with the arm size of 10 as denominator and no missing-data statement is printed. The categories are mutually exclusive and exhaustive within each arm.

Table 2 MoCA. The printed difference of -0.8 is not reproduced by the printed adjusted means (-0.5 to -0.7 difference). The printed CI centres on -0.8, so the printed difference and CI agree with each other. The mismatch is between the means and the difference in the same row. It is reported and not sealed.

Table 2 and Table 3 CIs. The Table 2 CIs centre on the printed differences and imply a t value of about 2.10, consistent with a model df near 18. The df is not stated in the paper, so this is treated as an unstated model df. The Table 3 CIs reproduce from the printed SD of change with t(9) = 2.262. Both are CI-containment checks and are not counted as substantive.

Significance wording. The Results describe the motor-function difference between groups as significantly better, with a printed CI of -0.1 to 10.9 for the mean difference of 5.4. The lower limit lies just below zero, and no p value is printed. The statement cannot be tested by a kernel check without a p value and is not sealed. Other significance statements (catalase, the within-group motor, LAPAQ, MoCA, and the quality-of-life domains) agree with their CIs as printed.

Participant flow. The text says 20 individuals were enrolled, 1 participant dropped out "before the study began" because of pneumonia, 19 completed the intervention and the retention rate was 95% (19 of 20). Table 1 and the 12-week columns of Tables 2 and 3 show n = 10 per arm, so 20 participants appear at baseline and at 12 weeks. The paper does not state which person is absent from the 19, so these statements do not share one denominator. This is reported and not sealed.

Participant percentages in the text. Satisfaction (17 of 19, 89%), frequency (12 of 19, 63%), duration (14 of 19, 74%), follow-up response (14 of 19, 74%) and follow-up practice (6 of 14, 43%; 4 of 14, 29%) each reproduce from the printed counts and denominators, as do the attendance figures (17 of 20, 85%).

Rows near a threshold. Several Table 2 rows sit on a rounding edge but are within the half-unit tolerance and are not findings: the GSSG ratio (0.6 printed against 0.6 to 0.8), protein carbonyl (2.1 against 2.0 to 2.2), GPx (-0.8 against -1.0 to -0.8), self-image (3.8 against 3.8 to 4.0), independence (-4.5 against -4.7 to -4.5), urinary function (-3.0 against -3.2 to -3.0) and global quality of life (1.2 against 1.2 to 1.4). In Table 3, the GSSG ratio (-2.7 against -2.9 to -2.7), protein carbonyl (-5.1 against -5.3 to -5.1) and PD sleep (5.8 against 5.8 to 6.0) reproduce at the edge of the tolerance.

## Limitations & Scope of Verdict

The verdict covers the JATS XML text, the three printed tables and the figure legend. The CONSORT figure was not read as a numeric source, and no supplement was available. Raw participant data are not public, so no row was recomputed from individual values. Printed values are the table and text figures as published. Derived values are the pooled mean, the rounding bounds, the implied differences and the implied t values, and each is stated where used. No figure value was read off an image for a sealed check.

Two findings are sealed with headline impact recorded as does_not_affect_headline. Their numbers are small with respect to the trial's conclusions, but both are recorded because each fails a deterministic check. Items marked as not sealed are reported with their reasons and are not counted toward the overall verdict. The overall verdict is FINDING_CONFIRMED on the strength of those two findings. A review with independent access to the raw data, or to the authors' analysis code, could test the unsealed items with more power.

# Audit Report: Multiplex Digital Methylation-Specific PCR for Noninvasive Screening of Lung Cancer.

- Work ID: `appl-pmc10238189`
- Track: `applied-econ` (as scaffolded; see Limitations)
- DOI: `10.1002/advs.202206518`
- PMCID: `PMC10238189`
- Journal: Advanced science (Weinheim, Baden-Wurttemberg, Germany)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC10238189 (source id `pmc_pmc10238189`, SHA-256 recorded in `source_snapshot.json`). The paper reports a microfluidic digital methylation-specific PCR assay (mdMSP) for four DNA methylation markers (SOX17, CDO1, TAC1, HOXA7) intended for liquid-biopsy detection of early-stage non-small-cell lung cancer (NSCLC). Table 1 gives analytical performance using synthetic DNA at copy numbers of 0 to 200, mixed with 200,000 unmethylated background molecules. Table 2 gives clinical sensitivity and specificity in plasma from 39 NSCLC patients and 33 cancer-negative, CT-positive controls with benign nodules. The Results text describes the same cohort as 72 patients with indeterminate pulmonary nodules: 28 with early-stage NSCLC, 11 with late-stage NSCLC, and 33 with benign nodules.

This audit covers the printed Table 2 percentages and the Table 1 analytical specificity column. The AUC values, the bootstrap confidence intervals, and the supplementary material were not recomputed.

## Audited Claims & Verbatim Quotes

The clinical cohort size is stated in the Figure 5 legend: "mdMSP detection of SOX17, CDO1 , TAC1 , and HOXA7 in plasma samples from 39 NSCLC patients and 33 cancer-negative but CT-positive controls." The Table 2 rows read, verbatim: "Specificity SOX17 a) 25 64% 4 88% CDO1 a) 21 54% 5 85% TAC1 a) 22 56% 0 100% HOXA7 a) 22 56% 5 85% 4-marker combination b) 35 90% 6 82%". The Table 2 header gives "Cancer ( n = 39) Control ( n = 33)".

The Figure 4 legend defines the specificity percentage as "the fraction of negative results in patients with benign nodules." This wording is attached to a different figure, and it is used here only to read the control columns of Table 2 in the same way.

The Results text also states: "yielding a sensitivity of 82% and 88% at a specificity of 77% and 94%, respectively" for the models that add pack-years or age. The Discussion states "a 90% clinical sensitivity at 82% specificity," which agrees with the 4-marker row of Table 2.

## Deterministic Forensic Verification

Five contingency checks were run and sealed, one per Table 2 row: SOX17, CDO1, TAC1, HOXA7, and the 4-marker combination. Each check takes a 2x2 table with the cancer row (n = 39) and the control row (n = 33). Each carries two percentage items: sensitivity (positive cancer results over 39) and specificity (negative control results over 33). Five rows were run, five were sealed, and ten percentage items were run.

Printed values are the Table 2 counts, the percentages, and the cohort sizes. Derived values are the cancer-negative counts (39 minus the printed sensitivity count) and the control-negative counts (33 minus the printed control count). The second "n" in each control pair is read as the number of positive control results. This is the only reading under which the printed specificity percentages reproduce: read as negatives, the SOX17 control count of 4 would give 12%, not the printed 88%.

| Row | Sensitivity: printed (exact) | Specificity: printed (exact) | Result |
|---|---|---|---|
| SOX17 | 64% (25/39 = 64.10%) | 88% (29/33 = 87.88%) | reproduces |
| CDO1 | 54% (21/39 = 53.85%) | 85% (28/33 = 84.85%) | reproduces |
| TAC1 | 56% (22/39 = 56.41%) | 100% (33/33 = 100.00%) | reproduces |
| HOXA7 | 56% (22/39 = 56.41%) | 85% (28/33 = 84.85%) | reproduces |
| 4-marker combination | 90% (35/39 = 89.74%) | 82% (27/33 = 81.82%) | reproduces |

All ten items reproduce at the printed integer precision, and the printed count is the only count that does so for each percentage.

Rows near a rounding edge, with distance measured from the printed half-unit boundary: the HOXA7 and TAC1 sensitivity value of 56.41% sits 0.09 point below the 56.5 upper edge, which is the nearest margin in this table. The 4-marker sensitivity of 89.74% is 0.24 point above the 89.5 lower edge. The CDO1 sensitivity of 53.85% is 0.35 point above the 53.5 lower edge. The CDO1 and HOXA7 specificity of 84.85% is 0.35 point above the 84.5 lower edge. The 4-marker specificity of 81.82% is 0.32 point above the 81.5 lower edge. The SOX17 specificity of 87.88% is 0.38 point above the 87.5 lower edge. These bounds were computed, and every row falls inside its printed rounding interval.

Table 1 analytical specificity was recomputed by hand as LoQ divided by 200,000, following footnote c. Of the eleven printed values, ten reproduce at the printed precision. The SOX17 and HOXA7 singleplex values of 0.0125% print as 0.013% under round-half-up. One value does not reproduce: the TAC1 singleplex (bulk) entry prints 0.0060%, while its stated LoQ of 12.5 copies gives 0.00625%. These arithmetic reconciliations were not sealed as kernel checks and are recorded here as a discrepancy, described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts to the recomputed percentages. For each Table 2 percentage, the only integer count that reproduces it at the printed denominator is listed in the table above. Changing that count by one moves the printed integer in every row: for example, 22 of 39 prints 56%, while 21 prints 54% and 23 prints 59%.

Two text values could not be reproduced at the printed cohort sizes. The Results sentence gives a sensitivity of 88% and a specificity of 77% for the pack-year and age models. At n = 39 no count prints 88% (34/39 = 87.18%, 35/39 = 89.74%). At n = 33 no count prints 77% (25/33 = 75.76%, 26/33 = 78.79%). The companion values of 82% (32/39 = 82.05%) and 94% (31/33 = 93.94%) do reproduce. The paper does not state the denominator used for these models. Other denominators reproduce the values, for example 22/25 = 88.00% and 23/30 = 76.67%, but those are not stated in the paper and are not treated as its denominator. This pair is listed here as a discrepancy, and no check was sealed for it.

The TAC1 singleplex analytical specificity sits outside the same rounding bound. Using the stated LoQ of 12.5 copies, the value is 0.00625%, which prints as 0.0063% under round-half-up. The printed 0.0060% matches 12 copies, and 12 copies is not a value in the tested series (0, 6.25, 12.5, 25, 50, 100, 200). The difference is 0.00025 percentage points. It is listed here as a discrepancy under the 0.2-point tolerance used for this audit, and no check was sealed for it.

## Falsification Checks & Alternative Explanations

The reading of the control "n" column as positive results was tested against the alternative reading as negatives. Under the alternative, the printed specificity percentages would be 12% (SOX17), 15% (CDO1), 0% (TAC1), 15% (HOXA7), and 18% (4-marker), none of which matches the printed values. The alternative was therefore rejected.

The sensitivity denominator of 39 was taken from the printed cancer cohort size and reproduces all five printed sensitivity percentages. No alternative sensitivity denominator was needed.

No table row is duplicated in whole. TAC1 and HOXA7 share a printed sensitivity count of 22 and a printed sensitivity of 56%, but their control counts (0 and 5) and specificity values (100% and 85%) differ, so the two rows are not copies.

The cohort sizes agree between the text and Table 2. The text gives 28 early-stage and 11 late-stage NSCLC patients, which sum to 39, and 33 benign-nodule controls, which matches the Table 2 control denominator.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five contingency reconciliations of the Table 2 percentages, ten items in all, computed from printed counts and cohort sizes. Five rows were run and five were sealed.

Not tested: the AUC values and bootstrap confidence intervals in the Figure 6 text (0.86 and the comparison AUCs); the standard-curve and amplification data behind Table 1 R-squared values and the LoD and LoQ entries; the per-sample values in Figure 5, which were not read off the image; and the supplementary tables and figures (Tables S1 and S3, Figures S2 and S6), which are not in the main-text JATS. No value was read off a figure image.

The scaffold lists the track as applied-econ. The paper is a biomedical assay study, and the track label was left unchanged in this bundle.

Discrepancies listed but not sealed as checks: the TAC1 singleplex analytical specificity value (0.0060% printed, 0.00625% computed) and the 88% and 77% pack-year and age pair, whose denominator the paper does not state. Neither is presented as a verified defect: the first falls inside a rounding tolerance of 0.2 point, and the second depends on a denominator the paper does not state.

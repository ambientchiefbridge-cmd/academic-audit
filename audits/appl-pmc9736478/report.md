# Audit Report: Extra-Virgin Olive Oil Enhances the Blood-Brain Barrier Function in Mild Cognitive Impairment: A Randomized Controlled Trial

- Work ID: `appl-pmc9736478`
- Track: `applied-econ`
- DOI: `10.3390/nu14235102`
- PMCID: `PMC9736478`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc9736478` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9736478&retmode=xml` (SHA-256: `47cced50bc80dc6b11c2c5cfff827a60333284440b70c684faea459a82038e51`)
- `ctgov_nct03824197` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03824197` (SHA-256: `24c9365bba8e2d24d49962900ce311be86848453b86abae89044014273af18ac`)

The target is a 6-month randomized, double-blind pilot trial in adults with mild cognitive impairment. Twenty-six participants were enrolled, 13 were randomized to extra-virgin olive oil (EVOO) and 13 to refined olive oil (ROO), and 25 completed the study. The analysed sample for the MRI preprocessing was 12 EVOO and 10 ROO participants. The Table 4 analyses in this audit use the printed group sizes of 13 (EVOO) and 12 (ROO) for the paired changes. The trial is registered as NCT03824197.

## Audited Claims & Verbatim Quotes

The overall-score claim in the Results text reads: "baseline and after 6 months of daily consumption of EVOO was observed in the overall score increased by 2.034 points (0.0127, 4.08; p = 0.05)". The corresponding Table 4 row reads "2.034 (4.347) 0.05 (-5.897, 1.182)" under the EVOO column, with the footnote "Mean is for mean difference (i.e., 6 months-baseline)".

The within-group CDR claims read "CDR -0.291 (0.257) 0.0024" for ROO and "CDR -0.154 (0.240) 0.039" for EVOO in Table 4. The EVOO visual reproduction recognition row reads "VR IIR 0.0 (1.13) 1.00 1.462 (1.81) 0.013" in Table 4.

The statistical methods section states: "Changes in outcomes and biomarkers within treatment groups were tested using a one-sample t-test." All locators in the proof file were generated with the desk quote tool.

## Deterministic Forensic Verification

Three counted nhst checks were run on Table 4 rows, and one further row was computed and is reported without being counted. Each takes the printed mean and SD of the 6-month minus baseline change, n = 12 (ROO) or 13 (EVOO), and the printed p-value. Values are labelled as printed (read directly from the paper), derived (computed from printed values), or read from a figure (none in this audit).

Uncounted row, the EVOO overall score, has printed values mean 2.034 and SD 4.347 with n = 13, so t = 1.6871 with df = 12 (derived). The two-sided p is 0.1174 (derived), against a printed p of 0.05. The one-sided p is 0.0587 (derived). Treating the printed p of 0.05 as significant under the paper's own asterisk convention (Table 3 footnote, p < 0.05), the recomputed value would not be. Review note: an earlier version of this bundle counted this row as a significance-decision mismatch. On review it was reclassified as uncounted, because the printed interval (0.0127, 4.08) and the printed p of 0.05 agree with each other and with the stated significance; only the printed SD disagrees, so the printed values do not determine which entry is in error. The recomputed p stays between 0.1173 and 0.1175 across rounding of the printed mean and SD (derived bounds). The printed 95 percent interval (0.0127, 4.08) implies an SD of 3.3653 (derived), and an SD of 3.3659 would give p = 0.05 (derived). The table's own 95 percent interval from SD 4.347 is (-0.593, 4.661) (derived), which includes zero.

Check chk-2, the ROO CDR change, has printed mean -0.291 and SD 0.257 with n = 12. The statistic is t = 3.9224 with df = 11, and the two-sided p is 0.00238 (derived), which matches the printed 0.0024 to the printed precision.

Check chk-3, the EVOO CDR change, has printed mean -0.154 and SD 0.240 with n = 13. The statistic is t = 2.3136 with df = 12, and the two-sided p is 0.03922 (derived), which matches the printed 0.039.

Check chk-4, the EVOO visual reproduction recognition change, has printed mean 1.462 and SD 1.81 with n = 13. The statistic is t = 2.9123 with df = 12, and the two-sided p is 0.01302 (derived), which matches the printed 0.013.

Several other printed values were recomputed in the same way and are not counted as checks. The ROO Abeta42/Abeta40 change in Table 5 (mean -0.0034, SD 0.004, n = 12, printed p = 0.041) gives a two-sided p of 0.0133 (derived). Across the rounding bounds of the printed mean and SD, p lies between 0.0058 and 0.0256 (derived), which does not contain 0.041. The printed interval (-0.0066, -0.00019) implies an SD of 0.00504 (derived). Table 1 reports p = 0.87 for baseline CDR between groups, while a Welch two-sample t-test from the printed means and SDs gives t = 0.4875 and p = 0.6305 (derived). Both discrepancies are outside the rounding bounds and are reported here without being counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the uncounted EVOO overall-score discrepancy. The printed mean and SD for the EVOO overall score in Table 4 give p = 0.1174 (derived). The printed p of 0.05 and the printed interval both imply a smaller SD, 3.3653 (derived), which is 22.6 percent below the printed 4.347 (derived as (4.347 - 3.3653) / 4.347). The rounding bounds on the printed mean and SD do not reconcile the two values, because the recomputed p moves only between 0.1173 and 0.1175 (derived).

The alternative that would reproduce the reported p is an unadjusted paired test with SD 3.366, or a statistic from a different model. Section 2.11 describes only one-sample and two-sample t-tests and does not describe a covariate or mixed model for this row. Under a one-sided test the recomputed p is 0.0587 (derived), which still exceeds 0.05. The sensitivity to the choice of the significance boundary is that the decision flips only if p = 0.05 is treated as significant; under a strict less-than threshold the printed value is not significant and no decision flip would be counted. This audit treats the paper's asterisk convention as the basis for the flip and states that choice here.

## Falsification Checks & Alternative Explanations

Before it was reclassified, the overall-score row was tested with the three falsification fields required for a significance-decision mismatch. The model-adjustment field records that no covariate or model adjustment is described for the overall-score row, so the recomputation is unadjusted. The methods-quote field records the paper's statement that within-group changes were tested by one-sample t-tests. The tailedness field records that the printed interval is two-sided and that the one-sided p of 0.0587 also exceeds 0.05.

The alternative explanation that cannot be excluded from the printed text is an adjusted model or a different variance estimate that the authors used to produce the printed interval and p-value, while the table SD column reports an unadjusted change SD. The text does not describe such a model, and the three within-group rows that do reproduce (CDR and VR IIR) use the same column convention, which argues against a column-wide labelling difference. A single misprinted SD is another explanation that the printed text cannot exclude. For these reasons the row is not counted.

The three counted checks, all REPRODUCED_CLEAN, confirm that the same table column and the same one-sample t-test convention reproduce the printed p-values for CDR (ROO and EVOO) and VR IIR (EVOO) to the printed precision. Typographical issues in Table 1 (the ROO body weight cell reads "74.± 3 ± 12.4") and in the Table 4 CI column labelling were noted and not counted.

## Limitations & Scope of Verdict

This audit covers the Table 4 nhst rows that have printed mean, SD, and p-value values, plus the discrepancy in the Table 1 and Table 5 rows described above. It does not cover the 2-way ANOVA results for neuroimaging, the permeability regression, or the functional connectivity p-values in Table 2, because those analyses are not reproducible from the printed summary statistics. The supplementary tables S1 and S2 and the certificate of analysis were not in the cached source and were not examined.

The verdict is REPRODUCED_CLEAN on the three counted Table 4 checks. The EVOO overall-score row, the Table 5 Abeta42/Abeta40 row and the Table 1 baseline CDR p-value are reported as uncounted discrepancies. A significance-decision reading of the overall-score row would depend on treating the printed p of 0.05 as significant and on the printed SD being correct, while the printed interval supports the stated significance. The audit does not allege intent, and the discrepancy may arise from a documented analysis choice that is not reproduced in the printed text. A corrected or clarified analysis from the authors would resolve it.

# Audit Report: Effects of community health worker-led interventions on cardiometabolic outcomes in vulnerable populations: A systematic review and meta-analysis.

- Work ID: `clin-pmc13514067`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pgph.0007191`
- PMCID: `PMC13514067`
- Journal: PLOS global public health

## Target Work & Canonical Source Anchors

The target is a systematic review and meta-analysis of 30 randomized controlled trials of community health worker-led interventions, with pooled outcomes for systolic and diastolic blood pressure, body mass index, HbA1c and LDL cholesterol. The article was published in 2026 and is registered as PROSPERO CRD420251248842. The canonical source is the PMC JATS XML for PMC13514067, cached at the pinned source anchor below. The audit used that XML only.

- `pmc_pmc13514067` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13514067&retmode=xml` (SHA-256: `be55c9955d54dba5d9c9356db8e4a3c9f68b8718d697f716d4fb2fc91a6848da`)

The Supporting Information files (S1 to S12, including the extracted dataset in S5 and the forest and funnel plots) were not retrieved for this audit, so every check below uses only the printed text, Table 1, Table 2 and Table 3. Table 1 lists 30 trials with sample sizes from 34 to 2,312 participants. Table 2 lists pooled estimates, confidence intervals, heterogeneity, Egger tests and trim-and-fill estimates for five outcomes. Table 3 lists GRADE ratings. The 30 sample sizes in Table 1 sum to 15,295, which matches the participant total in Results 3.1 and the Abstract. The Table 1 follow-up column has a median of 12 months and a range of 6 to 60 months.

## Audited Claims & Verbatim Quotes

The paper's primary claims are pooled reductions in systolic and diastolic blood pressure, with smaller reductions in BMI and HbA1c and no significant change in LDL cholesterol. Each test statistic and the sentence describing it were checked against the table that prints it. The three quotations below are the passages on which the sealed finding rests.

- Results 3.4: "The Egger test did not indicate funnel plot asymmetry (t = -0.49, df = 26, p = 0.63)."
- Results 3.3: "where these same moderators explained 70-78% of between-study heterogeneity (p < 0.01)"
- Results 3.6: "(R 2 = 77.6% and 69.4% respectively, both p < 0.01)"

The Results 3.3 range (70 to 78 percent) and the Results 3.6 values (77.6 and 69.4 percent) describe the same moderators. The whole-percent rounding of 77.6 is 78, which agrees with the range. The whole-percent rounding of 69.4 is 69, not 70. This is the one sealed discrepancy.

Other printed claims were checked by recomputation or by comparison with Table 2 and found to agree within rounding. These include the pooled WMD and confidence interval for each outcome, the trim-and-fill midpoints, the LMIC and HIC subgroup estimates, the I2 values in the text, and the statement that all five prediction intervals cross zero.

## Deterministic Forensic Verification

Nine kernel rows were run in total. Eight are sealed: seven `nhst` rows reproduced (`REPRODUCED_CLEAN`) and one `claim_consistency` row returned `CLAIM_CONSISTENCY_MISMATCH`. One further `nhst` row (SBP USA subgroup) was run and is left unsealed, explained below. Counts are taken from the sealed proof file after the final seal.

Sealed checks, with the kernel-recomputed p values:

- `chk-egger-sbp-t`: t = 0.49, df = 26 (printed in the text), recomputed two-sided p = 0.6282, printed p = 0.63. Reproduces.
- `chk-egger-dbp-t`: t = 0.27, df = 20, recomputed p = 0.7899, printed p = 0.79. Reproduces. The df is not printed in the row; it is N studies (22) minus 2, the convention the SBP row shows (28 minus 2 equals 26).
- `chk-egger-bmi-t`: t = 0.61, df = 15 (17 minus 2), recomputed p = 0.5510, printed p = 0.554. Reproduces once the printed t is allowed its rounding interval of 0.605 to 0.615, which gives p between 0.5478 and 0.5542.
- `chk-egger-hba1c-t`: t = 0.94, df = 13 (15 minus 2), recomputed p = 0.3644, printed p = 0.37. Reproduces once the printed t is allowed its rounding interval of 0.935 to 0.945, which gives p between 0.3619 and 0.3668.
- `chk-egger-lmic-z`: z = 0.85 (the text prints z = -0.85, p = 0.39), recomputed two-sided p = 0.3953 at the point value, with the rounding interval of 0.845 to 0.855 giving p between 0.3923 and 0.3981. Reproduces.
- `chk-qm-chi2-df2`: chi-square 3.88 with df = 2, recomputed p = 0.1437, printed p = 0.144. Reproduces.
- `chk-qm-chi2-df1`: chi-square 1.77 with df = 1, recomputed p = 0.1834, printed p = 0.18. Reproduces.
- `chk-matched-bmi-r2-70-vs-69.4`: the Results 3.3 value 70 (whole percent) and the Results 3.6 value 69.4 (one decimal) are the same moderator's R2. The gap is 0.6 points; the tolerance is the two half-units, 0.5 plus 0.05, which is 0.55. The kernel returned `CLAIM_CONSISTENCY_MISMATCH`.

Summary of the nine kernel rows run: seven reproduced, one sealed discrepancy, and one unsealed drift (SBP USA, below).

Two checks were not run as kernel rows. The subgroup weighted-mean conservation mode does not apply, because the subgroup values are random-effects pooled estimates, not raw means. The Table 1 sample-size sum was added by hand and matches 15,295 exactly; as a count-only sum it was not sealed.

Checks that were computed by hand and not sealed, with the reason for each:

- SBP USA subgroup, Egger t = -1.04, printed p = 0.30. With df = 13 the recomputed p is 0.3173 (kernel verdict `MINOR_NHST_DRIFT`). The row prints no df. The printed p lies inside the range over all df from 1 to infinity, which is 0.2983 to 0.4875, and with df of about 1000 the p is 0.2986. The z reference gives 0.2983, which also rounds to 0.30. The LMIC row in the same table uses z, but the paper does not state which reference applies to the USA row. The result therefore depends on an unstated test or df, so it is listed as unsealed.
- Prediction intervals, with midpoints computed from the printed endpoints. A symmetric prediction interval is centred on the pooled estimate. SBP midpoint -3.725 against -3.72 (0.005, within rounding); BMI midpoint -0.385 against -0.39 (0.005, within rounding); LDL-C midpoint -0.825 against -0.83 (0.005, within rounding). Diastolic BP midpoint -2.465 against -2.22 (gap 0.245) and HbA1c midpoint -0.26 against -0.31 (gap 0.05) are outside rounding. No kernel mode covers prediction intervals, so these two are listed as unsealed discrepancies with their arithmetic.
- Region subgroups for SBP: 3 (Africa) + 9 (Asia) + 15 (USA) = 27, against 28 trials in the SBP analysis. The paper does not state that these subgroups are exhaustive. It does not name the trial left out. Table 1 lists trials from Argentina and the Netherlands, and neither country fits the three region labels. The USA and HIC rows both print 15 trials but different estimates (-1.73 and -2.36), so the two rows do not hold the same trials. Count-only, not sealed.
- I2 range in Results 4.1 and 4.2: "I2 96 to 99%" across outcomes. Overall I2 values in Table 2 range from 98.6% (DBP and BMI) to 99.1% (SBP). The lower bound of 96 matches no printed overall I2. No kernel mode compares a range with a set of rows, so this is listed as unsealed.
- GRADE ratings (Table 3). Each domain rated "Serious" lowers the certainty by one level from High. SBP has three serious domains (risk of bias, inconsistency, publication bias) and is printed as Low, which the one-level tally gives as Very Low. DBP has the same three domains and is printed as Low. BMI has three serious domains (risk of bias, imprecision, publication bias) and is printed as Moderate, which the tally gives as Very Low. LDL-C has three serious domains and is printed as Low, which the tally gives as Very Low. HbA1c has four serious domains and is printed as Very Low, which agrees. The paper does not state a different tally rule. No kernel checks GRADE, so this is reported and not sealed.
- Fixed-effect confidence intervals are very narrow relative to the random-effects intervals (for example LDL-C -0.29 to -0.28 against -4.70 to 3.04). Their implied standard errors cannot be checked without study-level data, which is in supplement S5 and was not retrieved.
- Egger test for the HIC SBP subgroup (15 trials). Results 2.4 says formal publication bias testing was conducted for subgroups with 10 or more trials. Table 2 prints a dash for this row, and no Egger statistic is reported for it in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed discrepancy, the whole-percent rounding of the printed 69.4 is 69. A lower bound of 70 would require the underlying value to be at least 69.5, which is 0.1 above the printed value and outside its one-decimal rounding interval of 69.35 to 69.45. The upper bound, 78, is the rounding of 77.6 and is consistent. The comparison tolerance is 0.55 points, and the gap is 0.6 points, so the discrepancy is small but larger than the tolerance.

For the unsealed SBP USA row, the Egger t under df = 13 that gives p = 0.30 is about 1.08 (the kernel solves to 1.0795). The printed t of 1.04 gives p = 0.3173 under t(13), and p = 0.2983 under the normal reference. The printed p is therefore matched by the z reference but not by t with the paper's convention.

For the prediction intervals, the symmetric midpoint rule gives a centre of -2.465 for DBP, 0.245 away from the printed pooled estimate -2.22. The HbA1c centre of -0.26 differs from -0.31 by 0.05. Sensitivity to rounding cannot account for either gap, since the rounding half-unit of each endpoint is 0.005 for DBP and 0.005 for HbA1c.

Sensitivity of the headline. The sealed discrepancy concerns a descriptive range in the results text. It does not enter the pooled estimates, the significance decisions, or the GRADE ratings, and the explained-heterogeneity figures are supporting values for the moderator analysis. The kernel classes it as a tier 3 minor rounding issue, and it is recorded as not affecting the headline finding.

## Falsification Checks & Alternative Explanations

For the sealed finding, three alternatives were tested.

- A joint R2 for both moderators. A joint R2 cannot be below the larger single value (77.6 percent), so the lower bound of 70 cannot be a joint value. The range is therefore read as per-moderator.
- A convention that rounds to 70 at a coarser step. Rounding 69.4 to the nearest 5 or 10 points gives 70, but the upper bound 77.6 is rounded to whole points (78), so the paper would be applying two different conventions to the two ends of one range. The paper does not state such a convention.
- An approximate range ("about 70"). The text does not use approximate wording. The discrepancy is therefore left as printed, and the paper's authors would need to confirm the intended value.

None of the three alternatives clears the discrepancy. The remaining question, which value the authors intended, cannot be settled from the printed text. The finding is stated as a rounding discrepancy and its impact is recorded as not affecting the headline.

For the Egger rows, the df used is N studies minus 2 for the diastolic, BMI and HbA1c rows. This is the convention the SBP row demonstrates (df = 26 for 28 trials). The z reference is an alternative for the LMIC row, which the paper prints as z. For the SBP USA row, the z reference fits and t(13) does not, so that row is unsealed rather than counted as a finding. The BMI and HbA1c rows each pass only within the rounding interval of the printed t, and they are counted as reproduced for that reason.

The GRADE and prediction-interval observations have no kernel mode and are not findings of this audit. They are reported as observations with their arithmetic so that a reader can check them against the printed table.

## Limitations & Scope of Verdict

This verdict covers the printed text, Table 1, Table 2 and Table 3 of the JATS XML cached for PMC13514067. Study-level data and the Supporting Information were not retrieved, so pooled estimates, fixed-effect confidence intervals, the trim-and-fill results and the subgroup study counts were not recomputed from study inputs. The random-effects estimator for the pooled estimates is named but its variance estimator is not stated, so the pooled values were checked only against their printed intervals and not recomputed. The prediction-interval and GRADE observations have no kernel mode and are stated as observations only.

The verdict is FINDING_CONFIRMED because one discrepancy between two printed values of the same quantity passes the rule for sealing small rounding discrepancies. It is recorded as a tier 3 rounding issue that does not affect the headline finding. It is not a judgement about the conclusions of the meta-analysis as a whole, which rest on the pooled estimates and their intervals.

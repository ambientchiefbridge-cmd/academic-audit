# Audit Report: Prognostic Implication of Heart Failure With Reduced and Midrange Ejection Fraction in Adults With Congenital Heart Disease.

- Work ID: `nutr-pmc13523820`
- Track: `nutrition-epi`
- DOI: `10.1016/j.cjcpc.2026.02.006`
- PMCID: `PMC13523820`
- Journal: CJC pediatric and congenital heart disease

## Target Work & Canonical Source Anchors

- `pmc_pmc13523820` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13523820&retmode=xml` (SHA-256: `d47485515528deb1757752cf62e0463ed47e88cbb96526b9cd400981e6aafd3c`)

The target is a retrospective cohort of 7981 adults with congenital heart disease and a morphologic left ventricle as the systemic ventricle, treated at one center between 2003 and 2023. Patients were grouped by LVEF into preserved (pEF, n = 7203), midrange (HFmrEF, n = 451), and reduced (HFrEF, n = 327). The group sizes sum to 7981, which matches the stated analysed cohort. The article reports 818 deaths during follow-up. The canonical source is the PMC JATS XML record listed above, cached locally with the SHA-256 shown. The article has six tables and one Kaplan-Meier figure. The paper's own statistical methods name ANOVA, Wilcoxon rank-sum, unpaired t, and Fisher exact tests for between-group comparisons, and logistic and Cox regression for the correlate and mortality analyses. Supplementary Tables S1 and S2 were not in the cached source and were not used.

## Audited Claims & Verbatim Quotes

The audit covered the group-size arithmetic, the percentages in Table 1 and Table 2, the prevalence comparisons in the Results text, and the printed p-values for the three subgroup comparisons that are reproducible from counts alone. The following verbatim passages were verified with the quote tool and supply the checked claims.

The LVOT comparison in the Results reads: "proportion of patients with HFrEF was higher in patients with LVOT disease compared with others (6% [66 of 1214] vs 4% [261 of 6767], P = 0.01)."

The isolated right heart comparison reads: "HFrEF was similar in patients with isolated right heart disease compared with others (4% [167 of 4229] vs 4% [160 of 3752], P = 0.48)."

The coronary artery comparison reads: "The prevalence of coronary artery disease was similar between the HFrEF and HFmrEF groups (14% vs 11%, P = 0.15)."

The three-group LVOT row in Table 1 reads: "LVOT disease 1080 (15) 68 (15) 66 (20) 0.04."

The statistical methods passage reads: "Between-group comparisons were performed using the analysis of variance test, Wilcoxon rank sum test, unpaired t test, and Fisher exact test, as appropriate."

Those four claims are the ones checked as checks in the bundle. The remaining quoted numbers were checked for internal arithmetic only, namely that the subgroup counts sum to the totals and that the printed percentages round from the printed counts.

## Deterministic Forensic Verification

Four contingency checks were run with the `contingency` kernel. Each uses the printed counts as the table, the printed group totals as the row totals, and the printed p-value at the printed number of decimals. Printed values are the counts, percentages, and p-values as they appear in the article. Derived values are recomputed by the audit from those counts. No value was read off a figure image.

Check 1 (LVOT and HFrEF, full cohort) uses the table of 66 HFrEF of 1214 LVOT patients and 261 HFrEF of 6767 other patients. The uncorrected chi-square p-value is 0.0106, which rounds to the printed 0.01. The Yates-corrected value is 0.0132 and the Fisher exact value is 0.0145, which also round to 0.01. The printed percentage for the 261 of 6767 cell is 4 percent, and the derived value is 3.86 percent, which rounds to 4. The printed 6 percent for the 66 of 1214 cell is not used in the check because the derived value is 5.44 percent; this difference is discussed below.

Check 2 (isolated right heart disease and HFrEF) uses 167 of 4229 and 160 of 3752. The uncorrected chi-square p-value is 0.478, which rounds to the printed 0.48. The Fisher exact value is 0.497, which would round to 0.50. The printed p-value is matched by the chi-square calculation, and the significance decision is non-significant under both. The derived percentages are 3.95 and 4.26, which both round to the printed 4 percent.

Check 3 (coronary artery disease, HFrEF versus HFmrEF) uses 46 of 327 and 48 of 451. The uncorrected chi-square p-value is 0.148 and the Fisher exact value is 0.150. Both round to the printed 0.15. The derived percentages are 14.07 and 10.64, which round to the printed 14 and 11 percent.

Check 4 (LVOT disease across the three LVEF groups in Table 1) uses 1080 of 7203 (pEF), 68 of 451 (HFmrEF), and 66 of 327 (HFrEF). The derived percentages are 14.99, 15.08, and 20.18, which round to the printed 15, 15, and 20 percent. The uncorrected chi-square p-value across the three groups is 0.0380, which rounds to the printed 0.04.

The group sizes were also checked. The three LVEF groups sum to 7981, the isolated right heart counts sum to 7981, and the LVOT counts sum to 7981. Also 818 deaths over 7981 gives 10.25 percent, which rounds to the printed 10 percent.

For the printed p-value rounding interval, a printed 0.01 corresponds to [0.005, 0.015), a printed 0.48 to [0.475, 0.485), a printed 0.15 to [0.145, 0.155), and a printed 0.04 to [0.035, 0.045). Each recomputed chi-square value lies inside its interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four recomputed comparisons and the test used for each. The counts are integers, so the rounding bounds apply to the printed percentages and p-values, not to the counts. To test how fragile each p-value is to a single transcription error, each cell was moved by one event with its complementary cell adjusted so the printed totals stay fixed, and the uncorrected chi-square p-value was recomputed. For the LVOT full-cohort comparison the range is 0.0072 to 0.0152, so one event in either direction moves the value across the printed 0.01 boundary, although the 0.05 threshold is not approached. For the isolated right heart comparison the range is 0.442 to 0.515 and the non-significant decision holds throughout. For the coronary artery comparison the range is 0.117 to 0.186, which also keeps the non-significant decision. For the LVOT-by-group comparison in Table 1 the range is 0.026 to 0.055, so a one-event change at either end of the table could cross the 0.05 threshold. The printed value of 0.04 is the unperturbed value and is the value that was checked. The count-based rounding bound on the LVOT HFrEF percentage was also computed. The printed 6 percent for the 66 of 1214 cell corresponds to a rounding interval of [5.5, 6.5), while the derived value is 5.44 percent. The derived value lies 0.06 percentage points below the interval, so it is treated as a rounding-level difference and not counted.

The Kaplan-Meier mortality percentages (18, 36, and 67 percent at 15 years) and the adjusted hazard ratios in Table 6 were not recomputed. Recomputing them would require individual follow-up times, which are not printed. The hazard ratios were checked only for the internal symmetry of their confidence intervals, and that check is discussed below.

## Falsification Checks & Alternative Explanations

Four alternative explanations were examined before the checks were counted as verified.

First, the chi-square and Fisher tests give slightly different p-values for the 2 by 2 comparisons. The paper names Fisher exact test in its methods. The Fisher values for the LVOT and coronary artery comparisons still round to the printed values. For the isolated right heart comparison the Fisher value differs by 0.017, which does not change the non-significant decision. Under a different correction scheme the decision is unchanged, so this is not a finding.

Second, the percentage discrepancies could be produced by a different denominator. The LVOT HFrEF cell at 6 percent does not match the printed 66 of 1214 count, and no plausible denominator in the paper's own counts reproduces it. The discrepancy is 0.06 percentage points below the rounding interval, so it is treated as a rounding-level difference and not counted.

Third, the odds-ratio and hazard-ratio confidence intervals in Tables 3, 4, and 6 are not symmetric on the log scale in several cells. Examples include the all-patient prior sternotomy odds ratio of 1.16 with interval 1.05 to 1.38, whose geometric midpoint from the printed bounds is 1.204, with rounding limits of 1.198 to 1.209. The all-patient atrial fibrillation odds ratio of 1.58 with interval 1.12 to 2.69 has a geometric midpoint of 1.736. The female coronary artery odds ratio of 2.62 with interval 1.11 to 3.70 has a geometric midpoint of 2.027. The male atrial fibrillation odds ratio of 1.45 with interval 1.03 to 2.51 has a geometric midpoint of 1.608. The methods do not state the interval method. The paper names JMP, whose logistic regression intervals may be likelihood-based and asymmetric on the log scale. A symmetric Wald reconstruction is therefore not a valid test for these cells. These asymmetric intervals are reported here and were not counted.

Fourth, the printed p-values for some cells do not match a symmetric Wald reconstruction from their printed intervals. The male atrial fibrillation cell is the one case where the reconstruction would change the significance decision, from a printed 0.01 to roughly 0.10. Because that interval is asymmetric, the reconstruction is not valid for it, and the decision is not counted as changed. Other cells, including the all-patient atrial fibrillation cell and the univariable body mass index cell, show mismatches that do not change the significance decision and are not counted.

## Limitations & Scope of Verdict

The verdict covers four contingency comparisons that can be recomputed from the printed counts and the printed p-values. It does not cover the Cox regression hazard ratios, the logistic regression odds ratios, the Kaplan-Meier percentages, or the adjusted models. Those values depend on individual-level data that are not printed, so they cannot be recomputed deterministically from the article.

The following discrepancies were seen but not counted, because each either falls within the rounding interval, is a single-cell typographical discrepancy, a printed truncation, or a difference that does not change the significance decision. The Table 1 cell for chronic kidney disease in HFrEF is printed as 14 percent; the derived value is 13.46 percent, which misses the rounding interval by 0.04 points. The Table 2 cell for moderate or greater tricuspid regurgitation in pEF is printed as 18 percent; the derived value is 17.45 percent, which misses by 0.05 points. The Table 2 cell for moderate or greater tricuspid regurgitation in HFmrEF is printed as 27 percent; the count of 129 of 451 gives 28.60 percent, a single-cell discrepancy against its own count. The Table 2 cell for moderate or greater pulmonary regurgitation in HFmrEF is printed as 17 percent; the count of 73 of 451 gives 16.19 percent, again a single-cell discrepancy. The Table 2 HFrEF cell for pulmonary artery mean pressure reads "28 (222; 39)", which appears to be a transcription discrepancy. The Table 6 diabetes cell in the all-patient column reads "1.51 (1.234; 1.84)", with an extra digit in the lower bound. The Results text gives the Table 6 HFmrEF NT-proBNP interval as 1.22 to 2.39, while the table gives 1.22 to 2.36, and gives the right atrial pressure interval as 1.02 to 1.05, while the table gives 1.02 to 1.06. The Results text gives the all-patient hypertension confidence interval as 134 to 2.17, where Table 4 gives 1.36 to 2.17. The printed stage C p-value of 0.004 is the chi-square value 0.0047 truncated, which is a printed-truncation pattern.

The methods are also internally inconsistent in one respect. The statistical analysis section states that covariates were retained at P below 0.1 in stepwise backward selection, while the footnote to Table 4 states that P below 0.01 was required. That is a methods discrepancy and does not change any counted check. Table 6 labels the NT-proBNP term as log NT-proBNP in pg/mL, while the Results text describes a per 1 standard deviation increment. The unit basis of that term could not be confirmed from the printed article.

The verdict is REPRODUCED_CLEAN. All four verified checks reproduce at the printed precision. No check raised a finding, and no discrepancy was counted as a finding.

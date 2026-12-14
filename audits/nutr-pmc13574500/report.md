# Audit Report: Prediction of left atrial appendage dysfunction by atrial strain imaging in patients with rheumatic mitral stenosis in sinus rhythm.

- Work ID: `nutr-pmc13574500`
- Track: `nutrition-epi` (scaffold label; the paper is a cardiology echocardiography study)
- DOI: `10.1093/ehjopen/oeag130`
- PMCID: `PMC13574500`
- Journal: European heart journal open

## Target Work & Canonical Source Anchors

- `pmc_pmc13574500` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13574500&retmode=xml` (SHA-256: `fef15379551e8280230d65859259a257c4ff38ff57b6f3f16c114e2a02a04375`)

The target is a prospective single-centre cross-sectional study conducted from July 2023 to June 2024. It enrolled 138 patients with severe rheumatic mitral stenosis in sinus rhythm. Patients were divided by left atrial appendage emptying velocity (LAAEV): 108 patients with LAAEV below 25 cm/s (group A) and 30 with LAAEV at or above 25 cm/s (group B). The group sizes are printed in Table 1 and Table 2. The paper's main claim is that left atrial reservoir strain predicts LAA inactivity, with an area under the curve of 0.950.

The audit used only the canonical PMC JATS XML, cached and hashed in the snapshot above. No supplementary table was available in the cache, so the supplementary Tables S1 to S8 are not part of this audit. Patient-level data are not printed, so the logistic regression, receiver operating characteristic and Mann-Whitney results were not recomputed.

## Audited Claims & Verbatim Quotes

Claim 1, Table 2 mitral valve mean gradient row: "MVMG, mmHg 13.52 ± 6.41 10.33 ± 6.13 0.016".

Claim 2, Table 1 fibrinogen row: "Fibrinogen (mg/dL) 514.99 ± 229.48 164.33 ± 60.86 <0.0001".

Claim 3, Table 2 LASEC grade counts: "LASEC grade 0 or 1+ 8 (7.4%) 24 (80%) <0.0001 2+ 34 (31.5%) 6 (20%) 3+ 47 (43.5%) 0 (0%) 4+ 19 (17.6%)".

The Table 2 LAVI row was also examined: "LAVI, mL/m 2 63.17 ± 27.23 52.73 ± 21.81 0.045". It is not a counted check, for the reasons given below.

Method statement used for the test identity: "an unpaired Student’s t -test was performed to compare the two groups." The significance threshold is stated as "A P -value of <0.05 was considered significant." No tailedness is stated anywhere in the Methods.

## Deterministic Forensic Verification

The paper prints means, standard deviations, group sizes, p values, counts and percentages, but no t statistic for the group comparisons. Each t statistic below was derived from the printed means, standard deviations and group sizes with the pooled-variance formula that the Methods name, and each p value was derived from that t with the two-sided Student distribution at 136 degrees of freedom (108 plus 30 minus 2). Rounding ranges were derived by moving each printed mean and standard deviation by its half-unit of 0.005.

Check 1, mitral valve mean gradient (check type nhst). Derived t = 2.434 at df 136. Derived two-sided p = 0.0162, with a rounding range of 0.0158 to 0.0167. The printed p of 0.016 falls inside that range. Under Welch's unequal-variance test the derived p is 0.0160, with a range of 0.0156 to 0.0164, which also reproduces. Verdict REPRODUCED_CLEAN.

Check 2, fibrinogen (check type nhst). Derived t = 8.269 at df 136. The derived two-sided p is far below 0.0001 under both the Student and the Welch test, so the printed "<0.0001" reproduces. Verdict REPRODUCED_CLEAN.

Check 3, LASEC grade counts (check type contingency). Group A counts 8, 34, 47 and 19 sum to 108, and group B counts 24, 6, 0 and 0 sum to 30. Both sums match the printed group sizes. Each printed percentage reproduces at its printed precision when the count is divided by its group denominator: 7.4, 31.5, 43.5 and 17.6 percent for group A, and 80 and 20 percent for group B. The derived chi-square on the 2 by 4 table is 72.76 with 3 degrees of freedom, which gives p far below 0.0001, consistent with the printed "<0.0001". Verdict REPRODUCED_CLEAN.

All three counted checks are substantive and all reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed summary statistics to the derived p values and the test-variant sensitivity. No value was read from a figure image, and Figures 1 to 4 were not used.

Test variant. The Methods name the Student t-test, but most printed p values in Tables 1 and 2 match Welch's unequal-variance test rather than the pooled-variance test. Derived from the printed rows: age gives Student 0.094 and Welch 0.173 (printed 0.173); LVEDV gives 0.652 and 0.681 (printed 0.680); LVESV gives 0.054 and 0.087 (printed 0.087); LVEF gives 0.751 and 0.742 (printed 0.742). The counted checks reproduce under either variant, so their verdicts do not depend on this choice.

LAVI sensitivity. For the LAVI row the derived Student t is 1.933 and the two-sided p is 0.0553 (rounding range 0.0550 to 0.0556). The derived Welch t is 2.190 at about 56.7 degrees of freedom, with two-sided p 0.0326 (rounding range 0.0324 to 0.0328). The printed 0.045 reproduces under neither variant. Under the Student reading the derived p is above 0.05, while under the Welch reading, which matches most other rows, it is below 0.05 and the printed significance decision holds. A one-sided Student reading gives 0.028, which also keeps the decision.

## Falsification Checks & Alternative Explanations

The LAVI row was first drafted as a decision mismatch under the stated Student test with a two-sided reading. On review it was not counted. The printed p values elsewhere in the same tables follow the Welch test, which the Methods do not name, and under Welch the LAVI p remains below 0.05. A p mismatch that does not change the significance decision under a test variant the paper does not rule out is not treated as a finding. The LAVI value is therefore listed here as a discrepancy only.

Other discrepancies seen but not counted, because they are below the rounding threshold, do not change a significance decision, or are single-cell differences:

1. Table 1 sex p is printed as 0.200. The uncorrected chi-square on the 2 by 2 table gives 0.897, and Yates and Fisher give 1.000. All are non-significant.
2. Table 1 BMI p is printed as 0.286 and average heart rate p as 0.070. The derived Student and Welch values are 0.418 and 0.357 for BMI and 0.061 and 0.039 for average heart rate. Neither variant reproduces either printed value. The BMI decision is unchanged under both variants; for average heart rate the Welch value would fall below 0.05 while the printed value and the Student value do not.
3. The text gives the Table 3 model comparison as a change of 36.90 in chi-square, but the printed -2 log-likelihoods 123.77 and 56.87 differ by 66.90. Both give p below 0.001.
4. The text gives female sex as 77.7 percent in group A, and 84 of 108 is 77.78 percent, a difference below the 0.2 point threshold.
5. The text gives the LASct odds ratio confidence interval as 1.32 to 2.01, and Table 3 prints 1.33 to 2.01, a single-cell difference.
6. The overall fibrinogen, D-dimer and combined percentages, 57.2, 50.7 and 47.8 percent of 138, equal 79, 70 and 66 patients, the same counts printed for group A alone. This implies that no group B patient exceeded the cut-offs; the paper does not state this.

## Limitations & Scope of Verdict

The verdict covers the mitral valve gradient and fibrinogen comparisons and the LASEC count table. No patient-level data are available, so the derived t statistics are approximations from rounded summary statistics. The paper names the Student test while its printed p values mostly follow the Welch test; the counted checks reproduce under both. The LAVI p value and the other items above do not reproduce exactly and are reported as uncounted discrepancies.

Only the canonical JATS XML was used. The supplementary tables and figure images were not used for any value. The verdict does not evaluate the clinical claims, the diagnostic accuracy estimates, the logistic models or the receiver operating characteristic curves, because their underlying data are not printed.

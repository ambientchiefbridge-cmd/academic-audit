# Audit Report: Clinical benefit of optimization of heart failure therapy after heart failure hospitalization in adults with CHD.

- Work ID: `nutr-pmc13311908`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ijcchd.2026.100689`
- PMCID: `PMC13311908`
- Journal: International journal of cardiology. Congenital heart disease

## Target Work & Canonical Source Anchors

This audit covers a retrospective cohort study of adults with congenital heart disease, a systemic left ventricle and an LVEF of 40% or less, admitted for decompensated heart failure between 2003 and 2023. The exposure is a standardized guideline-directed medical therapy (GDMT) score at hospital discharge, and its change at one-year follow-up. Table 1 reports 153 patients split at a baseline GDMT score of 2 (64 above 2, 89 at or below 2). Table 4 reports 128 patients with one-year follow-up split by change in GDMT score (49 with a change above 0, 79 with a change of 0 or below). The canonical source is the PMC JATS full text, recorded as `pmc_pmc13311908` (`jats_xml`):

```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13311908&retmode=xml
SHA-256: 491dc5365ab7e908cba5c7c228584a4787e88844d2127bcd9bc49827ec441059
```

The supplementary material is listed in the source manifest but was not available to this audit. No value was read from a figure image. All numbers in this report are either printed in Tables 1 to 4 or computed by the audit from those printed values, and each is labelled as one or the other below.

## Audited Claims & Verbatim Quotes

The methods section states the comparison procedure: "Between-group comparisons were performed using independent t -test and Wilcoxon rank sum test for continuous variables, and Fisher's exact test for categorical variable." The table footnote states: "Data were presented as mean ± standard deviation, median (Q1, Q3), and count (%)."

The Results section makes a claim about the one-year safety indices: "There was no difference in the safety indices (heart rate, systolic blood pressure, serum potassium, and estimated glomerular filtration rate) between the 2 groups (Table 4)." This claim rests on the printed one-year p-values for heart rate, systolic blood pressure and potassium, which are tested below.

Four Table 4 rows are counted. Printed values are shown as mean ± SD for each group, then the printed p-value. Table 4 (columns: change above 0, N = 49; change at or below 0, N = 79): age 46 ± 17, 54 ± 16, p 0.09; one-year heart rate 68 ± 8, 73 ± 10, p 0.46; one-year systolic blood pressure 118 ± 15, 126 ± 19, p 0.19; one-year serum potassium 4.6 ± 0.5, 4.3 ± 0.4, p 0.37. Three Table 1 echocardiographic rows (columns: all, baseline GDMT above 2, baseline GDMT 2 or below) were also tested but are not counted, for the reason given under the falsification checks: LV end-diastolic volume 93 ± 28, 98 ± 27, 86 ± 32, p 0.34; LV end-systolic volume 61 ± 27, 66 ± 29, 54 ± 25, p 0.35; LV ejection fraction 29 ± 7, 32 ± 7, 28 ± 9, p 0.66. The verbatim source locator for each counted row is recorded in `proof.json`.

## Deterministic Forensic Verification

Each row was recomputed as a two-sided independent-samples t-test from the printed mean, standard deviation and group size. The printed source contains no t statistic, so the t statistic and its degrees of freedom are derived by the audit. Table 4 rows use the printed group sizes of 49 and 79, giving 126 degrees of freedom under the pooled test. The uncounted Table 1 rows were computed at the cohort group sizes of 64 and 89 (151 degrees of freedom) for comparison only.

Derived results, with the printed p-value first. Uncounted Table 1 rows: for LV ejection fraction, the printed p is 0.66, the derived pooled t is 2.967, and the recomputed two-sided p is 0.0035 (Welch 0.0024). For LV end-diastolic volume, the printed p is 0.34, the derived t is 2.439, and the recomputed p is 0.0159 (Welch 0.0132). For LV end-systolic volume, the printed p is 0.35, the derived t is 2.738, and the recomputed p is 0.0069 (Welch 0.0086). Counted Table 4 rows: for age, the printed p is 0.09, the derived t is 2.685, and the recomputed p is 0.0082 (Welch 0.0095). For one-year heart rate, the printed p is 0.46, the derived t is 2.960, and the recomputed p is 0.0037 (Welch 0.0023). For one-year systolic blood pressure, the printed p is 0.19, the derived t is 2.502, and the recomputed p is 0.0136 (Welch 0.0093). For one-year potassium, the printed p is 0.37, the derived t is 3.743, and the recomputed p is 0.0003 (Welch 0.0006).

Rounding bounds were computed rather than asserted. Each printed mean and SD was moved by half a unit in its last printed digit, across all sixteen corner combinations per row. Under the pooled test, the recomputed p-values for the counted rows range as follows: age 0.0023 to 0.0243; one-year heart rate 0.0003 to 0.0263; one-year systolic blood pressure 0.0044 to 0.0352; one-year potassium below 0.0001 to 0.0267. Under the Welch test the counted ranges stay below 0.036. No corner reproduces any printed p-value, and every corner stays on the significant side of 0.05. The nhst kernel (`verify_nhst`) returned a decision mismatch for each of the four counted rows at the point estimates.

Categorical rows were also recomputed from counts. The baseline male sex row (40 of 64 against 53 of 89) gives an uncorrected chi-square p of 0.712, which rounds to the printed 0.71. The one-year male sex row (31 of 49 against 47 of 79) gives 0.671, matching the printed 0.67. The methods name Fisher's exact test for categorical variables, and the Fisher values for these two rows (0.740 and 0.712) do not match the printed values, so the printed values follow the chi-square test. These two rows are not counted as findings and are not used to support any claim. Several other categorical p-values print a truncated third digit rather than a rounded one (for example a recomputed 0.797 printed as 0.79, and 0.918 printed as 0.91), which is not counted under the printed-truncation rule.

Subgroup counts were reconciled. In Table 1, the CHD severity counts reconcile to the group totals (12 = 7 + 5, 121 = 51 + 70, 20 = 6 + 14, and 64 + 89 = 153), and each printed percentage reproduces. In Table 4, the severity counts reconcile to 49 and 79 with each percentage reproducing. Table 2 counts sum to 153 (40, 49, 38, 18, 6 and 2), and the score distribution gives a mean of 2.39, matching the printed mean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each row, the audit solved for the equal group size that reproduces the printed p-value under the pooled t-test with the printed means and SDs. The results are approximately 26 per group for age, 4 for one-year heart rate, 16 for one-year systolic blood pressure, and 4 for one-year potassium. These are equal-group approximations, computed by the audit, and they are not printed in the paper. The Table 4 block prints group sizes of 49 and 79, and age at admission is a variable with no expected missingness. The paper states that missing data were handled by conditional imputation but does not say which variables had missing values or how many.

The sensitivity analysis is the rounding-bound range given above. It shows that the decision does not depend on the last printed digit of any mean or SD in the four counted rows.

## Falsification Checks & Alternative Explanations

Wilcoxon rank-sum test. The methods name this test for continuous variables without stating which rows used it. A rank test cannot be recomputed from means and SDs alone. For the printed magnitudes, such as 68 ± 8 against 73 ± 10 with 49 and 79 patients, a rank test would ordinarily be expected to give a p-value close to the t-test value rather than 0.46. The footnote presents some variables as mean ± SD and others (MELD-XI, NT-proBNP) as median (Q1, Q3), the usual convention when the first group is tested with the t-test and the second with the rank test, and all four counted rows are printed as mean ± SD. The audit cannot fully exclude an undisclosed row-specific test choice, and this remains the main uncertainty in the finding.

Welch versus Student test. Both variants place every row on the same side of 0.05 as the pooled test, so the choice of variance assumption does not explain the mismatch.

One-sided testing. A one-sided p-value is half the two-sided value, and the one-sided values remain far below the printed p-values for all four counted rows. Tailedness does not explain the mismatch.

Smaller echocardiographic subsets in Table 1. The three Table 1 echocardiographic rows print no per-row group size, and the printed all-patient means do not reconcile with the group means weighted at 64 and 89: LV end-diastolic volume gives 91.0 against a printed 93, LV end-systolic volume 59.0 against 61, and LV ejection fraction 29.7 against 29 (derived). This indicates that those rows may rest on different, unprinted denominators. Equal group sizes of about 2 to 12 per group would be needed to reproduce their printed p-values, which is implausible for a cohort of 153, but because the denominators cannot be fixed from the printed values these three rows are recorded and not counted.

Multiple-comparison adjustment. The paper reports no correction. A Bonferroni factor across the Table 4 comparisons does not reproduce all four printed values, so a single correction scheme does not account for the rows.

Different comparison in the one-year block. The one-year block carries asterisks only on echocardiographic and strain rows, and the table footnote defines the asterisk as a significant change from baseline. The p column is therefore read as a between-group test. A different quantity, such as change from baseline, would not be the quantity printed in that column, and the paper does not say so.

Single-cell copying. The printed p of 0.06 for the dual-chamber pacemaker row in Table 1 does not reproduce (recomputed chi-square p of 0.016), but it equals the recomputed p of the adjacent biventricular row (0.063). This is consistent with a copied value, and it is recorded here rather than counted.

Discrepancies recorded but not counted, under the rounding-margin and typo rules. The male sex percentage in the baseline GDMT 2 or below column is printed as 50 percent, but 53 of 89 is 59.6 percent, and the total of 93 and the 61 percent total are consistent with 40 plus 53. The tricuspid regurgitation total is printed as 50 (34 percent), but 50 of 153 is 32.7 percent. The coronary artery disease total of 13 (9 percent) gives 8.497 percent, a margin of 0.003 points. The Table 2 ARNI row (16, 11 percent) gives 10.46 percent, a margin of 0.04 points. The Table 4 baseline male sex cell of 47 (60 percent) in the change-at-or-below-0 column gives 59.49 percent, a margin of 0.006 points. The Table 2 standard deviation of 1.22 differs from the 1.18 recomputed from the score distribution, a difference of 0.04. The Results text gives one-year NT-proBNP as 484 [238, 1261] and 976 [411, 2088] pg/ml, while Table 4 prints 784 (338, 1361) and 1106 (652, 2088). Abstract and Results give different p-values for the same change-in-GDMT readmission hazard ratio (p below 0.001 against p equal to 0.01). The Table 4 text confidence intervals for mean differences (for example 0.44 [-0.21, 0.66]) are not centred on the printed estimate, which a bootstrap or other asymmetric method could produce. The hazard-ratio point estimates in Tables 3 and 5 are not at the geometric midpoint of their printed intervals; the methods do not disclose an asymmetric interval method, but profile-likelihood or similar methods the paper does not rule out would produce this pattern, so it is not counted. Table 5 Model E for mortality under the change in GDMT gives 0.69 (0.29, 1.02), an interval that includes 1.0, while the Results state that the associations "remained statistically significant on multivariable analysis." The statement is general across models, so it is recorded here and not counted as a separate check.

## Limitations & Scope of Verdict

The audit used published summary statistics only. Individual-level data, the supplementary material listed in the source manifest, and any analysis code were not available. The verdict is scoped to the four Table 4 rows listed in `proof.json`. It does not evaluate the Cox models beyond the discrepancies recorded above, the Kaplan-Meier curves, or the causal interpretation in the Discussion.

The finding is provisional because the audit assumes that each printed p-value is a two-sided between-group test of the printed means and SDs, as the methods describe, and the paper does not state which test produced each row. The Table 4 rows print group sizes of 49 and 79, and the sizes required to reproduce their printed p-values are far smaller than those counts. The three Table 1 echocardiographic rows show the same pattern but are excluded from the verdict because their denominators are not printed. Across Table 4 most other continuous rows also differ from their recomputed p-values (for example one-year LV ejection fraction, 38 ± 9 against 34 ± 10, printed p 0.72), which is consistent with the counted rows and is not counted separately.

The verdict does not establish why any p-value differs from the recomputed value, and it does not establish that the difference affects the clinical conclusions of the paper. The audit notes that the Results text relies on the one-year p-values to state that there was no difference in heart rate, systolic blood pressure or potassium between groups, and that the recomputed values do not support that statement under the stated test. The verdict makes no statement about intent.

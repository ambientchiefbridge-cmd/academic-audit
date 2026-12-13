# Audit Report: The effect of high-polyphenol Mediterranean diet on visceral adiposity (DIRECT PLUS)

- Work ID: `clin-pmc9523931`
- Track: `clinical-trials`
- PMCID: `PMC9523931`
- Journal: BMC Medicine (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc9523931` (`jats_xml`): canonical JATS XML from the PMC efetch endpoint, retrieved for this audit. The source reports an 18-month open-label, three-arm randomised dietary trial (healthy dietary guidelines, Mediterranean diet, and green-Mediterranean diet) in a workplace cohort in Israel, registered as ClinicalTrials.gov NCT03020186. Of 294 randomised participants, 286 had baseline abdominal MRI (Table 1 sample: HDG 98, MED 96, green-MED 92).
- The precheck found one table, three figures, one trial registration number, four funding groups, and one supplementary file set. Table 1 is the only printed table; it contains means, standard deviations, counts, and percentages by arm. The Results text prints percentage changes in visceral adipose tissue (VAT), weight, and waist circumference with standard deviations, and prints p-values for between-arm comparisons.
- The primary MRI, correlation, and dietary-component analyses depend on individual-level data that are not in the article. Those analyses were not recomputable and are discussed under limitations.

## Audited Claims & Verbatim Quotes

Four printed Table 1 statistics were recomputed. Each quote is the verified locator recorded in `proof.json`.

1. Age, by arm and for the full sample: HDG 51.1 (10.6), MED 51.5 (10.5), green-MED 49.8 (10.1), entire 50.8 (10.4).
2. Fasting glucose, by arm and for the full sample: HDG 102.1 (17.7), MED 100.6 (13.4), green-MED 102.9 (20.0), entire 101.8 (17.2) mg/dL.
3. Male waist circumference: HDG 110.7 (10.1), MED 110.7 (9.4), green-MED 110.0 (7.3), entire 110.5 (9.0) cm.
4. Male count and percentage by arm: 86 (87.8%), 85 (88.5%), 81 (88.0%), entire 252 (88.1%).

Values are labelled as printed (read from the source), derived (computed here), or read from a figure (none used).

## Deterministic Forensic Verification

All four checks returned REPRODUCED_CLEAN.

- chk-1 (`table_ratio_and_subgroup`, subgroup weighted mean and pooled SD, age). Derived pooled mean from the three arms is 50.82 (printed 50.8). Derived pooled SD by the within-plus-between identity is 10.40 (printed 10.4).
- chk-2 (`table_ratio_and_subgroup`, subgroup weighted mean and pooled SD, fasting glucose). Derived pooled mean is 101.85, which is 0.05 above the printed 101.8. Each arm mean is printed to one decimal, so each carries up to 0.05 of rounding, and the derived value is within that bound. Derived pooled SD is 17.18 (printed 17.2).
- chk-3 (`table_ratio_and_subgroup`, subgroup weighted mean and pooled SD, male waist circumference). Derived pooled mean is 110.48 (printed 110.5) and derived pooled SD is 9.01 (printed 9.0), using the male counts 86, 85, and 81 as subgroup sizes.
- chk-4 (`contingency`, male percentages). Derived percentages are 86/98 = 87.76, 85/96 = 88.54, and 81/92 = 88.04, which round to the printed 87.8, 88.5, and 88.0. The female counts 12, 11, and 11 are derived by subtraction from the printed group sizes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main claim tested by the text is that the green-MED arm lost more visceral fat than the MED arm: VAT change of -14.1% (SD 27.7) against -6.0% (SD 31.3), and the Results state "p < 0.05 green-MED vs. MED or vs. HDG groups." Using only the printed means, SDs, and arm sizes of 92 and 96 from Table 1, a Welch two-sample t-test gives t = 1.88 (df about 185) and a two-sided p of about 0.06. The corresponding green-MED versus HDG comparison (n = 98) gives t = 2.69 and p of about 0.007. The first unadjusted comparison therefore does not reach 0.05 under this approximation, while the second does. The Methods state that group differences were tested with ANOVA, Kruskal-Wallis, or chi-square tests, with Tukey or Bonferroni adjustments, and that log transformations were applied when needed. The printed p-value for the MED comparison therefore cannot be reproduced from the printed summary statistics, and the difference is not counted. The adjusted green-MED versus MED p-value of 0.023 reported in the Results is consistent with a covariate-adjusted model and is not tested here.

Weight and waist-circumference comparisons were examined the same way. Weight loss of green-MED versus HDG (t = 4.14, Welch p below 0.001) is consistent with the printed p below 0.001. Waist loss of green-MED versus HDG gives t = 2.67 and a Welch p of about 0.008, against a printed 0.02; both values are below 0.05, so the decision agrees, and the gap is not counted. Weight loss of HDG versus MED gives a Welch p of about 0.003, against a printed 0.02. The Tukey adjustment named in the Methods would raise that value, so the difference is attributed to the adjustment and is not counted. Both MED-versus-green-MED comparisons for weight and waist loss (t = 1.35 and 1.28) match the printed statement that they did not differ.

Correlation coefficients were examined for the sample sizes they imply. The printed r = 0.24 with p = 0.044 for Mankai consumption implies about 68 to 70 observations, while the green-MED arm had 92 participants; the printed r = 0.14 with p = 0.035 for walnut consumption implies about 227 observations. Neither sample size is printed, so the pairs cannot be resolved from the article and neither is counted.

## Falsification Checks & Alternative Explanations

The following were seen but not counted, under the rules for rounding, denominators, and unchanged decisions or for reasons that cannot be resolved from the printed text.

- Unadjusted green-MED versus MED visceral-fat p-value (described above). The Welch and pooled-variance approximations from printed summaries give about 0.06. The paper's stated tests, the transformations, and the imputed n used for change scores are not printed, so the mismatch may disappear under the paper's own test. Not counted.
- HDG versus MED weight-loss p-value (printed 0.02; Welch about 0.003). Explained by the Tukey adjustment named in the Methods. Not counted.
- Figure 1 caption describes the bars as "mean (SE)", while the Results give the same percentage changes without a label and the Methods say continuous variables are presented as means with standard deviations. If the values were standard errors, the implied SDs would be about 266 to 300 percentage points, which is implausible for these changes, so the printed values are most consistent with SDs. The labelling inconsistency is noted and not counted.
- Retention and completion rates. 89.8% of 294 randomised participants equals 264 (264/294 = 89.80%), which is consistent. 79.3% equals 233 of 294 (79.25%), which rounds to the printed value. No count is printed for the 286-participant analysis set, so the 79.3% figure is not checked against it.
- Abstract "29% VAT". The Table 1 proportions for men (29.9%) and women (19.9%) combine to a derived sample-weighted value of about 28.7% if the 34 women are used as the female count, which rounds to the printed 29%. Consistent, not counted as a check.

Alternative explanations for the matches above are rounding of one-decimal subgroup means and the use of printed SDs. No alternative explanation was needed for the four sealed checks.

## Limitations & Scope of Verdict

This verdict covers four Table 1 statistics and the arithmetic consistency of the printed means, SDs, and percentages. It does not cover the MRI change analyses, the adjusted models, the dietary-component and polyphenol associations, the correlation analyses, the adherence results, or the dropout comparison, because the individual-level data are not in the article, the Supplementary Tables were not available, and the printed p-values depend on test choices, transformations, and imputations that are not reproducible from the text. The paper's Methods state that the primary analysis was intention-to-treat with multiple imputation of 59 follow-up participants, which means the printed arm sizes for change scores may differ from the Table 1 baseline sizes used here. The audit does not assess the causal interpretation of the trial, the choice of dietary components, or the mechanistic discussion of polyphenols.

# Audit Report: Association of fasting glucose with lifetime risk of incident heart failure: the Lifetime Risk Pooling Project.

- Work ID: `nutr-pmc7983294`
- Track: `epidemiology`
- DOI: `10.1186/s12933-021-01265-y`
- Journal: Cardiovascular diabetology (2021)

## Target Work & Canonical Source Anchors

The target paper pools six US population cohorts from the Lifetime Risk Pooling Project and estimates lifetime risk of heart failure, years lived free of heart failure, and competing-risk hazard ratios for heart failure and non-heart-failure death. Exposure is fasting plasma glucose category (normal, prediabetes, diabetes), stratified by race, sex, and index age (40 to 59 years and 60 to 79 years). The canonical source is the PMC full-text record for PMC7983294 in the cached source snapshot, which contains two tables and two figures in the main text. Table 1 gives baseline characteristics and unadjusted event rates for the middle-aged index group. Table 2 gives adjusted Fine and Gray competing hazard ratios with 95% confidence intervals for the middle-aged index group.

Supplementary Additional file 1 (Tables S1 to S7 and Figures S1 and S2) is referenced in the text but is not in the cached main-text record. Any value that exists only in those supplementary files was not checked. Values in this report are labelled as printed (read from a table or the text), derived (computed here from printed values), or read from a figure image. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the printed hazard ratios for heart failure in the middle-aged index group and the text statements about whether each interval includes 1. Each quote was obtained with `desk.py quote` against the cached record.

1. "the HR of HF was significantly higher in White men (HR 1.39, 95% CI 1.15, 1.69)". Table 2 prints the same values for White men with prediabetes.
2. "and women (HR 1.29, 95% CI 1.04, 1.59)". Table 2 prints the same values for White women with prediabetes.
3. "as well as Black women (HR 1.59, 95% CI 1.19, 2.13) compared with normal FPG". Table 2 prints the same values for Black women with prediabetes.
4. "Black men with prediabetes did not have a significantly greater HR of HF in middle-age (HR 1.15, 95% CI 0.84, 1.57)". This is the text statement of non-significance for Black men with prediabetes.
5. "The competing risk-adjusted HR for incident HF in adults with diabetes was significantly higher than those with normal FPG across all race-sex groups". Table 2 prints the diabetes HR rows for White men (2.74, 2.09 to 3.59) and Black women (4.00, 2.98 to 5.36), among others.

## Deterministic Forensic Verification

Six hazard-ratio rows were checked with the `table_ratio_and_subgroup` kernel in the `log_ratio_ci_midpoint` mode, with decimals set to 2 and ratio kind HR. The kernel tests whether the printed point estimate is consistent with the printed interval on the log scale, within rounding, and flags asymmetry beyond a z threshold of 0.35. All six returned REPRODUCED_CLEAN.

- White men, HF, prediabetes: HR 1.39, interval 1.15 to 1.69.
- White women, HF, prediabetes: HR 1.29, interval 1.04 to 1.59.
- Black women, HF, prediabetes: HR 1.59, interval 1.19 to 2.13.
- Black men, HF, prediabetes: HR 1.15, interval 0.84 to 1.57. The interval includes 1, which matches the text.
- White men, HF, diabetes: HR 2.74, interval 2.09 to 3.59.
- Black women, HF, diabetes: HR 4.00, interval 2.98 to 5.36.

Derived values, computed here and not kernel outputs, are listed next. The geometric midpoint of each printed interval, the square root of the product of the bounds, is 1.3941, 1.2859, 1.5921, 1.1484, 2.7392 and 3.9966 for the six rows in the order above. Allowing for rounding of both the point estimate and the bounds, the feasible midpoint ranges are 1.3890 to 1.3992, 1.2808 to 1.2910, 1.5869 to 1.5973, 1.1431 to 1.1536, 2.7340 to 2.7444 and 3.9914 to 4.0018. Each range overlaps the rounding band of the printed point estimate, so every row is jointly consistent with rounding. The White women diabetes row, HR 2.43 with interval 1.79 to 3.28, has a geometric midpoint of 2.4231 at face value, which sits just below the printed-point band of 2.425 to 2.435. Its feasible range under joint rounding, 2.4178 to 2.4283, overlaps that band, so the row is consistent with rounding and is not counted as an anomaly.

Table 1 unadjusted diabetes prevalence was compared with the text. The text gives 11.9% for Black women, and Table 1 prints 12. The text gives 5.8% for White men and 4.3% for White women, and Table 1 prints 6 and 4. These differences are consistent with rounding of the same underlying values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single relation tested by the kernel. The printed point estimate must sit where the interval's log-scale midpoint implies, within rounding. Log-scale asymmetry is measured as a z statistic that uses the interval width as an implied standard error.

To test sensitivity, the White men prediabetes row was rerun with the printed point replaced by counterfactual values, holding the interval 1.15 to 1.69 fixed. At the printed value 1.39 the asymmetry z is 0.03 and the kernel returns REPRODUCED_CLEAN. At a point of 1.45 the asymmetry z is 0.40, which exceeds the 0.35 limit, and the kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY with the anomaly log_ci_asymmetry_impossible. At a point of 1.50 the asymmetry z is 0.75 and the same anomaly is returned. The flag threshold therefore lies between 1.39 and 1.45 on the point scale, and it was not located more precisely.

Only interval bounds that are printed and consistent with the point were tested. The kernel does not test whether the adjusted model itself is correctly specified, and it does not test Fine and Gray assumptions.

## Falsification Checks & Alternative Explanations

Each check's methods quote is a verbatim passage from the main text, listed in the audited claims section. The alternative explanations tested were as follows.

Rounding of the printed point and bounds could account for small asymmetries. The joint rounding feasibility ranges above show that all six rows are consistent with rounding, so rounding does not explain a mismatch in these rows.

A non-symmetric confidence interval could arise from a method that does not use a log scale. The text does not state that a non-log method was used. The kernel's asymmetry test was run with asymmetric_method_disclosed set to false, so the asymmetry limit was active for these rows. No row exceeded it.

The significance statements in the text were compared with the intervals. For the six rows, each interval excludes 1 except the Black men prediabetes interval, which includes 1 and matches the text statement that the estimate was not significant.

The paper labels the Black men prediabetes statement as not significant, and Table 2 prints the interval 0.84 to 1.57, which includes 1. The two agree.

The paper's adjusted model includes age, BMI, hypertension, smoking, and hyperlipidemia. Those covariates are not printed per row, so the kernel could not test covariate adjustment. This report does not treat adjustment as verified.

## Limitations & Scope of Verdict

The verdict covers six printed hazard ratios and their 95% intervals from Table 2, checked for log-scale consistency and agreement with the text on whether each interval includes 1. It also covers arithmetic on Table 1 prevalence statements. It does not cover the supplementary Additional file 1, the lifetime-risk estimates, the years-lived-free estimates, the cumulative incidence figures, or the Fine and Gray model specification, since their inputs are not printed in the main text. Lifetime-risk figures in the text, such as 7.9% (95% CI 6.2 to 9.7) for White men with prediabetes, were not reproduced because the person-year inputs and the modified Kaplan-Meier calculation are not printed.

One transcription issue was noted and not counted in the verdict. Table 2, row "Non-CVD death" for White men with prediabetes, prints the interval as "(0.97 1.32)" with the comma missing. The interval was read as 0.97 to 1.32 for the purpose of the check, and the rounding-feasible geometric midpoint for that interval is 1.1265 to 1.1366, consistent with the printed point 1.13.

The verdict is REPRODUCED_CLEAN for the six checked hazard ratios only. It does not extend to the lifetime-risk claims, the years-lived-free claims, or the public-health conclusions.

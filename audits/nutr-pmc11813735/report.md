# Audit Report: Disposable e-cigarette use: Factors, frequency and cigarette smoking among United States high school students.

- Work ID: `nutr-pmc11813735`
- Track: `nutrition-epi`
- DOI: `10.1111/add.16612`
- PMCID: `PMC11813735`
- Journal: Addiction (Abingdon, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc11813735` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11813735&retmode=xml` (SHA-256: `c22ae1ae7bbd03633b7d5731866abed8617498a471d75e20dbf77aa4108f331c`)

The target study is a cross-sectional secondary analysis of the 2022 National Youth Tobacco Survey, a self-administered, stratified three-stage cluster survey of students in grades 6 to 12. The analytic sample is 14,389 high school students, with a 1,769-student e-cigarette user subsample for the frequency count models and a 750-student cigarette user subsample for the cigarette frequency models. The paper was published in Addiction in 2024 (received 2023-12-18, accepted 2024-06-04, published 2024-07-09, from the article metadata). The printed NYTS participation rates are 59.4% (school), 76.1% (student) and 45.2% (overall); their product reproduces the overall rate (derived: 59.4 times 76.1 divided by 100 gives 45.2). The canonical source is the PMC JATS XML listed above. The audit used five tables (Tables 1 to 5) and one figure, which was not used for any value. Weighted percentages in Table 1 are survey-weighted, so they cannot be recomputed from the unweighted counts printed beside them.

## Audited Claims & Verbatim Quotes

The checked arithmetic concerns the printed ratio estimates in Table 2 (odds ratios from multinomial logistic regression), Table 4 (incidence rate ratios from a negative binomial model and a three-component finite mixture Poisson model), and Table 5 (incidence rate ratios for cigarette frequency). For each checked row, the printed ratio, its 95% confidence interval and its p-value were compared on the log scale. A verbatim row from Table 4 reads as follows.

> Disposables 0.96 (0.86, 1.07) 0.460 0.99 (0.96, 1.03) 0.740 0.98 (0.89, 1.07) 0.629 1.14 (0.97, 1.34) 0.103

A verbatim row from Table 2 reads as follows.

> Gay or lesbian 1.70 (1.11, 2.61) 0.015 0.95 (0.55, 1.64) 0.863 2.41 (1.12, 5.16) 0.024

The Table 1 e-cigarette categories read as follows, in the printed order of disposables, refillable, unknown and non-use: "Disposables 1019 7.50", "Refillable 562 4.10", "Unknown 188 1.38", and "Non-e-cigarette use 12 620 87.02". The text states that "Most students (87.71%) did not use e-cigarettes, 7.50% used disposable e-cigarettes and 4.10% used refillable e-cigarettes." The methods sentence that governs the model is: "We used multinomial logistic regression to analyze how different factors were associated with the type of e-cigarette use among high school students." No values were read from a figure image.

## Deterministic Forensic Verification

Eight ratio rows were run through the log-ratio CI midpoint and p-value agreement mode at two-decimal precision, with the half-step rounding tolerance of 0.005 applied to each printed value. For each row, the log-scale CI midpoint was compared with the printed ratio, the log-scale asymmetry z was computed, and the Wald p-value implied by the printed point estimate and interval was compared with the printed p (all derived). All eight counted rows show no anomaly. For example, the Bisexual disposable row (OR 1.52, interval 1.16 to 1.99, printed P 0.002) gives a log-scale midpoint of 1.5193, an asymmetry z of 0.003, and a Wald P of 0.00236, consistent with the printed value. The Table 4 disposable component 1 row (IRR 0.99, interval 0.96 to 1.03, printed P 0.740) gives a Wald P of 0.576 from the printed point estimate; allowing the point estimate its own rounding interval of 0.985 to 0.995 gives a Wald P range of 0.40 to 0.78 (derived), which contains the printed value.

Table 1 was checked for count conservation. The three e-cigarette user categories sum to 1,769 (1019 plus 562 plus 188), which equals the footnote sample size of 1,769 and the n of the Table 4 count models. Adding the 12,620 non-users gives 14,389, which equals the total sample size. The sex, sexual identity, race and grade counts each sum to 14,389 (derived).

Table 3 model selection was checked for internal parameter-count consistency. For the e-cigarette models (n = 1769), the difference BIC minus AIC divided by (ln n minus 2) gives 13.1, 14.1, 27.0 and 40.9 parameters for the Poisson, negative binomial, two-component and three-component mixtures, which match the parameter counts implied by a 13-parameter regression with mixing proportions (derived). For the cigarette models (n = 750), the same calculation gives 13.0, 14.0, 17.0, 27.1 and 29.0, which are consistent with the same structure (derived). The model ranking named in the text (three-component Poisson mixture for e-cigarettes; two-component negative binomial mixture for cigarettes) matches the lowest AIC and BIC values printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a confidence interval that is symmetric on the log scale. The log of a ratio estimate sits at the midpoint of the log bounds, and the standard error is the width of the log interval divided by 3.92. The Wald p-value is then the two-sided normal tail of the printed log ratio divided by that standard error. The diagram traces this for the Bisexual disposable row of Table 2: a point estimate of 1.52, a log-scale midpoint of 1.5193, a log standard error of 0.1377, a z of 3.04, and a Wald p of 0.0024 (derived), against a printed 0.002.

Sensitivity to rounding was examined for the printed point estimate, because a two-decimal ratio can move the Wald p substantially when the interval is narrow. For the Table 4 disposable component 1 row the derived Wald p range is 0.40 to 0.78, which contains the printed 0.740. The other checked rows are not sensitive to the point-estimate rounding in a way that changes their decision, because their intervals either exclude 1.0 with small p-values or include 1.0 with p-values far from 0.05 (derived). The counterfactual_summary field of each check carries these figures.

Table 1 weighted percentages cannot be reproduced from the printed unweighted counts, because the survey weights are not printed. Table 4 component means (21.33, 5.87 and 14.10 days) combined with the printed proportions (0.52, 0.32 and 0.16) give a proportion-weighted mean of 15.23 days (derived), against the sample mean of 15.70 printed in the text. Table 5 gives 5.24 days (derived) against a sample mean of 2.35. These comparisons are not counted, because the printed component means are covariate-adjusted reference values and the sample means are unadjusted, so a direct average is not a valid check.

## Falsification Checks & Alternative Explanations

For the eight counted rows the kernel reports no decision conflict and no asymmetry anomaly, and each printed p lies within a few thousandths of the Wald p from the printed point estimate, except for the disposable component 1 row, whose printed P of 0.740 lies within its rounding range (0.40 to 0.78) even though the Wald P from the printed point estimate is 0.576. The clean verdict depends on these rows and on the arithmetic reconciliations in Table 1 and Table 3.

One Table 2 cell is inconsistent with its own row and is not counted. The Other non-Hispanic unknown-type row reads "0.20 (0.09, 0.47) 0.09". Its interval excludes 1.0, but the printed P of 0.09 is above 0.05. The Wald P from the printed point estimate and interval is 0.000135 (derived), so the printed P does not match the interval. The printed P equals the printed lower interval bound (0.09). Under the audit rules a single printed cell contradicted by the other cells of its own row is treated as a probable transcription error and is reported here rather than counted as a finding. The pattern is not confined to this cell: five other unknown-type P values in the same column also equal the printed lower interval bound, which is consistent with the lower-bound values having been transcribed into the P column: grades 10 (0.70), grade 11 (0.57), grade 12 (0.58), non-Hispanic black (0.75) and Hispanic (0.74). For those five, the Wald P from the printed point estimate is 0.433, 0.877, 0.718, 0.295 and 0.430 (derived), so the printed values do not match, but the significance decision is unchanged, and they are not counted.

The text states that 87.71% of students did not use e-cigarettes. Table 1 prints 87.02% for non-use, and the printed categories sum to 100.00 only with 87.02. The text figure would make the four printed categories sum to 100.69 (derived). This is a text-to-table difference that is not counted.

The precheck GRIM leads for the e-cigarette and cigarette frequencies used a sample size of 14, which is a parsing artifact from the table footnote. At the correct sample sizes (1,769 and 750), the printed means of 15.70 and 2.35 are consistent with integer day totals (derived ranges 27,764 to 27,782 and 1,759 to 1,766), so GRIM is not informative here and is not counted.

The Table 4 and Table 5 reference-category values, the weighted percentages in Table 1, and the odds ratios of the regression models that were not in the counted set were not checked further. No alternative explanation was needed to account for the counted rows, because their printed values reproduce.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic consistency of the printed values in the JATS XML of this paper. The NYTS microdata are not available, so the audit cannot determine whether the printed Table 2 unknown-type P values are the ones computed in the analysis. The verdict of REPRODUCED_CLEAN covers eight checked ratio rows, the Table 1 count reconciliations, and the Table 3 parameter-count consistency; it does not cover the unchecked rows of Table 2 or the remaining rows of Tables 4 and 5. The discrepancy in the Table 2 unknown-type column is reported but not counted under the audit rules, because the printed odds ratios and intervals in that column are internally consistent and the pattern points to a transcription of interval bounds into the P column. The text claim of 87.71% for non-use is recorded as a text-to-table difference, and no value was taken from a figure image. The analysis was described by its authors as not pre-registered and exploratory, which bears on how the regression results should be read but is outside the arithmetic verdict.

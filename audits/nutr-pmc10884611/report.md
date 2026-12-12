# Audit Report: Dietary protein intake in midlife in relation to healthy aging

- Work ID: `nutr-pmc10884611`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajcnut.2023.11.010`
- PMCID: `PMC10884611`
- Journal: The American Journal of Clinical Nutrition

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10884611 (source id `pmc_pmc10884611`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10884611&retmode=xml`, SHA-256 `c560691ae54fc5549ffcde968a6b08ddba707dc0798ea6a18cc8e9caeddfaffb`). The paper is an observational cohort analysis of 48,762 Nurses' Health Study participants under age 60 in 1984. Protein intake was taken from food frequency questionnaires in 1984 and 1986, and healthy aging was assessed in 2014 and 2016. The printed headline result is 3,721 healthy agers (7.6%). Table 1 reports baseline characteristics by quintile of total protein intake, Table 2 reports odds ratios by quintile and per 3%-energy increment, and Table 3 reports domain-specific odds ratios.

The audit used only printed values from the JATS text and tables. Figure 1 (isocaloric substitution forest plot) was not read for any value, and no number in this report was read off a figure image.

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three claim groups were audited. The first is the headline cohort count and the five percentages in the Results paragraph. The second is the quintile sizes in Table 1 and the healthy-ager counts in Table 2, which should sum to the printed totals. The third is the four headline per-3%-energy odds ratios with 95% confidence intervals, which appear in the Abstract and in Table 2 (total protein, model 2; animal, dairy and plant protein, model 3).

Verbatim quotes, extracted with `desk.py quote`, include the Results sentence "The present analysis included 48,762 participants, of whom 3721 (7.6%) achieved healthy aging." The Results also state that "15,131 (31.0%) participants remained free from diagnoses of any of the 11 chronic diseases examined, 23,215 (47.6%) did not report memory complaints, 7303 (15.0%) did not develop any physical function limitations, and 18,211 (37.3%) maintained good mental health status." The Table 2 total-protein row reads "Healthy ager/participants (n) 723/9752 781/9753 796/9752 748/9753 673/9752."

## Deterministic Forensic Verification

All ten checks returned REPRODUCED_CLEAN. Four checks used the `table_ratio_and_subgroup` kernel in log-ratio CI midpoint mode. Each takes the printed odds ratio and its two printed bounds. The log-scale midpoint of the bounds, which is the geometric mean of the two bounds, is a derived value. For the total-protein row (1.05, 1.01 to 1.10) it is 1.054. For animal protein (1.07, 1.02 to 1.11) it is 1.064. For dairy protein (1.14, 1.06 to 1.23) it is 1.142. For plant protein (1.38, 1.24 to 1.54) it is 1.382. Each printed value has a rounding half-width of 0.005. Propagating that width gives midpoint ranges of 1.049 to 1.059, 1.059 to 1.069, 1.137 to 1.147, and 1.377 to 1.387 respectively. Each range overlaps the interval implied by the printed odds ratio, so no asymmetry was flagged. The animal-protein overlap is narrow: it holds only if the underlying odds ratio lies between 1.065 and 1.069, which is a derived bound.

Two further checks used the `contingency` kernel for margin sums. The five Table 1 quintile sizes (9752, 9753, 9752, 9753, 9752) sum to 48,762, which is the printed cohort total. The four rows of healthy-ager counts in Table 2 each sum to 3,721 (derived sums of printed counts for total, animal, dairy and plant protein). That matches the printed headline count.

The final check used the `contingency` kernel on the Results percentages. The printed counts 3721, 15,131, 23,215, 7,303 and 18,211 were each divided by the printed denominator 48,762 (derived). The exact values are 7.6309, 31.0303, 47.6088, 14.9768 and 37.3467 percent. Each rounds to the printed one-decimal value. The value for 18,211 sits 0.0033 below the 37.35 rounding boundary, so its agreement is close but consistent.

No printed test statistic in Table 2 or Table 3 was recomputed as a p-value, because those tables print confidence intervals and P-trend values without the underlying model estimates.

## Counterfactual Mechanism & Sensitivity Analysis

The checks are sensitive to small changes in the printed values, which is why they carry weight. If the plant-protein upper bound had been printed as 1.50 instead of 1.54, the log-scale midpoint would be 1.364 (derived), below the printed-odds-ratio interval of 1.375 to 1.385 that the point estimate implies. If one quintile size had been printed as 9751 instead of 9752, the quintile total would be 48,761 (derived), one short of the printed cohort total. If the total-protein healthy-ager count in one quintile had been one unit different, the sum would differ from 3,721 by one (derived).

These sensitivity values are arithmetic illustrations. They are not claims about the paper, and none of them is a finding. The printed values as they stand reconcile.

## Falsification Checks & Alternative Explanations

The midpoint check assumes that the printed intervals are symmetric on the log scale, as Wald intervals from logistic regression are. The Methods say only that the odds ratios and 95% confidence intervals came from multivariable logistic regression. They do not name the interval method. If profile-likelihood intervals were used, the log-scale midpoint would deviate from the printed odds ratio, most visibly where intervals are wide. The animal-protein row is the one with narrow overlap, so it is the row most sensitive to this assumption.

Table 2 reports a P-trend for each exposure. For age-adjusted total protein the P-trend is 0.06, while the per-3%-energy interval 1.01 to 1.09 implies a Wald P value of about 0.012 (derived from the printed interval). The P-trend treats quintile medians as a continuous variable (table footnote 5), while the per-increment estimate uses the continuous exposure, so the two need not agree. This difference was noted but not counted.

Table 1 is labelled as age-standardized (table footnote 1). The unadjusted text values were compared against the unweighted average of the five quintile values in Table 1 (derived). Mean total protein of 18.3% in the text compares with 18.14% from the table. The share with BMI at or above 25 of 38.6% in the text compares with 38.54% from the table. The share married of 88.2% in the text compares with 89.46% from the table. These differences are plausibly explained by age standardization, so they were not counted as discrepancies.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means that the printed counts, percentages, quintile sums and odds-ratio intervals reconcile with one another within rounding. It does not mean that the cohort analysis was re-run. The Nurses' Health Study data were not available, and no regression model was refit. The P-trend values, the isocaloric substitution estimates in Figure 1 and Supplementary Table 4, the domain analyses beyond Table 3, and the supplementary tables were not checked. The one supplementary file found in the source cache was not examined.

The Table 1 summary statistics are age-standardized, while the text reports unadjusted figures. For that reason the text-to-table comparisons above are limited to the description of the sample and do not test the regression results. The verdict covers internal numerical consistency of the printed material only.

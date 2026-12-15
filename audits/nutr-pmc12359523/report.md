# Audit Report: Tobacco and other substance co-use among adolescents and young adults with cancer who use tobacco: prevalence and associations with nicotine dependence and depression

- Work ID: `nutr-pmc12359523`
- Track: `nutrition-epi`
- DOI: `10.1136/fmch-2025-003362`
- PMCID: `PMC12359523`
- Journal: Family Medicine and Community Health (2025)

## Target Work & Canonical Source Anchors

The target is an open-access cross-sectional analysis of 2015 to 2019 National Survey on Drug Use and Health (NSDUH) data. It compares past-month tobacco co-use with cannabis, alcohol and illicit drugs among 7793 young adults aged 16 to 34 who currently use tobacco, of whom 228 report a cancer history. Logistic regression models use NSDUH survey weights. One model examines whether past-year major depressive episode moderates the association between alcohol co-use and nicotine dependence in the 228 cancer survivors.

The article prints three tables. Table 1 gives unweighted counts and weighted percentages by group. Table 2 gives adjusted odds ratios (aOR) with 95 percent confidence intervals for the three co-use outcomes. Table 3 gives adjusted odds ratios for nicotine dependence. The source file is the JATS full text cached for PMC12359523. The article has no figures. The text also reports several unadjusted odds ratios with confidence intervals.

Every number in this report is one of three kinds. Printed values were copied from the JATS table cells or running text. Derived values were computed in Python from printed values, and each derivation is named where it is used. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The central claims are that cancer history is not associated with co-use in adjusted models, and that alcohol co-use is associated with lower nicotine dependence only among cancer survivors with a past-year major depressive episode. The text states the interaction as "aOR=0.08, 95% CI=0.01, 0.53." It states the unadjusted cancer comparison for cannabis co-use as "OR=0.64, 95% CI=0.44, 0.94." The adjusted cancer estimate for cannabis co-use appears in Table 2 as 0.83 (0.54, 1.28).

Other text-level estimates were checked as well. The unadjusted alcohol association with nicotine dependence is stated as "OR=0.32, 95% CI=0.16, 0.64." Table 3 gives the cannabis and alcohol main effects and the depression main effect in the three adjusted models. The text also reports weighted percentages and bivariate chi-square comparisons, for example 29 percent versus 39 percent for cannabis co-use. Those values depend on survey weights that are not printed, so they could not be recomputed and are not counted.

## Deterministic Forensic Verification

Seven checks were run with the log-ratio confidence-interval mode of the table ratio kernel. Each check takes a printed odds ratio and its printed interval, computes the geometric midpoint of the interval on the log scale, and tests whether that midpoint agrees with the printed ratio within the rounding bounds of the printed digits. For two checks, the printed p value was also supplied to the kernel for comparison with the interval. All seven checks reproduce.

1. Table 3, alcohol by depression interaction, Model 2: 0.08 (0.01, 0.53), p = 0.013. The geometric midpoint of the printed bounds is 0.07 (derived, 0.0728). Its rounding range is 0.051 to 0.090, which contains the printed 0.08. The interval-implied two-sided p is 0.013 (derived), matching the printed value.
2. Table 2, adjusted cancer comparison for cannabis co-use, Model 1: 0.83 (0.54, 1.28), p = 0.395. The derived midpoint is 0.83 (0.8314). The interval-implied p is 0.397 (derived), within rounding of the printed 0.395.
3. Table 2, age 26 to 34 for alcohol co-use, Model 2: 2.01 (1.62, 2.48). The derived midpoint is 2.00 (2.0044). Its rounding range of 1.999 to 2.010 overlaps the printed 2.01 at the upper edge, so the check is consistent within rounding.
4. Table 2, non-Hispanic White for illicit drug co-use, Model 3: 2.18 (1.60, 2.98). The derived midpoint is 2.18 (2.1834).
5. Table 3, depression main effect, Model 2: 11.1 (2.06, 60.0). The derived midpoint is 11.1 (11.12). The check used one decimal place because the upper bound is printed to one decimal.
6. Text, unadjusted cancer comparison for cannabis co-use: 0.64 (0.44, 0.94). The derived midpoint is 0.64 (0.6431).
7. Text, unadjusted alcohol association with nicotine dependence: 0.32 (0.16, 0.64). The derived midpoint is exactly 0.32.

Table 1 unweighted counts were also summed. For each group variable, the cancer and non-cancer subgroup counts sum to 228 and 7565, and the overall counts sum to 7793, except for sexual identity. These sums were checked as arithmetic. They are not counted as substantive checks, because the printed percentages are weighted and cannot be reproduced from the counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity is the choice of confidence-interval method. A symmetric Wald-type interval on the log scale is the usual result for these models, and the checks above rely on that property. The paper does not state its interval method, so the midpoint test assumes it. If the printed intervals were asymmetric by design, the midpoint would not be expected to equal the printed ratio, and the checks would not be reliable.

A second sensitivity concerns the p values. For the depression main effect in Model 2, 11.1 (2.06, 60.0), the normal-theory p from the printed interval is 0.005 (derived). A t reference distribution with about 40 degrees of freedom gives 0.008 (derived), which matches the printed value. The paper does not state its test or its degrees of freedom, so the difference is recorded and not counted.

The printed Table 2 entry for public insurance in the illicit drug model, 0.99 (0.37, 3.70), is the one case where the midpoint does not match. The geometric midpoint of the printed bounds is 1.17 (derived, rounding range 1.16 to 1.18), while the printed ratio is 0.99. The printed p of 0.989 is consistent with a ratio near 1. The discrepancy sits in a single cell and the text does not address it, so it is recorded here and not counted as a finding.

## Falsification Checks & Alternative Explanations

Each check carries a verbatim methods quote. Five checks cite the statement that the models give adjusted odds ratios with 95 percent confidence intervals. One cites the statement that the interaction term was added to each model. One cites the statement that the Aim 1 analysis began with univariable models. These quotes establish that the printed values are the model outputs the checks were built around.

Several other discrepancies were found and are recorded without being counted. For the cannabis main effect in Table 3 Model 1 (1.29, 0.56 to 2.98), the printed p of 0.531 is about 0.02 below the interval-implied value of 0.550 (derived). For Table 2 Model 2 cancer (0.95, 0.65 to 1.37), the printed p of 0.759 is about 0.03 below the interval-implied value of 0.787 (derived). For Table 3 Model 1 depression (1.83, 0.79 to 4.26), the printed p of 0.148 is below the interval-implied value of 0.160 (derived). None of these changes a significance decision. For Table 1, the sexual identity categories sum to 7255 of 7793 overall and to 225 of 228 for cancer survivors. No missing or other category is printed, so the gap is recorded and not counted.

The depression main effect and the Table 2 public insurance cell were both examined against the rounding bounds before they were recorded. The public insurance cell remains inconsistent after rounding. The depression cell is explained by the degrees-of-freedom alternative above.

## Limitations & Scope of Verdict

The verdict covers seven ratio and interval checks, of which five come from the printed tables and two from the text. It does not reproduce any weighted percentage, any bivariate chi-square test, or any p value that depends on the survey design. The NSDUH public-use file was not in the cache, so no model was refit and no weight was applied. The verdict therefore describes arithmetic consistency of the printed odds ratios and intervals. It does not assess the survey design, the covariate choices, or the interpretation of the interaction.

The single discrepancy in Table 2 is not counted under the rules for single-cell typos, and it is flagged here for review. It does not change any conclusion stated in the text. The verdict is REPRODUCED_CLEAN for the checked odds ratios and intervals. It is not a judgement of the study's design, its sample, or its clinical interpretation.

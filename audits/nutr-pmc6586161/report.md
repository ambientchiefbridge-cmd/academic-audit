# Audit Report: Trends and predictors of appropriate complementary feeding practices in Nepal: An analysis of national household survey data collected between 2001 and 2014.

- Work ID: `nutr-pmc6586161`
- Track: `nutrition-epi`
- DOI: `10.1111/mcn.12564`
- PMCID: `PMC6586161`
- Journal: Maternal & child nutrition

## Target Work & Canonical Source Anchors

The target study pools Nepal household surveys (the 2001, 2006, and 2011 Nepal Demographic and Health Surveys and the 2014 Multiple Indicator Cluster Survey) and estimates four WHO-UNICEF complementary feeding indicators: timely introduction (INTRO), minimum meal frequency (MMF), minimum dietary diversity (MDD), and minimum acceptable diet (MAD). Each indicator is modelled with multilevel logistic regression. The canonical source is the PMC JATS XML record, anchored as `pmc_pmc6586161` with SHA-256 `625d0b1a3090ca898d9757a0b087f56e878a351768c72d6f6a2b78fbe448b4d5`. The JATS metadata gives received 2017-06-09, accepted 2017-10-09, and published 2017-11-17.

The cached XML contains three tables. Printed child-level sample sizes in Table 2 are 1885 (2001), 1418 (2006), 1431 (2011), and 1471 (2014). Table 3 prints N = 697 for INTRO, 3,715 for MMF, 3,795 for MDD, and 3,698 for MAD. The INTRO base is much smaller than the others; the parsed text does not explain it, and no check in this audit depends on it. The precheck counted one supplement file, which was not retrieved.

## Audited Claims & Verbatim Quotes

Four rows of Table 3 were selected because each prints an odds ratio, a 95% confidence interval, and a p-value in a form that can be tested for agreement. Verbatim table text, extracted with `desk.py quote`, includes the rows `2011 0.79 [0.49, 1.28] .34` (INTRO), `0.56 [0.42, 0.74] <.001` (MMF, 2011), `0.87 [0.62, 1.21] .40` (MMF, 2014), and `0.49 [0.35, 0.69] <.001` (MAD, lowest access rank).

The methods sentence checked for model class reads: "We used multilevel logistic regression models to identify independent factors associated with these indicators."

Table 2 footnote a defines the printed AARI column as: "AARI is calculated as [(% in the latest year/% in the earliest year)^(1/difference between latest year and earliest year)] - 1."

The abstract states that "the weighted proportion of children meeting INTRO, MMF, MDD, and MAD criteria were 72%, 82%, 36% and 35%, respectively." That claim is quoted but not recomputed. The indicator prevalence series do not appear in the parsed tables, and the survey microdata are not in the cache.

## Deterministic Forensic Verification

Four `table_ratio_and_subgroup` checks in the `log_ratio_ci_midpoint` mode were run on the Table 3 rows above, with 2-decimal rounding tolerance. Each returned REPRODUCED_CLEAN with no anomaly.

- chk-1, INTRO 2011: printed OR 0.79, CI 0.49 to 1.28, p = .34. Log-scale CI midpoint 0.792 (derived). Wald p implied by the printed CI is 0.336 (derived), which prints as .34.
- chk-2, MMF 2011: printed OR 0.56, CI 0.42 to 0.74, p < .001. Log-scale midpoint 0.557 (derived). Implied Wald p is about 0.00006 (derived), consistent with the printed bound.
- chk-3, MMF 2014: printed OR 0.87, CI 0.62 to 1.21, p = .40. Log-scale midpoint 0.866 (derived). Implied Wald p at the central values is 0.414 (derived), which would print as .41. Moving the OR and both CI limits by plus or minus 0.005 gives a range of 0.387 to 0.442 (derived), which contains the printed .40.
- chk-4, MAD lowest access: printed OR 0.49, CI 0.35 to 0.69, p < .001. Log-scale midpoint 0.491 (derived). Implied Wald p is about 0.00004 (derived), consistent with the printed bound.

Separately, the AARI column of Table 2 was recomputed by hand in this audit using the footnote formula over the 13-year span from 2001 to 2014. This recomputation is not a kernel check and is reported as derived. For the 13 rows that have both 2001 and 2014 values, the computed AARI values range from -9.215 (unimproved water source, derived) to 13.664 (delivery at a health facility, derived). Each printed AARI value lies within the interval produced by moving both endpoints by plus or minus 0.05. For example, the female child row computes to -0.851 (derived; interval -0.867 to -0.836), printed as -0.9. The diarrhoea row computes to -4.138 (derived; interval -4.170 to -4.106), printed as -4.1. The health facility delivery row computes to 13.664 (derived; interval 13.615 to 13.714), printed as 13.6.

The abstract's annual rate range of 1% to 2% for the four indicators was not recomputed, because the indicator series are absent from the parsed tables.

Counts used in the verdict are four verified checks on Table 3 and one hand-recomputed column on Table 2. The verdict requirement of at least two substantive verified checks is met by the four kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed values constrain one another. For a Wald-type odds ratio, the log-scale midpoint of the interval equals the log of the odds ratio, and the width of the interval fixes the standard error and therefore the p-value. Each printed value is rounded to two decimals, so the implied p-value carries rounding uncertainty.

Sensitivity is largest for MMF 2014, where the central implied p-value of 0.414 (derived) would print as .41, while the printed value is .40. The printed .40 is reproduced by inputs within the rounding bounds of 0.387 to 0.442 (derived). The mechanism that reproduces the printed value is therefore the rounding of the three printed inputs, not a different analysis. No value outside its bounds was found in any of the four rows.

For the INTRO 2011 row, the central implied p of 0.336 (derived) prints as .34 without relying on rounding bounds. The MMF 2011 and MAD lowest-access rows are far below 0.001 at the centre, so the printed bound is not sensitive to rounding.

## Falsification Checks & Alternative Explanations

- Interval method: the methods section does not state the confidence interval method. The checks assume Wald intervals on the log scale, which is the kernel default. If profile-likelihood or bootstrap intervals were used, the log-scale midpoint would not be exactly the odds ratio, and the asymmetry test would flag only departures above its tolerance. No flag was raised.
- Survey design: the models are multilevel and the data are weighted. Design-based standard errors could differ from the Wald values implied by the printed intervals. The checks test whether the printed values agree with each other, not whether the model reproduces them.
- Rounding: all four checks treat the printed values as rounded to two decimals, with a half-step tolerance of 0.005. Rounding can explain the MMF 2014 difference at the last printed digit.
- Descriptive column: the printed AARI values match the footnote formula over 13 rows. A different definition, such as a regression slope across the four surveys, would give different values. The match is evidence that the footnote formula was applied, not evidence about the trend itself.
- Table 2 percentages: the abstract describes the indicator proportions as weighted. GRIM-type reconstruction of integer counts from weighted percentages is not valid, so GRIM was not applied to Table 2 percentages.

## Limitations & Scope of Verdict

This verdict covers arithmetic consistency of the printed values in Table 3 for four rows and the AARI column of Table 2 for 13 rows. It does not cover the coefficients for the remaining rows, the model specification, the survey weights, the design effects, the indicator prevalence claims in the abstract, or the p-trend values. The NDHS and MICS microdata are not in the cache, so no regression was refitted. The supplement was counted by precheck but not retrieved. The verdict makes no statement about the appropriateness of the modelling choices.

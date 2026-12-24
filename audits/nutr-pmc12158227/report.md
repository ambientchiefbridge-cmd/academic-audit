# Audit Report: The Joint Association of Diet Quality and Sleep Regularity with Incident Cardiovascular Disease in the Multi-Ethnic Study of Atherosclerosis.

- Work ID: `nutr-pmc12158227`
- Track: `nutrition-epi`
- DOI: `10.3390/nu17111750`
- PMCID: `PMC12158227`
- Journal: Nutrients

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records seven confirmed discrepancies. The first version noticed the 16.5 percent education cell, the two different upper confidence limits (1.71 and 1.55) and the unrounded person-years, but set them aside. It missed a second education percentage, a season percentage and three cells that are off by 0.1. It also said that one Table 4 interval, 1.39 (0.84, 1.99), fell outside the check's tolerance; it does not. The ten checks sealed earlier are unchanged.

## Target Work & Canonical Source Anchors

This audit covers a 2025 Nutrients article that analyses the Multi-Ethnic Study of Atherosclerosis (MESA) sleep substudy. The paper reports a joint analysis of diet quality (Alternate Healthy Eating Index 2010, dichotomized at the median) and sleep regularity (intra-individual SD of sleep onset time and of sleep duration, actigraphy over seven nights) with incident total cardiovascular disease. The analysed sample is 1782 participants. Table 1 prints 188 CVD cases over 14,323.9 person-years, and the Results text states 188 events over 14,323 person-years.

Canonical source anchor: the PMC efetch JATS XML recorded in the snapshot as `pmc_pmc12158227` (kind `jats_xml`), SHA-256 `d63072bd363ad6d66b95c2ab0707318a9f890ec5fce010d07a28b3984fe869f5`. The four tables and all running text were read from this XML. The media manifest lists three figure images and one supplement archive. None of these were read, so Figure 1 (participant flow), Figures 2 and 3, and Supplementary Tables S1 to S3 play no part in any check below.

The sample-flow sentence in the Methods reads "Among 3789 eligible participants, 2237 enrolled, completing 7-day actigraphy and standardized sleep questionnaires", and the exclusion sequence ends with "leaving 1782 participants for this analysis." The arithmetic of that sequence is discussed under limitations.

## Audited Claims & Verbatim Quotes

The audit tested four groups of claims: the sample and event totals, the joint hazard ratios, the interaction measures, and the individual hazard ratios.

1. Joint effects (Results 3.3, Table 4). The Results state: "Those with low diet quality and irregular sleep timing had a 56% higher risk of CVD (HR: 1.56, 95% CI: 1.03, 2.37)". Table 4 prints the same value. The sleep-duration joint HR is printed as 1.70 (1.09, 2.67).
2. Interaction (Results 3.4, Table 4). The Results state: "We did not find evidence of additive or multiplicative interaction." Table 4 prints a multiplicative ratio of 0.92 (0.51, 1.64) and a RERI of -0.05 (-1.00, 0.66) for sleep timing, and 1.06 (0.58, 1.96) and 0.17 (-0.78, 1.04) for sleep duration. The continuous product-term p-values printed are 0.340 and 0.805.
3. Individual hazard ratios (Results 3.2, Table 3). The Results state, for SD sleep duration: "each one-hour increase in SD sleep duration was associated with a 24% higher hazard of CVD (model 3 HR [95% CI]: 1.24 [0.98, 1.71])". Table 3 prints the upper limit as 1.55 for the same cell. This is sealed as chk-16.
4. Stratum-specific hazard ratios (Results 3.3). The Results state: "HRs: 1.37 and 1.26 among those with high and low diet quality, respectively". The 1.37 and 1.26 values match Table 4 within the sleep-timing strata (regular and irregular), so the stratifying variable named in the sentence does not match the table.

Table 1 also prints "<High school 235 (13.4)", "High school degree 284 (16.5)" and "Winter (December-February) 238 (13.2)" for the total sample of 1782.

Table 1 and Table 2 counts were checked against each other and against the printed sample sizes. The Discussion's quintile statement ("0.74 (95% CI: 0.47, 1.16)" for highest versus lowest AHEI quintile) is the reciprocal of Table 3's quintile 1 versus 5 estimate, 1.35 (0.86, 2.12). The reciprocal of 1.35 is 0.741, and the inverted limits are 0.472 and 1.163, so the statement reproduces.

## Deterministic Forensic Verification

Seventeen checks are sealed: ten reproduce and seven are confirmed discrepancies.

Confirmed discrepancies:

| Check | Item | Printed | Recomputed or compared |
| --- | --- | --- | --- |
| chk-11 | Less than high school, 235 of 1782 | 13.4% | 13.2% |
| chk-11 | High school degree, 284 of 1782 | 16.5% | 15.9% |
| chk-12 | Winter actigraphy, 238 of 1782 | 13.2% | 13.4% |
| chk-13 | Women, high diet quality, 538 of 930 | 57.9% | 57.8% |
| chk-14 | Hispanic/Latino, low diet quality, 210 of 852 | 24.7% | 24.6% |
| chk-15 | Never smokers, 845 of 1782 | 47.5% | 47.4% |
| chk-16 | Upper limit, SD of sleep duration, model 3 | 1.71 (text) | 1.55 (Table 3) |
| chk-17 | Total person-years | 14,323 (text) | 14,323.9 (Table 1) |

Reproducing checks follow. Each check's input values are printed in the paper, except where noted.

- chk-1, contingency, Table 2 sleep timing by diet quality: cells 526, 436, 404, 416; printed row totals 962 and 820 (Table 1); printed column totals 930 and 852 (Table 1). The four percentages of N = 1782 (29.5, 24.5, 22.7, 23.3) reproduce.
- chk-2, contingency, Table 2 sleep duration by diet quality: cells 648, 589, 282, 263; row totals 545 (printed in Table 1) and 1237 (derived as 648 plus 589); column totals 930 and 852. The percentages 36.4, 33.1, 15.8, 14.8 reproduce against N = 1782.
- chk-3, contingency, Table 1 race and ethnicity by sleep timing: a four by two table with printed row totals 699, 205, 480, 398 and column totals 962 and 820. Four total percentages (39.2, 11.5, 26.9, 22.3) and eight column percentages (for example 431 of 962 is 44.8 percent, 268 of 820 is 32.7 percent) reproduce.
- chk-4, subgroup weighted mean, AHEI by diet quality: subgroup means 67.6 (n 930) and 50.1 (n 852). The implied weighted mean is 59.233 (derived). Under plus or minus 0.05 rounding on each subgroup mean the implied value lies between 59.183 and 59.283. The printed total of 59.3 lies within 0.10 of the implied value. The pooled SD range from the kernel is 10.750 to 10.890, containing the printed 10.8.
- chk-5, subgroup weighted mean, SD of sleep onset by timing: subgroup means 35.8 (n 962) and 131.6 (n 820). The implied weighted mean is 79.883 (derived), with rounding bounds of about 79.83 to 79.93. The printed total of 79.8 lies within 0.10 of the implied value, and the pooled SD range 93.367 to 93.484 contains the printed 93.4.
- chk-6, subgroup weighted mean, average sleep duration by diet quality: subgroup means 6.6 (n 930) and 6.5 (n 852), implied weighted mean 6.552 (derived), printed total 6.6. This check is close to the rounding edge, see the sensitivity section.
- chk-7, log-scale CI midpoint, Table 4 joint HR for sleep timing: 1.56 (1.03, 2.37); the log-scale midpoint is 1.562 and the asymmetry z is 0.007.
- chk-8, log-scale CI midpoint, Table 4 joint HR for sleep duration: 1.70 (1.09, 2.67); midpoint 1.706, asymmetry z 0.015.
- chk-9, log-scale CI midpoint, Table 3 model 3 SD sleep duration per hour: 1.24 (0.98, 1.55); midpoint 1.232, asymmetry z 0.052.
- chk-10, log-scale CI midpoint, Table 3 model 3 low diet quality: 1.35 (0.99, 1.84); midpoint 1.350, asymmetry z 0.002.

Values recomputed by hand from the printed tables, not kernel checks:

- Event rates in Table 2 (cases divided by person-years, per 10,000): 108.49, 126.24, 142.01, 155.14, 109.53, 131.32, 140.07, 168.32. All eight reproduce the printed one-decimal rates.
- Person-years in Table 2 summed across cells: sleep timing regular 7853.2 (printed 7853.1), irregular 6470.7 (printed 6470.8), diet high 7579.9 (printed 7579.9), diet low 6744.0 (printed 6744.0), total 14323.8 (printed 14323.9). The differences are within the rounding of summed one-decimal values.
- Case counts: 97 plus 91 equals 188 for sleep timing; 88 plus 100 equals 188 for diet quality; 125 plus 63 equals 188 for sleep duration. All reconcile.
- Interaction ratios (derived from printed HRs; rounding bounds from plus or minus 0.005 on each HR). Sleep timing: multiplicative 1.56 divided by (1.24 times 1.37) = 0.918, bounds 0.908 to 0.928, printed 0.92; RERI 1.56 minus 1.24 minus 1.37 plus 1 = -0.05, bounds -0.065 to -0.035, printed -0.05. Sleep duration: multiplicative 1.70 divided by (1.23 times 1.31) = 1.055, bounds 1.044 to 1.067, printed 1.06; RERI 0.16, bounds 0.145 to 0.175, printed 0.17.
- Stratum ratios: sleep timing, irregular versus regular within diet-low stratum, 1.56 divided by 1.37 = 1.139 (bounds 1.131 to 1.147), printed 1.14; low versus high diet within irregular timing, 1.56 divided by 1.24 = 1.258 (bounds 1.249 to 1.267), printed 1.26. Sleep duration, low versus high diet within irregular duration, 1.70 divided by 1.23 = 1.382 (bounds 1.373 to 1.392), printed 1.39; irregular versus regular within diet-low stratum, 1.70 divided by 1.31 = 1.298 (bounds 1.289 to 1.307), printed 1.30. All reproduce within bounds.

The interaction p-values (0.340, 0.805) cannot be recomputed from the printed data because the product-term estimates and their standard errors are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the paper is a 2 by 2 comparison against one common reference cell (high diet quality with regular sleep). Under no interaction, the joint HR would equal the product of the two individual HRs. For sleep timing the product is 1.24 times 1.37 = 1.699 (derived), against a printed joint HR of 1.56. A joint HR of about 1.70 would have given a multiplicative ratio of 1.00. For sleep duration the product is 1.23 times 1.31 = 1.611 (derived), and a joint HR of about 1.61 would have given a ratio of 1.00, against a printed joint HR of 1.70. The printed joint values therefore lie on opposite sides of the no-interaction value for the two sleep measures, and the reported ratios of 0.92 and 1.06 sit close to 1.

Sensitivity thresholds for the subgroup conservation checks were derived from the kernel tolerance of two half-units. For a one-decimal printed total mean, the kernel flags a row only when the printed value is more than 0.10 away from the implied weighted mean. For AHEI, the implied value is 59.233, so a printed total outside 59.133 to 59.333 would flag; the printed 59.3 is inside. For SD of sleep onset, the implied value is 79.883, so a printed total outside 79.783 to 79.983 would flag; the printed 79.8 is inside. For average sleep duration by diet quality, the implied value is 6.552, so a printed total outside 6.452 to 6.652 would flag; the printed 6.6 is inside but near the upper edge of that window when the subgroup means are taken at their rounding limits.

Sleep duration by sleep timing (regular 6.9 with n 962; irregular 6.1 with n 820) gives an implied total of 6.532 (derived). The printed 6.6 is reachable only when both subgroup means sit near the upper ends of their rounding intervals, with a maximum implied value of 6.582. This is feasible under rounding but tight, and it is recorded as a tight reconciliation rather than a discrepancy.

## Falsification Checks & Alternative Explanations

Missing data. The education counts add to 1782, and so do the season counts, so no smaller denominator applies to those rows. Table 1 states that percentages are of the column total and mentions no weighting. The printed education percentages add to 100.8. For the same rows, the percentages in the four subgroup columns reproduce, which places the problem in the total column. The two values 13.4 and 13.2 would both be right if they were exchanged between the "less than high school" and "winter" rows.

Rounding in two steps. The three cells that are off by 0.1 have exact values of 57.8495, 24.648 and 47.418 percent (47.445 if one missing smoking value is removed). Rounding first to two decimals and then to one would give the printed figures, with 1781 as the smoking denominator. That is a likely cause, but the paper does not describe it, and the printed values are not the correctly rounded ones. It cannot explain 16.5, 13.4 or 13.2 in the total column.

Text and table. The text gives 1.24 [0.98, 1.71] and Table 3 gives 1.24 (0.98, 1.55). The table interval is symmetric around 1.24 on the log scale, with a midpoint of 1.232. The text interval has a midpoint of 1.295. The next result in Table 3, irregular versus regular duration, is 1.25 (0.92, 1.71), so the text appears to carry the neighbouring upper limit. Both intervals include 1. The person-years figure is consistent with dropping the decimal instead of rounding it.

Table 4 interval. The effect of low versus high diet quality among people with irregular sleep duration is printed as 1.39 (0.84, 1.99). The midpoint of those limits is 1.293, so the estimate is off centre by more than rounding allows. The estimate itself agrees with the other cells (1.70 divided by 1.23 is 1.38), and an adjacent cell has the same upper limit, 1.30 (0.85, 1.99). The interval check has a tolerance for moderate asymmetry, measured in standard errors, of 0.35. This row scores 0.329 and passes. It is noted here as unusual and is not a confirmed discrepancy.

Unstated denominators. Chronotype counts add to 1762, and the insomnia, daytime sleepiness and shiftwork percentages fit totals of roughly 1750 to 1760. The paper does not print these totals. Most of the percentages fit the smaller totals; three chronotype cells (725, 133 and 49) differ by 0.1 in the way two-step rounding would produce. Because the denominators are inferred, these rows are not sealed.

Wording. The Table 4 footnote prints the RERI formula as "RERI = H R 11 - H R 10 + H R 01 + 1", while the printed RERI values match the standard form, HR11 minus HR10 minus HR01 plus 1. The Results also describe the stratum-specific ratios with labels that do not match the strata in Table 4. Neither point changes a printed number.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic and internal consistency of the printed tables and of the Results sentences that quote them. It does not re-analyse MESA data, does not refit the Cox models, and does not assess confounding, exposure measurement, or the choice of dichotomization cut-points. The supplementary material, the sample-flow figure, and the model figures were not read, so any claim that depends on them is outside this scope.

The sample flow is not fully reconciled. The Methods give 2237 enrolled, exclusions of 86, 18, 28, 34, 136 and 54 (total 356), 108 prior-CVD exclusions, and one loss to follow-up. That leaves 1772, while the Results state 1782. People who met more than one exclusion would close the gap of ten. The paper does not say whether the categories overlap, and the participant-flow figure was not read, so the difference is left open and is not sealed.

The interaction p-values 0.340 and 0.805 could not be recomputed.

The confirmed discrepancies concern descriptive percentages, one interval repeated in the text and one rounded total. The joint hazard ratios for diet quality and sleep regularity, 1.56 (1.03, 2.37) and 1.70 (1.09, 2.67), agree with their intervals. The verdict does not state that the associations are causal or that the adjustment set is complete.

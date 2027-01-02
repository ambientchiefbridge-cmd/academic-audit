# Audit Report: Characteristics that modify the effect of small-quantity lipid-based nutrient supplementation on child growth: an individual participant data meta-analysis of randomized controlled trials.

- Work ID: `nutr-pmc8560308`
- Track: `nutrition-epi`
- DOI: `10.1093/ajcn/nqab278`
- PMCID: `PMC8560308`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMCID PMC8560308, pinned by SHA-256 in the source snapshot (`pmc_pmc8560308`). The paper is an individual participant data meta-analysis of 14 randomized trials in 9 countries that tests small-quantity lipid-based nutrient supplements (SQ-LNS) given to infants and young children. Table 1 lists the 14 trials with their sample sizes. Those printed sample sizes sum to 37,066 children, which matches the total stated in the text. Table 2 reports pooled fixed-effect estimates for 17 outcome rows: five continuous mean differences (MD), six prevalence ratios (PR) and six prevalence differences (PD). The Supplemental Material (Supplemental Tables 1 to 5 and Supplemental Figures 1 to 7) was not retrieved, so estimates that appear only there are outside this audit.

## Audited Claims & Verbatim Quotes

The six PR rows of Table 2 were quoted from the cached XML with the table's own text. Stunting: "0.88 (0.85, 0.91)", P <0.001. Wasting: "0.86 (0.80, 0.93)", P <0.001, first occurrence in the table. Low MUAC: "0.82 (0.75, 0.89)", P <0.001. Acute malnutrition: "0.86 (0.80, 0.93)", P <0.001, second occurrence. Underweight: "0.87 (0.83, 0.91)", P <0.001. Small head size: "0.91 (0.86, 0.95)", P <0.001.

Text sentences were compared with Tables 1 and 2. The relative reductions of 12% (stunting), 14% (wasting and acute malnutrition), 18% (low MUAC), 13% (underweight) and 9% (small head size) equal 1 minus each printed PR, and the percentage-point reductions of 5, 1, 1, 1, 3 and 1 equal the magnitudes of the printed PDs rounded to whole points. The statement that LAZ (+0.14) had the largest and WLZ (+0.08) the smallest continuous mean difference matches Table 2. The I2 values of 0.49 for stunting and 0 for wasting match Table 2. The statement that all but 2 trials had sample sizes above 600 matches Table 1, where the two smaller trials have n = 194 and n = 300. The country and trial counts (10 trials in 7 African countries, 3 in Bangladesh, 1 in Haiti) match Table 1.

The abstract's relative reductions (12% stunting, 14% wasting, 18% low MUAC, 14% acute malnutrition, 13% underweight, 9% small head size) equal 1 minus the corresponding printed PRs, and its total of n = 37,066 matches Table 1.

Two count statements do not match Table 2. The text says that for LAZ, WLZ, WAZ, stunting and wasting, all 14 trials (17 comparisons) were represented. Table 2 prints 17 comparisons for LAZ, WLZ, WAZ and stunting, and 16 for wasting. The text gives 11 comparisons for HCZ and small head size together, while Table 2 prints 11 for HCZ and 10 for small head size. Both are listed under falsification checks below.

## Deterministic Forensic Verification

Six checks were sealed, one per PR row, each using the kernel's log-ratio midpoint test (table_ratio_and_subgroup, mode log_ratio_ci_midpoint) with decimals 2, a 95% CI and the printed p as "<0.001". Each test compares the printed ratio with the midpoint of its log-scale confidence interval, allowing for half a unit of the printed precision on every value, and checks that the printed p agrees with whether the interval excludes 1. All six passed.

The remaining Table 2 rows were recomputed by hand. Rows run: 17 (5 MD, 6 PR, 6 PD). Rows that passed the p-versus-CI arithmetic: 17 of 17. For the MD and PR rows the standard error was taken from the CI width, SE = (upper minus lower) divided by 3.92, and z = estimate divided by SE (for PRs on the log scale). The two-sided p values are all below 0.001 except wasting PD, which gives p = 0.0090 at the printed values. At the rounding bounds of its estimate and CI limits, that p lies between 0.0014 and 0.031, which contains the printed 0.010. The small head size PD gives p = 0.0017 against the printed 0.002. For each PD row the CI midpoint lies within rounding of the printed estimate; for example the wasting PD midpoint is -0.55 against -0.6 printed, and the two ranges overlap at -0.55 to -0.6.

Heterogeneity p values were recomputed from I2 and the number of comparisons, with Q = df divided by (1 minus I2) and df = comparisons minus 1. Sixteen of the 17 printed heterogeneity p values lie inside the range allowed by the printed I2 and comparison count. The exception is the underweight PR row, listed below. For the three rows with I2 printed as 0.00, the printed p values (0.872, 0.554 and 0.816) are consistent with Q below its degrees of freedom.

Tables 3 and 4 differences equal the subtraction of the printed means. The text statement that the Table 4 electrostatic difference (-0.7) lies within its respective uncertainties (0.5 and 0.4) holds only if the two uncertainties are combined in quadrature, which the paper does not state, so it was not sealed. The statement that MBAR had lower uncertainties than TI-GQ holds for two of the four terms at the printed precision (0.3 against 0.5, and 0.02 against 0.1) and is equal for the other two (0.2 and 0.1).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the pooled Table 2 rows to the six sealed ratio checks and to the three items left unsealed. No value in the verdict depends on a figure image. The values quoted here are printed, derived from printed values, or computed from them.

The small head size PR is the closest case to its rounding limit. The printed CI is 0.86 to 0.95, whose log-scale midpoint is 0.9039, below the printed ratio of 0.91. Across the rounding bounds of the two CI limits (0.855 to 0.865 and 0.945 to 0.955), the midpoint lies between 0.8989 and 0.9089. The printed ratio's rounding range is 0.905 to 0.915. These ranges overlap between 0.905 and 0.9089, so the row is consistent at the printed precision. A ratio below 0.905 would not be consistent with this CI at that precision.

For the stunting heterogeneity p value, the point value from I2 = 0.54 is 0.0043 and the rounding bounds give 0.0038 to 0.0048. The printed 0.005 has bounds of 0.0045 to 0.0055, and the two ranges overlap. This is consistent at the printed precision.

For the underweight PR heterogeneity, the printed I2 of 0.42 with 17 comparisons gives Q = 27.6 and p between 0.033 and 0.038, while the printed p is 0.031. Under the same model a printed p of 0.031 would require Q of about 28.1, which corresponds to I2 of 0.43. The printed I2 and p therefore differ by one unit in the second decimal of I2.

## Falsification Checks & Alternative Explanations

1. Underweight PR heterogeneity: printed p 0.031 against the p of 0.033 to 0.038 implied by the printed I2 of 0.42 and 17 comparisons. Alternative degrees of freedom were tested: with 16 comparisons (df 15) the implied p is 0.040, which also does not match. Rounding of I2 cannot reach 0.031. The paper does not name the heterogeneity test behind its P-heterogeneity column, so the p is not fully determined by the printed values. No kernel check takes I2 and a comparison count as inputs. This row is therefore listed as unsealed.

2. Wasting comparison count: the text gives 17 comparisons for wasting, and Table 2 prints 16. The comparison check for matched values uses a tolerance of one unit at integer precision, so a one-comparison gap is not flagged by the kernel. Both values and the gap are reported here as unsealed. The Supplemental Material, which was not retrieved, may explain the difference.

3. Small head size comparison count: the text gives 11 comparisons for small head size, and Table 2 prints 10. The same integer tolerance applies, so the gap is reported as unsealed under the same reasoning.

4. Subgroup sentences: the dose-duration estimates in the text (LAZ +0.4 with CI 0.02 to 0.78, midpoint 0.40; stunting PD -16.7 with CI -32.1 to -1.2, midpoint -16.65; LAZ +0.08 with CI -0.24 to 0.41, midpoint 0.085; stunting PD -9.3 with CI -22.6 to 3.9, midpoint -9.35) agree with their printed point values at the printed precision. They carry no p values and were not sealed.

5. The PR sensitivity ranges in the text (stunting 0.87 to 0.88, wasting 0.85 to 0.89) come from supplementary analyses and were not checked.

## Limitations & Scope of Verdict

The verdict rests on the six sealed PR checks, which passed, and on hand recomputation of the other Table 2 rows and the text sentences that restate Tables 1 and 2. The underlying trial data were not available, so the pooled estimates cannot be recomputed from participant-level values. The Supplemental Material was not retrieved, and the subgroup, sensitivity and forest-plot results that appear only there are outside scope. The Table 4 uncertainty-combination statement and the MBAR-uncertainty statement are interpretive and were not sealed.

Three items are deterministic discrepancies that the available checks cannot test: the underweight PR heterogeneity p value, and the comparison counts for wasting and small head size. They are reported here rather than counted as clean. They do not change the six sealed ratio checks, which are the basis of the REPRODUCED_CLEAN verdict.

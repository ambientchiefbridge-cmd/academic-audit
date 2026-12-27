# Audit Report: Critical Windows of Prenatal Exposure to Cadmium and Size at Birth.

- Work ID: `nutr-pmc5295309`
- Track: `nutrition-epi`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

- `pmc_pmc5295309` (`jats_xml`): cached full-text JATS XML of the article (three tables; no figures in the cached record).
- No ClinicalTrials.gov identifier is listed for the study, so no registry record was compared.
- Supplementary Tables S1 and S2 (and any further supplementary material) are cited in the text. They were not retrieved, so the supplementary material was not checked.

The paper is a study of 282 mother-infant pairs recruited at one maternity hospital in Wuhan, China, between October 2013 and October 2014. Creatinine-adjusted urinary cadmium was measured at about 13, 24 and 35 gestational weeks. Birth weight, birth length and ponderal index were analysed with generalized estimating equation (GEE) models. The analysed set is 238 infants with a urine sample at each trimester (girls 113, boys 125).

## Audited Claims & Verbatim Quotes

The audited claims are the descriptive percentages of Table 1, the mean birth weight in the Results text, the passive-smoking percentage in the Results text, the Table 3 GEE estimates against their confidence intervals, and the sample sizes across the three tables and the text. The source passages used as locators are:

- Table 1, household income: "Household income <50,000 Yuan per year 65 23.1 50,000-100,000 Yuan per year 121 42.9 >100,000 Yuan per year 96 34".
- Table 1, mothers' block n: "Mothers Age (years) 282 28.8 ± 3.4 (20-45)".
- Results text, infants: "the mean birth weight was 3310 g (range 2210-4500 g)".
- Table 1, infants: "Birth weight (g) 282 3321.6 ± 386.0 (2210-4500)".
- Results text, passive smoking: "although 29.1% reported being exposed to passive smoking during pregnancy".
- Table 1, passive smoking row: "Passive smoking (yes/no) 282 82/200".
- Methods, sample: "A total of 282 pregnant women who satisfied the following conditions were recruited".
- Methods, statistics: "Descriptive statistics were performed prior to bivariate analyses".

Text-against-table comparisons were also run for the abstract and Results values for girls and boys, the geometric means, the sample sizes lost to missing urine samples (3, 36 and 6), and the sex-specific counts. Each of those matches the printed table, with the exceptions reported below.

## Deterministic Forensic Verification

Six Table 1 count blocks were checked: household income, education, parity, pre-pregnancy BMI, infant sex, and passive smoking (the last against the Results text). These blocks contain 14 printed percentages. Each block's counts sum to 282, the printed mothers' n, so no unanswered item can explain a shortfall. Thirteen of the 14 percentages reproduce exactly at the printed precision. The exception is household income: 65 of 282 is 23.0496 percent (computed), which rounds to 23.0 at one decimal, while the table prints 23.1. The gap of 0.0504 points is larger than the half-unit of the printed decimal, so the check fails. This was sealed as a contingency check with a margin finding.

The Methods state that all 282 women donated at least two urine samples, that 238 donated one at each trimester, and that 3, 36 and 6 women did not donate in the first, second and third trimester. Under that statement a woman without all three samples missed exactly one, so the four groups should add to 282. They add to 283 (238 + 3 + 36 + 6, computed). The flow kernel fails this sum, and it was sealed as a claim-consistency finding.

The Results text states a mean birth weight of 3310 g for the 282 infants, with the range 2210 to 4500 g. Table 1 prints 3321.6 g with SD 386.0 for the same 282 infants, with the same range. The two values differ by 11.6 g (computed). The matched-claim kernel fails this comparison, because the gap exceeds the sum of the two half-units of the printed precision (0.5 g and 0.05 g). This was sealed as a claim-consistency finding.

Five checks passed and were sealed: education (19, 56 and 207 of 282 at 6.7, 19.9 and 73.4 percent), parity, pre-pregnancy BMI, infant sex and passive smoking, each with printed percentages reproducing from the counts. Eight checks were sealed in total: six contingency checks (one failing, five passing) and two claim-consistency checks (both failing).

The GEE results in Table 3 were checked for containment and for the Wald p values. All 27 printed point estimates lie inside their printed 95% confidence intervals. No standard error or t statistic is printed, so the kernel cannot derive a p value from the interval, and the p values were recomputed by hand. The Wald standard error implied by each interval is SE = (upper - lower) / 3.92 (computed). Taking the rounding of the printed interval limits and point estimates into account, 24 of the 27 printed p values lie inside the range implied by their intervals. The three that do not are listed below and were not sealed, because no kernel check can take a standard error as an input.

Table 3, rows that miss their implied Wald p range (computed from the printed CI):
- All infants, first trimester, birth weight: beta -56.91, CI (-124.04, 10.22); implied p = 0.097; printed p = 0.09.
- All infants, second trimester, birth weight: beta -62.89, CI (-152.50, 26.77); implied p = 0.169; printed p = 0.20. The interval midpoint is -62.865, which is 0.025 from the printed estimate, larger than the rounding of the limits.
- All infants, third trimester, ponderal index: beta 0.01, CI (-0.03, 0.04); implied p between 0.33 and 0.81 at the printed precision; printed p = 0.91.

Table 3, rows near the threshold: girls, first-trimester ponderal index (p 0.05 printed, implied 0.017 to 0.109) and all infants, second-trimester ponderal index (p 0.05 printed, implied 0.017 to 0.109) are consistent but sit at the 0.05 boundary, where the printed interval limits of two decimals leave wide bounds.

The interaction p values (pint) for birth weight, length and ponderal index are printed for all infants and by sex. They are a score test whose statistic and degrees of freedom are not printed, so they were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the household income block, the printed counts fix the percentages. With the block n of 282, the exact percentage for 65 is 23.0496 percent (computed), which rounds to 23.0. A denominator of 281 would give 23.13 for the 65 count, which rounds to the printed 23.1, but it would move the other two printed percentages: 121 of 281 is 43.06 percent (printed 42.9), so the printed set does not fit a single alternative denominator. The printed 23.1 is therefore a single-cell difference, not a denominator effect. The printed percentages sum to 100.0 with 23.1, which is consistent with a rounding adjustment on one cell.

For the mean birth weight, the two values cannot both describe the same sample at the printed precision. If the text value 3310 g were the mean of the 282 infants, the Table 1 mean would need to be 3310 to within its half-unit (0.05 g); the printed 3321.6 g is 11.6 g away. No rounding of the Table 1 mean or SD changes this conclusion.

For the urine samples, 282 minus 238 leaves 44 women with an incomplete set, while the three missing counts add to 45 (computed). One woman missing two samples would close the gap, but that contradicts the statement that all women gave at least two. The Table 2 sample sizes (279, 246 and 276) agree with the three missing counts.

For the Table 3 rows that miss their implied Wald range, the printed p values could be reproduced only with a standard error that the printed interval does not support. For the all-infants first-trimester birth-weight row, the implied p (0.097) would print as 0.10 at two decimals, not 0.09. The all-infants third-trimester ponderal index row would need a standard error about 5 times larger than the interval implies to reach 0.91 (computed). These are sensitivity statements computed from the printed intervals; they are not counterfactual values that the paper reports.

## Falsification Checks & Alternative Explanations

The household income percentage was tested against the alternatives that could explain a one-cell difference. A missing-data explanation is ruled out: the income counts sum to 282. A different denominator is ruled out by the other two printed percentages. The text does not state a different denominator for income, and descriptive counts are not affected by model adjustment.

The mean birth weight gap was tested for a different population. The text and Table 1 give the same range (2210 to 4500 g) and the same n (282), and no table footnote or subgroup statement gives a different mean. The gap was therefore not explained by a different sample.

The text sentence on the median urinary cadmium of 0.54 micrograms per gram of creatinine was not sealed. Table 2 prints 0.54 as the unadjusted first-trimester median in micrograms per litre. The creatinine-adjusted first-trimester median printed in Table 2 is 0.49. The adjusted medians by trimester are 0.49, 0.56 and 0.57, so a median pooled over all samples could be 0.54. The population the sentence refers to is not stated, so the text cannot be matched to a single table cell.

The Table 3 Wald p values that miss their range were not sealed, because the paper does not print the standard error and the kernel cannot derive one from an interval. Their numbers are reported above so that a reader can recompute them.

The Results text gives Spearman correlations (0.65, 0.55, 0.43) and Kruskal-Wallis p values (below 0.001 and 0.006) that are not printed in any table with a test statistic, so they were not tested.

Passive smoking, the 29.1 percent in the text, reproduces from the Table 1 count of 82 out of 282 (computed 29.08 percent).

## Limitations & Scope of Verdict

The verdict covers the three printed tables, the article text, and the absence of a registry record. Supplementary Tables S1 to S4 were not retrieved, so the claims resting on them (the sex comparison and the creatinine-adjusted sensitivity models) were not checked, and the calcium-supplementation and gestational-age sensitivity analyses described in the text were not checked against any printed table. Individual-level data were not retrieved, so the means, SDs, correlations and GEE estimates were not recomputed from observations. No figure appears in the cached record, so none was analysed.

The three sealed defects are small in scale. The household income percentage differs by 0.05 points, the mean birth weight by 11.6 g, and the urine sample counts by one woman. None affects the paper's main finding, which concerns the association of first-trimester cadmium with birth weight and ponderal index in girls. The three Table 3 p values that do not match their intervals were not sealed, and all three are in the all-infants rows, not the girls rows that carry the main finding; they should be read as unresolved until the standard errors are published. The checks in this bundle do not test the GEE estimates themselves.

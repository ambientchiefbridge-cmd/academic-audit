# Audit Report: Habitual coffee consumption and genetic predisposition to obesity: gene-diet interaction analyses in three US prospective studies

- Work ID: `nutr-pmc5424298`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-017-0862-0`
- PMCID: `PMC5424298`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The article reports gene-diet interaction analyses of habitual coffee consumption and a 77-locus genetic risk score for body mass index (BMI) and obesity. Three prospective cohorts were analysed: 5116 men in the Health Professionals Follow-up Study (HPFS), 9841 women in the Nurses' Health Study (NHS), and 5648 women in the Women's Health Initiative (WHI), giving 20,605 participants in total. Baseline characteristics are given in Table 1, and BMI differences per 10 risk alleles by coffee group are given in Table 2. The source record used for this audit is the PMC JATS XML for the article, identified by the canonical anchor `pmc_pmc5424298` (`jats_xml`, SHA-256 `dd4707c6f4a1ead5d325cbf30ed2cccbf9009465cde737dc4a1758bd3b6f0eb9`). The article was published in BMC Medicine in 2017. Additional file 1 (the supplementary tables and Figure S1) was not downloaded, so no claim depending on it was tested.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline means and standard deviations of total coffee intake and of the genetic risk score in the three cohorts. Each cohort has three coffee-group rows in Table 1, with the group sizes printed in the Participants, n row, and an overall mean and SD printed in the Results text. The six checks examined are:

- Total coffee intake, HPFS: printed overall 2.09 (SD 1.86), from Table 1 rows 0.40 ± 0.42, 2.26 ± 0.55, 4.89 ± 1.14 with n 2141, 1787, 1188.
- Total coffee intake, NHS: printed overall 2.43 (SD 1.83), from Table 1 rows 0.42 ± 0.42, 2.23 ± 0.53, 4.60 ± 1.09 with n 2679, 4296, 2866.
- Total coffee intake, WHI: printed overall 2.42 (SD 1.84), from Table 1 rows 0.32 ± 0.27, 1.89 ± 0.60, 4.94 ± 1.51 with n 951, 3223, 1474.
- Genetic risk score, HPFS, NHS and WHI: printed overall means and SDs of 69.3 (5.6), 69.5 (5.5) and 70.6 (5.6) in the Results text, against Table 1 coffee-group rows.

The Results sentence containing the coffee figures reads "The baseline means (SD) consumption of total coffee were 2.09 (1.86), 2.43 (1.83), and 2.42 (1.84) cups/day in HPFS (in 1986), NHS (in 1986), and WHI (in 1993), respectively." The Table 1 footnote reads "Baseline data were from 5116 men in the HPFS (1986), 9841 women in the NHS (1986), and 5648 women in the WHI (1993)." The Methods state that the analysed sample comprised "included 5116 initially healthy men and 9841 initially healthy women of European ancestry". Each quoted string was retrieved from the source record with the deterministic quote tool, and the numeric literals used in the checks occur in the quoted locators.

## Deterministic Forensic Verification

Six subgroup weighted-mean conservation checks were run with the table ratio and subgroup kernel. Each check uses the printed subgroup n, mean and SD, the printed total n, total mean and total SD, and two-decimal rounding for coffee and one-decimal rounding for the genetic risk score. The kernel verifies that the subgroup n values sum to the printed total, that the n-weighted mean reproduces the printed total mean within rounding, and that the pooled SD implied by the within-group and between-group sums of squares (sample SD) can reach the printed total SD within rounding and a small tolerance.

Five checks reproduce. For HPFS coffee the implied weighted mean is 2.092 (printed 2.09) and the implied pooled SD range is 1.8674 to 1.8783 (printed 1.86). For WHI coffee the implied mean is 2.422 (printed 2.42) and the SD range is 1.8309 to 1.8423 (printed 1.84). For the genetic risk score the implied means are 69.323 (HPFS, printed 69.3), 69.504 (NHS, printed 69.5) and 70.573 (WHI, printed 70.6), and the implied SD ranges are 5.517 to 5.621 (printed 5.6), 5.478 to 5.580 (printed 5.5) and 5.518 to 5.623 (printed 5.6). Subgroup n values sum exactly to 5116, 9841 and 5648, which equal the printed totals and the footnote counts; the three totals sum to the title figure of 20,605.

One check returns an arithmetic anomaly. For NHS total coffee the printed total SD is 1.83, while the three printed subgroup rows imply a pooled SD of 1.7281 to 1.7392 at the kernel bounds. An exact computation from the printed row values gives 1.7336 for the sample SD, and the population-SD variant gives the same value to four decimals. The printed total mean of 2.43 is reproduced (implied 2.427), so the discrepancy is confined to the dispersion figure. Its verdict is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, sealed as a Tier 2 table-arithmetic finding that does not affect the headline interaction result.

Table 2 pooled estimates were recomputed by hand, outside the kernel, because no kernel mode accepts pooled beta and SE pairs. The Methods state that pooling used random effects when the heterogeneity P value was below 0.05 and fixed effects otherwise, and the estimator for the between-study variance is not stated. Using DerSimonian-Laird when Cochran's Q gave P below 0.05, and fixed effects otherwise, all six printed pooled rows reproduce at printed precision. Model 1: below 1 cup/day Q = 8.14 (P = 0.017), estimate 1.416, SE 0.280 (printed 1.42 ± 0.28); 1 to 3 cups/day Q = 2.42 (P = 0.299), fixed estimate 1.049, SE 0.095 (printed 1.05 ± 0.10); above 3 cups/day Q = 7.34 (P = 0.026), estimate 0.871, SE 0.257 (printed 0.87 ± 0.26). Model 2: below 1 cup/day Q = 7.97 (P = 0.019), estimate 1.378, SE 0.277 (printed 1.38 ± 0.28); 1 to 3 cups/day Q = 0.85 (P = 0.653), fixed estimate 1.016, SE 0.095 (printed 1.02 ± 0.10); above 3 cups/day Q = 5.68 (P = 0.059), fixed estimate 0.953, SE 0.123 (printed 0.95 ± 0.12). Every pooled P value is below 0.001 in the printed table and in the recomputation.

The Table 2 interaction P values were not reproduced. The printed values (HPFS 0.012 and 0.023, NHS 0.048 and 0.039, WHI 0.049 and 0.044 for Models 1 and 2) cannot be derived from the printed slopes and SEs under an independent-group equality test. For example, a two-degree-of-freedom Wald test of equal HPFS Model 1 slopes gives P = 0.343. The interaction model, its covariance structure and the test form are not stated, so this is recorded as inconclusive and is not sealed as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the NHS coffee check, the counterfactual is the printed total SD. Reproducing 1.83 would require a pooled sum of squares of about 32,953 (1.83 squared times 9840), while the three printed rows allow about 29,386 to 29,764. The difference of roughly 3,200 units cannot be closed by rounding, because each input's rounding interval is already included in the kernel bounds. The subgroup n values sum exactly to the printed total, so missing baseline records do not explain the gap. A dispersion figure of about 1.73, the value implied by the printed rows, would reproduce the arithmetic; the printed 1.83 is the figure that does not.

The HPFS coffee SD is a borderline case and is recorded as a note only. The printed value 1.86 has a rounding interval of 1.855 to 1.865, which lies about 0.002 below the strict feasible range starting at 1.8674. The kernel accepts it because its tolerance, the larger of twice the SD rounding half-width and 2 percent of the printed SD, is 0.037. The exact sample SD computed from the printed HPFS rows is 1.873. This case is not sealed as a finding, and it is not treated as a reproduction failure.

Sensitivity to the pooling rule was checked. Switching every pooled row to fixed effects would change the below-1-cup Model 1 SE from 0.280 to about 0.13, which would not match the printed 0.28. The random-effects rule therefore matches the printed table better than fixed effects for the heterogeneous rows, and the printed Model 1 and Model 2 pooled figures are consistent with the Methods rule. The overall Table 1 and Results means were not sensitive to the tolerance choice, since the coffee means and genetic risk score means reproduce at two-decimal and one-decimal precision respectively.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the NHS SD is a different denominator, such as person-visits or the pooled follow-up rather than baseline participants. The Table 1 footnote and the Methods both describe baseline data, and the printed total n equals the sum of the three coffee groups, so the printed SD is most naturally read as a baseline statistic. No denominator statement in the text supports a different population for the dispersion figure.

A second alternative is that the subgroup SDs were computed on a different scale or from a different sample than the total SD. The kernel tested the within-plus-between identity directly, and the same rows reproduce the NHS total mean of 2.43, so a scale change in the SD alone would have to be unexplained by the text. The overall SD of 1.83 is printed only in the Results text; Table 1 prints the three group rows and no overall column. The comparison is therefore between one text value and the table rows, and the paper alone cannot show which of them is off.

The identity assumes that the text and the table both give raw, unweighted statistics for the same 9841 women. The Table 1 footnote says only that the plus-minus values are means and SDs, and no age standardisation or weighting is stated. The same rows reproduce the NHS mean, and the corresponding HPFS and WHI rows reproduce their overall means and SDs within the check's tolerance, which supports that reading. An unstated adjustment of one figure would be an alternative explanation that the paper does not offer.

The paper states that missing diet and BMI values during follow-up were coded as a missing category or carried forward, and that missing values were carried forward only once before censoring. These rules apply to follow-up, not to the baseline Table 1 counts, which sum to the printed totals. The subgroup weighted-mean checks therefore treat the baseline samples as complete and do not depend on the follow-up imputation rules.

The genetic risk score checks test the GRS summaries against the three coffee-group rows. A coffee-group difference in genetic score would not change an overall mean that is computed over all participants, so the checks do not depend on the coffee grouping being balanced. Each reproduces within its rounding interval.

## Limitations & Scope of Verdict

The verdict covers six Table 1 subgroup-summary checks, one of which is an arithmetic anomaly in a descriptive dispersion figure. It does not assess the gene-diet interaction results, the BMI and obesity estimates, or the causal interpretation in the Discussion. The pooled Table 2 estimates were checked by hand against a stated pooling rule rather than by a sealed kernel check, and the between-study variance estimator is not stated in the paper, so the reproduction is at printed precision only. The Table 2 interaction P values remain inconclusive because the interaction model is not stated. Obesity odds ratios (2.08, 1.50, 1.31) and obesity percentages (78, 48, 43) appear only in the text and Figure 1, so they were not tested. Table 1 count sums were checked only as a feasibility step. The current-smoker percentages lack per-cell denominators and were not tested. Supplementary Additional file 1 was not downloaded. The verdict is scoped to printed values in the article as retrieved from the PMC record on the audit date.

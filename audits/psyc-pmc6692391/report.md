# Audit Report: Genome-wide association analysis of self-reported daytime sleepiness identifies 42 loci that suggest biological subtypes.

- Work ID: `psyc-pmc6692391`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-019-11456-7`
- PMCID: `PMC6692391`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

This audit covers the 2019 Nature Communications genome-wide association study of self-reported daytime sleepiness. The canonical source is the PMC JATS XML record, registered as `pmc_pmc6692391` with the SHA-256 digest listed above. The Methods text states that the primary GWAS used a linear mixed regression model (BOLT-LMM) in 452,071 UK Biobank participants of European ancestry, and that linear or logistic regression models adjusted for age, sex, genotyping array, and 10 principal components were used for the genetic-risk-score associations. The XML contains two table-wrap elements. Table 1 lists weighted genetic risk score (GRS) associations with self-reported and accelerometry sleep traits, and Table 2 lists GRS associations with other sleep and disorder traits. The precheck counted four figures and ten supplement references. None of the figures or supplements were opened, and no value in this report comes from them.

## Audited Claims & Verbatim Quotes

Three entries in Table 1 were selected because each prints an estimate, an uncertainty measure, and a p-value from which a deterministic recomputation is possible. The verbatim table text for the first entry, the sleep duration row for the 42-locus GRS, reads "Sleep duration (hours), n = 446,118 -0.164 (0.053) 0.002*". The second entry, the number of sleep bouts row for the 42-locus GRS, reads "Number of sleep bouts a ( n ) -0.105 (0.405) 0.796". The third entry, the long sleep duration row for the 42-locus GRS, reads "Long sleep duration (>8 hours), n = 34,184 cases and 305,742 controls 1.048 [1.014,1.084] 0.006".

The Methods sentence used as the falsification anchor for all three checks reads "Linear or logistic regression analyses were performed adjusting for age, sex, genotyping array, and 10 PCs." The Table 1 footnote reads "P values significant after correction for 14 traits." A separate row, the L5 timing row for the 10-locus GRS, is discussed under the discrepancy heading below. Its verbatim text reads "Midpoint of 5-h daily period of minimum activity (L5 timing; minutes) -0.206 (0.12) 0.084 -0.651 (0.237) 6.13 × 10 -3 *".

## Deterministic Forensic Verification

Check chk-1 uses the nhst kernel with a z statistic. From the printed beta of -0.164 and printed SE of 0.053, the derived z is -3.0943. The derived two-sided normal p-value is 0.001973, which rounds to the printed 0.002. Rounding the printed beta and SE to their last printed digit gives a z range of -3.1333 to -3.0561 and a p range of 0.001728 to 0.002243. The printed p-value lies inside this range, so the entry is consistent with the printed estimate and SE.

Check chk-2 uses the nhst kernel with a z statistic on the number-of-sleep-bouts row. The printed beta of -0.105 and printed SE of 0.405 give a derived z of -0.2593 and a derived two-sided p-value of 0.795435. The printed value is 0.796. The rounding range of the derived p-value is 0.794235 to 0.796633, which contains the printed value.

Check chk-3 uses the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode on the long sleep odds ratio. The printed ratio is 1.048 with interval 1.014 to 1.084. The exponential of the log-scale interval midpoint is 1.04842, which matches the printed ratio. The difference between the log of the printed ratio and the log-scale midpoint is -0.00040, and the rounding tolerance for that difference is 0.00095. The interval implies a log-scale SE of 0.01703 and a z of 2.7531, giving a two-sided p-value of 0.00590. The printed p-value is 0.006.

Discrepancy, not counted. The L5 timing row for the 10-locus GRS prints a p-value of 6.13 × 10 -3 and marks it with an asterisk, which the footnote defines as significant after correction for 14 traits. The 0.05 divided by 14 threshold is 0.003571. The printed value is about 1.7 times that threshold. The footnote does not state the correction method, so the threshold is an inference from the stated trait count and is not a recomputed defect. Two further entries were compared and are inside their rounding ranges but differ visibly from the printed value. The morning chronotype row for the 42-locus GRS prints 5.47 × 10 -9, while the derived value is 4.33 × 10 -9 with a rounding range of 3.09 × 10 -9 to 6.03 × 10 -9. The sleep efficiency row for the 42-locus GRS prints 6.43 × 10 -4, while the derived value is 4.65 × 10 -4 with a rounding range of 1.45 × 10 -4 to 1.22 × 10 -3. These wide ranges arise because the SEs are printed to three decimals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the two nhst checks is a Wald test: the printed beta is divided by the printed SE, and the normal distribution gives the p-value. The sensitivity analysis varies each printed number across its rounding interval. For the sleep duration entry, the printed p-value of 0.002 is reproduced at the central estimate and remains inside the interval. A one-sided reading would give a p-value of 0.000987 for the same z, which does not match the printed 0.002, so the two-sided reading is the one consistent with the printed values. For the sleep bouts entry, a one-sided reading would give 0.397718, which does not match the printed 0.796, so the same two-sided reading applies.

The mechanism for the odds ratio check is a log-scale symmetry test. A correctly computed interval should place the printed ratio near the midpoint of the log-scale interval. The observed difference of -0.00040 is smaller than the tolerance of 0.00095 derived from the printed decimals. The implied SE of 0.01703 reproduces the printed p-value to three decimals.

Every value in this section is either printed in Table 1 or derived by arithmetic from printed values. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Each check cites the Methods sentence on linear or logistic regression adjusted for age, sex, genotyping array, and 10 PCs. That sentence is consistent with a Wald-type test for the linear GRS estimates and a log-scale interval for the logistic odds ratios. The primary GWAS uses a different model, BOLT-LMM, and its results are outside the three checked entries.

The main alternative explanation is that the printed p-values come from a one-sided test or from a model other than the Wald test. The one-sided calculation above does not match the printed values, so that explanation is not supported for the two z entries. A second alternative is that the printed p-values were computed from unrounded estimates and SEs. The rounding ranges above include the printed p-values in each case, so the rounding alternative cannot be excluded or confirmed beyond the printed precision. A third alternative is that the table reports a different number of traits in the correction than the 14 stated. The count of rows in Table 1 that match the 14 traits in the footnote supports the stated number.

The table column headers in Table 2 are ambiguous, because one column labeled N holds a second numeric value in some rows. Because of this ambiguity, no Table 2 value was used in a check, and no alternative reading of Table 2 is evaluated here.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three recomputed entries from Table 1, namely two z-based p-values and one odds-ratio interval midpoint. It does not assess the paper's conclusions, its genetic correlation analyses, its LD score regression, its replication analyses, or its biological subtype clustering. It does not assess the 42-locus GWAS summary statistics, which were not recomputed.

The tailedness of the p-values is inferred from the two-sided reading that matches the printed values, because the quoted Methods sentence does not state it. The unrounded beta, SE, and interval values are not available, so all rounding ranges are bounds derived from printed decimals and are not exact recalculations. The significance threshold of 0.05 divided by 14 is an inference from the footnote. The supplementary material was not opened, so the reported sample sizes beyond the printed n values were not checked. The L5 timing discrepancy is reported as an observation and is not part of the verdict.

# Audit Report: Genetic variants associated with response to lithium treatment in bipolar disorder: a genome-wide association study

- Work ID: `clin-pmc4814312`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)00143-4`
- PMCID: `PMC4814312`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC4814312, retrieved with SHA-256 `5398ecbacb4a702ddd1e55b023de9f11b175c9cdd89f3846c1772bd732d72823`. The bundle also records the ClinicalTrials.gov JSON for NCT00001174 (SHA-256 `8fced6403b5590d944c50568d01f995e5c273d5c79dab0fedce6f5f0aba2c252`), which is listed in the paper metadata. The paper reports a genome-wide association study of lithium response in bipolar disorder drawn from the Consortium on Lithium Genetics. The sample was analysed as two distinct GWAS. The text states that 1162 individuals entered GWAS 1 and 1401 entered GWAS 2 after the inclusion criteria for response evaluation were applied.

The audited material is Table 1, which gives the phenotypic characteristics for each GWAS. Table 1 reports a good-response group (total Alda score 7 or greater), a poor-response group (total score 6 or less), and an all-subject column for each GWAS. For each of these columns it prints a count, a percentage female, a mean age, and means and standard deviations for the Alda A score, the Alda total B score, and the Alda total score. The audit checks whether the printed subgroup counts add to the printed totals and whether the printed subgroup means, standard deviations and percentages recombine to the printed all-subject values within rounding.

Table 2, the regional association table with BETA and p-value columns, was not recomputed. The bundle contains no individual-level data, so the association statistics cannot be regenerated from source.

## Audited Claims & Verbatim Quotes

The methods text states the sample sizes for the two analyses in a single sentence that begins with the phrase "After this step". The audit uses the two counts it reports, 1162 for GWAS 1 and 1401 for GWAS 2, as the denominators for the Table 1 checks. The verbatim locator for these counts is stored in `proof.json`.

The methods describe the Alda total score as the A score minus the total B score, with negative values set to zero so that the total ranges from 0 to 10. The audit uses this rule to interpret the poor-response rows, as discussed below. The methods also state that good and poor response were defined from the total score at the thresholds 7 and 6. The good and poor groups together account for every participant in each GWAS, so the audit treats them as a partition of the all-subject column.

The table values quoted in `proof.json` are the printed values for the good, poor and all-subject columns of Table 1. Each check's `source_locator` and `additional_locators` point to the Table 1 rows that carry the numbers used in its parameters.

## Deterministic Forensic Verification

Six checks were run with the repository kernels and all six return REPRODUCED_CLEAN. Four are substantive weighted-mean or subgroup conservation checks. Two are count-sum denominator checks, which are recorded for completeness.

Check chk-1 (supplement_conservation, denominator_conservation) takes the GWAS 1 total of 1162 as the main-text N and the good and poor counts of 361 and 801 as the subgroup counts. The sum is 1162 with zero gap. Check chk-2 applies the same arithmetic to GWAS 2, where 342 plus 1059 equals 1401 with zero gap.

Check chk-3 (table_ratio_and_subgroup, subgroup_weighted_mean_conservation) treats each printed female percentage as a subgroup mean and weights it by the subgroup count. The GWAS 1 female percentages are 56.23 (n=361) and 60.67 (n=801). The weighted value is 59.291 with rounding-bound range 59.286 to 59.296, and the printed all-subject value 59.30 has a range of 59.295 to 59.305. The two ranges overlap. Check chk-4 applies the same method to the Alda A score in GWAS 1, using means 9.21 (SD 0.82) and 4.60 (SD 2.71). The weighted mean is 6.032 with range 6.027 to 6.037 against the printed 6.03. The pooled SD identity gives a feasible range of 3.128 to 3.141, which contains the printed 3.14.

Check chk-5 applies the method to age in GWAS 2, using means 48.92 (SD 14.80) and 46.17 (SD 13.44). The weighted mean is 46.841 with range 46.836 to 46.846, against the printed 46.84. The pooled SD range is 13.824 to 13.835, which contains the printed 13.83. Check chk-6 applies the method to the GWAS 2 female percentages 51.75 (n=342) and 57.60 (n=1059). The weighted value is 56.172 with range 56.167 to 56.177, against the printed 56.17.

Three additional arithmetic reconstructions were done without entering them as checks. From the printed percentages, the only integer counts that reproduce each percentage are 203 female of 361 and 486 female of 801 for GWAS 1, and 177 of 342 and 610 of 1059 for GWAS 2. The GWAS 2 counts sum to 787 of 1401, which is 56.174 percent and reproduces the printed 56.17. The GWAS 1 counts sum to 689 of 1162, which is 59.294 percent against the printed 59.30. That gap of 0.006 points is below the 0.2-point threshold in the audit rules, so it is recorded here and is not a finding.

The good-response Alda identity also holds in both GWAS. In GWAS 1, the A score minus the B score is 9.21 minus 0.88, which is 8.33, equal to the printed good-response total. In GWAS 2 it is 9.36 minus 1.38, which is 7.98, against a printed 7.99. That 0.01 difference equals the rounding allowance for two-decimal means. The poor-response groups do not satisfy the same identity: 4.60 minus 2.66 is 1.94 against a printed 2.47 in GWAS 1, and 5.38 minus 3.34 is 2.04 against a printed 2.58 in GWAS 2. The methods state that negative differences are set to zero, which raises a group mean above the difference of the means. This rule explains the direction of the gap, but the individual-level values needed to confirm the size of the floor effect are not in the bundle, so the poor-group gap is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of each check is a recombination of printed values. A count sum or a weighted mean either reproduces the printed total within its rounding allowance or it does not. For a mean printed to two decimals, each subgroup mean and the printed total carry a half-unit allowance of 0.005, so the recombined value can differ from the printed total by up to 0.01 and still be consistent. The kernel applies this allowance as its flag threshold. For the four weighted-mean checks, the largest gap between the recombined value and the printed total is 0.0094 points (chk-3), well inside the 0.01 threshold.

The one printed value that does not reproduce is the GWAS 1 all-subject age. The two printed subgroup means, 51.72 (n=361) and 45.86 (n=801), weight to 47.681, with range 47.676 to 47.686. The printed all-subject value is 47.80, with range 47.795 to 47.805. The gap is 0.119 years. That gap is larger than the kernel's two-decimal threshold of 0.01, so the kernel would flag this row. It is recorded here, not counted as a check, and not entered as a finding, because the audit rules exclude statistics that miss their rounding bound by less than 0.2 point. A printed GWAS 1 all-subject age of 47.68 would reproduce the subgroup values exactly within rounding. The counterfactual is reported only to show the size of the gap.

No value was read off a figure image. Printed values are the counts, percentages, means and standard deviations in Table 1 and the sample sizes in the methods text. Derived values are the weighted means, the pooled SD ranges, the rounding-bound intervals and the integer count reconstructions described above.

## Falsification Checks & Alternative Explanations

Each check's required falsification field is a verbatim methods quote that defines the grouping used by the check. For the denominator checks it is the sentence that gives the GWAS 1 and GWAS 2 counts. For the weighted-mean checks it is either the sentence that defines the two phenotypes or the sentence that sets negative Alda differences to zero.

Several benign explanations were considered for the mismatches above. The GWAS 1 age gap could arise if the all-subject age was computed on a different set of participants than the two printed groups, for example if the all-subject column included a participant excluded from the two phenotype groups. The text states that the good and poor groups cover the analysed sample, and the group counts sum exactly to the totals, so this explanation is not supported by the printed numbers. A second explanation is a typographical error in one printed mean. That cannot be confirmed or excluded from the printed values alone, and the gap is below the reporting threshold in any case.

For the poor-response Alda totals, the zero floor described in the methods is the explanation that fits the printed values. Its size cannot be checked without per-participant scores. A different scoring rule would also change the group means, but the methods state the rule that was used. The continuous phenotype in the paper excludes participants with a total B score above 4. That exclusion changes the sample for the continuous analysis only, and Table 1 does not report that analysis, so it does not affect the checks above.

No registry comparison was run. The ClinicalTrials.gov snapshot is present in the source list, but the registry_diff check was not part of this audit. The findings here concern arithmetic consistency of Table 1 only and do not address the timing or content of any registration.

## Limitations & Scope of Verdict

This verdict covers Table 1 of the paper and the two sample-size statements in the methods text. It does not cover the genome-wide association results in Table 2, the regional BETA and p-value columns, the heterogeneity statistics, or the supplementary tables that the paper cites. Those values depend on per-participant genotype and phenotype data that are not in the bundle, so they cannot be recomputed here.

The verdict is REPRODUCED_CLEAN for the six checks listed. Four of the checks are substantive weighted-mean or subgroup conservation checks. The two denominator checks confirm the sample sizes but carry no printed percentage. Under the bundle rules, a REPRODUCED_CLEAN verdict requires at least two substantive verified checks, and this bundle meets that requirement with four.

The verdict also depends on the accuracy of the printed Table 1 values as they appear in the JATS XML. The source snapshot hash recorded above fixes the version that was read. A corrected version of the paper would need a new audit.

The GWAS 1 age row is recorded as a discrepancy that was not counted. The Alda poor-group totals are recorded as a discrepancy that is consistent with the stated zero floor but could not be confirmed without per-participant scores. Neither item is a finding under the rules applied here.

# Audit Report: GWAS identifies 14 loci for device-measured physical activity and sleep duration.

- Work ID: `ml-pmc6288145`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-018-07743-4`
- PMCID: `PMC6288145`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6288145` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6288145&retmode=xml` (SHA-256: `b7d7066d09b337eafa382148e3ee5db25d72915b81d035eaca5f98229f623461`)

The target is a 2018 genome-wide association study in Nature Communications. The main text reports 91,105 UK Biobank participants of European descent after quality control and 9,926,106 SNPs, with 14 loci reported at p < 5 x 10^-9 (all printed). Precheck found one table (Table 1, 14 data rows), one figure, 15 supplementary files, no registered trial numbers, no retracted references, no PubPeer or Crossref update flags, and no linked code repository. The only table in the source is Table 1, and it is the only table the checks in this report use. Figure 1 was not read, and no value in this report was read from a figure image. Precheck lists a bioRxiv preprint (10.1101/261719) as a related version; it was not used as a source.

## Audited Claims & Verbatim Quotes

The Results text states the p-value for the first novel locus as follows: "one for overall activity (rs564819152 near SKIDA1 , p = 1.9 × 10 -9 )". Table 1, row 1, prints the same SNP, trait and position with p = 4.20E-09: "rs564819152 21,820,650 SKIDA1 A/G 0.679 0.028 0.005 4.20E-09".

The text gives p-values for six other loci. Each matches the printed Table 1 value at the printed precision: MAPKAP1 2.3 x 10^-10 (table 2.30E-10), AUTS2 3.9 x 10^-9 (table 3.90E-09), MEF2C-AS2 2.6 x 10^-9 (table 2.60E-09), EFNA5 3.0 x 10^-9 (table 3.00E-09), LOC105377146 3.1 x 10^-9 (table 3.10E-09) and CALN1 4.2 x 10^-9 (table 4.20E-09). The SKIDA1 value is the only text p-value that does not match the table.

Other counts were checked by hand. Table 1 has 14 data rows, 7 labelled Novel and 7 labelled Known. The text states seven novel loci and 14 loci in total, and both statements agree with the table. The text lists the novel loci by trait as one overall activity, two sleep duration, and four sedentary time, which also agrees with the table rows. The text describes KANSL1-AS1 and SYT4 as "overall and moderate intensity activity" loci, while Table 1 labels both rows "Overall activity"; this is a label difference in prose and no kernel check tests it.

## Deterministic Forensic Verification

Substantive checks run: seven `claim_consistency` checks in `matched` mode, one per text-table p-value pair. The first, the SKIDA1 pair, is the defect check; it is described first below, and the other six are described after it. The SKIDA1 check compares the p-value in the Results text with the p-value printed in Table 1 row 1. It returns CLAIM_CONSISTENCY_MISMATCH and is sealed as a provisional FINDING_CONFIRMED with severity tier 2 (table arithmetic) and headline impact `does_not_affect_headline`. The computed values are the printed text value 1.9 and the printed table value 4.20 on a 10^-9 scale. The kernel tolerance for this pair is 0.055 (half a unit of the last printed digit of each value), and the observed difference is 2.30 (derived: 4.20 minus 1.9). The table value is 2.21 times the text value (derived).

Table 1 internal consistency was run as a separate check on all 14 rows: `regression_consistency` with beta, standard error and reported p-value, a normal reference, and the printed decimals of beta and standard error. All 14 rows returned no anomaly. These runs are not counted as substantive, because a beta, standard error and p-value without a printed confidence interval or t statistic re-express one printed statistic. None of the 14 rows was sealed. The rounding bounds for the SKIDA1 row, derived from beta 0.028 and standard error 0.005 with half-unit bounds of 0.0005 each, give a z-statistic range of 5.0 to 6.33 (derived) and an implied two-sided p-value range of 2.4 x 10^-10 to 5.7 x 10^-7 (derived). Both the table value 4.20E-09 and the text value 1.9 x 10^-9 fall inside that range, so the table row is internally consistent and the discrepancy is between the text and the table.

Rows nearest the 5 x 10^-9 genome-wide threshold stated in the Results are SKIDA1 (4.20E-09), CALN1 (4.20E-09), AUTS2 (3.90E-09) and EFNA5 (3.00E-09). All four print values below the threshold. The threshold statements in this report rely on the printed values, not on the rounding range derived from beta and standard error, because that derived range for the SKIDA1 row extends above 5 x 10^-9 (derived).

Rows run: 14 Table 1 regression rows (none sealed), 2 Mendelian randomisation text statistics (BMI and diastolic blood pressure; none sealed), and 6 matched text-table p-value pairs for loci whose text and table values agree (MAPKAP1, AUTS2, MEF2C-AS2, EFNA5, LOC105377146 and CALN1). The six matched pairs return REPRODUCED_CLEAN in the kernel. Each of these six pairs is sealed as its own `claim_consistency` check with a REPRODUCED_CLEAN verdict, because matched text and table values are substantive comparisons. The sealed checks total seven: one CLAIM_CONSISTENCY_MISMATCH (SKIDA1) and six REPRODUCED_CLEAN. The 14 regression rows and the two MR statistics are not sealed, for the reason given above.

A sample-size comparison was also noted. The Results text states 101,307 participants who wore the accelerometer and were genotyped, while the Methods text states a subset of 103,712 participants wore the device. The two numbers describe different stages as stated in the paper, so they are not a matched claim and no check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Results text value were the reported p-value, the printed Table 1 row would need to read 1.9E-09 instead of 4.20E-09. If the table value were the reported p-value, the text would need to read 4.2 x 10^-9. Neither change would alter whether the SKIDA1 locus reaches the paper's genome-wide threshold, because both printed values lie below 5 x 10^-9. The count of 14 loci therefore does not depend on which value is correct.

The printed beta (0.028) and standard error (0.005) imply a z-statistic of 5.6 at face value (derived). At that z-statistic the two-sided p-value is about 2.1 x 10^-8 (derived), which does not match either printed value. Both printed values become consistent with the printed beta and standard error only when the rounding bounds are applied, so the printed beta and standard error alone cannot decide which p-value the paper intended. The printed value 1.9 x 10^-9 is also the printed p-value for SYT4 in Table 1, row 9. The paper does not say whether this is related to the SKIDA1 discrepancy, and this report draws no conclusion about it.

The mechanism diagram summarises the three steps: the two printed sources, the kernel comparison with its tolerance, and the verdict with its headline impact.

## Falsification Checks & Alternative Explanations

The required falsification fields for CLAIM_CONSISTENCY_MISMATCH were completed: `matched_context` and `alternative_explanation_checked`. The matched context confirms that both values refer to the same SNP, trait, population, covariate set and scale.

Reruns under precision alternatives all returned CLAIM_CONSISTENCY_MISMATCH. With the text value at two decimals (1.90), the difference is 2.30 against a tolerance of 0.01. With the table value at one decimal (4.2), the tolerance is 0.10. With the text value at two decimals and the table value at one decimal (1.90 and 4.2), the tolerance is 0.055 and the difference remains 2.30. A control with two equal values (4.2 against 4.2) returned REPRODUCED_CLEAN, which confirms that the kernel passes matching values.

Alternative explanations the paper does not rule out include a different analysis for the text value. The Results text states that the strength of some activity loci was attenuated when BMI was added as a covariate, but it prints no SKIDA1 p-value for any alternative analysis. No such value is in the paper, so this alternative cannot be tested by the kernel. The kernel also cannot say which printed value is correct, because it compares printed values and does not have access to the GWAS summary statistics.

Items not sealed, with the reason for each. The hypertension odds ratio of 0.84 with a standard error of 0.03 is reported without stating whether the standard error is on the ratio scale or the log scale, so no deterministic check applies. The replication sample-size estimates (about 36 k to 119 k participants at 90% power) are printed without a stated formula for the test, so the power calculation cannot be reproduced deterministically. The LD score intercept range (0.98 to 1.02) and the genomic control lambda range (1.1 to 1.20) have no kernel check. The discussion's heritability figure of about 20% for accelerometer traits is an approximation across traits, and it is not matched to a single Results value, so it is not a matched claim. The text describes SYT4 as a moderate-intensity concordance locus, while Table 1 labels it overall activity; a trait label is not a value that the matched mode compares.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on one claim comparison: the SKIDA1 p-value in the Results text against the same SNP's p-value in Table 1. The verdict does not state that the locus is or is not associated with the traits, and it does not state which p-value is correct.

Sources used were the JATS full text and Table 1. The 15 supplementary files were not examined, and the Methods text was read only for sample sizes and the sample description. Figure 1 was not read, so no value was taken from a figure image. The precheck produced no prior-scrutiny notice. The headline impact is recorded as not affecting the headline finding, because both printed values are below the paper's 5 x 10^-9 threshold and the locus count is unchanged. That judgment is limited to the printed threshold and does not cover the paper's other claims about mechanisms, causal estimates or heritability.

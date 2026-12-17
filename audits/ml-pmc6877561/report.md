# Audit Report: Identification of four novel associations for B-cell acute lymphoblastic leukaemia risk.

- Work ID: `ml-pmc6877561`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-019-13069-6`
- PMCID: `PMC6877561`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6877561` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6877561&retmode=xml` (SHA-256: `55c907d17ea4ade883ae018db38d55dd491ef49018d43c479a9cc798631fe5ae`)
- `ctgov_nct00005585` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00005585` (SHA-256: `82f40988dd681e8a156da86d44ea9220db4654cce2cfc10e5c3cf7150fa6acaa`)

The paper reports a meta-analysis of four B-cell ALL genome-wide association studies (UK GWAS I, German GWAS, UK GWAS II and COG_SJ) with a separate replication series. Methods state that risk estimates were combined by inverse-variance weighting under a fixed-effects model. Table 1 lists genome-wide significant loci with risk allele frequency, odds ratio with 95 percent confidence interval, and P value. The clinical-trial record cached for this paper was not used for any check. The audit used the JATS XML Table 1 and the Methods and Results text. The figures were not read as images, and the supplementary tables and Supplementary Fig. 1 were not available.

## Audited Claims & Verbatim Quotes

Three claims were audited.

The first claim is that each Table 1 row is internally consistent. The Methods say: "Risk estimates were combined through an inverse-variance-weighted fixed-effects meta-analysis." Under that method, the log odds ratio sits at the midpoint of its log-scale confidence interval, and the printed P should agree with the odds ratio and interval. Table 1 row 1 reads "1.74 (1.45–2.09) 2.37 × 10 −09." Fifteen rows were run, fourteen were counted, and one was excluded (row 12, chromosome 12, ELK3, printed as "1.15 (1.12–1.19) 3.75 × 10 −07").

The second claim concerns cohort totals. The Abstract states "totalling 5321 cases and 16,666 controls of European descent." The Methods list per-study sizes: UK GWAS I with 824 cases, German GWAS with 1155 cases, UK GWAS II with 1021 cases, and COG_SJ with 2,879 cases, plus the control counts given in the same paragraph.

The third claim concerns the number of loci. The Results state the meta-analysis "identified 16 risk loci above genome-wide significance," of which "10 are previously reported B-ALL risk loci," and that "six new genome-wide significant candidate risk loci" were tested. Table 1 has fifteen rows, four of them starred as new.

## Deterministic Forensic Verification

Rows run: 15. Rows sealed as REPRODUCED_CLEAN: 14. Rows excluded from the verdict: 1 (row 12, ELK3), with the reason given under Falsification Checks.

Each sealed row is a `table_ratio_and_subgroup` check in `log_ratio_ci_midpoint` mode. The kernel tests the printed odds ratio against the midpoint of its log-scale interval and tests whether the printed P agrees with the interval in significance direction. All fourteen rows pass both tests. The kernel does not test the magnitude of a P value, so I also recomputed the Wald P from each printed odds ratio and interval. The table below gives those values. Printed values are the odds ratio, the interval and the P. Derived values are the implied P, the rounding envelope and the crossing test. The envelope was computed by moving each printed odds ratio and interval bound by plus or minus 0.005 and taking the range of implied P values. No value was read from a figure image.

| Row | Locus | Chr | OR (95% CI) | Printed P | Implied P at printed OR | Envelope of implied P | Printed P inside envelope | Envelope crosses 5e-8 |
|---|---|---|---|---|---|---|---|---|
| 1 | rs17481869 | 2 | 1.74 (1.45-2.09) | 2.37e-09 | 2.87e-09 | 1.31e-09 to 6.07e-09 | yes | no |
| 2 | rs886285* | 5 | 1.29 (1.18-1.41) | 1.56e-08 | 2.08e-08 | 2.67e-09 to 1.23e-07 | yes | yes |
| 3 | rs210143* | 6 | 1.30 (1.19-1.43) | 2.21e-08 | 2.17e-08 | 3.06e-09 to 1.2e-07 | yes | yes |
| 4 | rs17133805 | 7 | 1.65 (1.56-1.74) | 5.28e-71 | 2.99e-72 | 9.53e-82 to 2.94e-64 | yes | no |
| 5 | rs75777619 | 8 | 1.26 (1.17-1.36) | 2.3e-09 | 1.74e-09 | 1.01e-10 to 1.91e-08 | yes | no |
| 6 | rs76925697* | 9 | 1.52 (1.31-1.76) | 2.11e-08 | 2.72e-08 | 9.98e-09 to 6.93e-08 | yes | yes |
| 7 | rs113650570 | 9 | 2.32 (2.03-2.65) | 8.06e-35 | 3.46e-35 | 1.75e-36 to 5.92e-34 | yes | no |
| 8 | rs10821936 | 10 | 1.80 (1.71-1.89) | 1.19e-106 | 2.83e-117 | 1.75e-132 to 1.85e-104 | yes | no |
| 9 | rs3824662 | 10 | 1.29 (1.21-1.38) | 3.57e-14 | 3.13e-14 | 2.58e-16 to 1.66e-12 | yes | no |
| 10 | rs2296624 | 10 | 1.25 (1.18-1.32) | 2.79e-15 | 6.11e-15 | 1.2e-17 to 8.7e-13 | yes | no |
| 11 | rs12779301 | 10 | 1.22 (1.15-1.29) | 5.72e-13 | 1.16e-11 | 8.75e-14 to 5.61e-10 | yes | no |
| 12 | rs4762284 | 12 | 1.15 (1.12-1.19) | 3.75e-07 | 1.61e-19 | 1.58e-27 to 1.86e-14 | no | no |
| 13 | rs2239630 | 14 | 1.28 (1.22-1.35) | 1.72e-21 | 1.21e-21 | 7.12e-26 to 2.49e-18 | yes | no |
| 14 | rs10853104* | 17 | 1.33 (1.21-1.47) | 1.82e-08 | 9.29e-09 | 1.42e-09 to 4.87e-08 | yes | near (upper end 4.87e-08) |
| 15 | rs9976326 | 21 | 1.33 (1.21-1.46) | 4.79e-09 | 2.65e-09 | 3.32e-10 to 1.64e-08 | yes | no |

All fourteen counted rows have a printed P inside the envelope of the implied P. Row 12 is the only row whose printed P falls outside its envelope, as discussed below. Four rows have an envelope that reaches or nears the 5 × 10 −8 genome-wide threshold that the paper uses: rows 2, 3 and 6 (starred) have envelopes that cross 5 × 10 −8, and row 14 (starred) has an upper envelope bound of 4.87 × 10 −8, just under the threshold. Their printed P values are below 5 × 10 −8, so the printed decision holds, but rounding alone could move the implied P across the threshold for rows 2, 3 and 6.

Cohort totals were recomputed from the Methods. Case counts 824, 1155, 1021 and 2879 sum to 5,879, not the 5,321 printed in the Abstract. Control counts 2699, 2501, 2132, 2976, 4446 and 2057 sum to 16,811, not 16,666. Neither printed total reproduces from the per-study sizes in the text. These are count sums with no printed percentage, so they are not counted as substantive checks.

Replication counts were checked for internal agreement. The Results and Methods both give 2237 cases and 3461 controls for the replication series, so those counts agree.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the log-scale Wald relation. The standard error is recovered from the printed interval as the difference of the log bounds divided by 2 times 1.96. The implied P follows from the printed odds ratio divided by that standard error. For row 12, the printed interval (1.12 to 1.19) implies a standard error of about 0.0155 and a Wald P of about 1.6 × 10 −19. A printed P of 3.75 × 10 −7 would instead need a standard error of about 0.0275, which corresponds to an interval of about 1.09 to 1.21 around the printed odds ratio of 1.15. Because the printed interval is narrower than that, the two printed values cannot both be exact.

A single-digit exponent change explains the row. Changing the exponent from -07 to -17 gives 3.75 × 10 −17, which lies inside the implied envelope of 1.58 × 10 −27 to 1.86 × 10 −14. This is a hypothesis, not a finding, and it is the reason the row was not counted.

For rows 2, 3 and 6, rounding of the printed odds ratio and interval is enough to move the implied P across 5 × 10 −8. The printed P is therefore not a fixed result for those rows on the printed digits alone. The kernel does not test this, and I did not seal a verdict that depends on it.

Rows run: 15. Rows sealed: 14. Rows near a threshold: rows 2, 3, 6 and 14 as stated above.

## Falsification Checks & Alternative Explanations

Row 12 (ELK3). The printed P of 3.75 × 10 −7 is outside the implied envelope of about 1.6 × 10 −27 to 1.9 × 10 −14. The printed value is also above the paper's own 5 × 10 −8 threshold, which conflicts with the Results text listing every table row as genome-wide significant. Three alternatives were considered. A genomic-control correction with the reported lambda of 1.02 to 1.08 would reduce the z statistic only to about 8.7, which does not reach the printed P. A different test is not disclosed for Table 1. A printed CI error would have to be large, since the printed P needs a much wider interval. The exponent-slip explanation fits the envelope, so the row was treated as a single-cell typo under the brief's rule and not counted as a finding. A reviewer should check the source Table 1 values.

Cohort totals. The Abstract totals of 5321 cases and 16,666 controls do not equal the Methods sums of 5,879 cases and 16,811 controls. The gaps are 558 cases and 145 controls. The Methods refer to quality control in each dataset and to Supplementary Fig. 1. That reference is the only candidate explanation in the text, and the figure was not available. Because the exclusion is not stated in the main text, the mismatch was not counted.

Locus counts. The Results say 16 loci reached genome-wide significance, 10 previously reported and six new. Table 1 has 15 rows, 11 unstarred and four starred. The difference is not explained in the main text and was not counted.

Introduction list. The Introduction lists 11 previously reported regions, including 16p13.3 (USP7). Table 1 does not include a USP7 row. This is a difference between the introduction and the table and was not counted.

No retraction, expression of concern or public scrutiny was flagged by the precheck for this record.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means only that fourteen rows of Table 1 pass a log-scale symmetry test and agree with their printed significance direction, and that the implied P values fall inside rounding envelopes for those rows. It does not mean the underlying GWAS, imputation, allele frequencies or replication results were reproduced. The per-study data are controlled-access and were not available to the audit.

The row 12 discrepancy and the cohort-total and locus-count differences are unresolved in this audit. They are reported above and are not counted as findings. The supplementary tables and Supplementary Fig. 1 were not reviewed, so the quality-control explanation for the cohort totals was not tested.

The verdict covers only what is recorded in the proof file and this report. Nothing in this report assigns intent to the authors. All statements are limited to printed numbers, verbatim quotes and the arithmetic recorded above.

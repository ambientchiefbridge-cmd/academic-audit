# Audit Report: GWAS of multiple neuropathology endophenotypes identifies new risk loci and provides insights into the genetic risk of dementia.

- Work ID: `nutr-pmc11549054`
- Track: `nutrition-epi`
- DOI: `10.1038/s41588-024-01939-9`
- PMCID: `PMC11549054`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

The target is a 2024 Nature Genetics article reporting genome-wide association analyses of 11 neuropathology endophenotypes (NPEs) in three cohorts: NACC, ROSMAP, and ACT. Table 1 gives the cohort composition, with 5,940 NACC, 1,183 ROSMAP, and 681 ACT participants, for a combined total of 7,804. Table 2 reports significant NPE-associated loci from the fixed-effects meta-analysis, and Table 3 reports associations between the NPEs and known Alzheimer's disease and related dementia (ADRD) loci.

The canonical source is the PMC JATS XML record, retrieved through the NCBI efetch endpoint and cached by the desk tool. Its anchor is `pmc_pmc11549054` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11549054&retmode=xml`, with SHA-256 `928b93992fa56eb022740ddfd35073e6d49dfad6f1ed7334561be5b6638120e2`. All quotes in this bundle were located by `desk.py quote` against that anchor. The article's editorial metadata records receipt on 2023-05-05, acceptance on 2024-08-30, and publication on 2024-10-08.

The track label `nutrition-epi` is inherited from the checkout scaffold. The paper is a genetic association study of neuropathology phenotypes, and that label is recorded here without change.

## Audited Claims & Verbatim Quotes

Three checks were run. Each one recomputes a printed quantity from other printed quantities in the same article.

Check 1 covers the sex distribution in Table 1. The table prints female counts and percentages for each cohort, and an overall P value of "<0.001" in the Sex row. The footnote states the test: "Except for the age of death (ANOVA), the P value from the chi-square test." The Table 1 row, verbatim from the JATS source, reads: "Sex Female 2,980 (50.2%) 798 (67.5%) 381 (55.9%) 4,159 (53.3%) <0.001 Male 2,960 (49.8%) 385 (32.5%)".

Check 2 covers the BIN1 locus for Braak NFT stage in Table 2, printed as "1.21 (1.14-1.29)" with P = 1.6 × 10^-9. The text repeats the same values: "BIN1 was associated with Braak NFT stage ( rs6733839 ; OR = 1.21; P = 1.6 × 10 -9 ; Table 2 and Fig. 2b )".

Check 3 covers the TMEM106B locus for LATE-NC in Table 2, printed as "0.70 (0.63-0.78)" with P = 5.8 × 10^-11. The row is verbatim: "A/G 0.70 (0.63-0.78) 5.8 × 10 - 11 0.37 Hippocampal sclerosis".

The methods statement used for checks 2 and 3 is: "Following analyses of individual cohorts, we performed fixed-effects meta-analyses using METAL software using inverse-variance weighting on variants with MAF > 1% in at least one cohort". Table 2 footnote c adds that the ORs are with respect to minor alleles.

## Deterministic Forensic Verification

Values are labelled as printed (read directly from the article), derived (computed here from printed values), or figure-read (none in this bundle). No values were read from figure images.

Check 1, `contingency`, was run on the 2 x 3 table of Female and Male counts by cohort. Printed values were used as inputs: the counts, the cohort totals, the row totals 4,159 and 3,645, and the percentages 50.2, 67.5, 55.9, and 53.3. Derived values: the uncorrected Pearson chi-square statistic is 120.554 with 2 degrees of freedom. The implied p value is on the order of 10^-27, which satisfies the printed "<0.001". All cohort totals and row totals reproduce exactly, with a grand total of 7,804. The four printed female percentages were checked against the exact ratios. Derived exact values are 50.168 (NACC), 67.456 (ROSMAP), 55.947 (ACT), and 53.293 (Overall). Each one lies inside the interval implied by its printed rounding, namely [printed - 0.05, printed + 0.05). The verdict code returned is REPRODUCED_CLEAN.

Check 2, `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode, was run on BIN1 with printed OR 1.21 and printed CI 1.14 to 1.29. Derived values: the log-scale midpoint of the CI is 1.2127 on the ratio scale. The Wald-type standard error implied by the CI is 0.03153 on the log scale, and the implied z statistic is 6.045. The printed p value corresponds to |z| of about 6.034 (derived). The implied two-sided p value is 1.50 x 10^-9, against the printed 1.6 x 10^-9. Across the rounding box of the three printed values (each shifted by plus or minus 0.005), the implied z ranges from 5.54 to 6.62, and the implied p value ranges from about 3.6 x 10^-11 to 3.0 x 10^-8. The printed p value lies inside that range. The rounding box is wide because the CI is printed to two decimals, so this check constrains the p value only weakly. The verdict code returned is REPRODUCED_CLEAN.

Check 3, the same mode, was run on TMEM106B with printed OR 0.70 and CI 0.63 to 0.78. Derived values: the log-scale CI midpoint is 0.7010. The implied standard error is 0.05448 on the log scale, the implied z is -6.546, and the implied p value is 5.89 x 10^-11, against the printed 5.8 x 10^-11. The printed p value corresponds to |z| of about 6.549 (derived). Across the rounding box the implied z ranges from -7.16 to -6.01. The verdict code returned is REPRODUCED_CLEAN.

One arithmetic statement in the article was also checked by hand, though it is not counted as a check. Table 2 footnote e states a Bonferroni-adjusted threshold of "P = 5 x 10^-8 / 11 = 4.55 x 10^-9". Derived: 5 x 10^-8 / 11 = 4.5454 x 10^-9, which rounds to 4.55 x 10^-9 at three significant figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three recomputation steps: the printed inputs, the derived quantity, and the comparison with the printed output. Under the stated inverse-variance meta-analysis, a printed OR and its CI together fix a standard error and a Wald p value, so a printed p value that disagreed with them would have been a discrepancy.

For check 2, the p value implied by the CI at the point estimate is 1.50 x 10^-9 (derived). That rounds to 1.5 x 10^-9, against the printed 1.6 x 10^-9, a difference of 0.10 x 10^-9. The printed value corresponds to |z| of about 6.03, against 6.04 from the CI (derived). Across the rounding box of the printed OR and CI bounds, the implied p value ranges from about 3.6 x 10^-11 to 3.0 x 10^-8 (derived). The printed value sits inside that range, but the range is wide, so this check does not separate the printed value from neighbouring values.

For check 3, the CI-implied p value at the point estimate is 5.89 x 10^-11 (derived), against a printed 5.8 x 10^-11. The printed value corresponds to |z| of about 6.55, against 6.55 from the CI (derived). Across the rounding box the implied p value ranges from about 8.2 x 10^-13 to 1.8 x 10^-9 (derived).

The sensitivity of both p-value checks to the CI rounding is large, because each CI bound is printed to two decimals. The OR and CI decision checks, which ask whether the CI excludes 1, are not affected by this, since both CIs exclude 1 and both printed p values are far below 0.05.

Check 1 has no continuous input to perturb. Its only inputs are integer counts, and the printed chi-square-based result reproduces from them. No alternative count was tested.

No printed value in the audited rows was shown to be inconsistent with the other printed values in its row or in the text.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote, as the schema requires. The falsification question for each check is whether a benign reading of the printed values could produce the same outputs.

For check 1, the alternative is that the printed P value comes from a test other than the chi-square test named in the Table 1 footnote. The footnote states the test directly, so this alternative was not pursued further. A second alternative is that the cohort totals include participants excluded from some sex rows. The cohort totals equal the sums of the Female and Male rows in every column (derived), so no sex category is missing from a column.

For checks 2 and 3, the main alternative is that the printed CI and the printed P value came from different models, for example a mixed-effects model with covariates. Table 2 footnote f marks the APOC2 CAA row as an APOE diplotype-adjusted analysis. That row is not one of the rows audited here, and the BIN1 and TMEM106B rows carry no such footnote. The article's methods describe inverse-variance METAL meta-analysis for the reported ORs, which is the comparison used here. Table 2 footnote d defines the Het. P column as a heterogeneity test. The audited values are from the P value column, not the Het. P column.

Two further items were noted but not counted. First, the PIK3R5 figure legend reports a meta-analysis sample of n = 6,604. That equals NACC n = 5,927 plus ACT n = 677 (derived), which is smaller than the Table 1 cohort sizes of 5,940 and 681. The legend does not explain the difference, and it is not a printed value in any audited row. Second, footnote e of Table 2 states that some loci reach genome-wide significance within one NPE but not experiment-wide significance after correction across 11 NPEs. The footnote's threshold arithmetic, 5 x 10^-8 / 11, gives 4.5454 x 10^-9 (derived), which rounds to the printed 4.55 x 10^-9. That statement was not tested beyond this arithmetic.

## Limitations & Scope of Verdict

The verdict covers three printed quantities: one categorical test in Table 1, and two odds-ratio rows in Table 2. The GWAS analyses, the summary statistics, the colocalization analyses, and the methylation and RNA analyses were not re-run. The article's ten supplementary files were recorded by the precheck but not parsed, so no statement is made about their contents.

The Wald reconstruction of p values from CIs depends on the printed CIs being symmetric Wald intervals on the log-odds scale, which the METAL inverse-variance methods statement supports but does not prove for each row. The CIs are printed to two decimals, so the rounding bounds computed above are wide, and the p-value agreement is weak evidence on its own. The verdict is limited to the printed values in the audited rows and to the rounding conventions stated.

The track label in the scaffold, nutrition-epi, does not describe this paper's subject matter. This is recorded as a scope note and was not altered.

The verdict is REPRODUCED_CLEAN on the three checks listed. It does not state that the associations are correct, complete, or free of other issues.

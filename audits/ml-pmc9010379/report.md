# Audit Report: HLA autoimmune risk alleles restrict the hypervariable region of T cell receptors.

- Work ID: `ml-pmc9010379`
- Track: `ml-compbio`
- DOI: `10.1038/s41588-022-01032-z`
- PMCID: `PMC9010379`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text, `pmc_pmc9010379`, retrieved through the NCBI efetch endpoint. Every quotation in this bundle is taken from that JATS text. The paper's main article reports a discovery dataset of 628 donors (666 downloaded, see the inventory), a replication dataset of 169 donors, and a set of Extended Data figures. Supplementary Tables 1 to 14 and the Supplementary Note were not retrieved, so results that appear only in the supplement are not checked here. No figure image was read, and no value in this report was read off a figure.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The paper's central quantities are the MANOVA P values for HLA-DRB1 site 13 and CDR3 position 109 (P = 2.7 x 10^-138, printed), the Bonferroni thresholds used to call associations significant, the counts of significant phenotypes (83, 187 and 119), and the Table 1 donor counts. The Results paragraph on CDR3 patterns associated with autoimmunity risk prints the threshold as "P < 3.7 x 10^-5 = 0.05/1,354 total tests" for the 83, 187 and 119 passing phenotypes. The Methods paragraph on the CDR3 risk score prints the same three counts with "P < 0.05/1,368". The Results paragraph on position-level signals prints "MANOVA test P < 2.1 x 10^-6 = 0.05/24,360 total tests". The Methods paragraph on the HLA gene-level conditional analysis prints "P > 0.05/24,430", and the Extended Data Fig. 7 legend for the same conditional analysis prints "P > 0.05/24,360 total tests". The exact quotations are stored in the `source_locator` and `additional_locators` fields of the two sealed checks.

## Deterministic Forensic Verification

The paper has one table and prints no test statistic with a p-value that could be recomputed, so the table and the Results and Methods text were read in full. Every row below was run by hand. Two rows were sealed with the `claim_consistency` matched mode, and the rest were checked and passed or were recorded as inconclusive.

Rows run: 11. Rows sealed: 2. Rows that miss: 2 (chk-1 and chk-2). Rows near a threshold: 2 (see the list below).

Sealed rows (printed values):
- chk-1: CDR3 phenotype Bonferroni denominator, 1,354 (Results) against 1,368 (Methods). Mismatch of 14 tests. Matched-mode tolerance for integer values is 1.0, so the gap fails.
- chk-2: gene-level conditional MMLM Bonferroni denominator, 24,360 (Extended Data Fig. 7) against 24,430 (Methods). Mismatch of 70 tests. The gap fails the same tolerance.

Rows run by hand and passing (count and arithmetic rows, derived values):
- Table 1 discovery ancestry: 348 + 19 + 8 + 8 + 245 = 628. Reconciles.
- Table 1 replication ancestry: 169. Reconciles.
- Table 1 discovery sex: 324 + 282 + 22 = 628. Reconciles.
- Table 1 replication sex: 72 + 97 + 0 = 169. Reconciles.
- Table 1 discovery CMV: 271 + 334 + 23 = 628. Reconciles.
- HLA-DQA1 genotype count: 522 + 144 = 666. Reconciles with the download size.
- Productive ratio: 100 - 17.9 = 82.1. Reconciles.
- Bonferroni arithmetic, printed values: 0.05/24,360 = 2.0525 x 10^-6, printed as 2.1 x 10^-6. Reconciles. 0.05/1,354 = 3.693 x 10^-5 and 0.05/1,368 = 3.655 x 10^-5, both printed as 3.7 x 10^-5. Reconciles at the printed precision. 0.05/1,249,742 = 4.001 x 10^-8, printed as 4.0 x 10^-8. Reconciles. 0.05/70 = 7.14 x 10^-4, printed as 7.1 x 10^-4. Reconciles.
- Derived products: 348 x 70 = 24,360 (exact). 923 x 1,354 = 1,249,742 (exact, the total tests of the LM analysis as printed). 349 x 70 = 24,430 (exact; the value is not printed).

Rows near a threshold:
- chk-1 alternative threshold 0.05/1,368 = 3.6550 x 10^-5. It sits 0.005 x 10^-5 above the 3.65 rounding boundary, so it prints as 3.7 x 10^-5 but is close to the boundary.
- Results value 2.1 x 10^-6 (chk-2): 0.05/24,360 = 2.0525 x 10^-6 sits 0.0025 x 10^-6 above the 2.05 rounding boundary. It prints as 2.1 x 10^-6, which is the printed value.

Rows recorded but not sealed:
- Methods sample counts (age 555, sex 642, ancestry 414): recorded as inconclusive. The counts exceed 628 for sex, so they refer to the 666-donor download. On that reading they reconcile with Table 1 (see the inventory). The paper does not state the pool relation.
- RA tetramer patient counts: per-epitope patient counts sum to 9 against a stated total of 7. The overlap is not stated, so the row is recorded as inconclusive.
- MANOVA P values, permutation-calibrated P values, linear-regression P values and the mixed-model results: not recomputable from the printed summaries. No per-individual data were in the retrieved text.
- Gliadin and citrullinated-epitope one-sided t tests (P = 0.0058, 0.0021, 0.0068, 0.04): the means, standard deviations and per-group sizes needed for recomputation are not printed. Not recomputed.
- Percentages 80.8% and 69.5% of 5,718 significant associations: they are consistent with integer counts of 4,620 and 3,974, but no counts are printed, so no kernel row was built.
- Pearson r values (0.65, 0.76, 0.92, -0.90, 0.46, 0.59, 0.47): the number of pairs is not printed for any of them, so the correlation tests cannot be bound.

## Counterfactual Mechanism & Sensitivity Analysis

The two sealed mismatches change only the denominators of the threshold. For the CDR3 phenotypes (chk-1), the threshold is 3.693 x 10^-5 at 1,354 tests and 3.655 x 10^-5 at 1,368 tests, a difference of 1.0%. For the MMLM family (chk-2), the threshold is 2.0525 x 10^-6 at 24,360 tests and 2.0467 x 10^-6 at 24,430 tests, a difference of 0.29%. Both differences are derived from the printed denominators and are not printed values.

At the printed precision, the chk-1 thresholds under the two denominators both print as 3.7 x 10^-5, so the printed threshold does not show which denominator was used. For chk-2, only the 24,360 value is printed (2.1 x 10^-6); the 24,430 value would print as 2.0 x 10^-6, but no such value appears in the paper. Whether any individual P value falls between the two thresholds is not printed and is not computed here. For that reason the headline impact of both checks is recorded as unclear.

The matched-mode tolerance for integer values is the sum of two half-units, 1.0. The gap of 14 in chk-1 and the gap of 70 in chk-2 each exceed it. No other reading of the denominator is stated in the paper, so no rerun under another denominator is recorded as clearing either check.

## Falsification Checks & Alternative Explanations

For chk-1 the paper describes the 1,368 threshold as selected by five-fold cross-validation of the RA CDR3 risk score in the discovery dataset. The 1,354 count is the number of tests in the HLA risk score scan. The paper does not state that these scans use different phenotype sets, and it does not state a count for the 14-test difference. The text therefore shows a mismatch between two printed denominators for the same 83, 187 and 119 phenotypes, and it does not show which denominator was applied.

For chk-2 the Results and the Extended Data Fig. 7 legend print 24,360 for the gene-level conditional analysis, and the Methods print 24,430 for the same analysis. A family of 349 HLA amino acid sites by 70 CDR3 positions would give 24,430 exactly. The paper states 348 sites for the main MMLM family and does not describe a 349-site family, so this is recorded as an alternative that is not supported by the paper.

The Methods also state that the ancestry, sex and age counts (414, 642 and 555) are the counts available in the 666-donor download, not in the 628-donor analysis set. This explains the Table 1 values, which reconcile with those counts on that reading (see the inventory). The paper does not state this relation, so it is recorded as an inference and not as a finding.

The examination inventory lists 10 items. The two discrepancy items are linked to chk-1 and chk-2. The other items are marked explained, inconclusive, untested or unavailable, each with its reason.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two count mismatches in the text. It is not a verdict on the paper's biological conclusions. The MANOVA, permutation, linear-regression, mixed-model and conditional-analysis results depend on individual-level genotype and TCR data that are not in the retrieved text and whose methods are not fully printed, so they are not recomputed. The supplementary tables, which hold the per-phenotype and per-allele results, were not retrieved. Each sealed check is recorded as provisional and is limited to the two printed denominators named in its source locators. The headline impact of both checks is unclear, because the paper's significance calls for individual phenotypes cannot be reproduced from the printed summaries.

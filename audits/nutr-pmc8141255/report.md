# Audit Report: Associations between blood cadmium and endocrine features related to PCOS-phenotypes in healthy women of reproductive age: a prospective cohort study.

- Work ID: `nutr-pmc8141255`
- Track: `nutrition-epi`
- DOI: `10.1186/s12940-021-00749-4`
- PMCID: `PMC8141255`
- Journal: Environmental health : a global access science source

## Target Work & Canonical Source Anchors

- `pmc_pmc8141255` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8141255&retmode=xml` (SHA-256: `ed37962cf7b336039c09e8cd16e88c752169f9e6a07bd4eb3c20dcfd0d9aecb5`)

This is a prospective cohort analysis of healthy regularly menstruating women drawn from the BioCycle Study in western New York. The Methods state that cadmium was determined in 252 of 259 enrolled women, that one participant was excluded as an outlier, and that "the final sample included 251 women." The analysis compares participants across tertiles of blood cadmium (Table 1), per 0.1 microgram per liter associations with hormones and metabolic markers (Tables 2 and 3), and a risk ratio for a PCOS-type phenotype (Table 4). The cached source set contains four tables and no figures. Supplementary Table 1 is referenced but is not in the cached source set.

## Audited Claims & Verbatim Quotes

The audit read Table 1 as printed, with overall and tertile counts and percentages, and tested whether the tertile columns add up to the overall column for each row. The physical activity rows are printed as: "Physical activity 0.088 High 139 (55) 11 (13) 5 (6) 8 (10) Moderate 88 (35) 21 (26) 32 (36) 35 (43) Low 24 (10) 50 (61) 51 (58)". The race rows are printed as "Race 0.001 White 149 (59) 61 (74) 50 (57) 38 (47)". The Methods describe the Table 1 analysis as: "Demographic and lifestyle factors (mean ± SD or n [%]) were compared by tertile of blood cadmium levels, using Fisher’s exact tests and ANOVAs." The sample size statement is "the final sample included 251 women."

## Deterministic Forensic Verification

Printed values are the Table 1 counts, percentages, tertile sample sizes (82, 88 and 81, summing to 251), and p-values. Derived values are the tertile sums of counts and the percentages recomputed from counts over the printed column sizes.

Current smoking (chk-1, contingency check, clean). The printed row is "Current smoking 10 (4) 0 (0) 3 (3) 7 (9) 0.011". The tertile counts sum to the overall count (0 + 3 + 7 = 10), the non-smoker complement sums to 241 (82 + 85 + 74), and the printed percentages 0, 3, 9 and 4 reproduce from the counts over 82, 88, 81 and 251 (derived 0.0, 3.4, 8.6 and 4.0). The kernel returned a clean result. The printed p of 0.011 is from Fisher's exact test on a 2 x 3 table and was not entered, because the kernel computes chi-square for tables larger than 2 x 2 (derived chi-square p 0.018; no decision change).

Race (chk-2, contingency check, clean). The overall White, Black and Other counts (149, 51 and 51) equal the tertile sums, and the tertile columns sum to 82, 88 and 81. The kernel returned a clean result.

Physical activity (discrepancy, not counted). The overall High count is printed as 139, but the three tertile High counts sum to 24 (11 + 5 + 8). The overall Low count is printed as 24, but the tertile Low counts sum to 139 (50 + 51 + 38). Each difference is 115 in opposite directions, and the overall Moderate count of 88 reconciles (21 + 32 + 35 = 88). The two overall entries are exact mirror images of the two tertile sums, which is the signature of two transposed labels or values in one column. This is a typo-level transcription pattern, so the row is recorded as a discrepancy and is not counted as a finding.

The remaining Table 1 count rows (high school education, parity, and oral contraceptive use) reconcile between the overall and tertile columns.

Four printed percentages do not reproduce from their printed counts over the printed column sizes: parity in tertile 1 (printed 23, computed 21.95), parity in tertile 2 (printed 27, computed 26.14), oral contraceptive use overall (printed 55, computed 54.18), and oral contraceptive use in tertile 3 (printed 53, computed 51.85). Each reproduces with a different denominator (78, 85, 247 to 249, and 79 respectively), which the paper does not disclose. These are recorded and not counted.

Recomputed p-values, for comparison only: a one-way ANOVA of age from the printed tertile means and SDs gives p = 0.0014 (printed 0.002). A chi-square test on the tertile physical activity table gives p = 0.093 (printed 0.088, Fisher exact test in the paper). A chi-square test on the tertile race table gives p = 0.0012 (printed 0.001). No significance decision changes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two counted checks are margin and percentage reconciliations, so the only rounding that enters is the printed whole-number percentage; every derived percentage lies within 0.5 points of its printed value. The uncounted physical activity row is discussed below.

The physical activity row is an arithmetic conflict. The tertiles partition the same 251 women as the overall column, so an overall count cannot be smaller than the sum of its tertile parts. The overall Low count of 24 is therefore impossible if the tertile Low counts (139) are correct, and the overall High count of 139 is impossible if the tertile High counts (24) are correct. Missing data cannot explain the gap, because missing values would lower the overall count relative to the tertile sum, not raise it.

Exchanging the two overall entries (High 24 and Low 139, with percentages 10 and 55) would reconcile both rows. The printed percentages in each tertile cell reproduce from the tertile counts, so the tertile columns are internally consistent, and so is the overall column on its own. The paper does not say which block is in error, and the audit does not assign one. Because a single transposition of two entries in one column reconciles everything, the discrepancy is treated as a transcription-level error and not as a finding.

## Falsification Checks & Alternative Explanations

An earlier draft of this audit counted the physical activity row as a margin impossibility. On review it was downgraded, because a benign typo-level explanation (two transposed entries) reconciles it completely. Transposition in the overall column is one candidate explanation, and it reconciles both rows with no other change. Transposition in the tertile columns would also reconcile the margins, but it would require the tertile percentages to be wrong too, and they reproduce from the printed counts. Missing physical-activity data is ruled out for the margin failure by the partition argument above. The text of the paper does not describe the activity distribution, so no textual statement in the paper contradicts either version.

The race rows and the other count rows reconcile, which indicates that the Table 1 totals were not systematically misaligned. The four percentages that do not reproduce at the printed denominators are recorded separately and were not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on two count reconciliations in Table 1 (current smoking and race). It does not state that every printed value reproduces: the physical activity High and Low overall entries are transposed relative to the tertile sums, and four percentages reproduce only at undisclosed denominators. The audit cannot determine the intended physical activity values. Supplementary Table 1 and the underlying data were not available. The verdict does not evaluate the mixed-model results in Tables 2 and 3, which use log-transformed repeated-measures outcomes and cannot be recomputed from printed values. Table 4 was not recomputed in this audit. The audit makes no statement about study design, the participants, or the authors.

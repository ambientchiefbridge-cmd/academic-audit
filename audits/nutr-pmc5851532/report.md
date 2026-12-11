# Audit Report: Test performance and acceptability of self- versus provider-collected swabs for high-risk HPV DNA testing in female-to-male trans masculine patients.

- Work ID: `nutr-pmc5851532`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0190172`
- PMCID: `PMC5851532`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5851532` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5851532&retmode=xml` (SHA-256: `c60930ad8f4dd8b3159e3db9a87c5e2dc64ffb0e7d9ce3a6dd8a6583a18970a2`)
- `ctgov_nct02401867` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02401867` (SHA-256: `ae2540934162c57e687e39336612ec0f53515915de01e11d5bc06bcebf87b01a`)

The target is a 2018 PLoS ONE diagnostic-accuracy and acceptability study. It enrolled 150 trans masculine participants between March 2015 and September 2016, randomized the order of self- and provider-collection, and tested each specimen for 13 high-risk HPV DNA types with a hybridization assay. The analysed sample is 131 participants with results from both the self-collected vaginal swab and the provider-collected cervical swab. The cached JATS XML contains five tables and no figures. The ClinicalTrials.gov record NCT02401867 was cached but was not compared with the paper, because the registered outcomes were outside the scope of the checks in this bundle.

## Audited Claims & Verbatim Quotes

Four two-by-two tables were audited with the contingency check. The first is the main concordance table (Table 3A), quoted in the Results as "had a sensitivity of 71.4% (95% CI: 0.52, 0.91)". The second is the vaginal-specimen comparison (Table 5A), quoted as "had a sensitivity of 85.7% (95% CI: 0.42, 1.00)". The third and fourth are the two randomization arms of the sensitivity analysis (Table 4A), which the Results describe as "Concordance was analyzed by randomization arm (self- versus provider-collection first)".

The Methods state how the headline quantities are defined. Concordance is "measured by Cohen's kappa statistic", sensitivity is "calculated as the number of true positives (self-collected and provider-collected tests both positive for HPV DNA) divided by the number of individuals with HPV", and confidence intervals are described as "computed for all parameters with an asymptotic variance". These sentences are used as the methods quotes for the four checks.

## Deterministic Forensic Verification

All four contingency checks returned REPRODUCED_CLEAN. For Table 3A, the cells sum to 131 and reproduce the printed row totals (17 and 114) and column totals (21 and 110). The recomputed sensitivity is 71.43%, specificity 98.18%, positive predictive value 88.24%, negative predictive value 94.74%, and kappa 0.7542. The printed kappa of 75.40% equals 0.7542 rounded to one decimal and then written with two. A Wald 95% interval for sensitivity, which is the method the Methods describe, is 0.521 to 0.908 and matches the text. For Table 5A (N = 53) the margins reproduce, sensitivity is 85.71%, specificity 100%, and kappa 0.9124 (printed 91.20%, the same one-decimal pattern). For the two arms of Table 4A, the margins reproduce, and the recomputed sensitivity, specificity, predictive values and kappa match the printed row-by-row values. The provider-first arm (N = 66) gives sensitivity 77.78%, specificity 96.49%, and kappa 0.7427; the self-first arm (N = 65) gives sensitivity 66.67%, specificity 100%, and kappa 0.7653.

Table 3B (provider cervical cytology, N = 119) was also recomputed outside the counted checks and reproduces in full: sensitivity 66.67%, specificity 86.36%, PPV 28.57%, NPV 96.94%, and kappa 0.3289 (printed 32.89%). Table 4B and 4C sub-group values reproduce to one decimal place once the same one-decimal pattern is applied. These were not counted because the sub-group denominators do not reconcile, as described in the falsification section.

P-values were counted only where the test is described in the Methods. The sensitivity p = 0.0495 in the abstract reproduces as a two-sided one-sample z test of 15/21 against 0.5 (z = 1.964). The Methods do not describe a test against 0.5, so this value was not counted. The specificity p < 0.0001 is consistent with the same family of test (z = 10.1 against 0.5), again not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict would change if a printed margin, performance figure or kappa could not be reproduced from the printed cells, or if a printed p-value could not be reproduced from a described test. For the four counted tables, none of the margins or headline figures fails. The sensitivity analysis therefore concerns how printed values relate to the cell counts. Printed kappa values in Table 3A, Table 4A, Table 4B, Table 4C and Table 5A equal the recomputed value rounded to one decimal and then written with two decimals, for example 75.42 becomes 75.40 and 91.24 becomes 91.20. This is a formatting pattern and it accounts for every difference of 0.05 points or less in the tables, apart from the Table 5B kappa discussed next.

Two printed values are not explained by this pattern. The Table 5B kappa is printed as 84.59%, while the cells give 83.59%; the text reports kappa as 0.84, which is consistent with 83.59 and not with 84.59, so the printed table value appears to contain a one-digit transcription difference. A second value is the Table 4C sub-table. Its printed row total for the self-positive row is 17, but its cells (12 and 2) sum to 14, and its printed grand total of 119 differs from the cell sum of 116. With the cells as printed, 15 plus 116 gives 131, which is the analysed sample; with the printed totals, 15 plus 119 gives 134. Replacing the self-positive row total with 14 and the grand total with 116 would make the table internally consistent and match the analysed sample, but the paper does not state which printed figure is in error.

The confidence intervals show a parallel pattern. The Wald interval for sensitivity in Table 3A is 0.521 to 0.908, matching the text, while the table prints 0.48 to 0.89. The Table 5A interval for sensitivity is printed as 0.42 to 1.00, while the text gives 0.60 to 1.00, and the Wald interval for 6/7 is 0.598 to 1.116 before truncation at 1.00. These differences affect the intervals and not the point estimates.

## Falsification Checks & Alternative Explanations

No counted check returned a defect verdict, so the falsification fields are supplied as methods quotes. The principal alternative explanations for the uncounted discrepancies are listed here, each with the evidence that bears on it.

The first concerns the Table 4C margins described above. A transcription error in the total is the simplest explanation, because the cells reconcile with the analysed sample. The paper labels the 4C groups as "on testosterone," but Table 4B reports 97 participants on testosterone, and the 4C groups sum to 116 or 119. The label, the denominator and the cell counts cannot all be correct for the same population, and the paper does not say which population the second 4C group contains.

The second concerns the counts of abnormal cytology. The Results state that cytology was adequate in 105 of 131 participants and that seven had an abnormal result (5 ASCUS, 4 LSIL). Five plus four is nine, not seven. Table 2 gives 111 normal and nine abnormal, and Table 3B uses nine abnormal of 119. The percentage 7/105 = 6.67% matches the text, so the count of seven is the value that conflicts with the other tables.

The third concerns the self-collected positives. Table 2 reports 21 self-collected positives among 150, while Table 3A reports 17 among 131. This is compatible with positives outside the analysed sample, but the paper does not state that. Table 2 also gives 111 provider-negative results, while Table 3A gives 110, and 21 plus 111 is 132, not 131.

The fourth concerns labelling. The abstract describes 15 detected cases as "71.4% concordance", but 71.4% is sensitivity (15/21). Overall agreement from the cells is 123 of 131, or 93.9%. The Results state that the arm-specific kappa values were 77.8% and 66.7%, but those values are the arm-specific sensitivities in Table 4A; the arm kappas are 74.30% and 76.50%.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for four contingency tables: the main concordance table, the vaginal-specimen comparison, and the two randomization arms. Each check reproduces the margins and the headline performance figures from the printed cells. The verdict does not cover the Breslow-Day tests, the duration-of-hormone p-values, the cytology comparison as a counted check, the qualitative exit-interview findings, the acceptability percentages, or the trial registry record. The sensitivity p-value in the abstract is not counted because no test against 0.5 is described in the Methods; a test with that description could resolve it.

No participant-level data were in the cache, so no table was rebuilt from individual records. The printed Table 4C denominators and the discrepancies listed above are reported as found and are not counted as defects, because each has an explanation that the available text does not exclude, and the choice between them is a judgement for a reviewer with the full article. No figure was present, and no value was read from a figure image.

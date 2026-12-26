# Audit Report: Robotic versus laparoscopic ventral hernia repair: multicenter, blinded randomized controlled trial.

- Work ID: `clin-pmc7359869`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.m2457`
- PMCID: `PMC7359869`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7359869` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7359869&retmode=xml` (SHA-256: `59cf7b0e63208eda8b7fdff4093b93138d1a31ddd923b49d7d3c57387b45aa82`)
- `ctgov_nct03490266` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03490266` (SHA-256: `d4acf1aa329e49e0a1b09fba80c963f198e3f76e65b74260b86864cb8717c55f`)

The target is a 2020 multicentre, blinded randomized controlled trial comparing robotic ventral hernia repair (RVHR) with laparoscopic ventral hernia repair (LVHR) in Houston, Texas. The Methods describe 124 adults randomized 1:1 by surgeon-stratified blocks, with 65 patients assigned to RVHR and 59 to LVHR. The primary outcome was days in hospital up to 90 days after surgery. Table 2 analyses 65 RVHR and 58 LVHR patients. The JATS full text and the cached ClinicalTrials.gov record for NCT03490266 are the canonical anchors. The supplementary tables (A to G) were not retrieved, so no supplementary value was checked. No figure image was used as a source of values. Every number in this report is printed in Tables 1 to 3 or in the text, or was computed by the auditor from those printed values.

## Audited Claims & Verbatim Quotes

Table 1 prints "Female sex | 85 (69) | 48 (74) | 37 (63)" and "ASA class: 1-2 | 84 (68) | 42 (65) | 42 (71)". Table 2 prints the days-in-hospital categories "0 days | 50 (77) | 49 (84)", "1 day | 9 (14) | 4 (7)", "2 days | 4 (6) | 1 (2)" and ">3 days | 2 (3) | 4 (7)", with arm headers "RVHR (n=65)" and "LVHR (n=58)". Table 3 prints the patient-reported category rows "Worsened: 22 (34) | 12 (20) | 1.69 * (0.92 to 3.10) | 0.22", "Improved: 30 (47) | 34 (58)" and "No change | 12 (19) | 13 (22)", under the header "RVHR (n=64) | LVHR (n=59)".

The Results state: "At one month after surgery, 123 (99%) patients were evaluated in the clinic. One patient who underwent LVHR could not be seen or contacted by phone or mail and was therefore excluded from the analysis." The primary claim is stated as "No evidence was seen of a difference in days in hospital between the two groups (median 0 v 0 days; relative rate 0.90, 95% confidence interval 0.37 to 2.19; P=0.82)." The abstract also states "Ninety day follow-up was completed in 123 (99%) patients."

## Deterministic Forensic Verification

The auditor ran 6 kernel checks, all contingency checks on printed counts. Five pass. Chk-1 reproduces the Table 1 female-sex percentages (48 of 65 = 73.8%, printed 74; 37 of 59 = 62.7%, printed 63; 85 of 124 = 68.5%, printed 69). Chk-2 reproduces the Table 1 ASA-class percentages on the arm sizes 65 and 59 and the totals on 124. Chk-3 reproduces the Table 3 P value of 0.22 for the three-category block with a Pearson chi-square (p = 0.2195). Chk-4 shows that the Table 3 category counts sum to the header sizes 64 (RVHR) and 59 (LVHR). Chk-6 reproduces the Table 2 days-in-hospital category percentages on 65 and 58, and the column sums equal 65 and 58.

One check failed and is sealed as a FINDING_CONFIRMED with tier 2 table arithmetic and no headline impact (chk-5). The Table 3 category counts for laparoscopic repair (LVHR) are 12, 34 and 13, which sum to 59. Fifty-nine LVHR patients were randomized, and the Results state that one of them could not be seen or contacted at one month and was excluded, which is why Table 2 prints 58. The Results text places the Table 3 scores at one-month follow-up, and the Methods say patients completed the survey at each evaluation, so at most 58 LVHR patients could have a one-month score. The contingency margin check returns a margin impossibility on the total of 58. The robotic arm (RVHR) has 64 in Table 3 and 65 in Table 2. That gap is not part of the finding, because one missing questionnaire would explain it.

The following rows were examined and not sealed. The reason is given for each.

- Table 2 P value 0.28 for the days-in-hospital categories. The test is not named. The exact Freeman-Halton test gives 0.2798 (rounds to 0.28), but the Pearson form gives 0.2599 (0.26) and the likelihood-ratio form gives 0.2415 (0.24). The contingency kernel does not compute the exact form for a 4 by 2 table, so the row was not sealed.
- Table 2 P values of 0.40 (seroma), 1.00 (surgical site infection), 1.00 (hematoma) and 1.00 (reoperation), in rows with no printed relative rate. The Methods name logistic modified Poisson regression for binary outcomes, which needs an adjusted estimate that is not printed for these rows. Standard forms give other values: seroma Pearson 0.36, Yates 0.50, likelihood-ratio 0.36 and Fisher 0.47; surgical site infection Pearson 0.29, Yates 0.95, likelihood-ratio 0.22 and Fisher 0.47; hematoma Pearson 0.13, Yates 0.43, likelihood-ratio 0.08 and Fisher 0.22. The printed 1.00 values are not reproduced by these forms, but the named model cannot be applied from printed data, so the rows are listed and not sealed.
- Major worsening, relative rate 2.07 (0.98 to 4.41), P = 0.058; major improvement, relative rate 1.20 (0.83 to 1.74), P = 0.33. Both reproduce from the printed arm counts of 64 and 59 with the log-scale Wald method (P 0.0579 and 0.334). They use the same denominators as chk-4 and chk-5, so they are consistent with the Table 3 counts, but no kernel mode tests a ratio, its interval and its P value against arm counts.
- Table 2 adjusted relative rates for readmission (0.27, P 0.25), emergency visits (1.28, P 0.66), wound complications (1.02, P 0.95), Clavien-Dindo (1.10, P 0.80) and conversion (0.76, P 0.84). Each printed P value lies within the rounding bounds implied by its printed relative rate and interval on the log scale. The adjusted estimates are not recomputable.
- Cost ratio 1.21 (1.07 to 1.38), P = 0.004. The printed P value is consistent with the interval (bounds 0.0026 to 0.0055). The crude ratio of means is 1.22; the printed value is covariate-adjusted, so it was not checked as a crude ratio.
- Primary outcome, median days in hospital (P = 0.82, relative rate 0.90). The printed P value matches the printed relative rate and interval (0.816), but the estimate comes from an adjusted negative binomial model whose covariates are not printed. Not sealed.
- Sample-size statements. The Methods give at least 120 patients without the dispersion or formula. The Discussion gives 1720 patients for an enterotomy comparison; a normal-approximation calculation for 2% against 0.5% gives 1,712 without continuity correction. The stated assumptions do not fix the method, so neither figure is deterministic.
- Table 3 medians, interquartile ranges and difference-in-median intervals, and the pain ANCOVA (0.42, -0.58 to 1.42, P 0.40). The median estimator is not stated. The pain P value lies within rounding bounds of about 0.40 to 0.42 under a normal approximation, and the AW-QOL ANCOVA P of 0.06 is consistent with -9.15 (-18.57 to 0.26) (0.057).
- Operating room time, 141 versus 77 minutes. The unadjusted difference is 64 minutes; the printed adjusted mean difference is 62.89 (45.75 to 80.01), whose midpoint is 62.88.
- Surgeon case distribution (52, 50 and 22, with arm splits 29/23, 24/26 and 12/10). Totals and percentages reproduce, but this is count-only text and no kernel check was sealed for it.

Rows run: 6 kernel checks. Rows sealed: 6, of which 5 are REPRODUCED_CLEAN and 1 is a FINDING_CONFIRMED discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed discrepancy involves one patient in the LVHR arm. If the Table 3 percentages had been computed on the one-month denominators of 65 and 58, they would read 30/65 = 46.2% (printed 47), 34/58 = 58.6% (printed 58) and 12/58 = 20.7% (printed 20). The printed percentages reproduce instead on 64 and 59, and the two relative rates in the text also reproduce only on 64 and 59. The discrepancy therefore sits in the denominator used for the patient-reported analysis, not in the arithmetic of the categories.

The size of the gap is one count in each arm, in opposite directions, so the arm totals of Table 3 sum to 123, the same as the one-month total printed in the text. One patient counted in the wrong arm would therefore explain both gaps, but the paper does not say so. Another reading is that one RVHR questionnaire is missing and the LVHR count is one too high.

For the day categories, the printed P value of 0.28 would require the exact test; with the Pearson form the value would be 0.26. The effect on the primary outcome is not testable from the printed counts, because the adjusted model is not printed.

## Falsification Checks & Alternative Explanations

For chk-5, a missing questionnaire can lower a count but cannot raise it, so it can explain 64 RVHR patients but not 59 LVHR patients. Including the lost patient, for example by carrying a baseline score forward, would give 59. The Results say that patient was excluded from the analysis, and no imputation is described, so this alternative is not supported by the paper.

For chk-3, the paper does not name the test for the category block. Yates and likelihood-ratio forms also give 0.22 (0.2195 and 0.2152), so the value is robust to the choice among standard forms. The Wald P for the worsened row alone, from its relative rate of 1.69 (0.92 to 3.10), is about 0.09, so the printed 0.22 is the category test and not that relative-rate test.

For chk-6, the printed P value of 0.28 is reproduced only by the exact Freeman-Halton form. The rows with no printed relative rate cannot be tested under the named model. These alternatives are recorded above and are not cleared.

The Methods state that the randomization variable and surgeon were covariates in all models. The adjusted relative rates and costs cannot be checked without those models, so the adjusted results are neither confirmed nor refuted by this audit.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the Results, Methods and Discussion text of the JATS full text. It does not cover the supplementary tables, the patient-level data, the covariate models or the adjusted estimates. The ClinicalTrials.gov record was cached, but no registry comparison was run for this audit, so no statement is made about registered outcomes or timing.

The abstract states that 90-day follow-up was completed in 123 (99%) patients, while the Results state that 123 (99%) were evaluated at the one-month clinic visit. The text does not reconcile these time points. This is recorded here as an unsealed count-and-timing statement.

The sealed finding is a count discrepancy of one LVHR patient in a secondary, patient-reported table. It is classed as tier 2 table arithmetic and does not affect the primary outcome of days in hospital, which the audit could not recompute from printed values. The unsealed rows are listed above with their reasons and are not counted as clean. The verdict is FINDING_CONFIRMED, with headline impact not affecting the primary result.

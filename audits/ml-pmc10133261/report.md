# Audit Report: AI-assisted prediction of differential response to antidepressant classes using electronic health records.

- Work ID: `ml-pmc10133261`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-023-00817-8`
- PMCID: `PMC10133261`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10133261` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10133261&retmode=xml` (SHA-256: `08c9765056e9a7d2a1ecc63daa4664d54958338234d4b4fffce74b4d862641ee`)

The target study is an electronic health record cohort of adults who began an antidepressant, grouped by the class of the first antidepressant prescribed (bupropion, mirtazapine, SNRI, SSRI). The article was received 2022-10-17, accepted 2023-04-04 and published 2023-04-26. The JATS full text prints two tables (Table 1, patient characteristics; Table 2, model performance metrics) and four figures. Two supplementary files are listed in the cached manifest but were not retrieved for this audit. The methods text states the cohort size in the sentence quoted below, and that sentence agrees with the Table 1 total.

## Audited Claims & Verbatim Quotes

The cohort size stated in the Results text, quoted from the JATS full text: "After applying our exclusion criteria, a total of 17,556 patients were included in the analysis".

The Table 1 total row, quoted from the table: "Total N 17556 1765 874 1635 13282". The four class counts in that row are 1765 (bupropion), 874 (mirtazapine), 1635 (SNRI) and 13282 (SSRI).

The gender, race, marital-status and primary-language blocks of Table 1 were audited for count-sum reconciliation against the overall column. Their overall-column rows are quoted from the table, for example "Male 5974 (34.03) 689 (39.04) 405 (46.34) 491 (30.03) 4389 (33.04) Female 11582 (65.97)".

Table 2 reports AUROC, AUPRC, accuracy, F1, NPV, PPV, sensitivity, specificity and threshold for 16 model configurations. The audited claim is only the internal arithmetic of the printed metrics, not the predictive validity of any model.

## Deterministic Forensic Verification

Five substantive count-sum checks were sealed with the supplement_conservation kernel (mode denominator_conservation). Each check takes the printed overall-column subgroup counts and the stated total of 17,556. The class split sums to 17,556 (1765 + 874 + 1635 + 13282). The gender split sums to 17,556 (5974 + 11582). The race split sums to 17,556 (1185 + 374 + 13197 + 1558 + 781 + 461). The marital-status split sums to 17,556 (6038 + 7519 + 108 + 2070 + 333 + 1488). The primary-language split sums to 17,556 (15265 + 1914 + 377). All five checks returned REPRODUCED_CLEAN.

Sibling columns were run with the same arithmetic. For each of the four variables, the Bupropion, Mirtazapine, SNRI and SSRI columns were summed and compared with their printed column totals (1765, 874, 1635 and 13282). All 16 of these sums reconcile. No sibling split failed, so no failure needed to be listed.

Printed percentages were run through the contingency kernel at two decimals. These were 85 cells across 17 category rows and five columns, plus the four printed class percentages (10.05, 4.98, 9.31, 75.66). All 89 cells reproduce. The closest cell is the SSRI class percentage. The exact value is 13282/17556 = 75.655047 percent, which rounds to the printed 75.66 only because it lies just above the 75.655 boundary.

Table 2 was checked by hand arithmetic and not sealed. Because the table prints no confusion-matrix counts, the classification_metric_algebra kernel cannot run its exact-count mode. For each of the 16 rows, the F1 score was recomputed as 2PR/(P+R) from the printed PPV (precision) and sensitivity (recall). Each recomputed value falls inside the rounding box of the printed F1 (printed values at two decimals, each with a plus or minus 0.005 half-unit). The largest raw gap is 0.0063 (random forest, treatment-response score yes, imputation no). Prevalence was also implied for each row: from PPV, sensitivity and specificity it ranges from 0.490 to 0.506, and from NPV, sensitivity and specificity from 0.496 to 0.509. The paper does not print a prevalence, so no accuracy-prevalence check was sealed.

Rows run: 5 sealed substantive checks, 20 sibling column sums, 89 percentage cells, and 16 Table 2 rows computed. No values were read from figure images. Printed values are the table cells and quoted sentences. Derived values are the sums, percentages, implied prevalences and F1 recomputations above.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No discrepancy is asserted, so there is no counterfactual value to report. The sensitivity analysis is limited to rounding. Each subgroup count in the sealed checks is an integer, so one miscounted patient moves a printed percentage by about 0.0057 points (100/17556), slightly more than the 0.005 two-decimal half-unit, so a single miscount could change the rounding of a cell that sits near a boundary. The F1 box test allows about 0.010 combined error from the two rounded inputs and the rounded output, and the largest observed gap of 0.0063 lies inside that box. The accuracy figure would move with prevalence, which the paper does not print, so no accuracy counterfactual is given.

## Falsification Checks & Alternative Explanations

The class and demographic percentages were tested against the overall total of 17,556. No alternative denominator was needed because every cell reproduces under that denominator. The "Unknown" category in race, marital status and language is printed as its own row, so the partitions are complete without any assumed exclusion.

The comorbidity block of Table 1 lists multi-select conditions, so its rows are not a partition and were not used for conservation checks. The Mean(SD) rows have no counts and were not testable by these kernels.

For Table 2, the rounding box test assumes the printed two-decimal values are rounded, not truncated. The accuracy test at prevalence 0.5 was not sealed because the balance of the test set is not stated. No benign explanation was needed for any sealed check, because none failed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the arithmetic of the printed Table 1 counts and percentages and the internal consistency of the printed Table 2 metrics within rounding. It does not evaluate the machine-learning method, the training or test split, the leakage risk, the AUROC or AUPRC values (which cannot be recomputed without patient-level data), the four figures, or the two supplementary files, which were listed but not retrieved. The GitHub repositories named in the data-availability statement were not inspected. Reference-level citation checks returned HTTP 429 (rate limit) and were not completed. The verdict is limited to the arithmetic described above.

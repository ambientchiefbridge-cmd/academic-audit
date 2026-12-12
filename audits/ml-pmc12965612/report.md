# Audit Report: Social determinants of healthy aging: An investigation using the all of us cohort.

- Work ID: `ml-pmc12965612`
- Track: `machine-learning`
- DOI: `10.1371/journal.pone.0342292`
- PMCID: `PMC12965612`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12965612` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12965612&retmode=xml` (SHA-256: `2fe2902c48d4eb37b98fcdaa33d5a21a88a89e441fd6fd682cd22fd2f14c1e5d`)

The paper is a retrospective cohort study of social determinants of health (SDOH) and healthy aging, built on the All of Us research cohort. Its primary cohort defines healthy aging as age 75 or older with a modified Charlson comorbidity index of zero. Its secondary cohort uses age above 85 for the same definition. Table 1 reports demographic and social characteristics for the overall population and for the healthy-aging and non-healthy-aging groups in each cohort. Table 2 reports fairness metrics for the XGBoost model.

This bundle uses the JATS full text as its only canonical source. The precheck detected one GitHub repository reference, which was not used for any check here. Every value below is labelled as printed, derived, or unavailable. Printed values are copied from the JATS tables or text. Derived values were computed in this audit from printed values, and each derived value names its inputs. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Claim 1 (Results text, primary cohort denominator). The text states that the primary cohort includes 99,936 participants, of whom 44,109 (44%) are classified as healthy aging. The same denominators appear as the column headers of Table 1, with 55,827 non-healthy aging. The source locator for this sentence is recorded in the falsification fields of chk-1 and chk-2.

Claim 2 (Table 1, primary cohort sex rows). The printed rows read Male 41,977 (42.0%) overall, 20,493 (46.5%) healthy aging and 21,484 (38.5%) non-healthy aging; Female 55,294 (55.3%), 22,455 (50.9%) and 32,839 (58.8%); Other 2,665 (2.7%), 1,161 (2.6%) and 1,504 (2.7%). These are the basis of chk-1.

Claim 3 (Table 1, primary cohort race rows). The printed rows read White 67,457 / 33,916 (76.9%) / 33,541 (60.1%); Black or African American 14,612 / 3,597 (8.2%) / 11,015 (19.7%); Asian 1,775 / 941 / 834; Other/Unknown 16,092 / 5,655 / 10,437. These are the basis of chk-2.

Claim 4 (Table 1, secondary cohort race rows). The secondary cohort header prints Overall n = 62,475, healthy aging (85) n = 6,648 and non-healthy aging n = 55,827. The printed race rows read White 38,802 (62.1%) / 5,261 (79.1%) / 33,541; Black or African American 11,437 / 422 / 11,015; Asian 954 / 120 (1.8%) / 834; Other/Unknown 11,282 / 845 (12.7%) / 10,437. These are the basis of chk-3. The verbatim quotes and locators for all three checks are recorded in `proof.json`.

## Deterministic Forensic Verification

All three checks used the contingency kernel in `tools/forensics/stat_consistency.py`, which compares printed cell counts with printed row totals, printed column totals, and printed percentages.

chk-1 (primary cohort sex rows). Input table: rows healthy aging and non-healthy aging, columns male, female and other. Derived row sums: 20,493 + 22,455 + 1,161 = 44,109 and 21,484 + 32,839 + 1,504 = 55,827, matching the printed denominators. Derived column sums: 41,977, 55,294 and 2,665, matching the printed overall column. The four printed healthy and non-healthy percentages reproduce (derived 46.46, 50.91, 38.48 and 58.82 percent). Verdict: REPRODUCED_CLEAN.

chk-2 (primary cohort race rows). Input table: rows healthy aging and non-healthy aging, columns White, Black, Asian and Other/Unknown. Derived row sums are 44,109 and 55,827, and derived column sums are 67,457, 14,612, 1,775 and 16,092, all matching the printed values. The four printed percentages tested reproduce (derived 76.89, 8.15, 60.08 and 19.73 percent). Verdict: REPRODUCED_CLEAN.

chk-3 (secondary cohort race rows). Input table: rows healthy aging (age 85 and over) and non-healthy aging, same four race columns. Derived row sums are 6,648 and 55,827, and derived column sums are 38,802, 11,437, 954 and 11,282, all matching the printed secondary overall column. The printed percentages 79.1, 1.8 and 12.7 (healthy, over 6,648) and 62.1 (overall White, over 62,475) reproduce (derived 79.14, 1.81, 12.71 and 62.11). Verdict: REPRODUCED_CLEAN. The secondary non-healthy race counts equal the primary non-healthy race counts, and 6,648 + 55,827 = 62,475, which indicates the secondary cohort combines the primary non-healthy group with a separate healthy group aged 85 and over.

Printed, derived, and unavailable values. Printed: all counts, percentages and denominators in Table 1 and the Results text. Derived: every sum and percentage quoted above with decimals beyond the printed precision. Unavailable: per-participant data, bootstrap intervals and model outputs. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the printed Table 1 counts through the contingency kernel. Counts are integers, so the margin checks have no rounding sensitivity: each sum either equals its printed total or it does not. Percentages are printed to one decimal; every tested percentage lies inside its rounding band of plus or minus 0.05 points.

The three reconciling checks constrain the denominators. Because the sex and race rows reproduce 44,109, 55,827, 6,648 and 62,475 exactly, the education-row mismatches described below cannot be explained by a different denominator for the cohort columns.

## Falsification Checks & Alternative Explanations

Each check is a direct margin and percentage recomputation from printed counts, and none produced a defect. The Table 1 footnote defines only the asterisk for multiple responses (insurance and substance-use rows). A search of the cached JATS text for the word missing returned no matches, so no missing-data rule is stated.

Three Table 1 inconsistencies were reviewed and not counted as findings, because each is reconciled by a single-cell or row-exchange transcription and no analysis in the paper depends on them:

1. Primary cohort education, healthy aging, Other/Unknown. Printed 1,134 (3.0%). The healthy-aging education counts sum to 43,932, 177 below 44,109, and the Other/Unknown column sums to 3,141 against a printed 3,318 (derived). A count of 1,311 (3,318 minus 2,007) restores both totals and gives 2.97 percent, which matches the printed 3.0 percent; 1,134 gives 2.57 percent.
2. Secondary cohort education, non-healthy column. Printed College 9,948 (17.8%) and High school 38,663 (69.3%). With those cells the College column sums to 15,058 against a printed 43,773 and High school to 39,579 against 10,864 (derived). With the two cells exchanged, 5,110 + 38,663 = 43,773 and 916 + 9,948 = 10,864, and the primary non-healthy column prints 38,663 for College.
3. Secondary cohort sex, non-healthy column. Printed Male 32,839 (58.8%) and Female 21,484 (38.5%). The printed secondary overall Male 24,671 equals 3,187 + 21,484 and Female 36,101 equals 3,262 + 32,839 (derived), so the two non-healthy values are exchanged relative to the overall column and to the primary non-healthy column.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for three Table 1 contingency checks: primary cohort sex, primary cohort race, and secondary cohort race. It covers the arithmetic consistency of those printed counts only. It does not validate the machine learning models, the fairness metrics, the bootstrap intervals or the SHAP analysis, which need per-participant data that the paper does not provide.

Discrepancies seen but not counted in the verdict:

- The three Table 1 cell inconsistencies listed in the previous section.
- The secondary healthy-aging Black or African American cell prints 422 (6.4%); 422 of 6,648 is 6.348 percent (derived), which rounds to 6.3 at one decimal. This percentage was excluded from chk-3.
- The abstract gives 99,935 participants. Table 1 and the Results text give 99,936, and the primary-cohort sums reconcile to 99,936 (derived).
- The Results text describes predictive parity ratios as ranging from 0.86 to 1.06. Table 2 prints parity ratios of 1.09 (primary cohort, gender TPR), 1.10 (secondary cohort, gender TPR), and 1.10 (primary cohort, accuracy, race). The secondary-cohort gender TPR parity of 1.10 is reachable from the printed 0.77 and 0.71 only at the edge of the rounding band (0.775 / 0.705 = 1.0993).
- The Table 2 accuracy entry for the secondary cohort's male group is printed as 0.7 rather than 0.70, a formatting difference with no arithmetic effect.

Readers should treat Table 1's education rows and the secondary-cohort sex row as containing transcription inconsistencies, while the sex and race margins that were checked reconcile exactly.

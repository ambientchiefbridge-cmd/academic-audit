# Audit Report: Senolytics dasatinib and quercetin in idiopathic pulmonary fibrosis: results of a phase I, single-blind, single-center, randomized, placebo-controlled pilot trial on feasibility and tolerability.

- Work ID: `psyc-pmc10006434`
- Track: `psych-behavior`
- DOI: `10.1016/j.ebiom.2023.104481`
- PMCID: `PMC10006434`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10006434` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10006434&retmode=xml` (SHA-256: `ed349c25794cf08cffe6c858685f8ed7c1e2ccc8aafb323153885ff1472234e8`)
- `ctgov_nct02874989` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02874989` (SHA-256: `d2a3ec678da2cd6f3b3d8b6f592ae95d34f1427aac4d40cc5df9cce061c3cdf8`)

The target is a phase I, single-blind, randomized, placebo-controlled pilot of dasatinib plus quercetin (D + Q) in idiopathic pulmonary fibrosis, published in EBioMedicine in February 2023. The Methods state the sample size as n = 6 per arm, with 12 participants randomized in total. The JATS XML was used as the canonical text, and the ClinicalTrials.gov record NCT02874989 was used for registry dates.

The precheck returned four tables, three figures, one trial identifier, three supplement files, and no retraction, Expression of Concern, or PubPeer flag. The registry record shows a first submission on 2016-08-17, before the 2016-12-16 start date, so the retrospective-registration flag did not trigger. The registry's last update (2020-05-12) falls 344 days after the primary completion date (2019-06-03). That interval is recorded here and was not tested as a check.

## Audited Claims & Verbatim Quotes

The following passages were extracted with `desk.py quote` and checked against the cached JATS XML.

- Sample size (Methods): "The sample size of n = 6 per arm (D + Q and placebo arms, 12 participants randomized in total) was selected to assess feasibility".
- Table 1, IPF severity block: "Moderate (50-80%) 6 (100) 4 (67)".
- Table 1, antifibrotic block: "None 3 (50) 1 (17) Nintedanib 2 (33) 3 (50) Pirfenidone 1 (17) 2 (33)".
- Table 1, non-IPF medication block: "≤ 5 0 2 (33) 6-10 3 (50) 2 (33) 11-15 1 (17) 1 (17) ≥ 16 2 (33) 1 (17)".
- Table 1, comorbidity block: "0-3 2 (33) 5 (83) 4-6 3 (50) 1 (17) > 6 1 (17) 0".
- Table 1, ethnicity block: "Non-Hispanic White (n (%)) 5 (83) 3 (50) Hispanic (n (%)) 1 (17) 3 (50)".

Three text statements were also located. The Results state "there were fewer patients on antifibrotic medications in the D + Q arm: 3/6 (50%) vs 5/6 (83%) in the placebo arm." The Results state "feeling unwell (83%, 5/6)" for the D + Q arm. The Results state "Sleep disturbances and anxiety were disproportionately represented in the D + Q arm (4/6 vs 0/6)." The Table 1 header prints "N 6 6". The Methods describe the arm comparison for adverse events as a Fisher exact test, but no p-value for that comparison is printed anywhere in the paper.

## Deterministic Forensic Verification

Five Table 1 categorical blocks were run through the `contingency` kernel. Each block was treated as a partition of its arm, with printed column totals of 6 and 6 for the two arms. For each block the counts were checked against the column totals, and each printed percentage was recomputed as count divided by 6 and compared with the printed value at its printed decimal precision.

Rows run and sealed: 5 blocks were run and 5 were sealed as REPRODUCED_CLEAN. These blocks contain 30 printed counts and 28 printed percentages. Every printed percentage reproduced. The derived values, computed in this audit, are as follows. Count 1 of 6 gives 16.67 and prints as 17. Count 2 of 6 gives 33.33 and prints as 33. Count 3 of 6 gives 50.00 and prints as 50. Count 4 of 6 gives 66.67 and prints as 67. Count 5 of 6 gives 83.33 and prints as 83. Count 6 of 6 gives 100 and prints as 100. The Preserved and Mild IPF cells for D + Q print 0 (0.0), and the derived value is 0.00.

Sibling variables of the same table were run as well. The male sex row (5 (83) in both arms) is a single category with no printed complement, so it is not a partition and was not counted. Active tobacco use (0 and 0) is trivially consistent. The rows for allergic rhinitis, hypertension, colon polyps, and trouble sleeping are single binary rows with no printed complement. Their printed percentages also reproduce at printed precision (for example 4/6 = 66.67 printed as 66.7, and 1/6 = 16.67 printed as 16.7), but they were not counted as conservation checks. No sibling split failed.

Rows near a threshold: no cell misses its rounding band. The closest cells are 16.67 (printed 17), 33.33 (printed 33), and 83.33 (printed 83). Each lies 0.17 points inside its half-unit band of 0.5. The trouble-sleeping cells, 66.67 (printed 66.7) and 16.67 (printed 16.7), lie 0.03 points from the printed value against a half-unit band of 0.05.

Not sealed, reported as a discrepancy: the 6-minute walk distance mean of 420.9 m (n = 6, placebo baseline, printed in both Table 1 and Table 3). If the walk distances are whole meters, six integers can only give means of 2525/6 = 420.83 (printed 420.8) or 2526/6 = 421.00, so 420.9 is not reachable. The paper does not state the recording resolution of the 6-minute walk distance. The GRIM arithmetic-impossibility verdict requires a verified integer scale and a quoted items statement, neither of which the paper supplies. The mean for the D + Q arm, 398.8 m, is reachable (2393/6 = 398.83).

Not counted, reported for transparency: the between-group confidence intervals in Tables 3 and 4 were recomputed from the printed means and SDs using Welch's t-test. For the FEV1 (% predicted) row, the centre is 1.2 minus 2.2 = -1.0, the Welch standard error is 2.51, and the Welch degrees of freedom are 8.06. The derived interval is [-6.77, 4.77], against the printed [-6.7, 4.7], which is within input rounding. For the 6-minute walk distance row, the derived interval is [-0.96, 46.96], against the printed [-1, 46.9]. These intervals were not counted because no t statistic or p-value is printed, so they test only interval containment.

Not counted: the Table 2 severity splits of non-serious adverse events reproduce (21 + 19 + 25 = 65 and 8 + 10 + 4 = 22). These are event counts rather than Table 1 denominator reconciliations, so they were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed percentage in Table 1 is a count divided by an arm total of 6. One participant therefore equals 16.67 percentage points. With half-unit rounding at integer precision, a printed 17 requires a count of 1 (band 16.5 to 17.5), and a printed 33 requires a count of 2 (band 32.5 to 33.5). The printed percentages therefore pin each count uniquely. No single-count change reproduces the other printed values while keeping the arm total at 6.

Alternative denominators were tested. Denominators of 5 and 7 give 1/5 = 20.0 and 1/7 = 14.3, and 2/5 = 40.0 and 2/7 = 28.6. Neither reproduces the printed 17 or 33. The denominator of 6 is the only one of these that reproduces the printed values. The text reports 12/12 retention and 12/12 assessment completion, which is consistent with the arm size of 6.

For the 6-minute walk distance mean of 420.9 m, the required integer sum would be 2525.4, which is not an integer. The nearest reachable means are 420.8 (sum 2525) and 421.0 (sum 2526). If the paper recorded the distance to a fraction of a meter, the constraint would not apply. The value printed for the D + Q arm is reachable under the integer assumption.

Printed versus derived values: all counts and percentages in the five checked blocks are printed values. All percentages, sums, and the Welch intervals reported above are derived values computed in this audit. No value was read off a figure image. The three figures were not used as a numeric source.

## Falsification Checks & Alternative Explanations

Each block was tested against the following alternatives.

1. Different denominator. Denominators of 5 and 7 were tested and fail to reproduce the printed percentages. The arm size of 6 is also stated in the Table 1 header and in the Methods.
2. Non-exclusive categories. The paper does not state whether the medication, comorbidity, or ethnicity categories are mutually exclusive. The printed counts in each block sum exactly to 6 in each arm, so none exceeds the arm total. Under a multi-select reading the sums would be expected to exceed 6 for at least some blocks; none did. The partition reading is consistent with the printed data, but the paper does not confirm it.
3. Whole-row duplication. The D + Q and placebo tuples in the five blocks differ from one another. No whole row was duplicated, so no cloned-tuple concern arises.
4. Text against table. The antifibrotic sentence (3/6 versus 5/6) reproduces from the antifibrotic block, where the placebo arm has 1 participant with no antifibrotic. The Results sentence "feeling unwell (83%, 5/6)" reproduces the printed Table 2 count of 5 unwell events in the D + Q arm, but Table 2 counts events, not patients. The sentence "Sleep disturbances and anxiety were disproportionately represented in the D + Q arm (4/6 vs 0/6)" does not match Table 2 for anxiety alone: Table 2 prints 3 anxiety events and 4 sleep-disturbance events in the D + Q arm, and 0 of each in the placebo arm. The 4/6 figure matches sleep disturbance alone. This is recorded as a text-versus-table discrepancy and was not counted.
5. Test-statistic checks. The paper describes Fisher exact tests for adverse events and t-based intervals for the change scores, but prints no p-values. No p-value was available to recompute.

Items that were not counted are listed in the deterministic section above: the 6-minute walk integer-scale question, the Table 3 and Table 4 intervals, and the Table 2 event sums.

## Limitations & Scope of Verdict

The verdict covers five categorical blocks of Table 1 and nothing else. It does not assess whether the drug combination is efficacious, and it does not assess the primary feasibility and tolerability outcome. The change-score tables (Tables 3 and 4) were examined but contributed no counted checks, because they print neither t statistics nor p-values.

The three supplement files listed by the precheck were not analyzed, and the three figures were not used for numeric checks. The registry record was used only for the registration dates recorded above.

The 6-minute walk distance observation depends on how the distance was recorded, and the paper does not state that. The verdict therefore leaves that item unresolved. REPRODUCED_CLEAN here means that the five Table 1 blocks reproduce at printed precision. It is not a finding about the trial's conclusions, and it does not establish that the text and tables agree on every adverse-event statement. The anxiety-count difference described above remains an open reading question for the reader.

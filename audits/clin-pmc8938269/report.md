# Audit Report: Tirzepatide cardiovascular event risk assessment: a pre-specified meta-analysis.

- Work ID: `clin-pmc8938269`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-022-01707-4`
- PMCID: `PMC8938269`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The paper reports a pre-specified pooled cardiovascular meta-analysis of seven randomized trials from the tirzepatide type 2 diabetes program: one phase 2 trial, five international phase 3 trials and one regional phase 3 trial in Japan. It pools 4,887 tirzepatide participants and 2,328 comparator participants, 7,215 in total. Hazard ratios come from a stratified Cox model with trial-level cardiovascular risk as the stratum. The primary outcome is MACE-4, a time-to-first-event composite.

Source anchors used in this bundle:

- `pmc_pmc8938269` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8938269&retmode=xml` (SHA-256: `100c95f1febf68e44ad9ea47a04f4f6c49b4ebe10f9823862e5ce90c6667380a`)
- `ctgov_nct03131687` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03131687` (SHA-256: `b61a72dd54280eeb734d9d2661743514d51e37398b033ca86f65b1152202ef14`)
- `ctgov_nct03730662` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03730662` (SHA-256: `61b1dd814d1631acbd7089597c693c67ff21da6cb09bebaba716f8374555e5a3`)
- `ctgov_nct03861052` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03861052` (SHA-256: `e8d3182c91c30eb4ba0f8aeb0c650616e5ba75dc5c23419b31136fa17eaf2db4`)
- `ctgov_nct03882970` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03882970` (SHA-256: `f1df2282b5a78229c151281227592a77b0d5ff49acca4a334603f530b16ec535`)
- `ctgov_nct03954834` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03954834` (SHA-256: `8ac2dab4a2be2a7bedd3a9ac634f909aa1c4c06f37be75d057c94c7f15be976a`)
- `ctgov_nct03987919` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03987919` (SHA-256: `4e8e2047295fe70056159176a7aaf0a9923a26f6b89f4f6f44be2f79f9b59d29`)
- `ctgov_nct04039503` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04039503` (SHA-256: `f774ac6643276cd854f1383dcfc7dd0d4d3e0725456e4cb13b77f16b65f57500`)
- `ctgov_nct04255433` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04255433` (SHA-256: `93b5a801f009d7b7dd2a522a756365e8613d0f5ec11e41c5012760229d0085e7`)

The full text came from the PMC JATS XML. Registry records for the eight trials were not compared in this bundle. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in the baseline table, the text statements that repeat table values, and the hazard ratios and p-values in the results text. The table header prints "Total N = 7,215" next to the arm headers "All tirzepatide N = 4,887" and "All comparator N = 2,328". The table footnote states: "Percentage is based on the number of participants with non-missing measurement at baseline." The same footnote continues: "Data are strata size adjusted estimate." The methods text says that "adjusted estimates of means, standard deviations, event rates and percentages were obtained by weighting with inverse probability of randomization for treatment within stratum."

Total-column quotes used by the sealed checks include "4,917 (68.1)", "2,298 (31.9)", "3,059 (42.4)", "3,303 (45.8)", "853 (11.8)", "1,587 (22.0)", "5,628 (78.0)", "3,125 (43.3)", "2,172 (30.1)", "1238 (17.2)", "4,652 (64.5)", "2,562 (35.5)", "596 (8.3)", "6,617 (91.7)" and "381 (5.3)". The results text gives the MACE-4 hazard ratio as 0.80 with a 95 percent interval, and the abstract repeats it. Two subgroup statements give "P = 0.089" for HR 0.73 and "P = 0.123" for HR 0.74.

## Deterministic Forensic Verification

Printed percentages were recomputed as count divided by denominator, rounded half-up to the printed decimals. Each cell was tested against the printed denominator for its column.

Rows run: 21 printed rows, each with a total-column cell and two arm cells, giving 21 total-column cells and 42 arm cells. Sealed: nine contingency checks covering 15 total-column cells. All nine are REPRODUCED_CLEAN. Hand-verified and not sealed: the five race cells, which reproduce on their own block sum of 7,209. Not sealed and inconclusive: the total-column microalbuminuria cell (24.0). Arm columns: 1 of 42 cells reproduces at one decimal against the arm N, and 41 do not. The 41 arm cells are listed as unsealed, because the table note states that these figures are strata-size adjusted and the weights are not printed.

Sealed checks (printed value, computed value from printed count and N = 7,215):

- Age under 65 years, 4,917 (68.1): 4,917 / 7,215 = 68.1497 percent, rounds to 68.1. Age 65 years and over, 2,298 (31.9): 31.8503 percent, rounds to 31.9. The two counts sum to 7,215.
- Female sex, 3,125 (43.3): 43.3125 percent, rounds to 43.3.
- Ethnicity, 3,059 (42.4), 3,303 (45.8) and 853 (11.8): 42.3978, 45.7796 and 11.8226 percent. The three counts sum to 7,215.
- Country, 1,587 (22.0) and 5,628 (78.0): 21.9958 and 78.0042 percent. The two counts sum to 7,215.
- Smoking history, 2,172 (30.1): 30.1040 percent.
- Current smoking, 1,238 (17.2): 17.1587 percent, rounds to 17.2.
- HbA1c, 4,652 (64.5) and 2,562 (35.5): 64.4768 and 35.5094 percent. The two counts sum to 7,214, so the block is not a partition.
- eGFR, 596 (8.3) and 6,617 (91.7): 8.2606 and 91.7117 percent. The two counts sum to 7,213.
- Macroalbuminuria, 381 (5.3): 5.2807 percent.

Substantive checks: nine, all passing. Three of them (age, ethnicity, country) are exact partitions of N = 7,215.

Race block, hand-computed: the five counts (520, 1,065, 254, 80 and 5,290) sum to 7,209. On 7,209 the percentages are 7.21, 14.77, 3.52, 1.11 and 73.38, which round to the printed 7.2, 14.8, 3.5, 1.1 and 73.4. On 7,215 the White cell would be 73.32, which misses the printed 73.4 by 0.08, beyond the 0.05 half-unit. The six missing items are not printed as a count, so the block is listed as explained rather than sealed.

Microalbuminuria, total column: 1,716 / 7,215 = 23.7838 percent, against the printed 24.0. A denominator from 7,136 to 7,164 reproduces 24.0. The footnote says percentages use non-missing measurements, so this cell is inconclusive.

Arm columns: the two arm denominators are 4,887 and 2,328. Every arm cell except the tirzepatide "Black or African American" cell (3.8 printed, 3.7856 computed) differs from its raw ratio by more than the half-unit. The largest difference is 3.4 percentage points in the comparator age categories (67.7 printed against 64.2612 computed for under 65 years). Even the largest possible comparator denominator, 2,328, gives 24.06 percent for the comparator microalbuminuria count of 560, while the table prints 23.4, so no raw proportion of the printed counts reproduces that cell.

Text statements, computed by hand:

- The abstract and results give the same MACE-4 hazard ratio (0.80, 95 percent interval 0.57 to 1.11), the same cardiovascular death ratio (0.90) and the same all-cause death ratio (0.80). These match.
- The abstract gives 109 plus 33 MACE-4 participants, which sums to the printed 142. This matches.
- Participant counts for components are 47, 60, 30 and 14, which sum to 151 against 142. Not sealed, as explained above.
- The P values 0.089 and 0.123 were checked as Wald tests on the log hazard ratio. The central values are 0.0876 and 0.1157. Rounding the hazard ratios and interval endpoints to their printed precision gives ranges of 0.0748 to 0.1014 and 0.1010 to 0.1313, which contain both printed values. These were not sealed.
- The hypertension, dyslipidemia and prior cardiovascular disease counts (4,627, 4,237 and 2,187) with their printed percentages share one denominator between 6,258 and 6,263. That denominator is not printed.

Text statements: the abstract and results agreements above match. The hypertension, p-value and component statements are inconclusive for the reasons given, and each is listed in examination_inventory.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The sealed checks use the total-column counts over the printed total N = 7,215. For a one-decimal percentage, the half-unit tolerance is 0.05, so a cell is flagged only when the computed value lies more than 0.05 from the printed value. Under this rule the nine sealed checks pass with the smallest margin at the age cells (computed 68.1497 and 31.8503, printed 68.1 and 31.9, margin 0.0497 and 0.0497).

The two total-column cells that do not pass on 7,215 are explained as follows. The race cell (73.4) reproduces on the block sum 7,209, which would give 73.38. The microalbuminuria cell (24.0) reproduces on any denominator between 7,136 and 7,164. Neither explanation is printed, so neither is a sealed finding.

For the arm columns, each cell was tested only against its arm N, because the table prints no arm-level denominator for the non-missing measurements. The arm figures may reflect the stratum weighting that the methods describe, but the weights are not printed, so the arm cells are not verified. Under the same half-unit rule, 41 of 42 arm cells differ from their raw ratio by more than 0.05.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, non-missing denominators. The footnote states that percentages use participants with non-missing measurements. This explains why the microalbuminuria total cell and the block shortfalls cannot be tested against 7,215, but no denominator for those measurements is printed, so these cells are not sealed.

Alternative explanation 2, inverse-probability weighting. The footnote and methods state that arm-level means, percentages and event rates were weighted. This explains the arm-column mismatch as a stated method, but the weights are not printed. The total column reproduces raw counts, so this bundle treats it as unweighted. The paper does not state this explicitly, and it is an inference from the reproduction.

Alternative explanation 3, rounding. Differences within the half-unit tolerance were not counted. The only total-column cell near the boundary is the age pair, whose computed values differ from the printed values by 0.0497, inside tolerance.

Alternative explanation 4, unanswered items. The race block sums to 7,209, the HbA1c block to 7,214 and the eGFR block to 7,213. These gaps are consistent with unanswered items, but the paper prints no missing count for them, so they are listed as inconclusive.

Alternative explanation 5, multiple components per participant. The component counts sum to 151 against 142 participants. This is consistent with participants contributing to more than one component, which the text does not address.

No alternative explanation was found for the three statements that match: the MACE-4 hazard ratio in the abstract and results, the 109 plus 33 participant split, and the total N of 7,215.

## Limitations & Scope of Verdict

The verdict covers nine total-column contingency checks on Table 1 and the text statements listed in examination_inventory. It does not cover the 41 arm cells that failed to reproduce, the race cell beyond its hand-computed block sum, the figures, or the supplementary tables. Figure images were not read, so no counts or p-values were taken from them. Supplementary material was not retrieved. Registry records were not compared. The verdict does not assess the trial design, the choice of comparator, or the paper's conclusions.

# Audit Report: nutr-pmc13390837

Verdict: FINDING_CONFIRMED (`BOUNDED_DISTRIBUTION_INFEASIBLE`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`)

## Target Work & Canonical Source Anchors

This audit evaluates Ziller et al. (2026), "Protein intake and injury outcomes among fallers in the Women's Health Initiative's Objective Physical Activity and Cardiovascular Health in Older Women Study," published in PLOS One (DOI `10.1371/journal.pone.0353769`, PMCID `PMC13390837`, PMID `42485356`, OpenAlex `W7170067248`). The paper analyzes N = 1,285 older women with at least one recorded fall and fall interview drawn from the combined WHI LLS, FI, and OPACH ancillary cohorts. Canonical JATS XML was retrieved from NCBI PMC E-utilities (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13390837&retmode=xml`) with SHA-256 `94811e193a70f0797525a47a7098e8ef05b84da6f23365152d66156b88260f20`.

JATS editorial metadata record Diego A. Bonilla (`contrib-type="editor"`, `role="Editor"`, Dynamical Business & Science Society - DBSS International SAS, Colombia) as handling editor. Received, accepted, and online publication dates are 2025-11-05, 2026-06-28, and 2026-07-22 (235 days from receipt to acceptance). Author metadata and ORCID identifiers were cross-checked against OpenAlex `W7170067248`. Funding acknowledgments name the National Heart, Lung, and Blood Institute (contracts `75N92021D00001` through `75N92021D00005` and grant `R01HL105065`, LaCroix PI) and the National Institute on Aging (grant `R00AG035002`, Beasley PI).

Priority profile links connect this work to prior confirmed audits by shared funder (`NIA NIH HHS`: `clin-pmc13157340`, `clin-pmc7808620`, `ml-pmc9249733`; `NHLBI NIH HHS`: `prec-pmc10954546`, `prec-pmc8387338`, `psyc-pmc8939766`), shared institution (`University of California San Diego`, affiliation of co-author Andrea Z. LaCroix: `clin-pmc12715698`, `nutr-pmc13653217`), and shared journal (`PLOS One`: `appl-pmc9140236`, `clin-pmc5884496`). The same taxonomy classes `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` recur here alongside `BOUNDED_DISTRIBUTION_INFEASIBLE`. Six prior clean audits share these funder or journal tags (`ml-pmc12461088`, `nutr-pmc13138925`, `appl-pmc7781485`, `nutr-pmc5894968`, `psyc-pmc7498100`, `psyc-pmc9439250`). These links provide factual queue context only.

## Audited Claims & Verbatim Quotes

All primary checks anchor directly to XPath nodes inside the canonical JATS XML:

1. Table 1 (`//table-wrap[@id='pone.0353769.t001']`), SPPB row: `SPPB 8.3 (6.6) 8.1 (2.6) 8.2 (2.6) 0.27`. Methods (`//sec[@id='sec010']`) define the scale: `The SPPB consisted of balance, timed-walk, and gait tests with a maximum score of 4 available for each test, with total scores ranging from 0–12 [25,26].`
2. Table 1, Low Total Protein row: `Low Total Protein (yes) 218 (25.0%) 236 (57.3%) 517 (40.2%) <0.01`.
3. Table 1, DM intervention arm row: `DM intervention arm (yes) 103 (11.8%) 59 (32.5%) 162 (12.6%)`.
4. Table 1, CaD intervention arm row: `CaD intervention arm (yes) 223 (25.5%) 110 (26.7%) 343 (26.7%)`.
5. Table 1, Fall with fracture row: `Fall with fracture*** (n = 444) 41 (4.5%) 29 (3.2%) 70 (7.7%) 0.07`, paired with footnote `***Sample size includes only those who fell with a reported injury.`
6. Table 3 (`//table-wrap[@id='pone.0353769.t003']`), Injury Status row: `Lower protein density 1.01 (0.83, 1.39) 3.81 (1.52, 9.54) 1.11 (0.85, 1.44) 5.54 (1.79, 17.19)`.
7. Comparator clean rows: `Low Animal Protein (yes) 323 (37.0%) 319 (77.4%) 642 (50.0%) <0.01`, `Low Vegetable Protein (yes) 421 (48.2%) 222 (53.9%) 643 (50.0%) 0.06`, and Table 1/Table 3 fracture counts `41`, `29`, `70` over `(n = 911; 70 fractures)`.

## Deterministic Forensic Verification

Nine kernel checks ran against the canonical XML. Six confirmed objective discrepancies across three modules, and three comparator rows reproduced cleanly:

| Check ID | Module | Verdict Code | Result |
| --- | --- | --- | --- |
| `chk_sppb_bhatia_davis` | `sprite_milp` | `BOUNDED_DISTRIBUTION_INFEASIBLE` | Reported SD 6.6 exceeds Bhatia-Davis ceiling 5.5653 (`min_sd_perturbation = 1.0347`) |
| `chk_t1_low_total_protein` | `contingency` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` | 218 + 236 = 454 vs printed Total 517 (-63 shortfall); complement 831 vs 768 |
| `chk_t1_dm_intervention_pct` | `contingency` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` | 59 / 412 = 14.32% vs printed 32.5% (+18.18 pp mismatch) |
| `chk_t1_cad_intervention_total` | `contingency` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` | 223 + 110 = 333 vs printed Total 343 (-10 shortfall) |
| `chk_t1_fracture_denom_pct` | `contingency` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` | Under n = 444, exact rates are 14.09%, 18.95%, 15.77%, p = 0.1813 vs printed 4.5%, 3.2%, 7.7%, p = 0.07 |
| `chk_t3_unadj_nodm_ci` | `table_ratio_and_subgroup` | `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` | Geometric midpoint 1.0741 vs printed OR 1.01 (`asymmetry_z = 0.4678`, CI 0.83 to 1.39) |
| `chk_t1_low_anim_protein_clean` | `contingency` | `REPRODUCED_CLEAN` | 323/873 = 37.00%, 319/412 = 77.43%, 642/1285 = 49.96%, chi-square p < 0.01 |
| `chk_t1_low_veg_protein_clean` | `contingency` | `REPRODUCED_CLEAN` | 421/873 = 48.22%, 222/412 = 53.88%, 643/1285 = 50.04%, p = 0.0583 |
| `chk_t3_unadj_fracture_clean` | `contingency` | `REPRODUCED_CLEAN` | 41/911 = 4.50%, 29/911 = 3.18%, 70/911 = 7.68% (Table 1 fracture row over n = 911) |

Secondary text-level inconsistencies verified outside the primary kernel checks reinforce the pattern of transcription errors in the results section:

- In `sec013`, 175 low-protein injured fallers plus 296 normal-protein injured fallers sum to 471 rather than 444. Transposing 296 to 269 yields 175 + 269 = 444, 269 / 768 = 35.03%, chi-square p = 0.6635, and crude OR = 0.9492 (0.7505, 1.2005), matching Table 2 (`0.95 (0.75, 1.20)`). That same sentence labels 59.8% meeting the RDA with the reversed inequality `<0.8g/kg weight`.
- In `sec014`, the text repeats `chi-square p = 0.66` for protein density versus injury (Table 1 prints `0.18`; recomputed `0.1810`) and reports `OR=5.11` for diabetes-medication-stratified lower protein density versus injury (Table 3 and the Abstract print `5.54 (1.79, 17.19)`).
- In `sec017`, the Discussion writes `increased risk of falls with injury by 554%` for an odds ratio of `5.54`, conflating the odds ratio with a percentage increase in risk (the corresponding odds increase is +454%).
- In `sec012`, total energy intake is given as `1563.3 Kcal` versus `1,565.3` kcal in Table 1 (weighted mean from subgroup values `(873 * 1554.3 + 412 * 1588.5) / 1285 = 1565.27`).

![Verified arithmetic discrepancy mechanisms in PMC13390837](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For `chk_sppb_bhatia_davis`, the cell immediately above SPPB in the same column (`Age at OPACH baseline`, Normal Protein Density) prints `79.1 (6.6)`. Using the reported Lower Protein Density and Total SPPB SDs (`2.6` and `2.6`), a Normal Protein Density SD near `2.6` matches the pooled SD `2.6`.

For `chk_t1_low_total_protein`, three independent prose and table values corroborate `517` low-protein and `768` normal-protein participants: `768 / 1285 = 59.77%` (reported `59.8%` in `sec013`), weighted mean total protein `(768 * 80.7 + 517 * 41.0) / 1285 = 64.73` g (matching Table 1 Total `64.7` g, whereas `454` low yields `66.67` g), and `175 / 517 = 33.85%` plus `269 / 768 = 35.03%` (matching `33.9%` and `35.0%` in `sec013`). Both printed cell percentages (`218 / 873 = 24.97%`, `236 / 412 = 57.28%`) reflect the smaller numbers as printed, leaving 63 participants unaccounted for between the stratified counts and the total column.

For `chk_t1_dm_intervention_pct`, the row directly above (`DM Clinical trial member (yes)`) prints `134 (32.5%)` in the Lower Protein Density column (`134 / 412 = 32.52%`), consistent with a cell-percentage carry-over into the next row (`59 / 412 = 14.32%`).

For `chk_t1_fracture_denom_pct`, dividing `41`, `29`, and `70` by `911` (the `841` uninjured fallers plus `70` fractured fallers) reproduces `4.50%`, `3.18%`, and `7.68%`, matching all three printed percentages. Computing within-group percentages over `n = 911` (`41 / 623 = 6.58%`, `29 / 288 = 10.07%`) matches `sec014` (`6.6%`, `10.1%`) and Table 1 `p = 0.07` (exact `0.0660`).

For `chk_t3_unadj_nodm_ci`, reflecting the upper bound `1.39` across `ln(1.01)` yields `exp(2 * ln(1.01) - ln(1.39)) = 0.7339` (`0.73`), matching the Table 2 adjusted row directly preceding it (`1.01 (0.73, 1.39)`). Using the geometric mean of `[0.83, 1.39]` instead gives `1.0741` with implied SE `0.1315`.

## Falsification Checks & Alternative Explanations

- Missing data for SPPB: Popoviciu's inequality bounds the population SD of any variable on `[0, 12]` by `6.0`. Even for an extreme hypothetical subsample of n = 10, the sample SD ceiling is `6.32 < 6.55`. Missingness cannot produce SD = `6.6`.
- Multi-item scaling for SPPB: The SPPB total is the sum of three integer sub-scores scored 0 to 4 each, giving integer totals in `0..12`.
- Table 1 footnotes and cell suppression: The `<10` suppression rule affects Race/Ethnicity and BMI rows (marked with `*`). Neither `Low Total Protein`, `DM intervention arm`, nor `CaD intervention arm` carries an asterisk or missingness note. Restricting `DM intervention arm` to `DM Clinical trial member = 134` yields `59 / 134 = 44.03%`, not `32.5%`. No integer missingness rule reconciles `223 + 110 = 333` with `343` or `218 + 236 = 454` with `517`.
- Non-parametric tests for continuous Table 1 rows: Summary-stat Welch t-tests diverge from reported p-values for `Total Vegetable Protein` (`p = 0.4786` vs `<0.01`), `BMI` (`p = 0.0586` vs `0.98`), and `Falls per month` (`p = 0.1522` vs `<0.01`; Student `p = 0.0441`), and `Grip strength` pooled SD is `6.79` versus `7.3`. Because the Methods do not confirm whether skewed covariates used rank tests or missing observations, none of those continuous p-values are claimed as confirmed defects.
- Alternative CI methods for Table 3: With `n = 1,169` and `407` events, Wald, profile-likelihood, and exact Cornfield 95% CIs agree within roughly `0.003` on the OR scale and do not generate a `1.63:1` log-scale asymmetry ratio (`0.096` OR units between `0.734` and `0.83`).
- Table 5 identical estimates: Animal and vegetable protein adjusted injury ORs are both `0.85 (0.67, 1.08)`. Because coincidence is mathematically feasible, this pair is noted for raw-output verification rather than flagged as a defect.

## Limitations & Scope of Verdict

This audit evaluates only internal mathematical, statistical, and documentary consistency of the published JATS XML. Underlying individual-level WHI LLS/FI/OPACH data are restricted through the WHI Papers and Proposals Committee and were not accessed, and the five `.docx` supplementary tables (`S1 Table` through `S5 Table`) were not parsed into this verification bundle. The confirmed discrepancies establish reproducible arithmetic and reporting mismatches in Tables 1 and 3 and in the Results prose; they do not establish cause, intent, or whether the primary adjusted association for protein density and fracture (`OR = 1.73; 95% CI: 1.02-2.92`) changes upon re-analysis of the source dataset.

## License & AI-Assistance Disclosure

Audit records, prose reports, proof metadata, and SVG diagrams in `audits/nutr-pmc13390837/` are dedicated to the public domain under CC0-1.0. Any verification or reproduction scripts referenced by this repository are licensed under Apache-2.0. Initial source screening, forensic script execution, and drafting were assisted by an automated AI workflow (`antigravity-hourly`), with every claim anchored verbatim to the SHA-256-verified canonical JATS XML and checked deterministically by the repository verification kernel.

# Audit Report: Temporal trends and patterns in heart failure incidence: a population-based study of 4 million individuals

- Work ID: `nutr-pmc5814791`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32520-5`
- PMCID: `PMC5814791`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

The target paper is a 2018 population-based electronic health record study in The Lancet (DOI 10.1016/s0140-6736(17)32520-5) analysing 3 992 417 eligible patients in linked UK CPRD and HES records, among whom 93 074 developed incident heart failure between 2002 and 2014. The canonical anchor is the Europe PMC JATS full-text XML (`pmc_pmc5814791`), recorded with its SHA-256 hash in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Six deterministic checks examine Table 1 baseline sex and socioeconomic status counts and three primary Poisson regression incidence rate ratios (IRRs). In Table 1 (`tbl1`), the column headers specify `SES 1 (n=18 371)`, `SES 5 (n=16 270)`, `2002-04 (n=21 943)`, and `2012-14 (n=20 804)`. Directly below, the Sex rows print `Women` as `8694 (48%)`, `8278 (52%)`, `10 889 (50%)`, and `10 163 (50%)`, and `Men` as `9510 (52%)`, `7612 (48%)`, `10874 (50%)`, and `10106 (50%)`. Further down in the same table, the Socioeconomic status quintile rows list `Male (n=47 427)` as `9677 (20%)` in Quintile 1 and `7992 (17%)` in Quintile 5. Verbatim locators for all Table 1 rows, footnote text, and Poisson IRR statements are recorded in `proof.json`.

## Deterministic Forensic Verification

Two checks returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and four returned `REPRODUCED_CLEAN`.

1. `chk-t1-ses-sex-mismatch` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`). In the Sex rows for SES 1 and SES 5, `8694 + 9510 = 18 204` (167 fewer than the header `n=18 371`) and `8278 + 7612 = 15 890` (380 fewer than `n=16 270`). Using the printed header denominators, `8694 / 18 371 = 47.32%` (47%, not 48%), `8278 / 16 270 = 50.88%` (51%, not 52%), and `7612 / 16 270 = 46.79%` (47%, not 48%). The printed percentages (`48%`, `52%`, `52%`, `48%`) instead match `8694 / 18 204 = 47.76%` and `8278 / 15 890 = 52.10%`.
2. `chk-t1-period-sex-mismatch` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`). In the Sex rows for 2002-04 and 2012-14, `10 889 + 10 874 = 21 763` (180 fewer than `n=21 943`) and `10 163 + 10 106 = 20 269` (535 fewer than `n=20 804`).
3. `chk-t1-ses-by-sex-quintiles` (`contingency` -> `REPRODUCED_CLEAN`). Across all five socioeconomic quintiles in the middle of Table 1, female counts (`8694 + 9737 + 9818 + 9120 + 8278 = 45 647`) and male counts (`9677 + 10 336 + 10 234 + 9188 + 7992 = 47 427`) sum exactly to the header totals and to `93 074`.
4. `chk-irr-temporal-0-93` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`). Temporal trend IRR `0.93 (95% CI 0.91-0.94)` has geometric midpoint `0.925`.
5. `chk-irr-sex-1-52` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`). Male vs female IRR `1.52 (95% CI 1.50-1.54)` has geometric midpoint `1.520`.
6. `chk-irr-ses-1-61` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`). SES 5 vs SES 1 IRR `1.61 (95% CI 1.58-1.64)` has geometric midpoint `1.610`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 contains a direct internal contradiction in the male counts across four subgroup columns. In Quintile 1 and Quintile 5, female counts match identically between the Sex row (`8694` and `8278`) and the Socioeconomic status quintile rows (`8694` and `8278`), whereas male counts are lower in the Sex row (`9510` vs `9677` in SES 1; `7612` vs `7992` in SES 5). Similarly, in 2002-04 and 2012-14, the five socioeconomic quintiles sum exactly to `21 943` and `20 804` (`4177+4680+4769+4387+3930 = 21 943`; `4344+4600+4500+3941+3419 = 20 804`), and BMI, smoking, and blood pressure plus their missing rows sum to `21 943` and `20 804`, while only the Sex row falls short by 180 and 535.

## Falsification Checks & Alternative Explanations

Missing sex data cannot explain the deficit. Table 1 marks every variable with missing entries using an asterisk (`*`) and displays an explicit "Missing data" row; `Sex` carries neither an asterisk nor a missing row, and in the `All patients (n=93 074)` column `45 647 + 47 427 = 93 074` (zero missing). Moreover, the Quintile 1 and Quintile 5 rows under `Male (n=47 427)` already record the full `9677` and `7992` male counts, proving that those 167 and 380 men had known sex and socioeconomic status. Because the printed percentages (`48%/52%` and `52%/48%`) equal `8694/18 204` and `8278/15 890`, the Sex row for those four columns was tabulated from an omitted-male subset (for instance, an unstated complete-case or restricted filter applied only to the Sex row). All comorbidity percentages across all seven columns of Table 1 were also verified against the column headers and reproduced within integer rounding.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the Sex-row count and percentage discrepancies across the four subgroup columns of Table 1 (`SES 1`, `SES 5`, `2002-04`, and `2012-14`). What still stands: the overall cohort sex counts (`45 647` women and `47 427` men), the full sex-by-quintile counts in rows 10-14 of Table 1, all comorbidity prevalence counts, and the primary Poisson regression IRRs for temporal change, sex, and socioeconomic inequality are unaffected and internally consistent. Individual-level CPRD/HES records and the supplementary appendix were not part of this audit.

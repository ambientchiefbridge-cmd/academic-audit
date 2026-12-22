# Audit Report: clin-pmc12435667

One arithmetic conservation discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) was confirmed by deterministic kernel verification in the published JATS XML of PMC12435667. In Table 1, the printed Overall count for Never married (`44/54 (83%)`) conflicts with the arm sum (`17 + 15 + 13 = 45`), the exact percentage (`44/54 = 81.48%`, whereas `45/54 = 83.33%`), and the category column sum (`44 + 1 + 8 = 53` instead of `54`). In Methods prose, the spelled-out count of `seven defective DBS cards` also conflicts with the spelled-out arm breakdown (`two` + `three` + `one` = `6`). Additional typographical and cross-source discrepancies were recorded without altering the primary pharmacokinetic conclusions of the study.

## Target Work & Canonical Source Anchors

- Work ID: `clin-pmc12435667` (`clinical-trials`, stratum `stratified_random`)
- Title: Adherence thresholds for emtricitabine-tenofovir disoproxil fumarate preexposure prophylaxis against HIV acquisition in cisgender women: A randomized directly observed dosing study
- Journal: PLoS Medicine (`ISSN 1549-1277`, Public Library of Science), received 2025-02-17, accepted 2025-08-22, published 2025-09-09 (186 days turnaround)
- Identifiers: `PMC12435667`, `PMID 40924774`, `DOI 10.1371/journal.pmed.1004732`, `OpenAlex W4414083872`, `NCT05057858`
- Academic editor (verified `<contrib contrib-type="editor">` in `contrib-group[2]`): Marie-Louise Newell (`Academic Editor`). All 25 named authors plus the group author appear separately under `contrib-type="author"` in `contrib-group[1]`.
- Canonical JATS XML URL: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12435667&retmode=xml` (`SHA-256: dcbd81641c62a8f9b00432c97a69166249e3b4905623b951be6618d40678d9de`)
- Canonical ClinicalTrials.gov API v2 URL: `https://clinicaltrials.gov/api/v2/studies/NCT05057858` (`SHA-256: 9e1ecb687b1ca94819c1dccab4b0b9591600f31753c12d35da5ef640908c82a1`, results first posted 2026-06-15)
- Retrieved at: `2026-12-22T16:24:58Z` (`2026-12-22T10:24:58-06:00` Central Time, America/Chicago)

In `priority_profile.json` (`priority_score: 40.19`), prior confirmed links share the same journal (`PLoS medicine`) and funder (`NIAID NIH HHS` / `National Institute of Allergy and Infectious Diseases`). Two earlier PLoS Medicine audits (`appl-pmc10263318`, `nutr-pmc2020496`) confirmed the same `CONTINGENCY_MARGIN_IMPOSSIBILITY` class, while `appl-pmc4679830` confirmed `GRANT_OR_ETHICS_RECORD_CONTRADICTION`. Prior NIAID-linked confirmed audits recorded `GRANT_OR_ETHICS_RECORD_CONTRADICTION` (`appl-pmc4679830`), `NUCLEOTIDE_REAGENT_MISMATCH` (`appl-pmc5358512`), and `UNDECLARED_SUBSET_DEPENDENCE` (`psyc-pmc8939766`), alongside one clean audit (`appl-pmc13766613`). None of those prior NIAID discrepancy classes appeared in `clin-pmc12435667`.

## Audited Claims & Verbatim Quotes

Table 1 (`//table-wrap[@id='pmed.1004732.t001']`) reports baseline marital status across the Overall (`N = 54`) and three randomized arms (`N = 18` each):

> "Marital status Never married 44/54 (83%) 17/18 (94%) 15/18 (83%) 13/18 (72%) Cohabiting 1/54 (2%) 0/18 (0%) 0/18 (0%) 1/18 (6%) Married, monogamous 8/54 (15%) 1/16 (6%) 3/18 (17%) 4/18 (22%)"

In the same Table 1, Body Mass Index reports:

> "Body Mass Index 21.9 (20.5–24.5) 221.9 (20.9–25.9) 20.9 (19.8–23.0) 22.6 (20.5–26.1)"

Methods -> Procedures (`//body//p[contains(.,'seven defective DBS cards')]`) states:

> "During processing we identified seven defective DBS cards (two in the two doses study arm, three in the four doses study arm and one in daily dosing arm)."

Table 2 (`//table-wrap[@id='pmed.1004732.t002']`) reports week 8 dried blood spot (DBS) FTC-TP detectability:

> "FTC-TP (fmol/punch)* N 16 16 17 n (%) with quantifiable levels 0 (0%) 3 (19%) 12(71%)"

By contrast, ClinicalTrials.gov `NCT05057858` `resultsSection.outcomeMeasuresModule.outcomeMeasures[0].description` states:

> "FTC-TP was not quantifiable in DBS samples from 100%, 81%, and 21% percent of participants receiving 2, 4, and 7 doses per week, respectively."

Results prose reports mean (SD) PBMC FTC-TP for the 2, 4, and 7 doses/week arms as `1306.19 ± 2079.11, 2601.6 ± 1774.33, 5628.35 ± 2427.34 fmol/10^6 cells`, whereas Table 3 prints `1306.2 ± 2079.1`, `2601.6 ± 1774.3`, and `5628.6 ± 2427.3`.

## Deterministic Forensic Verification

Six base-branch kernel checks were executed against the pinned canonical JATS XML and ClinicalTrials.gov JSON snapshots, each with literal source-cell input bindings where numeric tables are checked.

1. `chk-table1-marital-row-total-mismatch` (`contingency`): FAILED -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`. Input matrix `[[17, 15, 13], [0, 0, 1], [1, 3, 4]]` with `reported_row_totals = [44, 1, 8]` and `reported_col_totals = [18, 18, 18]` computes row sums `[45, 1, 8]` and column sums `[18, 18, 18]` (grand total `54`). The kernel flags `row_total_mismatch` on row 0 (reported `44`, actual `45`) and `percentage_mismatch` on `44/54` (reported `83%`, exact `81.48%`).
2. `chk-table1-contraceptive-clean` (`contingency`): PASSED -> `REPRODUCED_CLEAN`. All six rows sum cleanly (`[22, 16, 7, 4, 2, 3]`), column totals equal `[18, 18, 18]`, and integer percentages match.
3. `chk-table1-education-clean` (`contingency`): PASSED -> `REPRODUCED_CLEAN`. All five rows sum cleanly (`[0, 8, 4, 24, 18]`), column totals equal `[18, 18, 18]`, and integer percentages match.
4. `chk-table2-ftc-tp-clean` (`contingency`): PASSED -> `REPRODUCED_CLEAN`. Quantifiable counts `[0, 3, 12]` against denominators `[16, 16, 17]` reproduce the printed integer percentages `0%`, `19%`, and `71%` (`0.00%`, `18.75%`, `70.59%`).
5. `chk-registry-nct05057858-enrollment-disclosed` (`registry_diff`): PASSED -> `REPRODUCED_CLEAN`. Published primary outcomes (`steady-state fitted concentrations of TFV-DP in DBS` and `steady-state observed PBMC TFV-DP`, min token Jaccard `0.2727` >= `0.25`), timeframe (`8 weeks`), and analyzed sample `54` vs registered `72` (`ratio = 0.75`, explained by exclusion of the 18-participant pregnant cohort) show zero kernel divergences.
6. `chk-coi-and-funders-clean` (`funding_coi`): PASSED -> `REPRODUCED_CLEAN`. FundRef records disclose only NIAID/NIH grant `R01AI155086`, and the COI-statement footnote discloses Gilead, ViiV, and Merck ties for KKM, PLA, SM, and JMB.

Outside those six formal digit-bound checks, the Methods defective DBS cards sentence (`seven` vs spelled-out `two`, `three`, and `one`, sum `6`) is documented as a prose arithmetic inconsistency rather than a digit-bound contingency matrix.

![Deterministic verification diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For Table 1 Marital status, replacing the single printed cell `44/54` with the arm sum `45/54` resolves three inconsistencies simultaneously: the row total matches `17 + 15 + 13 = 45`, the Overall column sums to `45 + 1 + 8 = 54`, and the exact percentage `45/54 = 83.33%` rounds to the printed `83%`. In the same block, replacing the denominator in `Married, monogamous` for the 2 doses/week arm from `1/16` to `1/18` restores the `N = 18` arm denominator (`17 + 0 + 1 = 18`) while keeping the rounded percentage unchanged at `6%` (`5.56%` vs `6.25%`). Neither correction affects the pharmacokinetic endpoints.

For the defective DBS cards sentence, one of the three arms contained one more replacement card than listed in the parenthetical count (`2 + 3 + 1 = 6` vs `7`), or the prose count `seven` (repeated in Results) overstated the arm sum by one. Because sensitivity analysis excluding those replacement cards is stated qualitatively without arm-level estimates, the public XML cannot identify which number is authoritative.

Outside the two contingency checks, three secondary numerical inconsistencies appear across text, tables, and the ClinicalTrials.gov registry:

- Table 1 Body Mass Index prints `221.9 (20.9–25.9)` in the 2 doses/week column instead of a median inside the reported interquartile range (consistent with an extra leading digit `2` on `21.9`).
- Table 3 prints mean FTC-TP in PBMCs for 7 doses/week as `5628.6 ± 2427.3`, whereas Results prose reports `5628.35 ± 2427.34` (a `0.25` difference that cannot arise from rounding `5628.35` to one decimal place).
- `NCT05057858` narrative text states `21%` non-quantifiable DBS FTC-TP in the daily arm, whereas Table 2 implies `5/17 = 29.41%` (`29%`) non-quantifiable (an `8.41` percentage-point gap). In addition, `NCT05057858` `outcomeMeasures[1]` reports median PBMC TFV-DP for 2 doses/week as `7.4 (5.6–14.9)` with `N = 16`, whereas Table 3 reports `9.27 (5.97–14.85)` across `17` participants and `113` steady-state samples (4 and 7 doses/week medians agree to one decimal place).

## Falsification Checks & Alternative Explanations

Full-text JATS XML searches returned zero occurrences of `missing` and only one occurrence each of `marital`, `never married`, `monogamous`, and `cohabit`. Table 1's footnote describes only variable summary formats, OCP/other contraceptive definitions, and the Cockcroft-Gault equation; it discloses no missing baseline marital status record that could explain `44 + 1 + 8 = 53` or denominator `1/16`.

For the defective DBS card tally, the entire XML contains one occurrence of `defective` and two occurrences of `replacement`, both citing `seven` without noting any excluded or unallocated card.

For `NCT05057858` enrollment (`72` vs `54`), the protocol section and participant flow explicitly show four 18-participant arms: three non-pregnant arms (`54`) and one pregnant cohort (`18`). PMC12435667 states in Methods that drug levels during pregnancy are not presented in this report, explaining the `0.75` ratio. Comparing the two published outcome labels directly against the three registered primary outcomes yields token Jaccard similarities of `0.6667` (DBS fitted steady-state TFV-DP) and `0.2727` (PBMC steady-state TFV-DP), both above the `0.25` threshold, while dose proportionality is an additional pharmacokinetic summary computed on the week 8 DBS TFV-DP outcome. Note that the PBMC 2 doses/week median difference (`9.27` vs `7.4`) coincides with a different participant count (`17` vs `16`), consistent with including versus excluding one censored participant's samples.

## Limitations & Scope of Verdict

This audit inspected only the publicly available Europe PMC JATS XML (`PMC12435667`) and ClinicalTrials.gov API v2 JSON (`NCT05057858`). De-identified participant-level data require a formal request and data transfer agreement via `icrc@uw.edu` and are not publicly deposited, so the one-compartment nonlinear mixed-effects pharmacokinetic model, 1.27 extraction conversion factor, dose-proportionality slope (`1.02`, 90% CI `0.84–1.20`), half-life (`17.5` days, 95% CI `16.7–18.4`), and sensitivity analysis excluding defective DBS cards were not re-executed. Supporting files (`S1 Fig`, `S2 Fig`, `S1 Table`, `S1–S3 Files`) were outside the cached canonical snapshot.

The `CONTINGENCY_MARGIN_IMPOSSIBILITY` verdict applies strictly to the arithmetic conservation defect in Table 1 (`Marital status`), not to the validity of the study's pharmacological findings or clinical conclusions. The Methods defective DBS card tally (`seven` vs `two` + `three` + `one` = `6`), Table 1 Body Mass Index entry (`221.9`), Table 3 vs prose PBMC FTC-TP mean (`5628.6` vs `5628.35`), and `NCT05057858` narrative text (`21%` vs `29.41%`) are recorded as secondary document inconsistencies. All observed discrepancies reflect verifiable document inconsistencies without attributing cause or intent.

## License & AI-Assistance Disclosure

- Audit record, report prose, and SVG diagram (`diagrams/mechanism.svg`): licensed under `CC0-1.0` (Creative Commons Zero 1.0 Universal Public Domain Dedication).
- Verification and reproduction scripts referenced by this audit: licensed under `Apache-2.0` (Apache License, Version 2.0).
- AI-assistance disclosure: This audit was executed and drafted by the automated agent `antigravity-hourly` using deterministic Python forensic verifiers (`tools/forensics/`) against pinned canonical XML and ClinicalTrials.gov API v2 JSON records.

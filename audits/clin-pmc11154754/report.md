# Audit Report: Inhaled treprostinil in pulmonary hypertension associated with COPD: PERFECT study results.

- Work ID: `clin-pmc11154754`
- Track: `clinical-trials`
- DOI: `10.1183/13993003.00172-2024`
- PMCID: `PMC11154754`
- Journal: The European Respiratory Journal (2024, volume 63, issue 6)

## Target Work & Canonical Source Anchors

The target is a multicentre, randomised, double-blind, placebo-controlled trial of inhaled treprostinil (iTRE) in patients with pulmonary hypertension associated with COPD. The design was a 12-week crossover with a contingent parallel design added on FDA advice. The study was stopped early on the recommendation of the data and safety monitoring committee. The paper reports 188 patients screened, 108 who received at least one low-dose iTRE dose in the run-in, and 76 randomised (64 crossover, 12 contingent parallel).

Canonical sources used:

- `pmc_pmc11154754` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11154754&retmode=xml` (SHA-256: `a2a67fa0e9a26cff4e4fec32f59d9edbf06bc0cce9b720f67642742d8dbd00c9`)
- `ctgov_nct03496623` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03496623` (SHA-256: `743cf53c631a03779025538e476d3e604227d8f27a32065bfc6715b60d63e8cc`)

The supplementary files and the Figure 1 image were not retrieved, so no value was read from them. Figure 1 is listed as untested in the examination inventory.

## Audited Claims & Verbatim Quotes

Every table row and percentage that the kernel could bind is quoted from the cached JATS text by the locators in `proof.json`. The main claims audited are:

1. Table 1 sex, race and ethnicity counts and percentages for the four crossover cells, the crossover total and the three contingent cells. Quoted from the Table 1 header and rows, for example "Sex Male 19 (59.4) 12 (41.4) 14 (43.8) 16 (61.5) 33 (51.6) 6 (100.0) 4 (66.7) 10 (83.3)".
2. Table 3 subject-level counts and percentages (any TEAE, SAE, related TEAE, and discontinuations) for 108 run-in, 66 iTRE and 58 placebo patients.
3. Table 4 treatment-emergent adverse events in at least 4% of an arm, for 24 rows and three arms.
4. The Results sentence "28/29 (96.6%) received iTRE and 20/26 (76.9%) received placebo" in Treatment Period 2.

Other statements that were checked by hand (not kernel checks) are listed in the examination inventory with their reasons. These include the 66 and 58 exposure totals, the 6MWD means in Table 2, the death counts in Table 5, and the oxygen-use figures in the Discussion.

## Deterministic Forensic Verification

Six `contingency` checks were sealed, all with the verdict REPRODUCED_CLEAN. The checks cover 37 printed rows (2 sex rows, 3 race rows, 2 ethnicity rows, 5 Table 3 rows, 24 Table 4 rows and 1 Results row) and 130 printed percentages.

- `chk-t1-sex`: 15 of 15 percentages reproduce. Counts are bound to the Table 1 rows and denominators to the printed group n values (32, 29, 32, 26, 64, 6, 6, 12). The printed male and female counts sum to each group n (derived).
- `chk-t1-race`: 19 of 19 reproduce. Race rows sum to each group n in all eight columns (derived). The paper does not state that these categories are mutually exclusive, so no partition or total check was sealed.
- `chk-t1-ethnicity`: 13 of 13 reproduce. Hispanic plus non-Hispanic rows sum to each group n (derived).
- `chk-t3-subjects`: 15 of 15 reproduce, with denominators 108, 66 and 58.
- `chk-t4-teae-ge4pct`: 66 of 66 reproduce. Zero cells with no printed percentage were not tested. Rows are not a partition, so no totals were tested.
- `chk-text-tp2-percent`: 2 of 2 reproduce (96.6% for 28/29 and 76.9% for 20/26).

Rows run and sealed: 37 rows run, 37 rows sealed in 6 checks, 0 rows failing. Each sealed check reproduces its printed percentages at one decimal.

Rounding ties. Several printed values sit exactly on a half unit: 56.25 (18/32), 6.25 (2/32) and 15.15, 4.545 and 3.448 in Table 4 and Table 3 (exact values as derived). The printed values follow half-up rounding (56.3 and 6.3). Half-even rounding would give 56.2 and 6.2. Both conventions are accepted by the kernel, so these are recorded as rounding-tolerance matches and are not findings.

Near-threshold rows that are not failures: 3/66 = 4.5455 (printed 4.5), 10/66 = 15.1515 (printed 15.2), 2/58 = 3.4483 (printed 3.4) and 28/29 = 96.5517 (printed 96.6). All four match their printed value under both rounding conventions.

Table 2 means were not sealed as kernel checks. A hand GRIM test with integer 6MWD values found every printed mean at two decimals attainable for its printed n (derived sums: 8463/38, 9601/42, 8293/38, 9385/42, 697/3, 1110/4, 758/3, 1184/4 and the change sums -170/38, -216/42, 61/3 and 74/4). The baseline-to-week-12 change for the placebo arm is 5.15 m by subtraction of the two printed means (derived), against the printed -5.14. The two printed means each carry a half unit of rounding, so the gap is inside tolerance.

No failing kernel check was sealed. Nothing was found to fail on the counts, percentages or denominators that were tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage checks were recomputed as printed count divided by the printed group n (derived), then rounded to one decimal. Each of the 130 printed percentages reproduces with the printed column n, so no alternative denominator is needed to explain a match. Where the printed denominator was itself in doubt, the sensitivity question is the one in the next paragraph.

Sensitivity of the text claim on missing data. The Table 2 analysis-set counts (60 iTRE and 52 placebo) match the crossover-only exposures derived from Table 1 (32 + 28 and 32 + 20). The Patients (n) rows print 38 (iTRE) and 42 (placebo) for the baseline, week-12 and change values. The 22 and 10 gaps are not explained by any printed count, so the Table 2 n difference is reported as inconclusive rather than as a finding.

The death-table claim about baseline DLCO depends on whether the Table 5 DLCO column is a baseline value. If it is, 2 of the 6 deaths (26% and 27%) exceed the 25% threshold stated in the Results. The paper does not state the time point, so the claim is reported as inconclusive and is not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanations for the percentage matches were considered. A percentage can reproduce from a different denominator when the printed group n is itself a subset. For Table 1 the printed group n values equal the sums of their sibling cells, for example 33 + 31 = 64 for the sex rows, and each block reproduces on its own n. No sibling split failed, so no block-level denominator was needed.

Rounding alternatives were considered as described above. Both half-up and half-even conventions reproduce every printed value except 56.25 and 6.25, which match half-up only. The kernel accepts either convention, so no value is treated as a discrepancy.

The 66 and 58 exposure totals in the Results and Table 4 headers were reconciled by hand as derived above, and they match the Table 2 analysis-set counts when the contingent cells are added. The reconciliation depends on the printed 28/29 and 20/26 Treatment Period 2 figures and is not a kernel check.

The discrepancy class not sealed here is text against table when the table column is unlabelled. The DLCO statement in the Results and the Discussion uses two different inequality signs, and the Table 5 DLCO column is not labelled as baseline. Both facts are printed; whether the claim is false depends on a time point the paper does not state.

Registry comparison: the registry primary outcome matches the paper, and the registry enrollment of 188 matches the 188 patients screened. No registry_diff check was run.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the printed counts, percentages and denominators that were tested: Table 1, Table 3, Table 4 and one Results sentence. It does not apply to the efficacy analysis, which the paper states was not conducted because of early termination and an insufficient sample. Table 2 means were checked only by hand for feasibility; their standard deviations and medians were not tested.

Figure 1 was not read for counts. The supplementary material (S1 to S9, supplementary figures S5 to S8 and table S9) was not retrieved, so the post hoc counts and the eight deaths after drug withdrawal in the open-label extension were not tested.

Adverse-event percentages were checked only against the printed counts and denominators. Event classification, causality and the deaths' attribution to study drug are the investigators' judgements and are outside this verdict. The verdict makes no statement about the clinical conclusions of the paper.

# Audit Report: Liraglutide 3.0 mg and Intensive Behavioral Therapy (IBT) for Obesity in Primary Care: The SCALE IBT Randomized Controlled Trial.

- Work ID: `psyc-pmc7065111`
- Track: `psych-behavior`
- DOI: `10.1002/oby.22726`
- PMCID: `PMC7065111`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc7065111` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7065111&retmode=xml` (SHA-256: `3de202b2972aa7ddf58cfbfd567ef7f8954a2c62170423a9472d1c51568fec0b`)
- `ctgov_nct02963935` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02963935` (SHA-256: `485a1116beaca6683d39bc29412fd2eedca749d33ec75bac6351227c4a562233`)

The article reports SCALE IBT, a 56-week randomized, double-blind, placebo-controlled phase 3b trial of liraglutide 3.0 mg combined with intensive behavioral therapy in primary care (registry NCT02963935). The Results state that 328 individuals were screened and 282 were randomized, 142 to liraglutide-IBT and 140 to placebo-IBT. Table 1 gives baseline characteristics for the all-randomized set, Table 2 gives model-based treatment differences for secondary end points, and Table 3 gives on-drug adverse events for the safety analysis set with 142 and 140 participants. The sealed checks bind to the JATS table text of Table 1 and Table 3.

## Audited Claims & Verbatim Quotes

- Table 1 header and categorical rows: "Number of participants, n ( N ) 142 (142) 140 (140) Male sex, n (%) 23 (16.2) 24 (17.1)" followed by the race rows "White 112 (78.9) 115 (82.1) Black 27 (19.0) 22 (15.7) Asian 2 (1.4) 3 (2.1)" and "Ethnicity: not Hispanic or Latino, n (%) 118 (83.1) 131 (93.6)".
- Table 3 participant counts and percentages: "Number of participants 142 140 Total adverse events 136 95.8 867 609.0 124 88.6 601 452.1", through "Abdominal discomfort 8 5.6 9 6.3 4 2.9 4 3.0", with the footnote defining R as the event rate per 100 years of exposure time.
- Table 1 lipid rows: "HDL cholesterol, mmol/L, mean (SD) 1.3 (0.3) 1.4 (0.4) VLDL cholesterol, mmol/L, mean (SD) 1.4 (0.4) 0.6 (0.3)".

## Deterministic Forensic Verification

Four contingency rows were run and all four were sealed. Each row recomputes printed participant counts over the printed group size and compares the result with the printed one-decimal percentage. The kernel flags a cell only when the derived and printed values differ by more than 2 x the half-unit (0.1 point at one decimal).

- chk-1 (Table 1, liraglutide-IBT, n = 142): male sex 23 gives 16.20 (printed 16.2), White 112 gives 78.87 (78.9), Black 27 gives 19.01 (19.0), Asian 2 gives 1.41 (1.4), not Hispanic or Latino 118 gives 83.10 (83.1). All five reproduce.
- chk-2 (Table 1, placebo-IBT, n = 140): 24 gives 17.14 (17.1), 115 gives 82.14 (82.1), 22 gives 15.71 (15.7), 3 gives 2.14 (2.1), 131 gives 93.57 (93.6). All five reproduce.
- chk-3 (Table 3, liraglutide-IBT, n = 142): 136 gives 95.77 (95.8), 6 gives 4.23 (4.2), 12 gives 8.45 (8.5), 101 gives 71.13 (71.1), 68 gives 47.89 (47.9), 43 gives 30.28 (30.3), 31 gives 21.83 (21.8), 33 gives 23.24 (23.2), 8 gives 5.63 (5.6). All nine reproduce.
- chk-4 (Table 3, placebo-IBT, n = 140): 124 gives 88.57 (88.6), 2 gives 1.43 (1.4), 6 gives 4.29 (4.3), 68 gives 48.57 (48.6), 25 gives 17.86 (17.9), 26 gives 18.57 (18.6), 23 gives 16.43 (16.4), 7 gives 5.00 (5.0), 4 gives 2.86 (2.9). All nine reproduce.

The fatal adverse event row (0 in both arms) was not bound because it carries no information. The Table 1 and Table 3 checks are counted as separate substantive checks because they use different tables, analysis sets, and counts. No row in the four checks sits near the flag threshold; the largest gap between derived and printed values is 0.05 point (12 of 142, 8.45 printed as 8.5).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two printed group sizes feeding the Table 1 and Table 3 percentage checks, and the separate exposure-time reconciliation described here. Every count and percentage in the diagram is printed; the percentages to two decimals and the exposure intervals are derived by the audit.

Table 3 also prints event counts (E) and rates per 100 exposure years (R). If all rows in an arm share one exposure time, each rate interval implied by rounding R to one decimal must overlap. For liraglutide-IBT the nine nonzero rows overlap in 142.36 to 142.38 years; for placebo-IBT they overlap in 132.92 to 132.95 years. The rates are therefore internally consistent with one exposure time per arm. The exposure time is not printed, so this reconciliation is recorded but not sealed.

The liraglutide-IBT baseline VLDL cholesterol of 1.4 mmol/L does not fit the other printed lipid values for that arm. Total cholesterol 4.9 minus LDL 2.9 minus HDL 1.3 gives 0.7, and triglycerides 1.5 divided by 2.2 (the Friedewald conversion in mmol/L) gives 0.68. For placebo-IBT the same arithmetic gives 5.1 minus 3.1 minus 1.4 = 0.6 and 1.4 / 2.2 = 0.64, both matching the printed 0.6. The printed liraglutide value is twice the value the other cells imply. Means of separately measured or calculated lipid fractions need not sum exactly to mean total cholesterol, and no kernel mode tests this identity, so the value is reported here and is not sealed as a check in either direction. It has no bearing on the sealed checks.

## Falsification Checks & Alternative Explanations

Alternative denominators were considered for each sealed row. Table 1 states the all-randomized set with 142 and 140 participants, and Table 3 states the safety analysis set with the same 142 and 140; using these printed sizes reproduces every cell, so no alternative denominator was needed. The race rows were not treated as a partition: White, Black and Asian sum to 141 of 142 and 140 of 140, and the table does not state that the categories are exhaustive, so no sum check was run on them. Each cell was tested only against its own printed percentage.

Table 2 was examined but not sealed. Its treatment differences come from ANCOVA with jump-to-reference multiple imputation, and the table prints no standard errors or test statistics. A check of CI against P would test only containment, which is not substantive. The arm-level changes do match the printed differences where they can be compared (for example waist circumference, -9.4 minus -6.7 = -2.7).

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four sealed percentage checks on Table 1 and Table 3. It does not cover the primary weight-loss end points, the Table 2 model estimates, the continuous baseline means, or the supplementary tables, none of which can be recomputed from printed summaries with a kernel mode. The registry record was cached but not compared with the article in a sealed check. Participant-level data were not available, so the verdict is limited to internal consistency of the printed counts and percentages.

# Audit Report: Nitrosamine and nicotine exposure after switching from filtered to unfiltered cigarette smoking: a cross-over clinical trial.

- Work ID: `clin-pmc13151447`
- Track: `clinical-trials`
- DOI: `10.1136/tc-2024-058765`
- PMCID: `PMC13151447`
- Journal: Tobacco control

## Target Work & Canonical Source Anchors

- `pmc_pmc13151447` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13151447&retmode=xml` (SHA-256: `f7f2ce8af5fe7574002bd72c15a522d56f01887c6afbeacbfb180ff36acc09fa`)
- `ctgov_nct03749876` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03749876` (SHA-256: `6ad2a3fd1981967685dd1dd56a5c869e9323a65e3ff44fbcf93329ce7deefd4f`)

The target article is a cross-over randomised trial in people who smoke. Forty-four participants were recruited; the analytical sample for urinary biomarkers is 29 participants who completed both conditions and provided urine at all time points. The article compares creatinine-corrected NNAL and cotinine between filtered and unfiltered cigarette smoking. The JATS record gives a publication date of 21 October 2024 and lists four tables and no figures. The media manifest lists one supplement file (tc-35-2-s001.pdf). That supplement was not retrieved or used. Every check in this bundle reads only the main-text tables, so the audit depends on the printed table values and the printed regression coefficients. The ClinicalTrials.gov record was retrieved as a snapshot and was not used for any numeric check. The paper's data availability statement reads "No data are available", so no participant-level data were available for recomputation.

## Audited Claims & Verbatim Quotes

The audit examined the Table 1 baseline summary (N=29, arms FU n=14 and UF n=15) and the Table 1 count and mean rows. The verbatim table text is quoted here as extracted by the verification tool:

- Age row: "Age, mean (SD) 38.14 (9.05) 37.93 (9.08) 37.93 (9.35)". The column headers are Overall (N=29), FU (n=14) and UF (n=15).
- Sex row: "Female 15 (51.72) 8 (57.14) 7 (46.67) Male 14 (48.28) 6 (42.86) 8 (53.33)".
- Income row: "Income (in US$1000s), mean (SD) 39.97 (34.24) 44.86 (33.61) 35.40 (35.35)".
- Education rows: "High school or below 5 (17.24) 3 (21.43) 2 (13.34)" and "Some college or technical school 16 (55.17) 6 (42.86) 10 (66.67)".
- Methods statement: "Descriptive data included frequencies and percentages for categorical variables, mean and SDs for smoking behaviour/ST variables".

The Results text also states, in the Results, "there is a 0.24 ng/µg reduction of creatinine-corrected NNAL levels among those who smoked filtered cigarettes compared with" unfiltered cigarettes. That sentence is discussed below under the limitations section, because the coefficient it describes is a log-scale estimate in Table 3.

## Deterministic Forensic Verification

Four checks were run with the kernel checks named in the proof bundle. Each check's inputs are printed values from Table 1 unless marked as derived.

Check 1 (`chk-1-age-row-subgroup-mean`, `table_ratio_and_subgroup`, subgroup weighted-mean conservation) found an arithmetic discrepancy. The two arm rows (n=14 with mean 37.93, and n=15 with mean 37.93) sum to N=29, which matches the printed overall N. The arm-weighted mean is 37.93 (derived). Allowing for the printed rounding half-width of 0.005, the weighted mean lies between 37.925 and 37.935 (derived). The printed overall mean is 38.14, which lies between 38.135 and 38.145 (derived). The smallest gap between these intervals is 0.200 and the largest is 0.220 (derived). The kernel reported the anomaly kind weighted_mean_conservation_violation with a discrepancy of 0.21 (derived). The pooled SD check passed: the feasible pooled SD range is 9.0499 to 9.0597 (derived), which contains the printed overall SD of 9.05. The discrepancy therefore sits in the overall mean cell and not in the spread.

Check 2 (`chk-2-income-row-subgroup-conservation`, `table_ratio_and_subgroup`) reproduced the income row. The arm-weighted mean is 39.967 (derived) against a printed overall of 39.97. The feasible pooled SD range is 34.2352 to 34.2463 (derived), which contains the printed 34.24. This check passed with no anomaly.

Check 3 (`chk-3-sex-by-arm-contingency`, `contingency`) reproduced the sex-by-arm margins. The arm-by-sex counts are FU 8 female and 6 male, and UF 7 female and 8 male, derived from the printed percentages and counts. The row totals 14 and 15 and the column totals 15 and 14 match the printed margins. The uncorrected chi-square p-value is 0.573 and the Fisher exact two-sided p-value is 0.715 (both derived, not printed in the paper).

Check 4 (`chk-4-education-by-arm-contingency`, `contingency`) reproduced the education-by-arm counts. The column totals 5, 16 and 8 and the row totals 14 and 15 match the printed Table 1 counts. The uncorrected chi-square p-value is 0.434 (derived, not printed).

Three of the four checks passed. The kernel verdict for check 1 is the subgroup arithmetic verdict, and the overall verdict for the bundle is therefore a finding, reported as provisional.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed overall mean of 38.14 over 29 participants implies a total of 1106.06 age-years (derived). Two arm means of 37.93 over 29 participants imply a total of 1099.97 age-years (derived). The gap of 6.09 age-years (derived) is the size of the discrepancy in summed terms.

To reproduce the printed overall mean of 38.14 with one arm held at its printed value, the other arm would need a mean of about 38.34 (derived). If the filtered arm is held at 37.93, the unfiltered arm would need a mean of 38.34 (derived), with arithmetic bounds of 38.32 to 38.35 (derived). If the unfiltered arm is held at 37.93, the filtered arm would need a mean of 38.36 (derived), with bounds of 38.35 to 38.38 (derived). Neither counterfactual is claimed as the source value. They show the size of the change that a single arm would need to undergo for the printed overall figure to be arithmetically consistent.

The sensitivity of the other Table 1 rows was also checked. The income row and the SD rows reproduce. The sex and education counts reproduce their margins. A missing-data explanation was considered, since the paper excludes 15 of 44 recruited participants, but the table header states N=29 for the overall column and the arm counts sum to 29, so no missing-data gap is implied by the printed table.

## Falsification Checks & Alternative Explanations

Four explanations were considered for the age-row discrepancy. First, rounding: the rounding half-width is 0.005 on each printed mean, and the implied overall range (38.135 to 38.145) does not overlap the derived weighted-mean range (37.925 to 37.935), so rounding cannot account for the gap. Second, a different denominator for the overall row: the table prints N=29 in its header and the arm counts sum to 29, so a different denominator would contradict the printed counts. Third, a different age definition for the overall row than for the arm rows: the paper does not state how age was defined per row, and this explanation cannot be tested from the printed tables. Fourth, a subgroup-level data problem: the income and SD rows in the same table reproduce, which argues against a systematic problem in the arm-level data. The paper does not state the cause of the discrepancy, and the audit does not assign one.

The regression results were not refit. The mixed-effects models in Tables 3 and 4 cannot be re-estimated from printed coefficients, and the degrees of freedom are not printed.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and text of the main article. The participant-level data are not available, and the supplement PDF was not used. The overall verdict is FINDING_CONFIRMED on the basis of one arithmetic discrepancy in the Table 1 age row. That finding is provisional. It concerns a descriptive baseline summary and does not, by itself, bear on the NNAL or cotinine comparisons, which were not recomputed.

Other discrepancies were observed and are not counted as checks. First, the Results text reports that puff count (14.6), puff duration (1.8 s) and interpuff interval (23 s) were higher when smoking unfiltered cigarettes, but Table 2 prints 14.6, 1.8 and 23.0 in the Filtered column, with 13.7, 1.7 and 22.4 in the Unfiltered column. Peak flow, flow rate and volume match the text. Second, the text describes a log-scale coefficient as a "0.24 ng/µg reduction" in creatinine-corrected NNAL. Table 3 reports log-transformed estimates. The printed coefficient of -0.241 corresponds to a ratio of 0.786 (derived), and the final model coefficient of -0.318 with 95% CI -0.646 to 0.010 corresponds to a ratio of 0.728 with 95% CI 0.524 to 1.010 (derived). The cotinine text reports a 0.22 ng/µg reduction for a coefficient printed as -0.216 on the log scale. Third, Table 4 prints a standard error of 1.156 for the full-model filtered-cotinine coefficient. The printed estimate of -0.216 and t of -1.39 imply a standard error of about 0.155 (derived), so the printed 1.156 is probably a transcription error. Fourth, the final NNAL model prints t = -1.98 and p = 0.0570. With degrees of freedom of 27, inferred from the printed confidence-interval half-width (derived, not printed), the printed t gives p = 0.0580 (derived), while an unrounded t of -1.9875 implied by the printed coefficient and standard error gives p = 0.0571 (derived). The discrepancy is consistent with rounding of t, and it was not counted. Fifth, the Results text gives daily smoking rate averages as "28.3%", while Table 2 gives cigarettes per day. Sixth, the UF high-school count of 2 is printed as 13.34 percent, and 2 of 15 is 13.33 percent (derived).

Neutral reading of the finding: the printed overall age mean cannot be reproduced from the printed arm means and counts. The audit makes no claim about the cause or the intent behind the table value.

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The age row was moved out of the verdict. Both arm means are printed as the identical value 37.93, and the overall SD reconciles, which points to a copied cell rather than a computational defect. A transcription error of this kind is a benign explanation under the review rules. It remains an unresolved discrepancy for the reader.

# Audit Report: Relations of magnesium intake to cognitive impairment and dementia among participants in the Women's Health Initiative Memory Study

- Work ID: `nutr-pmc6858129`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjopen-2019-030052`
- PMCID: `PMC6858129`
- Journal: BMJ Open (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6858129` (`jats_xml`): full text of the PubMed Central record for PMC6858129, cached as JATS XML for this review.
- Design: a prospective cohort of women from the Women's Health Initiative Memory Study (WHIMS), followed for mild cognitive impairment (MCI) and probable dementia (PD). Total magnesium intake is divided into quintiles in Table 1 and Table 2; dietary magnesium is divided into quintiles in Table 3.
- Printed sample sizes: the Results give 7,479 WHIMS participants, 1,006 excluded and 6,473 analysed. The Table 1 quintile sizes are 1,294, 1,295, 1,295, 1,295 and 1,294, which sum to 6,473. The Model 2 analysis is printed with n = 6,183.
- Supplementary tables and the supplementary figure were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages in Table 1, the hazard ratios and 95% confidence intervals in Table 2 and Table 3, and the counts in the Results text. Quoted rows used in the checks:

- Table 1, race and ethnicity: "Non-Hispanic white 1040 (80.6%) 1121 (86.7%) 1160 (89.6%) 1194 (92.4%) 1168 (90.5%)".
- Table 1, college education: "Received college education or above 622 (48.3%) 698 (54%) 795 (61.5%) 817 (63.1%) 829 (64.4%)".
- Table 1 footnote: "Chi-squared test (categorical variables) and one-way analysis of variance (continuous variables) for subgroup differences."
- Table 2, MCI/PD, Model 2, quintile 3: "0.69 (0.53 to 0.91)", the estimate quoted in the Results text.
- Results text: "765 (11.8%) out of 6473 participants developed MCI/PD."

## Deterministic Forensic Verification

The bundle contains 37 sealed kernel checks. Twenty-eight reproduce within printed precision, and nine are sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY discrepancies. The twenty-eight clean checks are: four Table 1 blocks (region, hormone therapy arm, hormone therapy status, smoking status), all of which reproduce on the printed quintile sizes; the family history and medication use rows; the race and ethnicity rows for Hispanic/Latino and Other, which reproduce; and twenty hazard ratios, ten from Table 2 and ten from Table 3, which pass the log-ratio midpoint check.

Across the Table 1 rows that the checks cover, 135 printed percentages were recalculated as count divided by the printed quintile size, rounded half-up to the printed number of decimals. Of these, 108 reproduce (80.0%) and 27 do not (20.0%). The 27 mismatches sit in nine rows: non-Hispanic white (4 of 5 quintiles), Black or African-American (1), 7+ alcohol drinks per week (2), prevalent diabetes (1), prevalent cardiovascular disease (5), prevalent cancer (1), treated high cholesterol (5), history of hypertension (5), and college education (3). The largest gap between a printed percentage and its recalculated value is 0.49 percentage points, in the history of hypertension row, quintile 1 (printed 38.9%; recalculated 38.41%).

The nine failing rows are sealed. Each is a separate check on one row, with five counts, five printed percentages and five printed quintile sizes. The race rows are the least clear-cut. The four race counts sum to 1,290, 1,293, 1,294, 1,292 and 1,290 by quintile, which are below the printed quintile sizes. Their percentages reproduce on these sums, which suggests that participants with missing race were dropped from the percentage denominator. The paper does not print that denominator or a missing-race row. The Hispanic/Latino and Other rows reproduce on the printed sizes and are sealed as clean checks, so only the non-Hispanic white and Black rows are sealed as discrepancies.

The hazard ratios were checked with the log-ratio midpoint mode. All 48 ratios in Table 2 and Table 3 pass, with no point outside its interval and no asymmetry impossibility. Twenty were sealed under the per-table cap. The significance stars were not sealed, because the kernel has no star-level test. The footnote defines the symbols as upper bounds (* for P<0.05, ** for p<0.01), so a symbol stays true when p is smaller than its bound. Using the printed intervals, four symbols are weaker than the CI-implied Wald p value would allow: Table 2 MCI/PD Model 1 quintile 4 (printed *, p between 0.0034 and 0.0084); Table 2 MCI/PD Model 1 quintile 5 (printed *, p between 0.0026 and 0.0070); Table 2 MCI Model 1 quintile 3 (printed **, p between 0.0002 and 0.0007); and Table 2 MCI Model 2 quintile 3 (printed *, p between 0.0041 and 0.0085). None of the four is a false statement under the footnote, so they are observations and not discrepancies.

One Table 1 symbol was also examined. The history of hypertension row is marked NS. The footnoted chi-squared test on the printed counts and the full quintile sizes gives p = 0.043 (derived), below 0.05. The printed percentages in this row imply smaller denominators that the paper does not print, and across the denominators they allow p runs from about 0.045 to 0.056 (derived). The NS mark therefore cannot be settled from the printed values and is unsealed; the percentage mismatch in the same row is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how a printed percentage is recalculated from its count and the printed quintile size, and where the nine rows diverge. The sensitivity question is whether a different denominator would reproduce the printed percentages. For each failing row, a single denominator per column was tested. Each column has a range of integer denominators that reproduces its printed value, but the ranges differ between columns, so no single common denominator explains a whole row. The race rows are the exception: the block sums reproduce all of their percentages. Values derived by the reviewer are the recalculated percentages, the block sums, the feasible denominator ranges and the CI-implied p values. Printed values are the counts, quintile sizes, percentages, hazard ratios, intervals and stars. No value was read from a figure.

## Falsification Checks & Alternative Explanations

For each sealed discrepancy, the falsification fields record that the table footnotes give only test names, significance symbols and abbreviations, with no per-row denominator. The only missing-data wording in the paper is the cohort exclusion of "missing or extreme body mass index (BMI) values (BMI <15 or >50 kg/m2)", which is applied before analysis and concerns BMI, not the listed rows. The alternative explanation for the binary rows is column-specific missingness for each covariate. The paper gives indirect support for it: Model 2, which adds these covariates, is printed with n = 6,183 against 6,473 in Model 1, a loss of 290 that is consistent with missing covariate values (derived). No table note links that loss to the Table 1 rows, and no reduced denominator is printed for any row, so the explanation cannot be confirmed from the paper. The alternative explanation for the race rows is the block-sum denominator described above, which is consistent with the data but also not disclosed.

For the clean hazard-ratio checks, the falsification is the log-ratio midpoint check itself, with the Table 2 footnote describing the Model 1 adjustment set as the methods quote. No anomaly was found in any of the 48 ratios.

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages, hazard ratios and Results text figures in Tables 1 to 3. It does not cover the cohort data, the magnesium intake estimates, the dietary supplement questionnaire, or the model specifications beyond the printed footnotes. The overall verdict is FINDING_CONFIRMED because nine Table 1 rows fail the printed-denominator check. The headline impact is recorded as does_not_affect_headline, because these are descriptive baseline percentages, and the hazard ratios that carry the main comparisons are internally consistent. The four star symbols are unsealed because they remain true under the footnote's definitions. The NS mark on the hypertension row is unsealed because its denominators are not printed. No statement is made here about the causal interpretation or clinical relevance of the findings.

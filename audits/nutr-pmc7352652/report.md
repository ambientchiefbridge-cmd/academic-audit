# Audit Report: Association of Allostatic Load with All-Cause and Cancer Mortality by Race and Body Mass Index in the REGARDS Cohort.

- Work ID: `nutr-pmc7352652`
- Track: `nutrition-epi`
- DOI: `10.3390/cancers12061695`
- PMCID: `PMC7352652`
- Journal: Cancers

## Target Work & Canonical Source Anchors

- `pmc_pmc7352652` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7352652&retmode=xml` (SHA-256: `7df6f771d5c5e7052cec29e218de3d11bdd30dbaad23a2211010f73a66af8e20`)

The target is a 2020 Cancers article on allostatic load and mortality in the REGARDS cohort, with participants stratified by race. The analysis has N = 29,701 participants, with 4,622 printed all-cause deaths and 1,237 printed cancer deaths. Table 1 stratifies baseline characteristics by race, Table 2 by high (3 or more biomarkers, N = 11,280) versus low allostatic load (N = 18,421), Table 3 gives multivariable Cox hazard ratios overall and by race, Table 4 by BMI group, Table 5 by age group, and Table 6 by individual allostatic load component. The article has no supplement in the cached record and one figure, which was not read.

## Audited Claims & Verbatim Quotes

Four hazard-ratio cells were sealed as checks. Each quote was extracted with the desk quote tool and matches the JATS source:

- Table 6, overall, albumin, all-cause mortality, high vs low: "1.44 (1.31, 1.59)".
- Table 6, overall, creatinine, all-cause mortality, high vs low: "2.10 (1.93, 2.28)".
- Table 3, Model 4, Black participants, cancer mortality: "1.06 (0.99,1.13)".
- Table 4, Model 4, normal BMI, all-cause mortality: "1.29 (1.23, 1.35)".

The methods statement used for every check is the table title phrase "Multivariable Adjusted Cox Proportional Hazards Models". The Table 2 footnote states that p-values come from chi-squared, t-test or Kruskal-Wallis tests, and the Table 3 footnote states that models are adjusted for age, race, sex, education, income, smoking status, physical activity and alcohol consumption.

## Deterministic Forensic Verification

Scope. Every ratio-with-interval cell in Tables 3, 4, 5 and 6 was scanned. That is 180 cells in total. 37 cells have a ratio of upper to lower bound below 1.02 and were treated as containment-only (for example the per-unit component hazard ratios printed as 1.00 (1.00, 1.00)). The remaining 143 cells were tested by comparing the log-scale interval midpoint with the printed estimate. None of the 143 cells differs from its printed estimate by more than the 0.0100 tolerance, which is two half-units at two decimals.

Sealed checks. Four cells with log-scale interval width above 0.05 were sealed with the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode. The derived midpoints are 1.4432 for 1.44 (1.31, 1.59); 2.0977 for 2.10 (1.93, 2.28); 1.0577 for 1.06 (0.99, 1.13); and 1.2886 for 1.29 (1.23, 1.35). Each rounds to its printed estimate. Rows run: 180 ratio cells scanned, 143 substantive cells tested, 4 sealed checks, 0 missed.

Rows near the threshold. The two cells below are within tolerance but close to it. They were not sealed.

- Table row with printed 1.14 (1.09, 1.21); derived midpoint 1.1484; gap 0.0084 against tolerance 0.0100.
- Table row with printed 0.88 (0.65, 1.17); derived midpoint 0.8721; gap 0.0079 against tolerance 0.0100.

Discrepancies not counted. These are recorded here and are not findings under the review rules.

Overall all-cause deaths. Table 3 and Table 6 print 4,622 all-cause deaths overall. The race split in Table 3 gives 2,055 Black plus 2,607 White, which is 4,662. The age split in Table 5 gives 1,106 plus 3,556, which is 4,662. The BMI split in Table 4 gives 1,414 plus 3,248, which is 4,662. The three splits agree with each other and imply an overall count of 4,662, which is 40 more than the printed 4,622. The printed overall cell is contradicted by the other cells, so it is recorded here as a single-cell discrepancy. The cancer death counts reconcile: 513 plus 724 equals 1,237, and 320 plus 917 equals 1,237.

White cancer deaths. Table 6 prints 704 white cancer deaths. Table 3 prints 724, and 1,237 minus the Black count of 513 gives 724. The Table 6 cell is contradicted by Table 3 and by the overall total, which implies 724.

Table 2 percentages. Table 2 has 52 printed percentages, one per variable level and group. Thirteen of them sit outside their rounding bound at the printed decimal place. Each gap is between 0.02 and 0.08 point, which is under the 0.2-point threshold for non-findings. The printed values are listed here and were not counted:

- Female, low AL: count 10,088 over group total; printed 54.7 percent, recomputed 54.7636 percent (gap 0.0636 point).
- Black, high AL: count 5,454 over group total; printed 48.3 percent, recomputed 48.3511 percent (gap 0.0511 point).
- Black, low AL: count 6,770 over group total; printed 36.7 percent, recomputed 36.7515 percent (gap 0.0515 point).
- Stroke Belt, high AL: count 3,980 over group total; printed 35.2 percent, recomputed 35.2837 percent (gap 0.0837 point).
- Stroke Buckle, low AL: count 3,956 over group total; printed 21.4 percent, recomputed 21.4755 percent (gap 0.0755 point).
- Non-Belt, high AL: count 5,039 over group total; printed 44.6 percent, recomputed 44.6720 percent (gap 0.0720 point).
- Non-Belt, low AL: count 8,157 over group total; printed 44.2 percent, recomputed 44.2810 percent (gap 0.0810 point).
- Income >=75k, low AL: count 3,537 over group total; printed 19.23 percent, recomputed 19.2009 percent (gap 0.0291 point).
- Income 35-74k, high AL: count 3,040 over group total; printed 26.9 percent, recomputed 26.9504 percent (gap 0.0504 point).
- Education some college, low AL: count 4,965 over group total; printed 26.9 percent, recomputed 26.9529 percent (gap 0.0529 point).
- Education <high school, high AL: count 1,913 over group total; printed 16.9 percent, recomputed 16.9592 percent (gap 0.0592 point).
- Education <high school, low AL: count 1,797 over group total; printed 9.7 percent, recomputed 9.7552 percent (gap 0.0552 point).
- Smoking never, high AL: count 4,811 over group total; printed 42.6 percent, recomputed 42.6507 percent (gap 0.0507 point).

I did not test a single alternative denominator that would reproduce all thirteen cells, so the cause is not identified. Every Table 2 group count sums to the stated group total of 11,280 or 18,421.

Sample size. The race splits sum to 29,700 (12,224 Black plus 17,476 White), one below the stated N of 29,701. The age and BMI splits also sum to 29,700. The Table 2 race counts (5,454 plus 6,770 = 12,224) match the Table 3 Black N.

Chi-squared p-values. Recomputing the Table 2 tests from the printed counts gives p = 0.0097 for region (printed 0.009), p = 0.1496 for sex (printed 0.149), and p below 0.0001 for race. The printed values look truncated rather than rounded, and the decisions are unchanged, so they are recorded and not counted.

Table 1 and Table 2 means. Means and SDs with n above 10 at one decimal fall under the non-substantive GRIM-type rule, so they were not counted.

Counts. Table 2 cells tested: 52. Table 2 cells outside rounding: 13. Ratio cells scanned: 180. Sealed checks: 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a Cox hazard ratio with a symmetric log-scale interval, the printed estimate should equal the exponential of the mean of the log bounds. The check asks whether the printed estimate and printed bounds are arithmetically compatible. The tolerance is two half-units at the printed decimal, which is 0.0100 at two decimals, and a row is flagged only when the derived and printed values differ by more than that amount.

Derived values used: the four midpoints listed above, the 143 substantive cell differences, and the Table 2 recomputed percentages (count divided by the group total). Printed values used: the hazard ratios and bounds, the counts, and the printed percentages.

The overall death count is the only single-cell discrepancy where a count would change. Its counterfactual value is 4,662, the value implied by the three splits. Under that value the Table 3 and Table 6 all-cause overall cells would reconcile. The white cancer cell in Table 6 would reconcile at 724. Neither change affects any sealed check, because the sealed checks use hazard ratios and not death counts.

No figure value was read or used. The sensitivity statement is limited to the midpoint tolerance and the two implied counts above.

## Falsification Checks & Alternative Explanations

The main benign alternative for the midpoint test is that some intervals are not symmetric on the log scale, for example profile-likelihood intervals. The article's methods statement names Cox proportional hazards models but does not name the interval method in the text read here. Symmetry is therefore assumed. None of the four sealed rows shows a mismatch, so the assumption does not change any sealed result.

For the death counts, a benign alternative would be that the overall all-cause count excludes some participants who died and were removed from one split. That would not explain the three splits agreeing with one another at 4,662 while the printed overall is 4,622. It is recorded as a discrepancy rather than attributed to an exclusion, since the article does not state one.

For the Table 2 percentages, the alternative is a slightly different group total from a missing-data rule. The article states no such rule, and the gaps are all under 0.1 point, so they are recorded and not counted.

For the chi-squared p-values, the alternative is a different test (for example an ordinal trend test) or a continuity correction. A Yates-corrected sex test gives p = 0.153, which is further from the printed 0.149, so the correction does not explain the printed value.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the four sealed midpoint checks on hazard-ratio intervals. It does not verify the REGARDS cohort construction, the allostatic load score definition, the biomarker thresholds, the covariate coding, the follow-up, or the death ascertainment. The Table 2 percentage gaps and the Table 3, Table 5 and Table 6 death-count discrepancies are recorded in this report and are not counted toward the verdict. The one figure was not read. No supplement exists in the cached record. The results describe internal arithmetic in the printed tables only.

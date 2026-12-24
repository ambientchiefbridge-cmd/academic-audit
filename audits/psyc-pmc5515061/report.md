# Audit Report: High self-reported non-adherence to antiretroviral therapy amongst adolescents living with HIV in Malawi

- Work ID: `psyc-pmc5515061`
- Track: `psych-behavior`
- PMCID: `PMC5515061`
- Journal: as recorded in the bundle work metadata

## Target Work & Canonical Source Anchors

- `pmc_pmc5515061` (`jats_xml`): PMC full-text JATS record for PMC5515061 (the cached `PMC5515061_fullText.xml`). The study is a cross-sectional survey of 519 adolescents aged 12 to 18 living with HIV, recruited at two clinics in Malawi, with self-reported adherence over a 7-day recall. The Abstract, Table 1 (participant characteristics by adherence), Table 2 (unadjusted and adjusted odds ratios), Table 3 (multivariable logistic model), and Table 4 (self-reported barriers, Fisher's exact test) are the printed tables examined. The precheck run found no retraction, expression of concern, or public-scrutiny notice, and no supplement in the cache. Figures were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The Abstract states: "Of the 519 participants, 153 (30%) reported having missed ART doses within the past week, and 234 (45%) in the past month." Those two counts are the paper's prevalence claims. The Abstract also states that the factors "independently associated with missing a dose in the past week" are alcohol use (OR 4.96, 95% CI [1.41-17.4]), a missed clinic appointment (OR 2.23, 95% CI [1.43-3.49]), and witnessed or experienced violence (OR 1.86, 95% CI [1.08-3.21]). The Results state the depression finding as "AOR 1.7, 95% CI [1.08-2.70], p = 0.02". The Discussion gives the violence estimate as "AOR (95% CI), 1.86 (1.08, 3.22)". The Table 1 footnote reads "Fisher's exact test." for the alcohol row, and the Methods state: "Chi-square test or two-sample t-test was used to explore the association between potential factors and ART adherence."

## Deterministic Forensic Verification

Rows run. Table 1 has 15 categorical blocks with a printed p-value, and I recomputed each one. Table 2 has unadjusted and adjusted ORs with CIs, and I screened all 96 printed OR-CI pairs in Tables 2 and 3 for log-scale midpoint symmetry. Table 3 has 6 rows, and I compared each printed p-value with a Wald test from its printed OR and CI. Table 4 has 24 rows with Fisher p-values, and I recomputed each one from the printed counts.

Rows sealed. There are 17 sealed checks: 15 Table 1 contingency checks (chk-1 to chk-15, all REPRODUCED_CLEAN), one finding on the Abstract percentage (chk-16, CONTINGENCY_MARGIN_IMPOSSIBILITY) and one finding on the regimen counts in the Results text (chk-17, CLAIM_CONSISTENCY_MISMATCH). The 15 Table 1 checks reproduce from the printed counts with uncorrected Pearson chi-square, or with Fisher's exact test for the alcohol row. The Table 2 odds-ratio rows were not sealed, as explained below. The printed Table 1 p-values are uncorrected: Yates' correction would give 0.697 for gender where the table prints 0.63.

Table 1 recomputed p-values, printed in parentheses: gender 0.6267 (0.63), years on ART 0.0919 (0.09), school grade 0.3190 (0.32), income 0.5381 (0.54), home location 0.1004 (0.10), caregiver type 0.0530 (0.053), travel time 0.9891 (0.99), family deaths 0.0349 (0.03), violence 0.0002 (0.0002), missed clinic under 0.0001 (<0.0001), alcohol Fisher 0.0032 (0.003), efavirenz 0.3222 (0.32), second-line ART 0.7038 (0.70), WHO stage 0.7800 (0.78), HIV immunological class 0.2313 (0.23). Every printed percentage I checked reproduces at its printed precision from the counts over the non-missing denominators.

Table 2 unadjusted ORs recomputed from the Table 1 counts with Wald intervals (not sealed): missed clinic 2.417 [1.588, 3.679] p < 0.001, violence 0.399 [0.243, 0.656] p = 0.0003, alcohol 0.177 [0.054, 0.583] p = 0.0044, family death 0.615 [0.391, 0.968] p = 0.036. These match the printed 2.42 [1.59-3.68], 0.40 [0.24-0.66], 0.18 [0.05-0.58] and 0.62 [0.39-0.97] with their printed p-values. The Table 2 unadjusted ORs were not sealed. The verbatim quote renders each upper confidence bound after a hyphen, and the binding gate rejects a bound that follows a hyphen, so those rows cannot be bound to their printed cells. The CDRS-R unadjusted OR (1.71 [1.08-2.70], p 0.02) has no 2x2 counts printed. Its Wald p-value is 0.0217 with a rounding range of 0.0201 to 0.0234, so it reproduces within precision.

Table 3 Wald p-values from printed OR and CI: missed clinic under 0.001 (computed 0.0004), self-efficacy 0.04 (0.0386), witnessed violence 0.03 (0.0255), age 0.60 (0.61, rounding range 0.53-0.69), female 0.79 (0.78, range 0.75-0.80) all reproduce. Alcohol use (OR 4.96, CI 1.41-17.44) prints p = 0.02, but the Wald value is 0.0126, with a rounding range of 0.0124 to 0.0128, which lies outside the printed-precision interval for 0.02. This row was not sealed. The paper does not state the test used for Table 3 p-values. A likelihood-ratio test or an exact method would give a different value for a sparse cell with 9 and 4 observations, so the discrepancy depends on an unstated method and is not treated as a finding.

Rows near the 0.05 threshold. Table 2 self-efficacy (unadjusted 1.47 [1.00-2.17], p 0.05; adjusted 1.48 [1.00-2.19], p 0.05) has Wald values of 0.0513 and 0.0499, with rounding ranges 0.0471 to 0.0556 and 0.0460 to 0.0542. Both reproduce within printed precision and sit on the threshold, so they were not sealed as findings. The CDRS-R depression row (1.71 [1.08-2.70], p 0.02) has a Wald value of 0.0217 and a rounding range of 0.0201 to 0.0234, which reproduces. The BDI score row (1.02 [1.00-1.05]) has a rounding range from 0.013 to 0.319 because its printed OR and CI carry only two decimals, so that row is uninformative and was not sealed.

Table 4 Fisher p-values: each of the 24 rows reproduces from its counts, with the non-adherent and adherent "no" cells derived from the Table 1 group totals of 153 and 366. I did not seal these rows, because two cells in each 2x2 table are derived rather than printed.

Abstract percentage (sealed as a finding, chk-16). The Abstract reports 153 (30%) of 519 participants. 153 / 519 = 29.48%, which rounds to 29%, not 30%. The gap is 0.52 points against a half-unit tolerance of 0.5, so it is outside the kernel's rounding tolerance. Its tier is tier3_minor_rounding, and I judged it does not affect the headline finding. The Results text repeats the same 153 (30%).

Regimen counts (sealed as a finding, chk-17). The Results text states: "There were 451 (87%) participants on 1st line ART regimens, and 69 (13.3%) on 2nd line regimens." These sum to 520, one more than the 519 participants. Table 1 prints 450 participants not on a second-line regimen and 69 on one, which sum to 519. The tier is tier2_table_arithmetic, and the finding does not affect the headline.

Other values checked. The Discussion's violence estimate of 1.86 (1.08, 3.22) differs from Table 3's 1.86 [1.08-3.21] in the last printed digit of the upper bound. The matched-claim tolerance is the sum of the two half-units, 0.01, which accepts this difference, so it is inside tolerance and was not sealed. All 96 printed OR-CI pairs in Tables 2 and 3 pass the log-scale midpoint symmetry test.

Implied missing denominators. Several Table 1 blocks sum to fewer than 519 non-missing participants, and the printed percentages use those smaller denominators: income 495 (24 missing), HIV immunological class 469 (50 missing), missed clinic 510 (9), years on ART 514 (5), WHO stage 516 (3), travel time 518 (1). The paper does not state these missing counts. Because the percentages reproduce with the smaller denominators, I did not treat the gaps as discrepancies. A check that needs an undeclared count would test nothing.

Not decided. The Results text prints 28.8% versus 10.0% for violence by missed visit without counts. No whole count out of the Table 1 totals of 128 and 382 rounds to either value (37/128 = 28.9%, 38/382 = 9.9%, 39/382 = 10.2%). The sentence does not say which violence variable or denominators were used, so missing responses could explain the values. The alcohol comparison in the same paragraph, 1.6% versus 2.6%, is consistent with 2/128 and 10/382. The past-month figure of 234 (45%) reproduces from 519 (45.1%). The Results mean age of 14.5 (SD 2) years is not comparable with the Table 1 median of 14 (IQR 13 to 16).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the variables and tables examined. The two failing items are the Abstract percentage and the regimen counts. For the regimen counts, replacing 451 with the Table 1 value of 450 restores the total of 519. For the Abstract percentage, had the printed value been 29%, or 29.5%, the kernel would reproduce it. For a printed 30%, the denominator would need to lie between 502 and 518. The sentence states 519, so no other denominator is stated.

The alcohol Table 3 p-value would be consistent with the printed OR and CI if the test were a likelihood-ratio test or an exact method, which the paper does not name. The rounding range under the Wald test is 0.0124 to 0.0128, so a printed 0.01 would have matched it. The row is therefore a candidate that depends on the choice of test, and it is not sealed.

## Falsification Checks & Alternative Explanations

For the Abstract percentage, the benign alternatives were rechecked. Double rounding (29.48 to 29.5, then to 30) reproduces the printed value. This explanation is not listed as a non-finding, so the check was sealed. A different denominator in the range 502 to 518 would also produce 30%, such as 510, the missed-clinic count. The sentence states 519, so these alternatives are not the stated basis.

For the regimen counts, a third regimen group or missing entries would lower the sum, not raise it above 519, and the text describes no overlap between first-line and second-line treatment. The printed 87% does not decide between 450 and 451, since both round to it.

For the Table 3 alcohol p-value, the alternatives were a likelihood-ratio test and an exact logistic test. Either could give 0.02 with sparse cells, but the paper does not state which was used. The row was left unsealed for that reason.

For the Discussion's violence upper bound, the rounding alternatives were checked. A true value of about 3.215 rounds to 3.21 or 3.22 depending on convention, so the difference is within tolerance.

For Table 1, the missing-denominator alternatives were checked. Each percentage reproduces with the non-missing count as denominator, so no printed percentage requires a count the paper omits.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the Abstract, Tables 1 to 4, and the Results and Discussion restatements. It is an internal-consistency check. It does not refit the logistic models, and the underlying patient-level data were not available. Table 4 rows were checked by hand and were not sealed, because two cells in each 2x2 table are derived from group totals. Three items are not decided by the printed numbers: the Table 3 alcohol p-value depends on an unstated test, the violence-by-visit percentages have no printed denominators, and the implied missing denominators in Table 1 are not declared. The verdict is FINDING_CONFIRMED because one Abstract percentage and one pair of regimen counts fail their kernel checks. Neither changes the reported associations. The 15 Table 1 checks reproduce.

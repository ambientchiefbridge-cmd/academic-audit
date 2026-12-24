# Audit Report: Fine particles in homes of predominantly low-income families with children and smokers

- Work ID: `appl-pmc5435241`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0177718`
- PMCID: `PMC5435241`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2017 household study of indoor fine particle counts, with first author Neil E Klepeis and five listed authors. The canonical source is the JATS XML full text, `pmc_pmc5435241`, retrieved as a JATS XML record with SHA-256 `3b95826d0414e7a227880deafc22b5b0b7cee46cd3de52022d79a346b3f2d6af`. The study links to ClinicalTrials.gov record NCT01634334, retrieved as `ctgov_nct01634334` with SHA-256 `e0d88abb19441ff92306a1adf6e2be07c95492639af866dba13c24bb76762d8d`.

The precheck records 5 tables, 5 figures, 5 supplement files and one handling editor. The editorial timeline is received 2016-09-08, accepted 2017-04-28 and published 2017-05-17. Table 1 describes the analytic household sample of n = 262. Tables 3, 4 and 5 use n = 193 homes. Table 1 states in footnote b that the denominator for percentages is the total number of households, n = 262.

The precheck found zero running-text test statistics (`nhst_scanned=0`), so the statistics were located in the table cells. Those cells were read directly, and the checks below are built from them. The registry was not compared with the paper's outcomes; the registry_diff check was not run.

## Audited Claims & Verbatim Quotes

Table 1 reports household and parent or child counts with percentages. The quoted row for smoking reads "Anyone smoked tobacco or e-cigs in home, past 7 days 91 (34.6%)". The family income block reads "Family Annual Income less than $10,000 56 (21.3%)" and continues through "$80,000 or more 16 (6.0%)". The parent education block reads "EP education, years completed <12 years 44 (16.9%) 12 years 49 (18.8%) >12 years 168 (64.2%)".

Table 3 compares indoor smoking groups with a printed total row reading "TOTAL 193 44 149". The Table 3 footnote states that the p-values come from a test of equal proportions using prop.test() unless marked, that marks # indicate Fisher exact tests, and that marks ¶ indicate chi-squared tests. The # mark is printed on the gas heater, central air and air purifier rows. Table 3 also prints mean and standard deviation pairs for room volume, levels, rooms, doors leading outside, bedrooms and bathrooms.

The claims audited are that the counts in each row sum to the stated denominator, that the printed percentages reproduce from those counts, that the printed p-values reproduce from the printed counts under the stated test, and that the printed subgroup means and standard deviations conserve to the overall row.

## Deterministic Forensic Verification

Twenty-five checks were sealed. Each one was run through the forensic kernel, and each kernel verdict matched the verdict claimed in the proof.

Reproduced checks: the children, adults, parent age, parent race and ethnicity, child age and child race blocks of Table 1 each sum to 262 and reproduce every printed percentage. The Table 3 total of 193 equals 44 plus 149. The Table 3 roadway block reproduces its row totals, column totals and chi-squared p-value of 0.423. The six Table 3 continuous rows (room volume, levels, rooms, doors, bedrooms, bathrooms) conserve to their overall means and pooled standard deviations within the printed rounding.

Discrepancies sealed as FINDING_CONFIRMED with severity tier 2: the parent education counts 44, 49 and 168 sum to 261, not 262, and the printed 64.2% does not reproduce from any integer count at 261 or at 262. The family income counts 56, 46, 47, 37, 27, 16, 10, 9 and 16 sum to 264, not 262, and five printed percentages (21.3, 17.4, 14.0, 10.2 and 6.0) have no integer count at n = 262. The printed 34.6% for 91 households is 34.7% at n = 262.

Table 3 percentage discrepancies sealed: the hookah no-smoke row prints 1.4%, but 2 of 149 is 1.3%. The electric appliance row prints 93.2% overall and 93.9% for no smoking, but 179 of 193 is 92.7% and 139 of 149 is 93.3%. The window fan row prints 28.3%, 37.2% and 25.7%, but 54 of 193 is 28.0%, 16 of 44 is 36.4% and 38 of 149 is 25.5%.

Table 3 p-value discrepancies sealed: the central air p prints 0.030 with the Fisher mark, but Fisher exact gives 0.0063; the Yates-corrected test gives 0.0142 and the uncorrected chi-squared 0.0078. The Results text repeats p = 0.030. The air purifier p prints 0.765, against Fisher exact 0.7632. The gas heater p prints 0.769, against Fisher exact 0.7684 and Yates 0.7217. The home type p prints 0.334, against 0.3327 from the uncorrected chi-squared on the 3 by 2 table. In every case the significance decision is unchanged, so these are magnitude mismatches and not decision flips. The gas heater and home type gaps are very small (0.0006 and 0.0013).

The electric appliance and window fan p-values (0.722 and 0.198) differ from the values computed at 44 and 149 homes (0.8384 and 0.2229), but both reproduce at the denominators implied by the printed percentages: 40 of 44 and 139 of 148 gives 0.7219, and 16 of 43 and 38 of 148 gives 0.1984. The p-values are therefore consistent with the percentages, and the finding for those rows is the unstated denominator.

One text discrepancy is sealed: the Results text gives hookah smoking as 0.8% of homes without indoor cigarette smoking, while Table 3 prints 2 (1.4%) for that cell and 2 of 149 is 1.3%.

Counts run and sealed. Table 1 has 43 count rows: 37 rows in eight blocks plus the single smoking row, and five binary rows. All 43 were summed in Python. The 38 rows in the eight blocks and the smoking row were sealed inside nine contingency checks. The five binary rows (parent female 250 at 95.4%, single parent 97 at 37.0%, biological mother 222 at 84.7%, employed 104 at 39.7%, child female 125 at 47.7%) reproduce within half a unit and were not sealed separately. Table 3 has 27 count rows with printed percentages in three columns. All 27 rows were summed and percent-checked in Python, three rows miss, and those three rows were sealed. Table 3 has 18 printed p-values on count rows. Five were sealed (roadway, home type, central air, air purifier, gas heater). Thirteen were recomputed in Python. The electric appliance and window fan rows are described above. Nine reproduce within half a unit under the test of equal proportions: marijuana, incense or candles, burn food, gas or propane cooking, spray products, vacuum or dust, open window, open exterior door and exhaust fan. The e-cigarette and fry or sauté rows sit at the half-unit boundary and were not sealed. The six continuous rows print p-values of 0.841, 0.406, 0.309, 0.048, 0.138 and 0.054. Their rounding boxes were computed from the printed means and standard deviations, and each printed p lies inside the box, so none is a finding. They were not sealed because the nhst check needs a t statistic that the paper does not print.

Table 4 and Table 5 print beta, standard error and p-values. For every row, the printed p lies inside the range allowed by the rounded beta and standard error (t reference, 191 and 182 degrees of freedom). These were run by script and not sealed. The Table 4 overall p for home type (0.066) differs from the 0.037 that r2 = 0.034 implies under an ordinary F test with 2 and 190 degrees of freedom; the paper does not state which overall test was used, so this is recorded as inconclusive. The adjusted R-squared in Table 5 (0.314 printed) is consistent with R-squared 0.35, n = 193 and ten predictors, which gives 0.3143 by hand, but no kernel mode checks it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The income sum is 264, two more than the stated 262. No single change of up to three in one income count closes the sum and reproduces all nine printed percentages at n = 262. Missing responses would lower the sum, so they cannot produce a sum above 262 from 262 households. The parent education sum is 261, one below 262. With the denominator set to 261, the printed 16.9% and 18.8% reproduce (44 and 49 of 261), but 168 of 261 is 64.4%, not 64.2%. No integer count gives 64.2% at either 261 or 262, so the 64.2% figure fails under both denominators.

The printed 34.6% for smoking reproduces only at a denominator of 263 (91 of 263 is 34.6%). The paper's footnote fixes the denominator at 262, so this alternative is ruled out by the paper.

Rounding bounds. Percentages are printed to one decimal, so a printed value is accepted when it equals the exact value rounded to one decimal, which is a tolerance of 0.05 points. P-values are printed to three decimals, a tolerance of 0.0005. The reported discrepancies all exceed these tolerances. For the continuous p-values, the rounding boxes computed from printed means and standard deviations were: room volume 0.8407 to 0.8483 (printed 0.841), rooms 0.1335 to 0.3367 (printed 0.309), doors 0.0039 to 0.1130 (printed 0.048), bedrooms 0.0206 to 0.2898 (printed 0.138), bathrooms 0.0040 to 0.4061 (printed 0.054) and levels 0.0000 to 1.0000 (printed 0.406).

## Falsification Checks & Alternative Explanations

Alternative denominators. For income and parent education, denominators from 259 to 266 were rerun through the contingency kernel. No denominator reproduces all printed percentages. Income reproduces at best seven of nine rows, and only at 265, which the footnote rules out; education reproduces two of three rows at 261. The footnote fixes n = 262, which also rules out these alternatives.

Alternative tests. For each Table 3 two-by-two row, the three candidate tests were rerun: Yates-corrected chi-squared, uncorrected chi-squared, and Fisher exact two-sided. The central air, air purifier and gas heater p-values fail under every candidate, so the mismatch does not depend on which test the paper used. Dropping one to four homes from either group for missing answers was also tried for the air purifier and gas heater rows; no such table reproduces the printed p and all three printed percentages. For central air, no such table brings any candidate up to 0.030 (the largest value is 0.025). The home type 3 by 2 table admits only the uncorrected chi-squared, which gives 0.3327 against the printed 0.334.

Missing data. The Table 1 footnote does not describe missing responses. A missing-response explanation can lower a count but cannot raise the income total above 262, so the income discrepancy is not explained by it. For education it explains the 261 sum, but the 64.2% figure still fails.

Benign explanations that remain open. The paper does not state how the family-income and parent-education categories were coded, or whether households with a missing income response were removed before percentages were computed. The findings describe what the printed numbers do and do not reproduce, and do not depend on those coding choices beyond the denominator tests above.

Row denominators. The electric appliance, window fan and hookah percentages reproduce if a few homes had no answer to those questions (for example 148 instead of 149). The Methods describe a complete-case sample only for the variables kept in model selection, so missing answers on other variables are possible. Table 3 prints 193, 44 and 149 as its totals and no row-specific denominator, so the printed percentages do not follow from the printed totals. The likely explanation is unreported missing data, not miscounting.

Test marker. The source markup attaches the Fisher mark to the gas heater, central air and air purifier p-values, so Fisher exact is the stated test for those three rows. The electric appliance and fried-food rows also have a cell below five but carry no mark; their printed p-values follow the test of equal proportions.

## Limitations & Scope of Verdict

The verdict covers deterministic arithmetic in Tables 1 and 3: counts, sums, printed percentages, row and column totals, subgroup means and standard deviations, and the printed p-values for the rows listed above. It does not assess the study's design, measurement method, causal conclusions or the headline regression result.

Tables 4 and 5 were checked only for agreement between printed beta, standard error and p; the coefficients themselves need the raw data. The supplement files were not opened in this pass. The abstract was not checked against the tables. The registry record NCT01634334 was not compared with the primary and secondary outcomes; the precheck reports that the registration was first submitted 62 days after the listed start date and that a post-completion update was made 73 days after the primary completion date. These are precheck outputs and were not sealed.

The headline_finding_impact is recorded as unclear, because the regression results on which the headline rests were not recomputed. The verdict establishes only that the flagged descriptive rows do not reproduce as printed. Figure images were not read.

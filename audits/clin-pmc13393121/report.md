# Audit Report: A 48-Week, Randomized Controlled Trial of Doravirine for Individuals With HIV and Obesity on Integrase Inhibitors and Tenofovir Alafenamide: The Do IT Study (ACTG A5391).

- Work ID: `clin-pmc13393121`
- Track: `clinical-trials`
- DOI: `10.1093/cid/ciag196`
- PMCID: `PMC13393121`
- Journal: Clinical infectious diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc13393121` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13393121&retmode=xml` (SHA-256: `dd38488ff0110dc1912701552185dd1f30e2e32e913e4fde0c4eb5fe67615700`)
- `ctgov_nct04636437` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04636437` (SHA-256: `d6bf097ffb59b43def18767cc1c3ced8b602d8ae9d7adcc653640f86269c5478`)

The target is a 48-week, three-arm, open-label randomized trial in adults with HIV and obesity who were on an integrase inhibitor with tenofovir alafenamide and emtricitabine. Participants were randomized to switch to doravirine with TAF/FTC, switch to doravirine with TDF/FTC, or continue the current regimen. The paper reports 147 randomized, 145 who initiated treatment (47, 49 and 49 by arm, printed), and 127 in the primary efficacy population (39, 45 and 43, printed). The primary outcome is percent change in body weight at week 48, estimated by linear regression adjusted for sex, race and entry weight. The source XML contains one table (Table 1, baseline characteristics) and three figures. The ClinicalTrials.gov record lists 147 as the actual enrollment and the same primary outcome, which agrees with the paper.

Values in this report are labelled as printed (stated in the source), derived (computed here from printed values), or recomputed (a statistic calculated here). No value was read off a figure image, and no figure-based estimate is used in any check.

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 count and percentage blocks, which are the only printed counts in the source that are presented as cell-level counts with percentages. The Table 1 header gives arm totals of N = 145 overall, 47 for DOR + TAF/FTC, 49 for DOR + TDF/FTC and 49 for INSTI + TAF/FTC. The blocks tested were race, gender identity, screening ART regimen, food security and BMI category. The primary-outcome estimates and treatment differences in the Results were read for arithmetic consistency only, as described below.

The primary-outcome estimates are reported in the abstract as "−0.47% (95% CI: −2.09, 1.14) for the DOR + TAF/FTC arm, −2.73% (−4.22, −1.23) for DOR + TDF/FTC, and −1.84% (−3.37, −0.30) for INSTI + TAF/FTC arm." The Table 1 header is quoted as "Overall (N = 145) DOR + TAF/FTC (N = 47) DOR + TDF/FTC (N = 49) INSTI + TAF/FTC (N = 49)."

## Deterministic Forensic Verification

Five contingency checks were run on Table 1 and each returned REPRODUCED_CLEAN. In each check the rows are categories, the columns are the three arms, and the overall column is the printed row total. The arm column sums and the overall total were checked against the printed arm and overall denominators, and every printed percentage was recomputed from its count and denominator and rounded to whole percent.

Check chk-1 covers race. The arm counts 22, 21 and 19 (White), 24, 26 and 27 (Black), and 1, 2 and 3 (other or unknown) sum to 47, 49 and 49. The overall rows 62, 77 and 6 sum to 145. All printed percentages reproduce, including 47 percent for White in the DOR + TAF/FTC arm and 53 percent for Black overall.

Check chk-2 covers gender identity with four categories. The arm columns sum to 47, 49 and 49, and the overall rows 71, 69, 2 and 3 sum to 145. Every printed percentage reproduces, including the 1 percent and 2 percent entries for the small categories.

Check chk-3 covers the screening ART regimen. The counts 39, 42 and 44 (bictegravir), 8, 6 and 5 (dolutegravir), and 0, 1 and 0 (raltegravir) sum to the arm totals of 47, 49 and 49 and to the overall rows 125, 19 and 1, which sum to 145. The printed overall raltegravir entry is "<1%" and was not tested as a number. All other printed percentages reproduce.

Check chk-4 covers food security. The table prints a Missing row of 1, 1, 0 and 0. Removing that row gives arm denominators of 46, 49 and 49 and an overall denominator of 144. With those denominators every printed percentage reproduces. The denominator of 46 for the DOR + TAF/FTC arm is derived from the printed Missing row, not printed directly.

Check chk-5 covers BMI category. The counts 4, 1 and 3 (25 to 29.9), 16, 27 and 22 (30 to 34.9), 15, 11 and 13 (35 to 39.9), and 12, 10 and 11 (40 or more) sum to the arm totals, and the overall rows 8, 65, 39 and 33 sum to 145. All printed percentages reproduce.

The primary-outcome estimates were checked for arithmetic consistency only. The difference of the printed arm estimates (−0.47 minus −1.84) is 1.37, which lies within the rounding range of the printed 1.36. The difference of −2.73 minus −1.84 is −0.89, matching the printed value. The difference of −0.47 minus −2.73 is 2.26, within the rounding range of the printed 2.25. These differences were not counted as substantive checks, because the arm estimates are covariate-adjusted least-squares means and the covariance between arms is not printed.

Discrepancies that were seen but not counted are listed here, each with the reason it was not counted. First, the nadir CD4 block does not reconcile at the column size of 49 for the DOR + TDF/FTC arm. The printed 9 (19 percent), 6 (13 percent) and 33 (69 percent) give 18.4, 12.2 and 67.3 percent at a denominator of 49. The same three entries reproduce exactly at a denominator of 48 (18.8, 12.5 and 68.8 percent, printed as 19, 13 and 69), and the three counts sum to 48. The overall nadir column sums to 144 against N = 145, and the table has no missing row for nadir CD4. The mismatch therefore disappears under a plausible undisclosed exclusion of one participant, which is not counted. Second, the HIV-1 RNA block sums to 45 of 47 in the DOR + TAF/FTC arm and to 143 of 145 overall. Its printed percentages reproduce at the full denominators of 47 and 145, so the two participants in each column fall in categories that the table does not print, and no missing count is given. Third, the fasting lipid result for LDL is printed as "−12.4 (21.2, −3.6)," where the lower bound lacks a minus sign. The bound of −21.2 is implied by the printed midpoint of −12.4, so this is a single-cell typographical omission and was not counted. Fourth, the sample-size paragraph states that 222 participants were required for 80 percent power to detect a 5 percentage-point difference with a standard deviation of 9 percent at a 2.5 percent significance level, with 10 percent inflation. Recomputed with a two-sided alpha of 0.025 and 80 percent power, the requirement is about 61.6 participants per arm before inflation, or about 67.8 per arm after a 10 percent inflation, which gives about 203 across three arms. The paper does not state its test, its allocation or its inflation formula, so the difference is an unstated assumption and was not counted. Fifth, the paper reports 98 percent power for the reduced sample of 45 per arm at a standard deviation of 5.3. The recomputed power under the same normal approximation is 98.7 percent. The printed value appears to be truncated, which is not counted. The recomputed power for a 3.5-point difference with the same inputs is 81.4 percent, which is consistent with the printed 80 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the arm denominators used in the checks. The 147 randomized and 145 initiated participants are printed. The 127 in the primary efficacy population are printed (39, 45 and 43 by arm). The Table 1 arm totals of 47, 49 and 49 are printed and sum to 145. The food-security denominators of 46 and 144 are derived by removing the printed Missing row.

The sensitivity of the reconciliations to the denominator choice can be stated from the kernel tolerance, which flags a whole-number percentage only when the derived and printed values differ by more than two half-units, that is, by more than 1 percentage point. At a column size of 49 for the DOR + TDF/FTC arm, only the nadir entry of 69 percent would be flagged, because its difference from 67.3 percent is 1.7 points. The entries of 19 and 13 percent differ from 18.4 and 12.2 percent by 0.6 and 0.8 points, which is under the threshold. At a denominator of 48 all three differences are 0.5 point or less. For the food-security row, using the full column size of 47 instead of 46 for the DOR + TAF/FTC arm would flag the high-security entry, because 30 of 47 gives 63.8 percent against the printed 65 percent, a difference of 1.2 points. The derived denominator of 46 removes that flag, and that denominator is supported by the printed Missing row. No other tested block changes under the 1-point threshold.

The primary-outcome sensitivity to the choice of interval type is not testable from the printed values, because the 97.5 percent intervals for the treatment differences are not reproducible without the covariance between arm estimates. Approximate recomputation assuming independent arms gives a half-width of about 2.55 for the DOR + TAF/FTC versus INSTI + TAF/FTC comparison, against the printed 2.56, and about 2.45 for the DOR + TDF/FTC versus INSTI + TAF/FTC comparison, against the printed 2.46. Those agreements are consistent with the printed intervals but were not counted.

## Falsification Checks & Alternative Explanations

The reconciliations test arithmetic consistency of printed numbers. They do not test whether the trial design, randomization or analysis supports the conclusions in the Discussion. The principal alternative explanation for the nadir CD4 and HIV-1 RNA discrepancies is undisclosed missing or non-categorized data, which would be consistent with the printed totals and percentages. The paper reports missing counts for food security and physical activity but not for nadir CD4 or HIV-1 RNA, so this alternative cannot be ruled out from the text. A second alternative is that the HIV-1 RNA categories were collapsed or relabelled between the analysis and the table, which the paper does not describe.

The registry record provides a check on design, not on the arithmetic. The registry lists the same primary outcome as the paper, percent change in body weight from entry to week 48, and an actual enrollment of 147, which matches the randomized count. The study start date of July 2021 and first submission date of November 2020 show that the registration was made before the trial began, so no retrospective-registration concern arises from these dates.

The paper states that the primary outcome was analyzed among participants who received at least one dose and were assessed at week 48, which gives 127 analyzed participants (printed). The paper also states, in the same Methods section, that the primary analysis analyzed participants as randomized. The denominators in the Table 1 blocks refer to the 145 participants who initiated treatment, not to the week-48 analysis set, and the two statements in the Methods are not reconciled in the text. The results in Table 1 therefore describe baseline characteristics of 145 initiated participants, and the 127 analyzed participants may differ on these characteristics. That difference was not tested.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the five Table 1 blocks listed above, each of which reconciles to its printed column totals. It does not cover the primary-outcome estimates, the adjusted models, the subgroup analyses, the safety tables, or the three figures, because the individual-level trial data and the model specifications were not available and the figures were not used. The 97.5 percent intervals for the treatment differences were checked for arithmetic consistency only.

Two of the Table 1 blocks, nadir CD4 and HIV-1 RNA, did not reconcile without an undisclosed missing or uncategorized count, and they were not counted as substantive checks. The five counted checks are therefore a subset of the Table 1 content. The verdict is REPRODUCED_CLEAN for those five checks only. It does not assert that the trial conclusions are correct or incorrect. The language in this report is neutral and describes arithmetic consistency and the printed counts only.

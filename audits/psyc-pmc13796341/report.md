# Audit Report: Feasibility and acceptability of the STEAM program, a Phase I trial in people with mild to moderate Parkinson's disease

- Work ID: `psyc-pmc13796341`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1871831`
- PMCID: `PMC13796341`
- Journal: Frontiers in Psychology (2026)

## Target Work & Canonical Source Anchors

The paper reports a two-arm, single-blinded Phase I feasibility trial of the Spatiotemporal Activity Modification (STEAM) program, delivered as ten 90-minute sessions over three weeks in an isolated (ISO, n = 21) or coupled (COU, n = 18) format. The canonical source is the PMC JATS XML for PMC13796341 (`pmc_pmc13796341`, SHA-256 `c99f6ee4b0af3cb94c034efd854d43418bf0064e74deaf60ce3c098a1d4a6bb0`). The trial registry record `NCT07697664` is listed as `ctgov_nct07697664` in the source snapshot. No figure images were read for any value in this report. Supplementary Tables S1 and S2 are cited by the text but were not available in the cached source, so nothing from them is tested here.

## Audited Claims & Verbatim Quotes

Three groups of printed statements were audited. First, the Table 1 counts and percentages for sex, race, body mass index, Hoehn and Yahr stage, falls and assistive device use. Second, the baseline group means and standard deviations for the continuous rows. Third, the omnibus F tests reported for the rating-of-perceived-exertion models in Section 3.4 and the session effect in the same section. The Table 1 falls row reads "Falls in past year (#) 3 5.36 ± 11.38 6.24 ± 14.09 4.33 ± 7.32 0.6", and its footnote 4 states that the falls count "includes only participants who reported at least one fall in the past year". The sex split reads "Female 13 (33) 7 (33) 6 (33) Male 26 (67) 14 (67) 12 (67)", with the footnote stating that p-values were calculated with "chi-square tests for categorical variables". The RPE and RPCE statistics are quoted in the checks above, each taken with the desk quote tool.

## Deterministic Forensic Verification

Rows run: 6 candidate kernel rows; 5 sealed. All five sealed checks are nhst checks on printed F statistics with their printed Satterthwaite degrees of freedom: F(3, 1416.31) = 455.87, p < 0.001 (chk-2); F(1, 35.31) = 11.71, p = 0.002 (chk-3; recomputed p = 0.00159); F(1, 36.39) = 2.21, p = 0.145 (chk-4; recomputed p = 0.1457, range 0.1453 to 0.1462 over the rounding of F); F(3, 1417.45) = 388.65, p < 0.001 (chk-5); F(9, 1418.73) = 11.55, p < 0.001 (chk-6; recomputed p = 1.2e-17). Each reproduces at the printed precision. Two of them (chk-3, chk-4) test an exact printed p value; the other three test a p < 0.001 bound.

Table 1 percentages were recomputed from the printed counts. Every printed integer percentage in the sex, race, body mass index, Hoehn and Yahr, falls and assistive device rows reproduces under standard rounding, and the categorical count sums reconcile to 39, 21 and 18. These were checked by hand and not sealed.

Sibling conservation runs on the continuous baseline rows (age, education, disease duration, comorbidities, MDS-UPDRS Part III, MDS-UPDRS total, composite physical function, FOG, Mini-BEST) conserve the printed overall mean under a complete-case assumption. They are not counted as substantive because the Table 1 footnote states that missing data were excluded and no per-row n is printed.

Discrepancies noted but not counted:
- Falls in past year row: the subgroup means 6.24 (n = 12) and 4.33 (n = 9) give a weighted mean of 5.421 (rounding range 5.416 to 5.426), against the printed 5.36. The miss is 0.056 point, under the 0.2-point never-finding threshold, and the footnote's missing-data exclusion with no per-row n is an undisclosed-denominator alternative that cannot be ruled out. It was removed from the sealed checks on review.
- The feedback line "71%" in Section 3.6 does not equal a whole-number percentage of 32 respondents (22 of 32 is 68.75 percent, 23 of 32 is 71.875 percent); it matches 23 of 32 truncated.
- The "1,125 possible observations" denominator and 99.6 percent availability in Section 2.12 do not fit the attendance arithmetic in Section 3.3 (372 attended participant-sessions of 390), so the observation unit cannot be confirmed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed F test, the p value was recomputed from the printed F and the printed degrees of freedom, and again at F plus and minus 0.005. For chk-4 (F = 2.21) the p range is 0.1453 to 0.1462, which contains the printed 0.145 at three decimals; for chk-3 (F = 11.71) the range is 0.00158 to 0.00159, which rounds to the printed 0.002. The three p < 0.001 rows are far below the bound (largest recomputed p is 1.2e-17), so no plausible change in df would move them across it.

For the uncounted falls row, holding the ISO mean at 6.24, the printed 5.36 would need a COU mean of 4.19 (derived: (5.36 x 21 - 12 x 6.24) / 9 = 4.187); neither value is printed, so these numbers only describe the size of the gap.

## Falsification Checks & Alternative Explanations

The F tests use the Satterthwaite degrees of freedom printed in the text, and the Methods state Type III ANOVA with Satterthwaite's approximation from lmerTest, so no alternative df was needed to reach agreement.

The falls-row discrepancy has two benign explanations the paper does not rule out: the size of the miss (0.056 point, under the 0.2-point threshold), and the footnote's exclusion of missing data, which could change the pooled-row denominator without a printed per-row n. Under the audit rules this is recorded as an uncounted discrepancy.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers in the JATS text and the Table 1 layout. The raw trial data, the supplementary tables and the figure panels were not available, so the exertion models are checked only at the level of their printed F statistics and p values, not their coefficients. The overall verdict is REPRODUCED_CLEAN on five sealed F-test checks. The audit does not assess the intervention's efficacy, the randomization procedure or the blinding statements, and it makes no statement about the authors' intentions.

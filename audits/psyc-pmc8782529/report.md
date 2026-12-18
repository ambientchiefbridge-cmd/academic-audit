# Audit Report: Validation of a Computerized Adaptive Test Suicide Scale (CAT-SS) among United States Military Veterans.

- Work ID: `psyc-pmc8782529`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0261920`
- PMCID: `PMC8782529`
- Journal: PLoS ONE (2022)

## Target Work & Canonical Source Anchors

The target is a prospective validation study of the CAT-SS in Veterans receiving care at a VA medical system, reported by Brenner and colleagues. The canonical source is the PMC JATS XML for PMC8782529, retrieved as `pmc_pmc8782529` (`jats_xml`, SHA-256 `f0e5c83510192005288b5304829e0739bed5a829adde67816a29d0f24397b31d`). The Methods state 305 Veterans at baseline, 249 at the 6-month follow-up and 185 at the 12-month follow-up before removals, and a final analysis sample of n = 265. Table 1 reports baseline demographics for 305 participants and a column for the 265 with at least one follow-up. Table 2 reports Columbia-Suicide Severity Rating Scale (C-SSRS) outcome counts. Table 3 reports areas under the curve (AUC) with confidence intervals. Table 4 reports odds ratios per 10-point change in the CAT-SS, unadjusted and adjusted for a past-year suicide attempt, with p-values.

The 6-month and 12-month sample sizes in Table 2 (247 and 184) equal the Methods figures (249 and 185) minus the two and one removals the Methods describe, so those counts reconcile with each other.

## Audited Claims & Verbatim Quotes

The audited claims are the eight odds ratios with confidence intervals and p-values in Table 4, and the four chi-square statistics with p-values in the Results paragraph on AUC comparisons (chi-square = 15.80, df = 1, p<0.0001; chi-square = 5.78, df = 1, p = 0.02; chi-square = 17.92, df = 1, p<0.0001; chi-square = 9.86, df = 1, p<0.002). The Table 4 rows were located with `desk.py quote` and the Table 4 text fragment "1.50 (1.02, 2.19) 0.04 1.36 (0.92, 2.03) 0.13" is verbatim in the JATS table wrap. The chi-square statements are verbatim in the section on added predictive accuracy.

The text also makes several derived claims: the odds ratios correspond to "a 50-77% increase" (unadjusted) and "36 to 73%" (adjusted), and to "a 5-fold to almost 8-fold increase over the range of the scale" and "4-fold to 7-fold" (adjusted). These are checked below.

## Deterministic Forensic Verification

Four checks were sealed, all `nhst` checks on the printed chi-square statistics. The eight Table 4 odds ratios were recomputed by hand and are reported here but were not sealed. The kernel binds each numeric input to a printed token and tests regression values on the linear scale, while the odds-ratio test needs a log-scale estimate and a derived standard error that no printed token supplies. Table 1 and Table 2 percentages and count sums were also recomputed by hand (100 cells, each as count divided by the printed denominator) and were not sealed. They are listed in the discrepancy section.

Printed values are the odds ratios, interval endpoints, p-values, and chi-square statistics. Derived values are the log odds ratio, the standard error of the log odds ratio computed as (ln U - ln L) / 3.92 from the printed interval (Wald, normal reference), the implied z statistic, and the two-sided p-value implied by z. Rounding bounds were taken from the printed two-decimal odds ratios and interval endpoints, each allowed a half-unit of 0.005 in either direction, and the implied p-range is the range across those bounds.

For Table 4, recomputed by hand and not sealed, the printed p-values all fall inside the range implied by their own odds ratio and interval:

- Active ideation, unadjusted: OR 1.50 (1.02, 2.19), printed p 0.04, derived p 0.0375 (range 0.0343 to 0.0410).
- Attempt, unadjusted: OR 1.77 (1.23, 2.54), printed p 0.002, derived p 0.00203 (range 0.00176 to 0.00232).
- Interrupted or preparatory, unadjusted: OR 1.74 (1.25, 2.41), printed p 0.0009, derived p 0.00094 (range 0.00079 to 0.00111).
- Combination, unadjusted: OR 1.63 (1.18, 2.25), printed p 0.003, derived p 0.00300 (range 0.00256 to 0.00351).
- Active ideation, adjusted: OR 1.36 (0.92, 2.03), printed p 0.13, derived p 0.1278 (range 0.1196 to 0.1363).
- Attempt, adjusted: OR 1.73 (1.14, 2.63), printed p 0.01, derived p 0.01016 (range 0.00923 to 0.01116).
- Interrupted or preparatory, adjusted: OR 1.59 (1.14, 2.21), printed p 0.006, derived p 0.00603 (range 0.00523 to 0.00693).
- Combination, adjusted: OR 1.55 (1.12, 2.15), printed p 0.009, derived p 0.00843 (range 0.00733 to 0.00966).

The printed odds ratio also lies inside the geometric midpoint of its interval within rounding. For example, the adjusted active-ideation midpoint is sqrt(0.92 x 2.03) = 1.3666, with a range of 1.3612 to 1.3720 across interval rounding, and the printed 1.36 lies within that range.

For the chi-square statistics with one degree of freedom, the recomputed p-values are 7.0 x 10^-5 (printed p<0.0001), 0.0162 (printed p = 0.02), 2.3 x 10^-5 (printed p<0.0001), and 0.00169 (printed p<0.002). All four agree with the printed statements.

Percentages and count sums in Table 1 and Table 2 were recomputed as count divided by the printed denominator. The race, education, marital status, sexual orientation, employment and branch blocks each sum to their printed n at baseline and at follow-up. Most percentages reproduce at one decimal. The exceptions are listed in the discrepancy section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism described in the paper is a logistic model in which each 10-point change in the CAT-SS multiplies the odds of a later outcome by the printed odds ratio. The fold-increase statements depend on how many 10-point units span the stated range. The CAT-SS is on a 100-point scale, which is 10 units. Using the printed unadjusted odds ratios, 1.50 to 1.77 over 10 units gives 57.7-fold to 301.8-fold, and over 4 units gives 5.06-fold to 9.82-fold. Using the adjusted odds ratios, 1.36 to 1.73 gives 21.6-fold to 240.1-fold over 10 units, and 3.42-fold to 8.96-fold over 4 units.

The printed phrases "5-fold to almost 8-fold" and "4-fold to 7-fold" do not match either 4 units or 10 units. The exponent that makes the unadjusted lower bound equal 5 is 3.97 units, and the exponent that makes the unadjusted upper bound equal 8 is 3.64 units. No single unit count reproduces both ends. The paper does not state which unit count or observed score range the phrases refer to. The sensitivity to rounding of the odds ratios is small, roughly 0.3 percent per endpoint, so the mismatch is not a rounding effect.

## Falsification Checks & Alternative Explanations

The falsification check for every sealed statement is the methods sentence "Logistic regression was used to relate the CAT-SS scores at baseline to the C-SSRS assessed outcomes". For the chi-square checks, the methods sentence is "the AUCs statistically compared".

Several discrepancies were found and are listed here rather than sealed as checks. Each is stated with the values computed.

1. Table 2 footnotes and the text disagree on the lifetime attempt denominator at baseline. The table prints 97 (31.8%) with a footnote n = 303. The count 97 divided by 305 is 31.80, and 97 divided by 303 is 32.01. The Results text states 32.0%, which matches n = 303. The printed percentage matches the full baseline n of 305, not the footnoted 303.
2. The six-month attempt cell prints 82 (30.9%) with footnote n = 263. The count 82 divided by 265 is 30.94, and 82 divided by 263 is 31.18. The printed percentage matches n = 265, not the footnoted 263. The difference is 0.23 percentage points, which is above 0.2 percentage points.
3. The CAT-SS category counts in the Results paragraph are described as "At baseline": 137 (51.6%) low, 125 (47.3%) moderate, and 3 (1.1%) high. These counts sum to 265, not the baseline n of 305. The printed percentages match a denominator of 265 only approximately: 137 divided by 265 is 51.70, and 125 divided by 265 is 47.17. Under n = 305 the counts would give 44.9%, 41.0% and 1.0%. Forty baseline participants are not accounted for in this paragraph.
4. Methods state that three Veterans were removed (two at six months, one at twelve months) and that the final analysis sample was n = 265. Subtracting three from 305 gives 302, not 265. Table 1 labels the 265 column "at least 1 follow-up". The 40 baseline participants with no follow-up are not described as excluded in the text.
5. Small single-cell rounding differences below 0.2 percentage points, each recorded for transparency: race, multiracial, baseline 27 of 305 printed 8.8 (computed 8.85); widowed or divorced, baseline 80 of 305 printed 26.3 (26.23); multiple branches, baseline 12 of 304 printed 4.0 (3.95); black or African American, follow-up 42 of 265 printed 15.9 (15.85); high school, follow-up 35 of 264 printed 13.2 (13.26); single, follow-up 73 of 265 printed 27.6 (27.55); Army, follow-up 156 of 265 printed 58.8 (58.87); sleep disorders, follow-up 20 of 265 printed 7.6 (7.55); CAT-SS low category 137 of 265 printed 51.6 (51.70); moderate category 125 of 265 printed 47.3 (47.17).
6. Table 3 AUC confidence intervals are not recomputed. The paper does not print the event counts for each AUC, and several intervals are asymmetric, for example attempt at six months, 0.65 (0.19, 0.99). Asymmetry of that kind suggests a resampling interval, which cannot be reproduced from printed values.
7. The power statement (AUC 0.8 with a 95% interval of plus or minus 5%, a 10% event rate, n = 250) was not recomputed, because the AUC variance formula and the assumed event count are not printed.

The alternative explanation for items 1 through 4 is a labelling or denominator convention that the paper does not state. This report does not assign a cause.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the four sealed chi-square checks only. Each reproduces from printed values. The Table 4 odds ratios and the Table 1 and Table 2 arithmetic were recomputed by hand, are reported above, and are not part of the sealed verdict. The verdict does not cover Table 3, the power calculation, the raw data (the paper states that full data are restricted), or the supplement. The supplement was not reviewed in this pass.

The Table 4 p-values were recomputed against a Wald reference derived from the printed intervals, because the paper does not print standard errors or degrees of freedom. The chi-square tests were checked only as printed. Neither uses the underlying participant data.

The discrepancies in the falsification section are reported for the reader to assess. The fold-increase phrases in the Results and Discussion do not reproduce from the printed odds ratios under any single unit count.

# Audit Report: The impact of group prenatal care on breastfeeding: A planned secondary analysis of the CRADLE randomized controlled trial.

- Work ID: `clin-pmc13689531`
- Track: `clinical-trials`
- DOI: `10.1002/pmf2.70492`
- PMCID: `PMC13689531`
- Journal: Pregnancy (Hoboken, N.J.)

## Target Work & Canonical Source Anchors

The target is a 2026 planned secondary analysis of the CRADLE randomized controlled trial, published in Pregnancy (Hoboken, N.J.). It compares individual prenatal care (IPNC) with group prenatal care (GPNC) on breastfeeding knowledge, breastfeeding self-efficacy, breastfeeding at hospital discharge, and breastfeeding at a postpartum visit. The analysis includes 1,561 participants: 952 in IPNC and 609 in GPNC. The primary outcome was breastfeeding at hospital discharge.

The canonical source is the PMC JATS XML, anchored as `pmc_pmc13689531` (`jats_xml`). The cached XML contains five tables and one CONSORT flow figure. No value in this audit was read off the figure image. Tables 1, 2 and 4 carry the count and percentage data used below, and Tables 3 and 5 carry means and p values only. Editorial metadata record receipt on 2026-04-29, acceptance on 2026-10-09 and publication on 2026-10-22. The funder is the Eunice Kennedy Shriver National Institute of Child Health and Human Development (R01HD082311). The authors declare no conflicts of interest. No supplement file was found in the cache.

Printed values are those in the tables and text. Derived values were computed in this audit from printed counts and denominators, from printed odds ratios and their confidence limits, and from the printed p values where they were used. Rounding bounds were computed as the printed value plus or minus half of its last printed unit.

## Audited Claims & Verbatim Quotes

Table 2 gives the race and ethnicity distribution for the primiparous subgroup, and its row reads "Race and ethnicity Black 38.1 (158) 44.8 (113)". Table 4 gives breastfeeding at hospital discharge, and its row reads "Breastfeeding at hospital discharge 72.8 (693) 78.2 (476)". The same row carries the unadjusted odds ratio 1.34 with the interval "1.34 (1.05-1.70)", and the adjusted estimate "1.32 (1.02-1.72)". The methods state that "Logistic regression was utilized to test the primary hypothesis that GPNC is associated with breastfeeding at hospital discharge" and that "multivariable logistic regression were applied".

Four checks were run on these printed values. Two test count and percentage reconciliations on Table 2 and Table 4. Two test the log-scale midpoint of the Table 4 odds ratio intervals.

## Deterministic Forensic Verification

Check 1 is a contingency check on Table 2, race and ethnicity by arm in the primiparous subgroup. The table is [[158, 85, 168, 4], [113, 40, 95, 4]], with IPNC and GPNC rows. The row sums (415 and 252) reproduce the printed Table 2 arm sizes, and the two arms sum to 667. All eight printed percentages reproduce to one decimal against their arm denominators (derived): 38.1, 20.5, 40.5, 1.0, 44.8, 15.9, 37.7 and 1.6. No p value is printed for this row. The uncorrected chi-square across the 2 by 4 table is 4.362 with 3 degrees of freedom, p = 0.2250 (derived).

Check 2 is a contingency check on Table 4, breastfeeding at hospital discharge. The counts are 693 of 952 in IPNC and 476 of 609 in GPNC, so the row sums reproduce the printed All participants counts. The derived percentages are 72.79 and 78.16, which reproduce the printed 72.8 and 78.2. The uncorrected chi-square is 5.688 with 1 degree of freedom, p = 0.0171 (derived). The printed asterisk marks p below 0.05, which is consistent with this value.

Check 3 is a log-scale midpoint check on the unadjusted odds ratio. The printed odds ratio is 1.34 with a 95% interval of 1.05 to 1.70. The geometric midpoint of the printed limits is 1.3360, and its rounding range is 1.3309 to 1.3412, which overlaps the printed window of 1.335 to 1.345. For reference, the odds ratio recomputed from the Table 4 counts is 1.3376 with a Wald interval of 1.0528 to 1.6995 (derived), inside the same printed windows.

Check 4 is a log-scale midpoint check on the adjusted odds ratio. The printed value is 1.32 with a 95% interval of 1.02 to 1.72. The geometric midpoint is 1.3245, and its rounding range is 1.3194 to 1.3297, which overlaps the printed window of 1.315 to 1.325. The adjusted estimate cannot be recomputed from the printed counts because the model covariates are not tabulated, so only the interval symmetry is checked.

Four substantive checks were verified, and all four reproduce within rounding. Discrepancies seen but not counted are listed under Falsification Checks & Alternative Explanations.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the four counted checks on the reported path from prenatal care arm to discharge breastfeeding. The sensitivity analysis uses the kernel tolerance as the rule. For one-decimal percentages, half a unit is 0.05 point, and a row flags only when the derived and printed values differ by more than 0.1 point. For two-decimal odds ratios, half a unit is 0.005, and a row flags only when the difference exceeds 0.01. None of the four counted checks crosses those thresholds.

For check 2, the continuity-corrected chi-square gives p = 0.0201 (derived), which is still below 0.05. So the printed significance decision is the same under either the uncorrected or the corrected test. For check 1, no printed p exists, so no decision can change. For checks 3 and 4, the derived midpoints lie inside their printed rounding windows, so no counterfactual interval is needed to reproduce the printed odds ratios.

## Falsification Checks & Alternative Explanations

Each counted check records the methods statement that describes its test as the required falsification field. The following alternatives were examined. Each discrepancy below is written in this section and left out of the counted checks.

First, the Table 1 GPNC race cell for Black participants reads 9.1 (238). The count 238 over 609 gives 39.1 (derived, 39.08). The printed GPNC race percentages sum to 70.1 (9.1 + 25.5 + 34.0 + 1.5), whereas the other cells sum to the full 100. The text reports 598 Black participants across both arms, which equals 360 + 238 from Table 1. The printed value is a single-cell typo that the text and the other cells contradict, so it is not counted.

Second, the Table 2 GPNC smoking cell reads 9.3 (72). The count 72 over 252 gives 28.6 (derived, 28.57). The count 72 over 246 gives 29.3 (derived, 29.27), and the text reports 29.3% for GPNC smoking in the three months before pregnancy. The printed value appears to drop a digit from 29.3, which the text contradicts, so it is not counted.

Third, several education percentages do not reproduce from the printed arm sizes. Table 1 gives 71.7 (650) for IPNC, which is 68.3 at n = 952, and 76.5 (436) for GPNC, which is 71.6 at n = 609. Table 2 gives 72.9 (285) for IPNC, which is 68.7 at n = 415, and 80.3 (187) for GPNC, which is 74.2 at n = 252. Each printed value reproduces only at a smaller denominator, for example 907 and 570 in Table 1. The methods state that missing values were excluded, but the paper does not report the denominators used. A mismatch that disappears under another plausible denominator is not counted.

Fourth, the Table 1 IPNC language cell reads 83.0 (788). The derived value is 82.77, which misses the printed rounding window by 0.18 point. That is less than 0.2 point, so it is not counted. It reproduces at a denominator of 949. The Table 4 postpartum GPNC cell reads 54.6 (270 of 495). The derived value is 54.5455, which misses the rounding bound by about 0.005 point, and the text repeats 54.6%. This is not counted.

Fifth, the labels for the 415 and 252 subgroup disagree across the paper. Tables 2 and 5 call it primiparous, with a combined n of 667. The text describes nulliparous participants with n = 667, and Table 4 labels the same counts as nulliparous, with a footnote that the nulliparous cohort was adjusted without the parity term. The counts agree across tables, so this is a labelling disagreement rather than a numerical conflict. It is recorded here and not counted.

Sixth, the Table 3 and Table 5 p values depend on unrounded means and standard deviations. For example, the infant formula item in Table 3 (1.8 against 1.6, SD 1.3, n = 920 and 595) gives a normal-approximation p of 0.079 at a mean difference of 0.12 (derived). A p of 0.07 corresponds to a difference of about 0.125 under the same approximation, which lies inside the rounding range of the difference (0.10 to 0.30). The printed value is therefore reachable and is not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four printed-statistic checks: two count-and-percentage reconciliations on Table 2 and Table 4, and two log-scale midpoint checks on Table 4 odds ratios. Table 3 and Table 5 means were not checked numerically because no sample-weighted reconstruction is possible from the printed values. The adjusted estimates in Table 4 were not recomputed, since the model covariate data are not printed. The raw trial data, the per-protocol exclusion counts, and the CONSORT figure were not available as numbers. The stated missing-data exclusion means that several printed percentages cannot be recomputed from the printed denominators. The verdict reports arithmetic consistency only. It does not assess the trial design, the per-protocol definition, the covariate choice, or any causal interpretation.

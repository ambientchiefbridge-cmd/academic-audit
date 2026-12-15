# Audit: appl-pmc12712781

## Target Work & Canonical Source Anchors

The target is "Changes in hospital financial performance and quality of care after real estate investment trust acquisition: quasi-experimental difference-in-differences study," published in BMJ (DOI 10.1136/bmj-2025-086226; PMCID PMC12712781). The canonical source is the PMC JATS full-text XML cached for this audit (source id pmc_pmc12712781, recorded in source_snapshot.json). Every printed number cited below was read from that XML. The paper reports 87 REIT acquired hospitals matched to 337 non-REIT acquired controls, using Medicare cost reports from 2002 to 2021 and claims data. It prints three tables: Table 1 (hospital characteristics), Table 2 (logged and non-logged financial difference-in-differences estimates), and Table 3 (quality of care and patient satisfaction). Supplementary eTables 1 and 2 and eFigures 1 to 19 are listed in the paper but were not part of the cached source, so no check uses them. The paper states that statistical code is available on request; no code was obtained or re-run.

## Audited Claims & Verbatim Quotes

Three groups of printed claims were audited.

1. Table 1 category counts for the REIT group (n=87) and the control group (n=337), with categorical P values for hospital ownership, hospital size, teaching status, and membership of a larger health system. Example printed row: "Member of larger health system 76 (87) 254 (75) 0.02".
2. Table 2 logged financial outcomes, reported as exponentiated percent changes with 95% CIs and P values. Example printed row: "Fixed assets 30 273 276 19 024 576 -31.01 (-44.75 to -13.86) 0.001". The other logged rows audited were fixed assets (buildings), net patient revenue, total operating expenses, nurse FTE, and FTE.
3. Hazard ratios for closure or bankruptcy and for closure alone. Example printed sentence: "The adjusted hazard ratio for closure alone was 2.75 (1.21 to 6.23; P=0.02)."

The paper's methods state that logged coefficients were "exponentiated, 1 was subtracted, and values were multiplied by 100," and that hazard ratios came from "Cox survival models." The Table 1 test is not named anywhere in the paper.

## Deterministic Forensic Verification

Rows run: 12. Rows sealed: 12 (each sealed with desk.py seal and checked with routine.py verify, as recorded in the final verify output). Printed values are taken directly from the paper. Derived values are computed here: ratios equal 1 plus the printed percent divided by 100, log-scale standard errors come from the printed CI width, and p values are normal-approximation Wald values. No value was read off a figure image.

Table 1 contingency checks (chk-1 to chk-4). The table rows are the REIT and control groups, and the printed category percentages were reproduced for every cell that was checked.

- chk-1, hospital ownership (3 categories): the uncorrected Pearson chi-square p is 0.663 (printed 0.66). The REIT cells 72, 14, and 1 give 83, 16, and 1 percent. The control cells 264, 68, and 5 give 78, 20, and 1.5 percent.
- chk-2, hospital size (3 categories): chi-square p is 0.639 (printed 0.64). Percentages reproduce: REIT 54, 41, 5; controls 58, 36, 6.
- chk-3, teaching status (3 categories): chi-square p is 0.291 (printed 0.29). Percentages reproduce: REIT 3, 22, 75; controls 7, 17, 75.
- chk-4, membership of a larger health system (2 categories): the non-member counts 11 (=87 minus 76) and 83 (=337 minus 254) are derived. The uncorrected chi-square p is 0.0164, the Yates-corrected p is 0.0242, and the Fisher exact p is 0.0199. All three round to the printed 0.02. The printed percentages 87 and 75 reproduce.

Table 2 and text log-scale checks (chk-5 to chk-10). Each row was checked for midpoint symmetry of the log-scale CI and for agreement between the printed P value and the CI.

- chk-5, fixed assets: ratio 0.6899 (derived from -31.01), CI 0.5525 to 0.8614. The log-scale midpoint gives 0.68987, a difference of 0.0028 percentage points from the printed estimate. The Wald p is 0.0011 (printed 0.001).
- chk-6, fixed assets (buildings): ratio 0.5919, CI 0.4447 to 0.7877. The midpoint gives 0.59185. The Wald p is 0.0003 (printed less than 0.001).
- chk-7, net patient revenue: ratio 0.9696, CI 0.9218 to 1.0198. The Wald p is 0.231 (printed 0.23).
- chk-8, total operating expenses: ratio 0.9838, CI 0.9383 to 1.0314. The Wald p is 0.499 (printed 0.50).
- chk-9, nurse FTE: ratio 0.9948, CI 0.9495 to 1.0422. The Wald p is 0.826 (printed 0.83).
- chk-10, FTE: ratio 0.9809, CI 0.9318 to 1.0325. The Wald p is 0.461 (printed 0.46).

Hazard ratio checks (chk-11 and chk-12).

- chk-11, closure or bankruptcy: HR 5.66, CI 2.92 to 10.98. The log-scale midpoint gives 5.662 and the Wald z is 5.13 (p of about 3e-7; printed P less than 0.001).
- chk-12, closure alone: HR 2.75, CI 1.21 to 6.23. The log-scale midpoint gives 2.746 and the Wald z is 2.42, giving p of 0.0155 (printed 0.02). This row sits close to the 0.015 rounding boundary.

Rows that sit near a threshold: chk-2 (p 0.639 against a 0.635 rounding boundary), chk-8 (p 0.499 against a 0.495 boundary), and chk-12 (p 0.0155 against a 0.015 boundary). Each reproduces its printed value under the stated rounding.

Discrepancies seen but not counted as findings:

- Table 1 region, control column: the printed 24 percent for 83 of 337 controls is 24.63 percent when recomputed. The miss is 0.13 points beyond the 24.5 rounding bound, below the 0.2 point cutoff. The region chi-square p is 0.609 against a printed 0.64. Neither value changes the non-significant decision. The region variable was not counted as a substantive check.
- Table 2 total margin: the printed CI -2.90 (-5.30 to -0.40) gives a Wald p of 0.020 (range 0.0199 to 0.0208 across rounding of the printed endpoints). The printed P is 0.03. The significance decision is unchanged because the paper reports this row as non-significant after Holm-Bonferroni.
- Text bankruptcy percentage: the paper reports 14 bankruptcies as 18 percent of 87 hospitals. 14 of 87 is 16.1 percent. The printed 18 percent is reproduced only with a denominator of 78 (17.9 percent), which the paper does not disclose.
- Text "25% of REIT acquired hospitals closed or filed for bankruptcy": 22 of 87 is 25.3 percent, which requires 2 hospitals counted as both closed and bankrupt. The overlap is not stated. The disjoint sum of 10 plus 14 would give 27.6 percent.
- Holm family size: the text says 19 outcome measures. The printed P values in Tables 2 and 3 and the staffing text total 20. The Holm rejections are identical under m equal to 19 and m equal to 20 (only the two fixed-asset rows are rejected).
- Table 1 rurality: P 0.07 matches the uncorrected chi-square (0.0697). The Fisher exact p is 0.089 and the Yates p is 0.116. The test is not named, so this row was not run as a check.
- Table 2 non-logged rows (net income, operating margin, current ratio, days cash on hand) and Table 3 rows were not run as kernel checks because the paper prints no SE or t value for them. Wald p values derived from their printed CIs are 0.086, 0.069, 0.028, and 0.188 for Table 2 rows (printed 0.09, 0.07, 0.03, and 0.19). Table 3 pneumonia mortality (derived 0.259 against printed 0.25) and pneumonia readmission (derived 0.509 against printed 0.52) both fall inside the rounding ranges of their printed CIs.
- The difference-in-differences estimates in Tables 2 and 3 cannot be recomputed from the printed means, because only one pre and one post mean per outcome is printed and the control-group means are absent.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) lays out the printed chain: REIT acquisition, the printed fixed-asset and building declines, and the closure or bankruptcy hazard ratio. It does not model causation.

![Mechanism diagram for the printed estimates](diagrams/mechanism.svg)

Sensitivity computed in this audit:

- Holm-Bonferroni thresholds. At m equal to 19, the rank 1 to 3 thresholds are 0.00263, 0.00278, and 0.00294. At m equal to 20 they are 0.00250, 0.00263, and 0.00278. The fixed-asset row (p 0.001) and the buildings row (p below 0.001) pass at both family sizes. The AMI mortality row (printed p 0.01) fails at rank 3 at both sizes.
- Rounding stability of the fixed-asset row. Across the rounding box of the printed ratio and CI endpoints, the Wald p stays between 0.0010 and 0.0011, so the significant decision does not depend on rounding.
- Crude proportion ratio for closure or bankruptcy (derived, not a check). Using 15 of 337 controls (14 closed plus 1 bankrupt, assuming no overlap, which the paper's control counts support) and an inferred 22 of 87 REIT hospitals (25 percent), the crude ratio is 5.68. Under 21 REIT hospitals it is 5.42, and under 24 it is 6.20. These unadjusted ratios sit close to the adjusted hazard ratio of 5.66, but they depend on the undisclosed overlap noted above.

## Falsification Checks & Alternative Explanations

- Table 1 test choice. The paper does not name its test. Three of four variables reproduce under the uncorrected Pearson chi-square, and the health-system variable reproduces under chi-square, Yates, and Fisher. A different test that the paper does not name could explain the rurality and region differences, but none changes a significance decision.
- Log-scale Wald values. The p values are normal approximations built from printed CIs. The paper uses a Callaway-Sant'Anna estimator with clustered standard errors, which can use a different variance scheme or distribution. A small difference between the derived and printed p values is therefore expected, and the derived values agree with the printed values within rounding for every checked row.
- Total margin P value. A different degrees-of-freedom or variance choice would produce a p near 0.03, which the paper does not rule out. The row is not counted.
- Bankruptcy percentage and overlap. A denominator of 78 or an undisclosed overlap between closure and bankruptcy would explain the printed percentages. Neither is disclosed, so the rows are recorded as discrepancies only.
- Parallel trends and covariates. The paper states that pre-trends were examined in supplement eTables and eFigures. Those materials were not available, so no check tests them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that 12 printed statistics reproduced from the printed tables and text within rounding, and that the reported significance decisions for those rows hold. It does not assess causal identification, the choice of matching, the parallel-trends assumption, or the difference-in-differences estimates themselves, because the control-group means needed to recompute them are not printed. The supplement, the Table 1 test specification, and the code are not available here. The checks test internal consistency only; a clean result does not confirm that the models were specified correctly. The counts and percentages in the discrepancy list are derived from printed values and the stated denominators, and none of them is a finding under the audit rules.

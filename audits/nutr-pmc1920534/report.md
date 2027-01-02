# Audit Report: Practical methods for incorporating summary time-to-event data into meta-analysis.

- Work ID: `nutr-pmc1920534`
- Track: `nutrition-epi`
- DOI: `10.1186/1745-6215-8-16`
- PMCID: `PMC1920534`
- Journal: Trials

## Target Work & Canonical Source Anchors

- `pmc_pmc1920534` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=1920534&retmode=xml` (SHA-256 as recorded in the source snapshot)

The target is a 2007 methods paper in Trials on obtaining a hazard ratio and its statistics from published time-to-event summaries, with a worked example drawn from a randomised bladder cancer trial. The worked example is the source of every printed number checked here: Table 1 (randomised 491 and 485, observed events 229 and 256, hazard ratio 0.85 with 95% CI 0.71 to 1.02, logrank p 0.075), Table 2 (percent event-free and numbers at risk at 3-month and later intervals), and the step-by-step calculations in the Results of the worked example. The supplementary spreadsheet was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the hazard ratio and CI in Table 1, the logrank p-value and its z-score in the worked example, the censoring formula for the control arm over 0 to 12 months, and the Table 2 numbers at risk at 12 months. The quotes used by the checks are:

- Table 1 (hazard ratio row): "Hazard ratio, confidence interval (& level e.g. 95%) 0.85, CI 0.71 to1.02 (95%)".
- Worked example, logrank (z-score): "The logrank p-value of 0.075 gives a z-score of 1.78".
- Table 2 (12-month row): "12 78 75 372 355".
- Worked example, censoring formula, 0 to 12 months: "Censored during (0 - 12 month), control = 2 x ( 485 x 75 - 385 x 100 ) ( 100 + 75 ) = 10.00". The source text marks the multiplication and minus signs as symbols; the letters of the label are spaced in the flattened XML.
- Worked example, expected events, 0 to 12 months: "( 106.67 + 120.00 ) × 484.83 484.83 + 484.00 = 113.90", against step 1: "( 485 + 355 ) × 100 ( 100 + 75 ) = 480.00".
- Worked example, V* and V: "= 0.0085" from equation (10), then "V = 1 0.0082 = 117.07".

## Deterministic Forensic Verification

Five kernel checks were run. Three fail and are sealed as findings; two reproduce.

1. `chk-censor-control-385-vs-table2-355` (claim_consistency, matched mode). The worked censoring formula for the control arm over 0 to 12 months uses 385 at risk. Table 2 prints 355 at risk on control at 12 months. The verdict is CLAIM_CONSISTENCY_MISMATCH. The gap is 30 (derived), well beyond the rounding tolerance of two half-units at zero decimals.
2. `chk-at-risk-control-484-vs-480` (claim_consistency, matched mode). The expected-events formula uses 484.00 at risk on control for 0 to 12 months. Step 1 prints 480.00 for the same number, and the variance formula uses 480. The verdict is CLAIM_CONSISTENCY_MISMATCH.
3. `chk-vstar-0082-vs-0085` (claim_consistency, matched mode). Equation (10) gives V* = 0.0085. The next equation, which takes that V*, prints 1/0.0082. The verdict is CLAIM_CONSISTENCY_MISMATCH.
4. `chk-logrank-z-vs-p` (nhst, z). The stated z-score of 1.78 gives a two-sided p of 0.0751 (derived), which rounds to the printed 0.075. REPRODUCED_CLEAN.
5. `chk-hr-ci-log-midpoint` (table_ratio_and_subgroup, log_ratio_ci_midpoint). The geometric midpoint of the CI 0.71 to 1.02 is 0.851 (derived), which rounds to the printed hazard ratio 0.85. The log-scale CI width is 0.36 (derived), so this check is substantive. REPRODUCED_CLEAN.

Hand recomputation, not kernel checks. The derived values of the worked example were recomputed: the variance values 120.87 and 121.25, the observed-minus-expected values -19.64, -19.70, 19.57, 19.60 and -19.03, the hazard ratios recovered from them (0.8505 and 0.8507, each printed as 0.85), the intermediate values 382.98, 363.75, 358.43 and 339.50, the interval counts 484.83, 480.00, 120.00 and 10.00, the censored counts 8.02 and 7.60, the absolute improvement 0.0494, the median 43.53, and the minimum and maximum follow-up 13.5 and 82.5. These reproduce within the rounding of the printed inputs once the three misprinted inputs are replaced. Two research-arm values differ in the last digit: 106.66 (derived) against a printed 106.67 events, and 12.34 (derived) against a printed 12.33 censored. No kernel check evaluates those formulas, so they are unsealed.

The 15 to 18 month hazard ratio of 0.68 reproduces from V = 15.17 and O-E = -5.74 (0.68497, derived). The maximum follow-up of 82 is printed where the stated rule gives 82.5 (derived); the paper calls it an estimate and the half-unit difference is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each discrepancy is a single input in one formula, and each printed result follows from the other printed value. Substituting 355 for 385 gives 2 x (485 x 75 - 355 x 100) / 175 = 10.00 (derived), which matches the printed result. Substituting 385 gives -24.29 (derived), which is not a possible censored count. The same 12-month control count, 355, appears in the worked example's at-risk line (480.00) and events line (120.00), and the research arm's formula uses its Table 2 count (372) in the same position.

For the expected events, 226.67 x 484.83 / (484.83 + 480.00) gives the printed 113.90, while 484.00 gives 113.43 (derived). For V*, the unrounded value is 0.00854 and its reciprocal is the printed 117.07, while 1/0.0082 is 121.95 (derived).

The hazard ratio and its statistics are not affected. The logrank z-score of 1.78 and the CI 0.71 to 1.02 are used only to illustrate the method, and the printed hazard ratio 0.85 reproduces from either route (0.8505 and 0.8507, derived). A 385 in place of 355 would change no printed hazard ratio, variance or observed-minus-expected value, because the 12-month censoring count enters only the censored-count line.

## Falsification Checks & Alternative Explanations

Alternative explanations were checked before sealing. The 385 could be a different quantity: no printed control-arm 385 appears elsewhere in the worked example, and the estimated event-free counts for the later intervals (363.75 and 339.50) are described by the paper as differing somewhat from Table 2, but they do not include 385. The 385 could be a rounding result: the count is an integer at risk, so no rounding of the printed percentages produces 30 individuals. The 385 could be a correct value in a different calculation: the only formula that uses it is the censoring line for 0 to 12 months, and with 355 that line gives the printed result. No reading of the paper supports 385, so the check stands as a finding.

The 484.00 could be a different quantity, but the step says it uses the numbers at risk during the current interval, which step 1 gives as 480.00. The 0.0082 could be a less rounded V*, because the text says V* is used without rounding, but the unrounded value is 0.00854. Neither reading explains the printed input.

Text statements that could not be tested are listed here with the reason:

- "around 8 patients in the research arm and 7 patients in the control arm" (15 to 18 month censoring). The printed formula results are 8.02 and 7.60 (derived). The word "around" makes the count approximate, so it is not a deterministic test. The rounding of 7.60 to 7 would be to 8 under standard rounding; this is noted, not sealed.
- The numbers-at-risk and event-free values are derived from the Table 2 percentages. Table 2 prints percentages without group sizes, so the at-risk values cannot be checked against an independent count.
- The Table 1 follow-up dates ("11/9 to 7/95") are not explicit about the month and day form. The 69-month accrual period is consistent with November 1989 to July 1995 counted inclusively, but this reading is an assumption and is not tested.
- The logrank p of 0.075 and the CI 0.71 to 1.02 come from different statistics (a logrank test and a Cox-type interval). The z-score of 1.78 is the one the paper states, so the two are compared only through that stated z. No second test is reproduced.

## Limitations & Scope of Verdict

This verdict covers the article XML for the paper. The supplementary spreadsheet was not retrieved, so the calculations it performs were not run. The worked example's numbers come from a single published trial, and the audit recomputes only the paper's arithmetic from its printed values. It does not test whether the bladder cancer trial figures are themselves correct, and it does not judge the method.

Several equations in the XML are rendered from a typesetting system whose text does not always show the operators cleanly, so some formulas were checked against the printed results rather than read symbol by symbol. Where a printed result could be reproduced, it is reported as reproduced; where the only route to a printed result is a formula that is not cleanly rendered, the check was not sealed.

The verdict is FINDING_CONFIRMED on three misprinted formula inputs of tier 3, none of which affects any printed hazard ratio, variance or observed-minus-expected value, so the headline impact is recorded as does_not_affect_headline.

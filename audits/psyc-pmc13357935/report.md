# Audit Report: Removing registration holds reduced alcohol prevention program completion without improving college student retention.

- Work ID: `psyc-pmc13357935`
- Track: `psych-behavior`
- DOI: `10.3389/fpubh.2026.1830979`
- PMCID: `PMC13357935`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

The target is a single-university natural experiment on an online alcohol prevention requirement. Through the 2023-2024 academic year the university enforced Alcohol-Wise part 1 with registration holds; from Fall 2024 it removed the holds and used AlcoholEDU. The paper reports three aims: part 1 and part 2 completion before and after hold removal (Aim 1), first-to-second-term retention before and after removal (Aim 2), and demographic predictors of the optional part 2 follow-up (Aim 3). Canonical source anchor: `pmc_pmc13357935` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13357935&retmode=xml` with SHA-256 `2d15e4364cf9bafd557fcb8ae4395ffeb9594880d1232098858463264483ab2a`, matching the scaffolded snapshot.

The verifiable numbers are in four printed tables. Table 2 gives yearly enrollment and part 1 and part 2 completer counts for 2018-2019 through 2024-2025. Table 3 gives first-to-second-term retention counts and percentages by subgroup. Table 4 gives Aim 3 descriptive counts. Table 5 gives logistic-regression odds ratios with 95% confidence intervals and p-values. The retention sample is stated in the text as 32,634 first-time students across 2018-2024 (Section 2.4.1). The publication timeline fields in the bundle metadata are null; they were not used in any check.

## Audited Claims & Verbatim Quotes

Verbatim quotations below were extracted with `desk.py quote` against the JATS source.

1. Aim 1 completion: "In the first year without registration holds (academic year 2024-2025), 81.2% of students completed the required portion of the online alcohol prevention program (part 1), which is the lowest" (Section 3.1). Printed figure 81.2 percent.
2. Aim 1 part 2 range: "of students had completed both parts of Alcohol-Wise in academic years beginning 2019-2023 (range = 41.7-61.5% completion rate)" (Section 3.1). Printed range 41.7 to 61.5 percent.
3. Aim 1 part 2 for 2024-2025: "with only 6.4% of enrolled students completing both parts of AlcoholEDU" (Section 3.1). Printed figure 6.4 percent.
4. Aim 1 test: "A series of chi-square tests were used to determine if the rate of part 1 completion in 2024-2025 (when no registration holds were used) was significantly lower than the rate" (Section 2.3.3). The results section reports "(adjusted p s < 0.01)".
5. Aim 2 retention: "Two-sample proportion tests with Holm correction showed no significant change in student retention when overall retention rates were compared pre-2024 to rates in academic year 2024-2025" (Section 3.2).
6. Aim 2 sample and method: "A total of 32,634 first-time students were counted in the week four of fall term census across 2018-2024" (Section 2.4.1); "Two-sample proportion tests were used to compare retention rates between academic years beginning in 2018-2023 (when registration holds were in place) to the" (Section 2.4.3).
7. Table 3 overall row: "26,459 (96.1%) 4,907 (96.5%)" for holds in use (2018-2023) and no holds (2024).
8. Table 5 odds ratios: "Monthly or less than monthly 1.10 [1.02, 1.18] 0.018" and "Hispanic or Latino 0.93 [0.83, 1.03] 0.146".
9. Aim 3 model: "A single logistic regression model was fit to the data predicting follow-up completion (coded 0 or 1)" (Section 2.5.3).

## Deterministic Forensic Verification

Four kernel checks were run, one per claimed comparison. Each check is listed in `proof.json` with its exact parameters. Values are labelled as printed (taken from the paper), derived (computed by me from printed values, not by the kernel), or kernel output (returned by the kernel).

Check 1, `contingency`, Aim 2 overall retention. The 2 by 2 table is holds retained 26,459 and not retained 1,088, against no-holds retained 4,907 and not retained 180. The denominators 27,547 and 5,087 are derived: they are the only integer pair that reproduces the printed 96.1 and 96.5 percent and sums to the printed sample of 32,634. Kernel output: uncorrected chi-square 1.944, p = 0.163; Yates p = 0.175; two-sided Fisher p = 0.167. Verdict REPRODUCED_CLEAN, with no printed p-value to compare against.

Check 2, `contingency`, Aim 1 part 1 completion. The 2024-2025 row is 5,101 completers of 6,279 enrolled (printed enrollment, Table 2), giving 81.24 percent (derived; printed 81.2). The comparison row is 2020-2021, with 5,086 completers of 5,156 enrolled. Kernel output: uncorrected chi-square 881.9; its p-value rounds to 0.0 in the output. My separate computation gives p of about 8e-194 for this pair (derived). Verdict REPRODUCED_CLEAN.

Check 3, `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode, Table 5 row "Monthly or less than monthly" (printed OR 1.10, CI 1.02 to 1.18, p 0.018). Kernel output: log-scale midpoint ratio 1.097, asymmetry z 0.071, point Wald p 0.0104. Verdict REPRODUCED_CLEAN.

Check 4, `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode, Table 5 row "Hispanic or Latino" (printed OR 0.93, CI 0.83 to 1.03, p 0.146). Kernel output: log-scale midpoint ratio 0.925, asymmetry z 0.106, point Wald p 0.188. Verdict REPRODUCED_CLEAN.

Arithmetic from Table 2 and the text (derived, not counted as checks). Part 1 completion for the six prior years ranges from 87.90 to 98.64 percent, matching the printed 87.9 to 98.6. Part 2 completion for 2019-2020 through 2023-2024 ranges from 41.71 to 61.50 percent, matching the printed range of 41.7 to 61.5. Part 2 completion in 2024-2025 is 404 of 6,279, or 6.43 percent, matching the printed 6.4. Cohen's h for 2024-2025 against each prior year ranges from 0.185 to 0.662 (derived), matching the printed range of 0.19 to 0.66 at two decimals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown in the diagram is the chain from printed counts to recomputed statistics for each of the four checks. The sensitivity analysis asks whether the printed conclusions survive the rounding of the printed values.

For the Aim 2 retention comparison, the denominators are not printed, so I swept every integer pair consistent with the printed percentages (holds 27,519 to 27,547; no-holds 5,083 to 5,087, derived). The uncorrected two-proportion p-value ranges from 0.098 to 0.283 across that set (derived). The paper's statement of no significant change holds across the entire range. The printed difference of 0.4 percentage points has bounds of about 0.3 to 0.5 points from the rounding of the two printed percentages (derived).

For the Aim 1 completion comparison, the rounding of 81.2 percent changes the proportion by at most 0.05 points, which does not change the result. Every Holm-adjusted p-value across the six prior-year comparisons is far below 0.01 (derived), so the printed statement holds regardless of the rounding of the enrollment counts.

For the Table 5 odds-ratio rows, I allowed each printed ratio and confidence limit to vary by its rounding half-step of 0.005. For the "Monthly or less than monthly" row the implied Wald p ranges from about 0.004 to 0.022 (derived), which contains the printed 0.018. For the "Hispanic or Latino" row the range is about 0.136 to 0.245 (derived), which contains the printed 0.146. Both rows therefore agree with their printed p-values within rounding. The point estimates alone give 0.010 and 0.188, which are not the printed values, showing that the printed p-values depend on the software standard errors rather than on the printed interval midpoints.

No counterfactual value was needed to reproduce any printed number. No value was read off Figure 1 or any other figure image; the figure was not used in any check.

## Falsification Checks & Alternative Explanations

Two alternatives were considered for the most visible arithmetic differences.

The first concerns the part 2 totals. Table 4 gives 9,707 students who completed parts 1 and 2 across 2019-2020 through 2021-2022 (Aim 3 sample). Table 2 gives 9,646 part 2 completers over the same three years (summed, derived). The difference is 61. Section 2.5.2.2 defines a part 2 completer as any student who opened the part 2 link, a more generous definition than a completed follow-up. The Table 2 counts come from program-aggregate data, while Table 4 comes from individual-level records. Definitional or source differences are a plausible explanation, but the paper does not state the Table 2 definition, so I did not count this as a discrepancy.

The second concerns the Aim 3 missing data. The text says only 15 cases were missing demographic data. Table 4 implies 8 missing in Part 1 only (7,070 minus the sex total of 7,062) and 6 missing in Part 1 plus Part 2 (9,707 minus 9,701), which is 14 cases for age and sex together (derived). The stated 15 is the union across all demographic variables, so a single additional case missing only on race or alcohol use would be consistent with the text. This is not counted as a discrepancy.

For the Aim 1 and Aim 2 comparisons, the two-sample test used in the paper and the uncorrected chi-square used by the kernel are equivalent for a 2 by 2 table: the squared z statistic equals the uncorrected chi-square (derived). The kernel also reports a Fisher exact p-value, which gives the same conclusion.

Benign explanations for the change in completion that the audit cannot separate from the hold removal include the switch from Alcohol-Wise to AlcoholEDU, the change in reminder emails (two reminders in Fall 2024 versus weekly reminders before), and the exemption policy introduced in Spring 2022. The paper acknowledges the program switch and reports the reminder difference. None of these alternatives changes a recomputed number; they bear on the causal interpretation, which the audit does not evaluate.

## Limitations & Scope of Verdict

The verdict covers four recomputed comparisons: one retention 2 by 2 table (Aim 2), one part 1 completion comparison (Aim 1), and two odds-ratio rows of Table 5 (Aim 3). Each check is verified only for internal arithmetic consistency between printed counts, percentages, confidence intervals and p-values. The verdict does not reproduce the Holm-adjusted subgroup retention tests in Table 3, because the subgroup denominators are not printed; the subgroup checks were not run.

The audit did not reproduce the Aim 3 logistic regression. Individual-level data were not published, so the model coefficients and standard errors could not be refit. The Wald p-values derived from printed intervals are approximations; they agree with the printed p-values within rounding for the two rows checked, but they are not the software output. The remaining Table 5 rows were not checked.

The denominators 27,547 and 5,087 are derived from rounded percentages and the printed sample size; they are not printed in the paper and may differ from the underlying counts. Figure 1 was not read or used. The supplementary materials, if any, were not available to the audit.

The verdict is limited to the arithmetic checks listed above. It makes no statement about whether the registration hold policy caused the change in completion, about the adequacy of the program, or about any individual student. The check on the 61-person difference between Table 2 and Table 4 remains an open question about definition, and the audit records it without a finding.

# Audit Report: Massachusetts health reform and disparities in joint replacement use: difference in differences study

- Work ID: `appl-pmc4353277`
- Track: `applied-econ`
- DOI: `10.1136/bmj.h440`
- PMCID: `PMC4353277`
- Journal: BMJ (Clinical research ed.), published 2015

## Target Work & Canonical Source Anchors

The target is a quasi-experimental difference-in-differences study of knee and hip replacement use in Massachusetts after its 2006 insurance expansion. Massachusetts residents aged 40 to 64 are compared with similarly aged residents of New Jersey, New York and Pennsylvania. Procedure counts cover 2004 to 2006 (before reform) and 2008 to 2010 (after reform). The canonical source is the JATS XML record `pmc_pmc4353277` (`jats_xml`, SHA-256 `6148cc652b0d4e87ce0fdc707d7e24609dfd12e63cd83c7985c087f221c241b9`). The XML contains three tables and their footnotes. Precheck recorded one figure and one supplement file. Neither was retrieved or read, and no statement below depends on them.

Table 1 gives counts with percentages for total procedures, sex, age, race/ethnicity and zip-code median income, for Massachusetts and the comparison states, in both periods. Table 2 gives procedure rates per 10,000 with 95% intervals, overall percentage changes, and difference-in-differences estimates. Table 3 gives the share of procedures performed in safety-net hospitals.

## Audited Claims & Verbatim Quotes

The audited claims are the arithmetic linking Table 1 counts to printed totals and percentages, the footnote percentages for area-income exclusions, the overall percentage changes in Table 2, and the observed-minus-expected arithmetic in Table 3. The Massachusetts before-reform age row is the primary quote for the sealed check. Each quote was extracted with `desk.py quote`.

Age row: "Age (years): 40-54 5283 (35.2) 7290 (35.4) 30 451 (35.9) 37 593 (34.4) 55-64 9746 (64.9) 13 283 (64.6) 54 399 (64.1) 71 812" (table `tbl1`).

Sex row (women count used as an operand): "Women 8278 (55.1) 11 403 (55.4) 50 411 (59.4) 63 620 (58.2) Men 6741 (44.9)" (table `tbl1`, via `8278 (55.1)` and the age-row locator).

Total row: "Total No of procedures performed 15 019 20 573 84 850 109 405" (table `tbl1`).

Footnote: "Area income could not be grouped in small proportion of cases (0.2% in MA and 1.7% in comparisons states) because of missing or invalid zip code." (table `tbl1`).

## Deterministic Forensic Verification

Three checks are sealed. The first is `chk-ma-before-age-count-sum`, run through the `contingency` kernel (verdict CONTINGENCY_MARGIN_IMPOSSIBILITY). The Massachusetts before-reform age counts (5,283 and 9,746) sum to 15,029. The row total is bound to 15,019 through the printed sex counts (8,278 + 6,741 = 15,019). The printed total token "15 019" is space-separated and cannot be bound directly, so the binding uses the sex-row sum, which the printed sex counts equal exactly. The kernel reports row_total_mismatch (reported 15,019, actual 15,029). The printed shares 35.2 and 64.9 reproduce against 15,019 under the rounding variants of the kernel.

Table 1 was checked block by block. There are 16 count blocks (sex, age, race/ethnicity and zip-code income, each in four columns). Eleven blocks sum exactly to their printed totals and their printed shares reproduce. The Massachusetts before-reform age block above does not. Four further blocks do not sum to the printed totals. Two are the Massachusetts zip-income blocks (14,993 before and 20,537 after, against 15,019 and 20,573). Their printed shares reproduce only with the subtotals as denominators, and the footnote's 0.2% reproduces as 0.17% in both periods (26 of 15,019 and 36 of 20,573). These two are explained by the footnote and are not findings. The other two are the comparison-state zip-income blocks, sealed as described below.

Comparison-state zip-income blocks (`chk-comp-before-zip-exclusion` and `chk-comp-after-zip-exclusion`). The before-reform counts sum to 83,804 against 84,850 printed, and the after-reform counts sum to 107,688 against 109,405. The footnote gives 1.7% excluded. The kernel `supplement_conservation` was run with the smallest exclusion that rounds to 1.7% (1.65%, or 1,400 and 1,805 procedures). It returned SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY, with gaps of 354 and 88 procedures. The source prints these totals with a space as the thousands separator (84 850), so the numbers are anchored by the quoted rows and not by single tokens.

Table 2 contains 21 overall-change rows. I recomputed each percentage change from the printed rates, and every printed value lies within the rounding bounds implied by the rates' half-unit precision. Seven subgroup pairs were checked for knee plus hip against total. All seven before-reform sums match, and four after-reform sums match exactly. Three after-reform sums differ by 0.1 (Hispanic 17.8 against 17.9, low-income 33.2 against 33.3, medium-income 35.0 against 35.1), inside the half-unit tolerance. I ran the 21 difference-in-differences rows through the `log_ratio_ci_midpoint` kernel with ratio = 1 + estimate / 100 and the printed bounds. All 21 returned REPRODUCED_CLEAN. These are not substantive checks and were not sealed.

Table 3 contains seven rows. For each row, observed minus expected after reform equals the printed change, and the printed intervals are centred on the printed values. Weighted by the Table 1 before-reform counts, the three zip-income groups give a before-reform share of 12.66, which rounds to the printed 12.7. The race groups printed in Table 3 (excluding the unreported Other and Unknown groups) give 12.75, which also rounds to 12.7. These are raw proportions. The kernel's subgroup mode needs standard deviations, which are not printed for proportions, so no kernel run was made on them.

Counts. Rows run through a kernel: 21 log-ratio rows, 1 contingency check, and 2 supplement-conservation checks. Sealed: 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed check, the age counts for Massachusetts before reform sum to 15,029, which is 10 above the printed total of 15,019. The printed shares 35.2 and 64.9 reproduce against 15,019 (computed 35.17 and 64.89). The one-digit changes that would close the gap are 5,273 for 5,283 or 9,736 for 9,746. Those give shares of 35.1 or 64.8, which do not match the printed shares. Taking 15,029 as the total does not help: 9,746 / 15,029 = 64.85%, which prints as 64.8 and not 64.9, and the sex rows (8,278 + 6,741 = 15,019) and race rows also sum to 15,019. The effect on the printed before-reform rate is 29.0 x 10 / 15,019 = 0.019 per 10,000, so the printed value 29.0 does not change. Printed values reported as "printed" are taken directly from the article. Values reported as "derived" are computed from printed counts. No value in this section was read from a figure image.

For the comparison-state footnote discrepancy, the table's own subgroup counts imply an excluded share of 1,046 / 84,850 = 1.23% before reform and 1,717 / 109,405 = 1.57% after reform. The footnote gives 1.7%. The rounding bounds 1.65% and 1.75% give 1,400 to 1,484 excluded procedures before reform and 1,805 to 1,914 after reform. The table counts lie 354 and 88 below the lower bounds. The printed shares 20.0, 26.5 and 53.5 (before) and 20.4, 26.6 and 53.0 (after) reproduce only with the subtotal denominators.

## Falsification Checks & Alternative Explanations

The age check was tested against three alternatives: a wrong printed total (15,029), a one-digit error in one age count, and a different denominator for the percentages. The first is ruled out by the sex and race rows, which both sum to 15,019. The second does not reproduce the printed percentages. The third fails on the 55-64 share (64.8 against the printed 64.9) and breaks the sex and race partitions. The footnote on missing zip codes was checked, as the verdict requires. It explains the Massachusetts zip-income exclusions (26 and 36 procedures, both consistent with 0.2%), but it does not reconcile the comparison-state figures.

For the comparison-state discrepancy, the benign alternatives were also considered. A full-N denominator gives shares of 19.7, 26.2 and 52.8 before reform, which do not match the printed 20.0, 26.5 and 53.5. A pooled denominator over both periods gives 2,763 / 194,255 = 1.42% excluded, which is not 1.7%. Rounding of the footnote percentage cannot reach the table counts. A percentage computed on a wider period, such as one that includes the transition quarters from mid-2006 to the end of 2007, could differ, but the footnote sits under a table that covers only the two printed periods and states no other base. None of these alternatives clears the discrepancy.

Rows examined and not sealed, with the reason for each:

- Difference-in-differences p-values. Several printed p-values differ widely from the Wald p-value implied by the printed interval on the log scale. For example, the Black total row prints p = 0.03 with an interval of 7.2 to 15.8, which implies p of roughly 4 x 10^-8. All 21 rows agree with the printed decision at the 0.05 level, so the kernel's decision test does not fire. The footnote says standard errors are clustered within states. With four states, a t reference with 2 or 3 degrees of freedom gives far larger p-values (0.03 or 0.01 for this row). The paper does not state the reference or its degrees of freedom, so these p-values cannot be recomputed deterministically.
- The knee-only Hispanic row prints 33.0 with an interval of 32.0 to 34.1, much narrower than the Hispanic total row (37.9; 31.8 to 44.2). No kernel check tests interval width against related rows.
- Table 3 race rows omit the Other and Unknown groups, so a complete weighted-mean conservation check cannot be made from printed values.
- The abstract phrase "decreased by 1.0%" describes a change of 1.0 percentage points in share (Table 3). This is a wording note with no kernel check.

Near thresholds: the knee-only low-income row prints p = 0.06 with an interval that includes zero (-0.2 to 12.4), and the total hip row prints p = 0.05 with an interval of 0.1 to 7.8. Neither decision conflicts with the printed p-value.

## Limitations & Scope of Verdict

This audit covers the three printed tables and their footnotes in the JATS XML, plus the abstract text used for cross-checks. It does not cover the figure or the supplement, and it does not include the discharge data or regression code, which are not in the canonical source. The difference-in-differences estimates were not recomputed, because the comparison-state rates and the model specification are not printed. The verdict is therefore limited to count arithmetic, footnote consistency and printed-interval arithmetic. The sealed findings concern Table 1 counts and one footnote. The age-count discrepancy does not change the printed before-reform rate, and the footnote discrepancy concerns how many records lacked an income group. Neither contradicts the reported changes in procedure rates. The findings describe only printed numbers and the arithmetic that relates them.

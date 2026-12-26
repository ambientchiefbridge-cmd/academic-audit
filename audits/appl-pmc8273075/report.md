# Audit Report: The effect of clean cooking interventions on mother and child personal exposure to air pollution: results from the Ghana Randomized Air Pollution and Health Study (GRAPHS).

- Work ID: `appl-pmc8273075`
- Track: `applied-econ`
- DOI: `10.1038/s41370-021-00309-5`
- PMCID: `PMC8273075`
- Journal: Journal of exposure science & environmental epidemiology

## Target Work & Canonical Source Anchors

The source is the PMC JATS full text (PMC8273075). The cached copy was read from the JATS XML. The clinical trial record NCT01335490 was not retrieved for this bundle, and no registry comparison was run. The paper reports five tables: Table 1 (model specifications), Table 2 (baseline descriptive statistics for the valid CO population, three arms), Table 3 (monitoring deployments), Table 4 (post-intervention personal exposure by arm and season) and Table 5 (maternal CO estimates under different specifications). Table 1 contains no printed statistics, so it was not tested.

The study randomized 1,414 households into three arms (control 526, improved biomass 527, LPG 361). The analysis population is the set of valid 48-hour exposure estimates, with cluster sizes of 515, 519 and 355 in Table 2.

## Audited Claims & Verbatim Quotes

Each check's verbatim source locator is stored in `proof.json`. The checks cover Table 2 percentages (count and percentage pairs with their printed column sample sizes), the sample-size totals in Table 3 and Table 4, and the text figures that restate Table 4 intervals. The text figures reproduced from Table 4 are the LPG and improved biomass CO reductions (42%, 35% to 48%; 10%, 1% to 18%), the LPG PM2.5 reduction (32%, 26% to 38%), the child CO reductions (22%, 6% to 35%) and the Harmattan and Non-Harmattan intervals. All of these match the printed Table 4 values. Two intervals reported from Table 5 do not match and are sealed as checks 14 and 20.

Three text figures do not reproduce and are listed under the falsification section: the population density means in the Discussion, the PM2.5 session flow, and the statement that more than 80% of PM2.5 sessions were high-validity.

## Deterministic Forensic Verification

Twenty checks were written and all twenty are sealed. Nine pass (checks 1 to 9, contingency percentages that reproduce at the printed sample sizes). Eleven fail (checks 10 to 13 and 15 to 17, seven contingency percentage checks; checks 18 and 19, two supplement conservation checks; and checks 14 and 20, two matched comparisons of printed intervals). The failing checks are sealed as FINDING_CONFIRMED.

The sealed failures are:

- Table 2, LPG education (checks 10 to 13). The printed percentages 47, 20, 28 and 5 are tested against the column sample size of 355. At N = 355 the counts give 33.8%, 15.5%, 20.0% and 4.2%. The block's own total is 261 (120 + 55 + 71 + 15), and at that total the counts give 46.0%, 21.1%, 27.2% and 5.7%. The block total cannot be bound to the printed table because it is a four-operand sum, so the sealed checks use N = 355. Under the block total each value is still off by 0.7 to 1.1 percentage points, so the four values do not reproduce under either denominator.
- Abstract against Results text, main LPG result (check 14). The abstract prints a 47% reduction with a 95% CI of 34 to 57%. The Results text prints 47% with 36 to 56% for the same difference-in-differences model, and Table 5 prints (-56%, -36%). The lower limits differ by 2 points, more than the 1 point that two whole-number roundings allow. Both intervals exclude zero.
- Table 2, cooking location shared, improved biomass (check 15): 307 (60%) at N = 519 gives 59.2%.
- Table 2, primary fuel, improved biomass (check 16): 18 (4%) at N = 519 gives 3.5%, which rounds to 3.
- Table 2, gather firewood, improved biomass (check 17): 490 (95%) at N = 519 gives 94.4%. The same value reproduces at any N from 514 to 518, which the printed table does not state.
- Table 4, child CO season subgroups (check 18): Harmattan 598 and Non-Harmattan 1,303 sum to 1,901. The printed All value is 1,903. The two seasons are defined in the text as December to March and April to November, which together cover all dates, so the two-session shortfall has no printed explanation.
- Table 3, child CO Overall measures (check 19): the arm values 683, 716 and 499 sum to 1,898. The post-intervention child measures in the same table (685, 719, 499) sum to 1,903, as do the text (1,903 valid child estimates) and Table 4 (All 1,903). Table 3 has no baseline child measures, so the Overall and post values should coincide. Footnote 6 explains one maternal estimate (5,655 against 5,654) and does not give a child count.

- Table 5 against Results text, control arm before-and-after change (check 20). Table 5 prints -32% (-49%, -24%). The text prints 32% lower with a 95% CI of 24 to 39% lower. The limits of 49 and 39 differ by 10 points. On the log scale the text interval is centered on a 32% reduction, as a ratio interval should be, while the table interval is centered on a 38% reduction, so the table limit appears to be the wrong one. The text gives reductions as "percent lower"; the check restates them as negative percent changes to match Table 5.

The passing checks cover these cells, which reproduce at the printed column sample size: education (control and improved), electricity access, separate room, smoker in household, secondary fuel, gather and purchase, purchase (improved and LPG), shared location (control and LPG) and gather (LPG).

The rows that were not sealed, with the reason for each, are:

- Table 2, secondary cooking location fully outside: 76 (19%), 68 (18%) and 35 (14%). At N = 515, 519 and 355 the counts give 14.8%, 13.1% and 9.9%, so all three printed values fail. Each fits a smaller denominator (390 to 410, 368 to 388 and 242 to 259). The primary cooking location block has the same pattern and fits its own smaller answered total, so the row probably leaves out households that gave no answer or had no second location. The paper does not print that denominator.
- Table 2, primary cooking location (control, improved and LPG blocks). Each printed percentage reproduces on the block's own three-count total (422, 436 and 290), computed by hand. The three-operand sum cannot be bound, so no sealed check was written.
- Table 2, principal method for firewood, control column. Gather at 93% and purchase at 4% fail at N = 515 (92.4% and 3.5%). Two of three printed values in the block fail, and a single smaller denominator of 514 reproduces all three (92.6%, 3.5%, 2.5%). The paper prints no denominator for this block, so it is listed unsealed under the block exception.
- Table 3, CO measures per participant. The PM2.5 values reproduce as measures divided by households (1.62, 1.57 and 1.47). The CO values do not (maternal 4.10, 4.07 and 4.03 against 4.68, 4.64 and 4.51; child 1.73, 1.78 and 1.76 against 2.05, 2.08 and 2.05). The paper prints no participant count for CO, so the denominator is not stated.
- Table 2 cluster size against Table 3 households. Improved biomass is 519 against 520 and LPG is 355 against 354. The totals agree at 1,389. The kernel tolerance for a one-count gap is not exceeded, so the check does not fail.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed contingency check, the value that would reproduce the printed percentage is the count divided by the printed percentage, which gives the implied denominator. The implied denominator ranges are: LPG education row 1 (47%) 253 to 258; row 2 (20%) 269 to 282; row 3 (28%) 250 to 258 for the middle row; shared improved (60%) 508 to 515; primary fuel improved (4%) 401 to 514. No single denominator fits all four LPG education rows, because the row 1 range does not overlap the row 2 range.

For the child season check, adding the two season subgroups leaves two sessions unaccounted for. For the Overall child check, the arm-level gap is 5 measures. Neither gap changes a printed sign or a printed interval in the text, because the shortfalls are on counts only.

The benign alternatives were rerun. A block denominator of 261 for the LPG education rows was tested by hand, and it leaves a 0.7 to 1.1 point gap on each row. A denominator of 514 for the control principal-method block fits every value of that block. Neither alternative was adopted as a sealed explanation, because the paper does not state an unanswered-item rule for those blocks.

## Falsification Checks & Alternative Explanations

The table footnotes were checked. Table 2 has no footnote in the source. The only missing-data statement in the paper is: "Mothers (N=16) and children (N=1) with no valid exposure estimates were dropped from analyses." That statement covers the analysis population, not any education or cooking-location item, so it does not explain the education percentages.

For the supplement checks, Table 3 footnote 6 was tested as a possible explanation of the child Overall gap. The footnote states that one household had no identifiable cluster and is omitted from cluster-specific analyses. It quantifies one maternal estimate (5,655 against 5,654). The paper does not state the number of child measures for that household, so the footnote cannot be used to explain the five-measure child gap, and the gap remains sealed.

The alternative explanations left open by the paper are an unstated answered-item denominator for the education, cooking-location and firewood blocks, and an unstated participant count for the CO measures-per-participant row. Neither can be tested without the session data or the unanswered-item counts, which were not retrieved.

Other text statements were compared with the tables. The PM2.5 improved-biomass interval in the text (11% lower to 4% higher) and Table 4 (12% lower to 3% higher) differ by one unit in each bound. The two sets are consistent with a common unrounded bound, so the difference is within printed rounding. The post-intervention PM2.5 medians and quartiles in Table 3 and Table 4 also differ by one unit in three cells (96 against 97, 44 against 45, 64 against 65), which is inside the same tolerance. The Discussion's population density means (48.4, 48.6, 53.9) differ from Table 2 (46.8, 50.1, 53.3); the text does not state its population, so the values are not matched. The text's statement that more than 80% of PM2.5 sessions were high-validity does not hold for the printed counts, which give 79.4% (1,389 of 1,750); no kernel mode tests a worded inequality, so it is unsealed. The PM2.5 flow from 1,750 sessions to 1,389 leaves 14 sessions unaccounted for after the three listed exclusions (134, 184 and 29). No kernel mode tests the inequality, and the flow shortfall is not sealed because the text does not state that its list is complete.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the stated text only. The session-level exposure data, the Supporting Information validation tables and the trial registry record were not retrieved, so the primary exposure estimates (Table 4 and Table 5 percentages) were not recomputed. Their intervals were checked for containment of the point estimates only, which is not a substantive test.

The sealed findings are small in size. They sit in the abstract's interval for the main result, one interval in Table 5, a baseline descriptive table and count totals. They do not change the headline direction of any exposure estimate. The headline impact is recorded as not affecting the headline finding.

Counts: 20 checks sealed (9 reproduce, 11 fail). Five table items are listed as unsealed above (secondary cooking location, primary cooking location block, control principal-method block, CO measures per participant, and cluster size against households), and further text-against-table items are recorded as inconclusive or explained in the examination inventory.

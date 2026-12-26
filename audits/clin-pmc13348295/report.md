# Audit Report: Nurse leaders' perspectives on a feasibility randomized controlled trial evaluating an online training program to improve evidence-based leadership

- Work ID: `clin-pmc13348295`
- Track: `clinical-trials`
- DOI: `10.1186/s12912-026-04779-6`
- PMCID: `PMC13348295`
- Journal: BMC nursing

## Target Work & Canonical Source Anchors

The audited article is a qualitative descriptive study. It reports five mini-focus group interviews with 25 nurse leaders who had taken part in a feasibility randomized controlled trial of an online evidence-based leadership training. The abstract states that the feasibility trial was prospectively registered at ClinicalTrials.gov as NCT05244499 on February 7, 2022. The canonical source is the PMC JATS XML, recorded in the bundle as `pmc_pmc13348295`. The publisher PDF, Additional file 1 (COREQ checklist) and Additional file 2 (interview guide) were not downloaded. Figure 1 (an example of the analysis process) and Figure 2 (the summary of qualitative findings) are images and were not read.

The registry record for NCT05244499 was read only as metadata to confirm the registration dates. The registry's start date (2022-07-13) follows the study's first submission date (2022-02-07), so the registration precedes the start. No registry outcome comparison was run for this qualitative article.

## Audited Claims & Verbatim Quotes

The audit covers the printed counts and percentages of Table 1 (participant demographics, n = 25) and the recruitment sentence in the Methods. The verbatim source quotes are the locators stored in `proof.json`. The main quoted claims are the following.

- Recruitment, Methods, Sample size and non-participation: "All 59 intervention group participants were invited to join this qualitative study: 25 (42.4%) participated in the focus group interviews, while 34 (57.6%) did not respond."
- Table 1, Age block: "Age 30-39 yrs 5 (20%) 40-49 yrs 15 (60%) 50-59 yrs 5 (20%)".
- Table 1, Degree block: "Degree Bachelor 10 (40%) Postgraduate 15 (60%)".
- Table 1, length of working as a nurse leader: "< 10 yrs 11 (44%) 10-19 yrs 12 (48%) 20-29 yrs 2 (8%)".
- Table 1, total length of time working in healthcare: "< 20 yrs 9 (36%) 20-29 yrs 10 (40%) 30-39 yrs 6 (24%)".
- Results text, Study participants: "Approximately two-thirds held a postgraduate degree." The same section states that "Nearly half had 10-19 years of experience as a nurse leader" and that "over one-third had worked in healthcare for 20-29 years".
- Abstract: "we conducted five focus group interviews with 25 participants."

## Deterministic Forensic Verification

Rows run: 16 printed count-and-percentage cells. Table 1 has 14 such cells: Specialty 25 (100%); Age 5 (20%), 15 (60%), 5 (20%); Gender 25 (100%); Degree 10 (40%), 15 (60%); Position 25 (100%); years as nurse leader 11 (44%), 12 (48%), 2 (8%); years in healthcare 9 (36%), 10 (40%), 6 (24%). The Methods recruitment sentence adds 2 cells: 25 (42.4%) and 34 (57.6%).

Rows sealed: 13 cells in five `contingency` checks, all tagged REPRODUCED_CLEAN. `chk-1` is the Age block, `chk-2` the Degree block, `chk-3` the years-as-nurse-leader block, `chk-4` the years-in-healthcare block, and `chk-5` the recruitment pair. Each block was split by its printed heading, which is an independent block. The three single-category rows (Specialty, Gender, Position, each 25 of 25 = 100%) reproduce, but a single category tests nothing beyond the printed n. They are listed here as unsealed for that reason.

Arithmetic, with the values that are printed, derived, or read otherwise:

- Printed: every count and percentage in the table and the Methods sentence, and the printed n = 25 and n = 59.
- Derived: row sums 5+15+5 = 25; 10+15 = 25; 11+12+2 = 25; 9+10+6 = 25; 25+34 = 59. Exact percentages: 5/25 = 20.0%, 15/25 = 60.0%, 10/25 = 40.0%, 11/25 = 44.0%, 12/25 = 48.0%, 2/25 = 8.0%, 9/25 = 36.0%, 10/25 = 40.0%, 6/25 = 24.0%, 25/59 = 42.37%, 34/59 = 57.63%.
- Rounding bounds: at n = 25 each printed percentage is an exact multiple of 4%, so the printed value is exact with no slack. At n = 59, 42.4 is reproduced only by a count of 25 (the half-unit window 42.35 to 42.45 contains 25/59 = 42.373 and no other count from 0 to 59), and 57.6 only by 34 (window 57.55 to 57.65 contains 34/59 = 57.627).
- Read from figures: none. Figures 1 and 2 were not read, and no value was taken from them.

All 16 cells reproduced at the printed precision. No row missed. Near-threshold rows: 42.373 rounds to 42.4 and sits about 0.02 points above the lower half-unit boundary (42.35). 57.627 rounds to 57.6 and sits about 0.02 points below the upper boundary (57.65). Both are inside the half-unit window for one decimal place.

The sibling-variable rule for weighted or subgroup means does not apply to these rows, because they are raw counts and no weighted mean is printed.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram is at ![Mechanism diagram](diagrams/mechanism.svg). It shows the path from the printed counts to the four block checks and the recruitment check.

Sensitivity to the denominator: for each four-group block, the only integer denominator from the block's largest count up to 200 that reproduces every printed percentage at the printed decimals is 25. For the recruitment pair, the only denominator that reproduces both 42.4 and 57.6 is 59. So an alternative denominator, such as 24, 26 or a missing-item subset, would have produced a different printed percentage, and the printed percentages fix the denominators used in the table. For example, 15/24 = 62.5% and 15/26 = 57.7%, neither of which is the printed 60%.

Sensitivity to the recruitment denominator: at n = 59, the counts that print as 42.4% and 57.6% are exactly 25 and 34. The sum 25 + 34 = 59 equals the printed invited total, so the two recruitment cells form a complete partition of the invited group.

No counterfactual value changes any printed result, so the mechanism analysis does not alter the verdict.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a denominator other than the printed n. Each block sums to 25 and the recruitment pair sums to 59. A denominator of answered items would have to equal 25 for every block, which is consistent with the printed n and gives no independent evidence against it.

Alternative explanation 2, rounding. Every printed percentage matches its exact value at the printed precision, so no rounding explanation is needed.

Text statement not tested by a kernel check: the Results text says "Approximately two-thirds held a postgraduate degree." Table 1 prints 15 of 25, or 60%. Two-thirds of 25 is 16.7, so the wording overstates the printed share by about 6.7 percentage points. This is a verbal approximation, not a printed number, and no kernel check takes a verbal quantifier as input. It is therefore listed as unsealed and recorded for the reader. The printed table value is the one that reproduces.

Other text statements checked by hand. "Nearly half had 10-19 years" matches the printed 48%. "Over one-third had worked in healthcare for 20-29 years" matches the printed 40%. "Most were between the ages of 40 and 49" matches the printed 60%. "All 25 participants were female registered nurses" matches the Table 1 Gender row 25 (100%). The Methods statement of five groups of five participants gives 5 x 5 = 25, matching the abstract's "five focus group interviews with 25 participants". The Results name four categories and eight subcategories. Counted from the text, Category 1 has four subcategories, Category 2 has one, Category 3 has one and Category 4 has two, for a total of eight. Figure 2 was not read, so this count is from the text alone. The feasibility RCT numbers in the Methods (119 registered nurses, 59 intervention and 60 control) sum correctly: 59 + 60 = 119.

Statements that cannot be tested from this article: that the qualitative sample "was generally similar" to the feasibility RCT intervention group in gender, education and position. The RCT's own demographic table is in the companion article, which was not downloaded, so no kernel comparison is possible. Likewise the 21 nurses who completed the training and the 160 nurse leaders across the two hospitals cannot be checked against any printed table in this article.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal arithmetic of the demographic counts and the recruitment sentence. It does not assess the qualitative coding, the themes, the illustrative quotations, the category figure, the supplementary files, or the feasibility trial itself. No raw interview data were available, so the printed counts were taken as given and not verified against source data. The `contingency` kernel tests counts and percentages, not whether the participant categories are defined as the paper describes. The Table 1 counts describe the 25 participants interviewed, not the full intervention group.

Five substantive checks were sealed and each passed. The recruitment pair and the four Table 1 blocks are independent of one another, so the five checks do not repeat the same printed statistic. The single-category rows and the abstract sentence are not counted toward the verdict. The verdict is stated for the printed article as of the cached JATS XML.

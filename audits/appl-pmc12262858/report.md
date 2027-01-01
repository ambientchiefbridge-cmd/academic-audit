# Audit Report: Teenage mothers report poor health and economic functioning in Western Kenya: A call to action.

- Work ID: `appl-pmc12262858`
- Track: `applied-econ`
- PMCID: `PMC12262858`
- Journal: PLOS global public health (2025), DOI `10.1371/journal.pgph.0004732`

## Target Work & Canonical Source Anchors

- `pmc_pmc12262858` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12262858&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The study is a cross-sectional analysis of 6,089 female respondents aged 20 or older with at least one birth, drawn from the 2021 Lwala Household Survey in Migori County. Women are split into adult mothers (first birth at age 20 or older), teenage mothers to one child, and teenage mothers to two or more children. The paper reports one table of descriptive characteristics (Table 1), one table of unadjusted outcomes by group (Table 2), and regression estimates in Figures 2 to 4. The audit used the cached JATS XML only. The supplementary appendix (Fig A flow chart; Tables A to G), the survey microdata and the regression output were not retrieved, so no regression estimate was recomputed.

## Audited Claims & Verbatim Quotes

Table 1, Number of participants: "Number of participants 3,230 (54.9%) 1,813 (30.8%) 845 (14.4%) 6,089". The Methods state that "Each woman was categorized into a study group" and that the sample was "resulting in a final sample of 6,089 women".

Table 1, Married or cohabiting: "Married or cohabiting 2,696 (83.5%) 1,622 (89.5%) 757 (89.6%) 5,249 (86.2%)".

Table 1, Birth cohort rows: the Total column reads 89 (1.5%), 139 (2.3%), 368 (6.0%), 1563 (25.7%), 3,436 (56.4%) and 493 (8.1%).

Table 2: "Has loans 591 (18.9%) 392 (22.1%) 238 (28.6%)" and "Food insecurity 266 (8.3%) 201 (11.1%) 170 (20.2%)".

Abstract: "We found that among 6,089 mothers, 45.2% had their first child during adolescence." Discussion: "Our study found that 46.9% of the sampled women were teenage mothers."

Results, Health outcomes: "In absolute terms, 3.4% of adult mothers experienced the death of a child compared to 15.3% of teenage mothers to 2 + children." Table 2 prints 3.3% and 13.0% for the same outcome.

## Deterministic Forensic Verification

Sealed checks: six (claim-consistency flow and matched checks and contingency checks). Kernel rows run: six sealed checks plus the Table 2 rows summarized below. Kernel rows passing: 0 of the sealed six. Rows sealed as failing: six.

Table 1, group sizes against the stated total. The three group counts sum to 5,888 (3,230 + 1,813 + 845), 201 below the printed total of 6,089. The paper states that each woman was categorized into one group, so the groups should partition the sample. The printed group percentages (54.9, 30.8, 14.4) reproduce on 5,888, not on 6,089. Sealed as `flow` with `partition` set and the two stated totals.

Table 1, married row. The group cells are 2,696, 1,622 and 757, which sum to 5,075. The printed total is 5,249, 174 above that sum. Sealed as `flow`. The printed percentage for the total (86.2%) reproduces on 5,249 of 6,089 (86.20%) and on 5,075 of 5,888 (86.19%).

Table 1, birth-cohort rows. The six Total-column cohort counts sum to 6,088, one below the printed 6,089. Changing the last cohort count from 493 to 494 would close the gap; the paper does not say which count is intended. Against the group total of 5,888, the cohort Total column is 200 higher. Each cohort group column (the three separate group columns) sums exactly to its group size, so the shortfall sits only in the Total column. Sealed as `flow`.

Table 2, Has loans. Printed percentages 18.9 (591 of 3,230), 22.1 (392 of 1,813) and 28.6 (238 of 845) are not reproduced; the exact values are 18.297, 21.622 and 28.166. All three cells fail. Sealed as `contingency` with the three cells in one row.

Table 2, Food insecurity. Printed 8.3 (266 of 3,230) and 20.2 (170 of 845) fail; exact values 8.235 and 20.118. The printed 11.1 (201 of 1,813) reproduces (11.087). Sealed as `contingency` with the row's three cells.

Smaller denominators were tested before sealing. For each failing cell, these denominators reproduce the printed percentage: Has loans 3,119 to 3,135 in group 1, 1,770 to 1,777 in group 2 and 831 to 833 in group 3; Food insecurity 3,186 to 3,224 in group 1 and 840 to 843 in group 3. A few percent of unanswered loan questions and fewer unanswered food questions would therefore explain every failing cell, in the same way that the religion and wealth blocks in Table 1 reproduce on their own sums. The paper prints no missing count or separate base for either row, so the rows are sealed against the printed group sizes, with item non-response as the most likely cause.

Abstract and discussion, teenage share. The abstract gives 45.2% and the discussion gives 46.9% for the same quantity (unadjusted share of the sampled mothers whose first birth was before age 20). The counts printed in the paper give 2,658 teenage mothers, which is 45.1% of 5,888 and 43.7% of 6,089. Neither sentence reproduces from the printed counts. Sealed as `matched`: the two values differ by 1.7 percentage points, against a tolerance of 0.1.

Rows that pass (not separately sealed): the 13 Table 2 percentages outside the Has loans and Food insecurity rows reproduce on 3,230, 1,813 and 845. The Table 1 birth-cohort group columns sum exactly to 3,230, 1,813 and 845. The Table 1 percentages in the three group columns reproduce on 5,888, the sum of the three groups.

Not sealed, with reasons. The Table 1 religion block sums to 3,189, 1,785, 823 and 5,978 against group sizes 3,230, 1,813, 845 and 6,089 (shortfalls 41, 28, 22 and 111). The wealth-index block sums to 3,207, 1,805, 843 and 6,053 (shortfalls 23, 8, 2 and 36). Each printed percentage in those blocks reproduces on its own block sum. Religion and wealth are survey items that respondents can leave unanswered, and the paper prints no missing count or block total for either, so the shortfalls are listed and not sealed.

Table 2 p-values, not sealed. The note says they come from t-tests on unadjusted outcomes. Five of them do not follow from the printed counts and group sizes (two-sided, pooled and Welch t-tests, derived):

| Row and comparison | Printed percentages | Printed p | Recomputed p |
| --- | --- | --- | --- |
| Has loans, (1) vs (2) | 18.9, 22.1 | 0.001 | 0.0042 to 0.0050 |
| Has loans, (2) vs (3) | 22.1, 28.6 | 0.0542 | 0.0002 to 0.0003 |
| Poorest mental health, (1) vs (2) | 28.6, 32.9 | 0.011 | 0.0015 to 0.0017 |
| Short birth spacing, (1) vs (2) | 27.1, 30.2 | 0.004 | 0.016 to 0.017 |
| Short birth spacing, (2) vs (3) | 30.2, 74.9 | 0.0113 | below 0.0001 |

The loan comparison of groups 2 and 3 is the one where the .05 decision differs. The remaining 13 p-values agree. These rows are not sealed for two reasons. The kernel has no t-test from counts, and its chi-square check needs the number of women without each outcome, which is not printed and cannot be bound here. The table also prints no test statistic, degrees of freedom or variance form, so a clustered standard error could move the smaller gaps. It could not plausibly explain the last row.

Text against table, child mortality. The Results give 3.4% and 15.3%; Table 2 gives 3.3% and 13.0%. The text's 11.9 point gap equals the regression coefficient in Figure 3, and the Figure 3 note says each bar is the control mean plus the coefficient, so 15.3% is 3.4% plus 11.9 points, an adjusted value. The 3.4% against 3.3% for adult mothers may reflect the regression sample. Not sealed, because the two sources state different quantities.

Text against table, short birth spacing. The Discussion gives 27 pp. The unadjusted Table 2 gap is 47.8 pp (74.9 minus 27.1), and the Results give 24.9 pp (95% CI 21.6 to 28.2) as an adjusted estimate. The Discussion states no adjustment, so it cannot be matched to either. Not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the group-size sums, the shortfall is 201 women if the three groups are the full sample, and it is 0 if the sample is 5,888. The paper prints 6,089 in three places (Methods, Table 1 total, and the abstract's 6,089 mothers), so both readings are not available at once. The printed group percentages reproduce on 5,888, which supports the groups as the analytic base.

For the married row, the shortfall is 174 (5,249 against 5,075). Its total percentage (86.2%) reproduces as 5,249 of 6,089 and as 5,075 of 5,888, so the percentage cannot tell the two readings apart. The cohort total is 6,088, so a single digit change (493 to 494) would close that sum.

For the two Table 2 rows, the smaller denominators that reproduce the failing cells differ from the base of the other rows. Each row would need its own base, as item non-response would give, and the paper prints none.

For the teenage share, 2,658 teenage mothers over 5,888 gives 45.1%, and over 6,089 gives 43.7%. The abstract's 45.2% and the discussion's 46.9% therefore cannot both be the same quantity computed from the printed counts. Neither is recovered from any printed count pair.

## Falsification Checks & Alternative Explanations

Alternative one: the supplementary flow chart (Fig A) may show an exclusion between the survey respondents and the three study groups. The supplement was not retrieved, so this is not ruled out. The paper's main text states the analytic sample as 6,089 and also lists the three groups as the final analytic sample, and no main-text sentence explains the gap. If Fig A shows the 201 women as excluded from the groups, the Table 1 total is the only printed figure that disagrees with the groups.

Alternative two: the regression sample (non-missing covariates, per the sensitivity analysis) might differ from the descriptive sample. The paper prints no count for that sample in Table 1 or Table 2, and the Table 1 note says all variables in that table entered the regression as covariates. The regression-based text values (for example 3.4% and 15.3%) are the control mean plus the adjusted coefficient, according to the Figure 3 note, so they need not equal Table 2.

Alternative three: the Table 2 percentages may use a different unit for loans or food insecurity (for example household rather than respondent). The table note does not say so, and the counts themselves are printed as respondent counts, so this reading is not supported by the paper.

Alternative four: the p-values in Table 2 may come from a test other than a two-sample t-test on proportions. The note states t-tests, so only that test is considered; no other test is named.

Not sealed, and the reasons: the regression estimates in Figures 2 to 4 (no respondent-level data); the Table 1 religion and wealth blocks (survey items that may be unanswered); the Table 2 p-values (no kernel check fits, and the statistics and variance form are not printed); the text's child-mortality rates (an adjusted value) and the discussion's 27 pp (adjustment not stated); and the discussion's phrase that teenage motherhood "halves" primary completion (Table 2 gives ratios of 0.78 and 0.35 for the two teenage groups, so the word describes neither group).

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages and statistics in Tables 1 and 2, the abstract and discussion sentences that state sample shares, and the text sentences that repeat table values. It does not cover the regression estimates, the survey design, the supplementary appendix or the survey data, which were not retrieved. The sealed findings are internal arithmetic inconsistencies in the printed numbers; they do not establish which count is intended, and they do not test the causal claims of the paper. None of the sealed rows changes a regression estimate reported in the paper, so the headline impact is recorded as not affected.

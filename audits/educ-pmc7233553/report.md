# Audit Report: Recreational drug use among Nigerian university students: Prevalence, correlates and frequency of use

- Work ID: `educ-pmc7233553`
- Track: `education`
- DOI: `10.1371/journal.pone.0232964`
- PMCID: `PMC7233553`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The target is a cross-sectional study of 784 university students selected by stratified random sampling, with binary logistic regression for ever use and current use of drugs. The Abstract states a final sample of 784. The canonical source is the PMC JATS full text, `pmc_pmc7233553`, retrieved from the NCBI efetch endpoint and hashed in `source_snapshot.json`. The paper prints three tables: Table 1 (sociodemographic and family characteristics by gender, with counts and column percentages), Table 2 (ever use: yes and no counts with row percentages, unadjusted and adjusted odds ratios), and Table 3 (current use, same layout). The paper has one figure, which was not recomputed. The precheck reported no supplements for this paper, so no supplement-based check was run.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition in Table 1, the row counts and percentages in Tables 2 and 3, and the percentages printed in the Results text. The Abstract sentence reads: "a final sample of 784 male and female university students". The main quoted rows are:

- Table 2: "Adequate/moderate support 160 (22.0) 559 (77.7)" and "Nuclear 89 (19.7) 362 (80.3)".
- Table 3: "Adequate/moderate support 26 (42.6) 35 (57.4)" and "Nuclear family 69 (21.2) 256 (78.8)".
- Table 2, whole sample: "All participants 191 (24.5) 589 (75.5)".
- Results text: "Most participants were aged 24 years and below (66.9%)".
- Results text: "23.8% used drugs in more than 10 days of the last month", with "n = 25/84" for males and "13.3%; n = 7/53" for females.
- Table 1: "Muslim 208 (26.6) 105 (26.6) 103 (27.1)".
- Table 3: "Once month or in a year 30 (55.6) 24 (55.6)".

## Deterministic Forensic Verification

This audit ran 25 checks. 12 reproduced the printed values and 13 recorded discrepancies. Each percentage was tested at one decimal with the half-unit tolerance of 0.05 points, on its printed denominator or on the sum of the two printed counts in its row.

The discrepancies are:

1. Table 3, adequate/moderate support: 26 + 35 = 61 students (derived), against 160 + 559 = 719 in Table 2 (derived). The Table 3 row is identical to the reference row below it.
2. Table 3, nuclear family: 69 + 256 = 325 (derived), against 89 + 362 = 451 in Table 2 (derived) and 454 in Table 1.
3. Table 2, religion rows: 192 yes and 592 no (derived), above the whole-sample row of 191 and 589.
4. Table 2, attendance rows: also 192 and 592 (derived), above 191 and 589.
5. Table 2, Muslim row: 64 + 146 = 210 (derived), against 208 in Table 1.
6. Table 3, Muslim row: 47 + 163 = 210 (derived), against 208 in Table 1.
7. Table 3, mother not alive: 22 + 61 = 83 (derived), against 82 in Table 1.
8. Results text, aged 24 years and below: 66.9%, against 603 of 784, or 76.9% (derived).
9. Table 1, male Muslim: 26.6%, against 105/402 = 26.12 (derived).
10. Table 2, adequate/moderate support yes: 22.0%, against 160/719 = 22.25 (derived).
11. Table 3, once a month or in a year, no column: 55.6%, against 24/54 = 44.44 (derived).
12. Results text, females using drugs on more than 10 days: 13.3%, against 7/53 = 13.21 (derived).
13. Results text, all current users on more than 10 days: 23.8%, against 32/137 = 23.36 (derived).

All 46 percentage cells of Table 2 and all 46 of Table 3 were run on their own row totals. One cell in each table fails (items 10 and 11). No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The unadjusted odds ratios in Tables 2 and 3 were recomputed by hand from the printed counts. All 12 in Table 2 and 10 of 12 in Table 3 match the printed estimates and intervals within 0.02. The two that do not are the rows in items 1 and 2.

For nuclear family, the Table 3 counts as printed give an odds ratio of 1.62 (derived), against the printed 0.63 (0.44-0.92). With the nuclear row and the reference row exchanged, the counts give 0.62 with an interval of 0.42 to 0.90 (derived), close to the printed values. The reference row totals 448 (derived), near the 451 nuclear family students in Table 2. For adequate/moderate support, two identical rows give an odds ratio of 1.00 (derived), against the printed 0.24 (0.14-0.42). The printed odds ratios are therefore consistent with counts other than the ones shown in these rows.

For the mother item, a count of 60 in place of 61 would give the Table 1 total of 82 and an odds ratio of 0.53 (derived), the printed value. For the age sentence, the Table 1 percentages 27.9 and 49.0 add to 76.9 (derived), ten points above the printed 66.9. The remaining percentage differences are between 0.1 and 0.5 points, apart from item 11, where the no column repeats the yes column.

## Falsification Checks & Alternative Explanations

The first alternative is missing responses. Missing answers can make the categories of a variable sum to less than the sample, but not to more. The Table 2 religion and attendance rows and the Table 3 mother row exceed their totals, so missing answers do not explain them. The gaps in items 1 and 2 (658 and 126 students, derived) are far larger than any shortfall in the paper.

Several Table 1 blocks sum to fewer than 784: residence 783, religion 782, living arrangement 773, mother alive 782, family type 780 and family support 783 (derived). The Table 2 whole-sample row sums to 780 (derived). The printed percentages use these smaller totals, which is consistent with unanswered items. The Methods describe the 784 questionnaires as having "complete responses", but the paper does not state that each category list is exhaustive. These shortfalls are listed in the inventory and were not sealed.

The second alternative is a different group definition. The row labels for nuclear family, adequate or moderate support, and Muslim are the same across the tables, and the paper states no different grouping for current use.

The third alternative is rounding. None of the failing percentages lies on a rounding tie at one decimal, so half-up and half-even rounding agree. For item 13, no whole number of students out of 137 gives 23.8%.

Three further items were not sealed. The text says adequate support made current use 53% less likely, while the adjusted odds ratio of 0.39 corresponds to 61% lower odds (derived). The text says age remained significant in the adjusted current-use model, while Table 3 prints 0.60 (0.36-1.01) without a significance mark. The household items (living with the father or the mother) have counts of 689 and 718 (derived), above the 654 and 700 students whose parent is alive, and the paper does not print the rule for who answered them.

## Limitations & Scope of Verdict

The verdict covers Tables 1 to 3, the Abstract and Methods sample statements, and the percentages printed in the Results text. The adjusted odds ratios quoted in the Abstract come from Table 2 and cannot be recomputed from printed counts, so they are untested. The figure was not recomputed, and no supplement was retrieved. The study's underlying dataset, which the paper cites in another article, was also not retrieved.

Some Table 1 percentages (living arrangement, religion, family type and family support) reproduce by hand on sums of three or four printed counts. Those sums are not printed and cannot be bound to a single source token, so these cells were not sealed as passing checks.

The verdict is FINDING_CONFIRMED, with 13 recorded discrepancies. The verdict does not state which of two conflicting values is correct. The overall impact is recorded as unclear. The abstract's family support estimate comes from Table 2, where the unadjusted odds ratio agrees with the counts, but the Table 3 family support and family structure counts cannot support the odds ratios printed beside them.

# Audit Report: Joinpoint trend analysis of prevalence of combustible and non-combustible tobacco product use by adults in the United States, using cross-sectional data from NHIS 2015-2023.

- Work ID: `nutr-pmc12811843`
- Track: `nutrition-epi`
- DOI: `10.18332/tid/213343`
- PMCID: `PMC12811843`
- Journal: Tobacco induced diseases

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC12811843 (`pmc_pmc12811843`, SHA-256 `a396b70e76b6f83f8590d01dfcffe365e6f9b5cc1542732df762d28caa2c956c`). The paper is a pooled secondary analysis of the US National Health Interview Survey for 2015 to 2023. It reports unweighted counts of people using any tobacco, combustible tobacco, or non-combustible tobacco (`n`), survey-weighted prevalences (%) with 95% confidence intervals, and joinpoint annual percentage changes (APCs), by sex and by four age groups (18-24, 25-34, 35-54, and 55 or older). The printed tables are Table 1 (any use), Table 2 (combustible use), and Table 3 (non-combustible use). Each table has 15 subgroup series (both sexes, males and females, each with an all-adults row and four age rows) across 9 survey years, so each table prints 135 count values, 135 prevalence values and 135 interval pairs.

Supplementary Tables 1-4 and Figures 1-4 were not retrieved. Claims that depend only on them are not audited here.

## Audited Claims & Verbatim Quotes

The audit covered three groups of printed values.

First, the Results text states that the analysis population is 51,791 respondents, 30,565 males and 21,226 females. Table 1 prints unweighted counts of people reporting any tobacco use. The nine-year sums of those counts are 51,791 (both sexes), 30,565 (males) and 21,226 (females). The Table 1 caption and the Results text ("Table 1 shows unweighted number of users") describe the same counts as users, while the sentence that states the totals calls them respondents. The inclusion quote used for the partition checks, from the Abstract, is: "All NHIS participants with valid data on tobacco use, age and sex were included in the analyses."

Second, Table 2 prints the unweighted combustible-user counts. The printed male count for ages 25-34 in 2019 is 552 (quoted as "467 552 429 426 376 380" in the Table 2 male block). The printed male total for 2019 is 2871 ("Males ≥ 18 Sample size, n 3346 3414 2670 2534 2871 2536 2400 2263 2344"). The printed female count for ages 25-34 in 2019 is 378 ("356 378 251 271 208 219"). The printed both-sexes count for ages 25-34 in 2019 is 900 ("823 900 680 697 584 599").

Third, the Abstract and Results state APCs of -1.0% (95% CI -2.1 to 0.12) for any use, -3.6% (95% CI -4.6 to -2.6) for combustible use, and 8.9% (95% CI 6.5 to 15.8) for non-combustible use after 2017. Age-specific combustible APCs are -12.2%, -5.2%, -2.5% and -1.2%.

## Deterministic Forensic Verification

Rows run and sealed:

- Count conservation, age groups against the sex total (`supplement_conservation`, denominator conservation): 81 rows (3 tables x 3 sex groups x 9 years). One row fails: Table 2, males, 2019. The four printed male age counts (141, 552, 1051, 1157) sum to 2901. The printed male total is 2871. The difference is 30. Sealed as chk-1.
- Count conservation, sexes against the age group (`supplement_conservation`): 108 rows (3 tables x 4 age groups x 9 years). One row fails: Table 2, ages 25-34, 2019. The printed male count (552) plus the printed female count (378) sum to 930. The printed both-sexes count is 900. The difference is 30. Sealed as chk-2.
- Count conservation, sexes against the both-sexes total: 27 rows (3 tables x 9 years). All pass.
- Count bounds: for every cell (3 sex groups x 5 age rows x 9 years), the any-use count is at least the larger of the combustible and non-combustible counts and at most their sum. 135 rows; none fail.
- Prevalence bounds: the same ordering applied to the weighted prevalences, with a tolerance of 0.05 percentage points. 135 rows; none fail.
- Prevalence-interval containment and ordering: 405 rows. One fails: Table 3, males, ages 25-34, 2018. The printed interval is 11.3-4.8, with a printed prevalence of 13.0. The upper limit is below the lower limit, so the interval cannot contain the estimate. Sealed as chk-3 (`regression_consistency`, interval containment).

Sealed checks: all 3 failing rows (two count sums and one interval). The finding verdict rests on them and is provisional.

Derived values. The male 2019 age-group sum (2901) and the both-sexes 2019 age-group sum (930) are computed from the printed counts. The implied count is 522 in two independent ways: the printed male total minus the other three male age counts (2871 - (141 + 1051 + 1157) = 522), and the printed both-sexes total minus the printed female count (900 - 378 = 522). Both gaps are exactly 30.

Printed values, derived values, and figure values. The counts and intervals are printed. The sums, differences, implied counts and log-linear fits are derived. No value was read from a figure image. Figures 1-3 were not read.

Sibling-variable review. The rule for sums was applied to every sibling split in each table. The age split and the sex split were both run for every year and every table, and the only failures are the two rows above. Table 1 and Table 3 pass every sum.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sums that fail and the single printed cell that both sums depend on. The interval failure (chk-3) is a separate cell in Table 3. An upper limit of 14.8, which adds one leading digit to the printed 4.8, would give an interval midpoint of 13.05, close to the printed 13.0 (derived); the paper does not confirm that value.

Single-cell test. The count that reproduces both totals is 522 in place of the printed 552 (a change of the second digit, 5 to 2). With 522, the male age-group sum is 2871, which matches the printed male total, and the both-sexes 25-34 sum is 900, which matches the printed both-sexes total. No other single printed cell closes both checks. Changing one male age count (141, 1051 or 1157) closes chk-1 only. Changing the female 25-34 count (378) to 348 closes chk-2 only. Changing the printed male total (2871) to 2901 would make the male and female totals sum to 5117 instead of the printed both-sexes total of 5087.

Headline sensitivity. The count feeds neither the APCs nor the prevalences. The joinpoint analysis is based on the weighted prevalences and their intervals, so the headline estimates do not depend on this cell. The impact is recorded as `does_not_affect_headline` with severity tier `tier2_table_arithmetic`.

## Falsification Checks & Alternative Explanations

Each failing row was rerun under the benign alternatives the paper does not rule out.

1. Excluded or missing records. The Abstract states that all NHIS participants with valid data on tobacco use, age and sex were included. No exclusion is declared. An alternative in which 30 males aged 25-34 were excluded from the totals would close both gaps, but it would require a declared exclusion of 30 that the paper does not state and that the inclusion sentence rules out. `declared_missing_or_excluded` is therefore set to 0 in both checks.
2. Another denominator. The printed counts are unweighted user counts. The sums and totals are all unweighted and use the same definition, so no change of denominator closes the gap without a changed cell.
3. Rounding. Counts are integers, so no rounding tolerance applies.
4. Sibling splits. Every other sibling split in the same tables reproduces, so the gap is not a table-wide denominator issue.
5. Interval method (chk-3). Any method gives an upper limit that is not below the lower limit, so the choice of survey method does not explain 11.3 to 4.8.

Rows that were not sealed, with the reason:

- Weighted prevalences and their intervals in Tables 1-3 (405 pairs, of which 404 pass containment). They use survey weights, strata and clusters that are not printed, so they cannot be recomputed from the printed counts.
- Overall weighted-mean comparisons (overall prevalence against sex and age prevalences). These are survey-weighted, so they are not counted as checks.
- The APCs in the Abstract and Results. Joinpoint software fits segments with weights and a permutation-based test that the paper does not fully specify. Unweighted log-linear fits to the printed 2015-2023 prevalences give -1.02% (any use), -3.55% (combustible use), -12.24%, -5.21%, -2.50% and -1.19% (combustible, by age). These agree with the printed values within rounding, but agreement with a descriptive fit is not a test of the joinpoint estimate. An unweighted log-linear fit to the non-combustible prevalences for 2017-2023 gives 9.05% per year, against the printed 8.9% (joinpoint segment, 95% CI 6.5 to 15.8). The segment cannot be located from the printed data, so it is not sealed.
- The labels "respondents" (Methods and Results) and "users" (Table 1 caption). The printed totals equal the sums of the user counts, but the paper does not print the number of respondents. The two labels describe different quantities, so this is not a claim-consistency mismatch and it is not sealed.
- Claims that depend on the Supplementary Tables and Figures, including the statement that the prevalence of EC use exceeded that of cigarettes among adults aged 18-24 in 2023. These were not retrieved.

## Limitations & Scope of Verdict

The verdict covers the two printed count sums in Table 2 and the one interval in Table 3, and nothing else. It does not establish that the paper's prevalence estimates, intervals or APCs are correct or incorrect, because they depend on survey design information and on the joinpoint method, neither of which is printed. The verdict is provisional: it depends on the printed values in the cached JATS XML, and no erratum or corrected table was retrieved. The Supplementary Tables and Figures were not downloaded, so claims that rely on them are outside the scope of this audit. The reported counts of 51,791, 30,565 and 21,226 were checked as sums of the printed Table 1 counts. The paper's own label for those counts differs from the table caption, and that difference is recorded above without a verdict.

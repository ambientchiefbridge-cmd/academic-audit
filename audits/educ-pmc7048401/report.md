# Audit Report: Facilitating Growth through Frustration: Using Genomics Research in a Course-Based Undergraduate Research Experience

- Work ID: `educ-pmc7048401`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v21i1.2005`
- PMCID: `PMC7048401`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The target is a 2020 article describing a course-based undergraduate research experience (CURE) in which students annotate genes with Genomics Education Partnership tools. Its central interpretive claim is that struggle, described as "formative frustration," supports learning. The canonical source is the PMC JATS XML record `pmc_pmc7048401`, retrieved from the NCBI E-utilities endpoint and pinned by the SHA-256 digest recorded in `source_snapshot.json`. The cached full text contains the article body and six tables.

This audit uses Table 4 (student survey comments, N = 647), Table 5 (student focus-group comments, seven groups, 669 comments), and the in-text counts that restate them. Tables 1 to 3 (faculty survey coding) and Table 6 (quotations) were read but are not entered as checks. The article reports no inferential test statistics or p values, so the precheck produced no nhst leads. No value in this report was read off a figure image; the figures were not used.

## Audited Claims & Verbatim Quotes

Claim A (focus groups, Table 5 and body text). The body states that "manual analysis revealed that 11% of comments (75 of 669) included a keyword or phrase associated with struggle or frustration, and of these, 72% (54 of 75) also referenced learning gains." Table 5 prints seven rows of total comments, frustration comments, and frustration-plus-learning comments, each with a printed percentage, and an aggregate row of 669, 11.2% (n = 75), and 72.0% (n = 54). Source locator: `table-wrap t5-jmbe-21-6`.

Claim B (student survey, Table 4 and body text). Table 4 prints "Frustration only (55/647 = 8.5%)" and "Frustration and Success (71/647 = 11.0%)". The body states that "only 20% of comments (126 of 647) were identified as mentioning struggle or frustration, yet over half of these comments (56%; 71 of 126) also mentioned success." Source locator: `table-wrap t4-jmbe-21-6`.

## Deterministic Forensic Verification

Two checks were run with the `contingency` kernel. It verifies that printed totals equal the sums of the printed cells, and that each printed percentage reproduces from its printed count and denominator at the printed precision.

chk-1 (focus groups, Table 5): REPRODUCED_CLEAN. The seven frustration counts (12, 8, 9, 12, 17, 11, 6) were entered as one column and checked against the printed aggregate of 75. Their sum is 75, which matches. Sixteen printed percentages were checked at one decimal: seven group percentages of total comments, the aggregate 11.2% (75 of 669), seven group percentages of frustration comments, and the aggregate 72.0% (54 of 75). All sixteen reproduce.

chk-2 (student survey, Table 4 and body text): REPRODUCED_CLEAN. The two Table 4 counts (55 and 71) were entered as one column and checked against the 126 printed in the body text. Their sum is 126, which matches. Three printed percentages were checked: 8.5% (55 of 647) and 11.0% (71 of 647) at one decimal, and 56% (71 of 126) at integer precision. All three reproduce.

Hand reconciliations, not entered as checks because these tables print no percentages for them: Table 1 positive effects sum to 96 across nine printed subcategories (26, 17, 15, 10, 9, 9, 4, 4, 2). Table 2 positive effects sum to 112 (40, 27, 16, 9, 7, 7, 6), and its negative effects sum to 15 (7, 6, 2). Table 3 reasons sum correctly within each block: 84 (43, 27, 14), 102 (39, 32, 17, 8, 6), 22 (17, 5), and 53 (39, 9, 5). The focus-group totals sum to 669, the frustration counts to 75, and the frustration-plus-learning counts to 54.

Printed values are all table cells and the percentages and totals quoted above. Derived values are the exact quotients (for example, 12 divided by 81 equals 14.815 percent) and the column sums.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the path from printed counts to printed percentages. A one-decimal printed value reproduces when the exact quotient lies inside its half-unit interval of 0.05 points on either side. For the nineteen percentages in chk-1 and chk-2, every exact value lies inside its interval. The tightest case is 6 of 101, which equals 5.9406 percent against a printed 5.9; its interval is [5.85, 5.95), so the margin to the nearer bound is 0.0094 points. The margin for 71 of 126 at integer precision is 0.15 points.

One printed value does not reproduce at integer precision. The body text says "only 20% of comments (126 of 647)", and the Table 4 footnote says "approximately 20%". The exact value is 126 divided by 647, which is 19.4745 percent. Its integer rounding interval is [19.5, 20.5), so the exact value misses the lower bound by 0.0255 points. This gap is under the 0.2-point exclusion and is not counted. Derived sensitivity: a denominator of 615 through 646 would place 126 of N inside [19.5, 20.5), and the printed 647 is the first integer outside that range. No alternative denominator is asserted as the true one.

## Falsification Checks & Alternative Explanations

The REPRODUCED_CLEAN verdict requires a methods quote, and both checks carry one. The focus-group footnote states that comments were "manually evaluated as to whether they contained a word or phrase signifying frustration." The survey footnote states that comments "were examined in light of the number of comments that were coded as" mixed.

Alternative explanations considered:

1. Different denominators across tables. The 647 survey comments and the 669 focus-group comments are separate datasets, as the text describes. Each table's sums close on its own denominator, so no cross-table denominator is needed.
2. Table 1 negative row. The printed negative subcategories (18, 6, 4, 3) sum to 31 of the printed negative total of 46. The row "Less accomplished during project" prints no count. The remaining 15 responses may belong to that row, which cannot be verified from the printed table. This is recorded as a discrepancy and is not counted.
3. The "20%" wording. The exact figure is 19.47 percent, and the footnote uses "approximately." The difference is inside the exclusion described above and is recorded, not counted.
4. Duplicated rows. Inspection of Tables 4 and 5 shows no repeated rows or repeated count tuples, so no cloned-tuple concern arises.
5. Coding reliability. Searches of the cached full text for "coder," "reliab," "kappa," and "inter-rater" returned no matches. The text therefore does not report how many people coded the comments or an agreement statistic. This is a scope observation about the methods, not a computed check.

## Limitations & Scope of Verdict

The verdict covers arithmetic only: that the printed counts sum to the printed totals and that the printed percentages reproduce at the printed precision. It does not evaluate the qualitative coding categories, the NVivo procedure, the assignment of comments to frustration or learning categories, or the article's inference that frustration is formative. The article reports no inferential statistics, so none could be tested.

Appendix 2 (faculty survey) and Appendix 3 (focus-group protocol) are referenced in the text but were not examined. The precheck lists one supplement, which was not opened. The figures were not used. Findings outside the two checked tables are limited to the hand reconciliations listed above.

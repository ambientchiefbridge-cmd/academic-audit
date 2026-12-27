# Audit Report: Student Behaviors and Interactions Influence Group Discussions in an Introductory Biology Lab Setting

- Work ID: `educ-pmc8693937`
- Track: `education-policy`
- DOI: `10.1187/cbe.20-03-0054`
- PMCID: `PMC8693937`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc8693937` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8693937&retmode=xml` (SHA-256: `d898ffb7c0542c99a5d043ebb99e7a14a14399e2b65a167445d6c14b9adf3bff`)

The article reports a mixed-methods study of 30 student groups (91 analysed discussions) in an introductory biology laboratory course. It codes 15 interaction behaviours, assigns ten student roles, and scores each discussion on an Exchange of Quality Reasoning scale. The audited material is the JATS full text in the cached PMC record. The one supplement listed in the cache was not retrieved, and no figure image was read.

## Audited Claims & Verbatim Quotes

The audit covers the printed numbers in Tables 1, 4, 6, 7, 9 and 10, the chi-square statements in the Results and the Figure 4B caption, and the sample sizes stated in the Methods, Results and Abstract.

The primary quotations are these. Table 10: "Percent of students (n = 109)", "Strict preference 23.4%" and "strict role preference (n = 29)". Table 4A: "Post 0.85 (0.07)" with the footnote "n = 46; paired t test". Table 7: "All male 3 All female 9 ... Homogeneous for gender 11", with the Results sentence "9 of the 11 homogeneous gender groups". Table 9: the nine role rows and the printed total "357 total individual roles". Results: "(12, N = 91) = 17.51, p = 0.1267" and the Figure 4B caption "χ2(9, N = 91) = 41.849, p = 3.502e-06".

## Deterministic Forensic Verification

Six checks were sealed through the kernel. Four are defects, one is a minor drift, and one reproduces.

1. Table 4A post-course SD (grimmer, mean 0.85, SD 0.07, n = 46, whole-number counts). The kernel returned ARITHMETIC_IMPOSSIBILITY. For integer counts with mean 0.85 across 46 students the sum must be 39, which gives a sample SD of at least 0.363. The printed 0.07 is below that floor by a factor of about five.
2. Table 7 homogeneous-for-gender groups (claim_consistency, flow over clusters). The printed parts are all male 3 and all female 9, which total 12, against a printed total of 11. The kernel returned CLAIM_CONSISTENCY_MISMATCH. The Results sentence repeats 11.
3. Table 7 cross-classification (claim_consistency, flow over clusters). Every group is heterogeneous for gender (19), heterogeneous for race/ethnicity only (18 - 11 = 7, derived) or homogeneous for both (3). These add to 29 against the printed total of 30. The printed margins imply 4 groups homogeneous for both. The kernel returned CLAIM_CONSISTENCY_MISMATCH.
4. Results chi-square for role distribution (nhst, chi-square, df 12, statistic 17.51). The recalculated p is 0.1314 against 0.1267 printed. The kernel returned MINOR_NHST_DRIFT. The decision (not significant) is unchanged.
5. Figure 4B chi-square for discussion quality (nhst, chi-square, df 9, statistic 41.849). The recalculated p is 3.502e-06, which matches the printed value. The kernel returned REPRODUCED_CLEAN.
6. Table 10 strict role preference (contingency). Part B gives 29 students with a strict preference, and its four role counts (6, 14, 6, 3) add to 29. Part A gives 23.4% of n = 109. The recalculated share is 29/109 = 26.6%. The kernel returned CONTINGENCY_MARGIN_IMPOSSIBILITY.

Rows run by hand and not sealed. The percentage-to-count checks could not be sealed. The kernel's proportion form needs the constant 100 as a printed token, and this paper prints no 100 anywhere in the cached record, so these values cannot be bound. Under the whole-count model, which is the correct model for a percentage of students or discussions, the following values are impossible: 49.2% and 27.4% of n = 109 (Table 10A); 47.8% of n = 45 (text), which reproduces only with n = 46; 72% of n = 91 (Results, Figure 4A); and 26% of 16 students (Results, Table 4B text). Each is listed in the inventory with both printed values. The Table 4B percentages 23.9, 28.3, 34.8 and 13.0 reproduce exactly from the counts 11, 13, 16 and 6 out of 46.

Other counts were checked by hand. The Table 9 group-count column reproduces with 91 discussions (75/91 = 82.4%, and so on). The Table 1 blocks reproduce with n = 97 and not with the 98 consenting students, so the block is listed as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the six sealed checks. For the Table 4A standard deviation, the floor of 0.363 comes from the least dispersed integer distribution consistent with a sum of 39 across 46 students; any other integer distribution has a larger SD. The minimum is achieved by 39 students with one statement and 7 with none, so the bound does not depend on any assumed maximum count.

For Table 7, the gender split would close with all male 2, all female 8, or a total of 12. The cross-classification would close with 4 groups homogeneous for both in place of 3.

For Table 10, all three part A percentages reproduce with n = 124 (61, 34 and 29 students), which exceeds the 121 students enrolled. No printed sample size in the paper gives 23.4% for 29 students: 29/121 is 24.0% and 29/98 is 29.6%.

For the role chi-square, the recalculated p is 0.1314 using the stated df of 12. The printed p (0.1267) would need a statistic of about 17.65 at 12 degrees of freedom. The rounding bounds of 17.51 (17.505 to 17.515) give p between 0.1312 and 0.1316, so the printed p does not match the printed statistic at any rounding.

## Falsification Checks & Alternative Explanations

A group cannot be both all male and all female, so double counting does not explain a gender split that adds to one more than its total. No footnote explains either Table 7 mismatch. The gender rows (19 + 11) and the race/ethnicity rows (18 + 12) each add to 30, so no group is unclassified.

The nine role rows in Table 9 add to 299 against a printed total of 357. This is not a finding. The text describes ten roles and names minimalist among the four most common, but the table has no minimalist row, so the printed rows are not the whole. The remainder is 58 (16.2% of 357). The printed percentages reproduce with 357 as the denominator (129/357 = 36.1%, 72/357 = 20.2%, 60/357 = 16.8%).

Table 9 also prints 5 individual roles but 6 discussions for both discussion driver and affirmer. A role taken 5 times cannot appear in 6 discussions. No kernel mode tests an inequality between two printed counts, so this is unsealed.

The reasoning standard deviation might be a misprint for 0.67. That reading is plausible but unverifiable from the text, so the finding is left as printed.

Sample size. The Methods and Results give n = 45 for the paired pre and post analysis, while the Table 4 footnote gives n = 46, and the percentages reproduce only with 46. The kernel treats a one-count difference as inside its rounding tolerance for integer counts, so this mismatch was not sealed. It is listed as inconclusive.

The Cramer's V of 0.18 printed for the discussion-quality test cannot be reproduced from the printed statistic and N under the standard formula, which gives 0.39 for the 4 by 4 table. No kernel mode covers effect sizes, so it is listed as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the cached full text. Figure images, the supplement and the raw transcripts were not available, so the figure-based numbers (Figure 4A shares, Figure 6 group means) were not read. The remaining percentage-to-count misses are reported with both values but are not sealed, because the kernel cannot bind them without a printed 100. The verdict rests on four sealed defects and one minor drift in secondary tables; the main discussion-quality test reproduces, and the headline impact is recorded as unclear.

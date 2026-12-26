# Audit Report: Using WeChat as an educational tool in MOOC-based flipped classroom: What can we learn from students' learning experience?

- Work ID: `educ-pmc9887726`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.1098585`
- PMCID: `PMC9887726`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9887726` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9887726&retmode=xml` (SHA-256: `1d4d4322927a58c0a27d2622cfbbcfe22b3528e6ad91862391b27a65346f7ca9`)

The study is a quasi-experiment in one advanced mathematics course at a Chinese teacher-training college. Two intact classes took part: an experimental group of 58 students who used WeChat discussion groups alongside a MOOC-based flipped classroom, and a control group of 52 students. The paper reports video-lecture and online-exercise frequency (Tables 3 and 4), a post-test analysis of covariance (Table 5), a WeChat posting content analysis (Table 6), correlation and group comparisons of postings with performance (Tables 7 to 9), and an 11-item perception questionnaire (Table 1). The published date in the source is 2022-01-01. The canonical source is the JATS XML full text cached from PMC. The PDF was not downloaded, and no supplement is printed in the source. Precheck found no registry identifiers and no retracted references in the cached text.

## Audited Claims & Verbatim Quotes

The primary claim checked is that postings had no significant direct effect on post-test performance (Table 7, quoted from the cached JATS table: "Postings 0.12 0.52"). The second table claim checked is the per-group column in Table 6 ("per group ( N = 12) 47.4 28.2 9.6 10.3"). The abstract's group sizes (N = 58 and N = 52) match Tables 3 and 5.

The Results text states that the experimental group completed online quizzes more often "by an average of 0.45", while Table 4 prints means of 1.85 and 1.60 for the same comparison. Table 5 prints F = 7.89 beside p = 0.91 for the post-test ANCOVA. Table 8 prints t = -0.34 and p = 0.73 for low and high posting groups, and the Methods do not name the test used for that comparison.

## Deterministic Forensic Verification

The printed values of Table 1 (overall mean), Tables 3 to 9 (t, F, r and count or mean sums) and the abstract's group sizes and posting counts were recomputed. Two checks are sealed, both as FINDING_CONFIRMED. The other rows are listed in the examination inventory.

Sealed finding 1 (`chk-table6-per-group-flow`, claim_consistency flow, tier 2). The three per-group posting columns print 28.2, 9.6 and 10.3, which sum to 48.1 against the printed total of 47.4. Computed from the printed counts (331, 115, 123, 569 over 12 groups) the values are 27.6, 9.6, 10.3 and 47.4. The printed 28.2 is reproduced only by 338 postings over 12 groups, which conflicts with the printed 331 in the total row and in the Results text.

Sealed finding 2 (`chk-online-exercise-difference`, claim_consistency matched, tier 2). The Results text states that the experimental group completed more online quizzes "by an average of 0.45". Table 4 prints means of 1.85 and 1.60, a difference of 0.25. The gap of 0.20 is far outside rounding. The Table 3 means for video lectures (2.04 and 1.59) do differ by 0.45, and the text prints 0.45 for both activities.

Table 7 is not sealed. It prints r = 0.12 and p = 0.52 with no sample size. With the 58 students of Table 6, the two-tailed p is 0.370. With n = 31, which is the size of the low-posting group in Table 8, it is 0.520. The degrees of freedom are not stated, so the row is recorded as inconclusive.

Rows checked and explained within rounding: Table 3 (t = -4.17; pooled t = 4.25, Welch t = 4.20), Table 4 (t = -2.55; pooled 2.52, Welch 2.49), Table 1 overall mean (3.37; unweighted mean of the 11 item means 3.376). Count and mean arithmetic that reproduces: Table 6 totals (331 + 115 + 123 = 569; 238 substantive = 115 + 123), per-student values (569/58 = 9.8; 331/58 = 5.7; 115/58 = 2.0; 123/58 = 2.1), Table 8 group sizes (31 + 27 = 58) and posting totals (87 + 482 = 569; 87/31 = 2.81; 482/27 = 17.85), Table 9 group sizes (25 + 33 = 58) and elaborated postings (1.20 x 25 + 2.82 x 33 = 123.1 against 123).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 6 column, the mechanism is a denominator or transcription difference in one cell. Using the printed total of 331 non-substantive postings, the expected value is 27.6, and the column then sums to 47.5, inside rounding of 47.4. The printed 28.2 would require 338 postings, a count the paper does not print elsewhere.

For the online exercise difference, the printed t of -2.55 reproduces from the printed means, SDs and group sizes, so Table 4 is consistent with a difference of 0.25. A difference of 0.45 with the same SDs would give a t of about 4.5.

Table 5 is the largest unresolved discrepancy. F = 7.89 with df (1, 107) gives p = 0.006. For every error degrees-of-freedom value from 3 to 110, the p-value for F = 7.89 lies between 0.006 and 0.067. A printed p of 0.91 would require F = 0.013. The discrepancy cannot be sealed as a kernel check because the error degrees of freedom (107) is not a single printed value and cannot be bound as one two-operand operation. The sealed finding on this table is therefore absent; the discrepancy is reported in the inventory as inconclusive.

## Falsification Checks & Alternative Explanations

For `chk-table6-per-group-flow`, other denominators (11 groups: 30.1; 13 groups: 25.5) do not give 28.2. The 9.6, 10.3 and 47.4 cells reproduce with 12 groups, so the 12-group denominator is supported for the other cells. A transcription error in the column is a possible explanation and cannot be distinguished from a denominator error without the underlying data. The tier is 2 (table arithmetic). The finding does not affect the headline results, which rest on the significance decisions.

For `chk-online-exercise-difference`, the text states no adjustment, subset or other scale. Rounding of the two means moves the difference by at most 0.01. A repeated value from the preceding sentence would explain the 0.45, but the paper does not settle this. The finding does not change the reported significance decision.

Items not sealed, with reasons. Table 5 (F = 7.89, p = 0.91): the error degrees of freedom cannot be bound as a single operation, so the check is inconclusive, as stated above. Table 8 (t = -0.34, p = 0.73): the test is not named. An unadjusted t-test from the printed means and SDs gives t = -2.29 (Welch, df 53.5; two-tailed p = 0.026) or -2.30 (pooled, df 56). The printed t and p are consistent with each other at df 56 but not with the printed means. Whether the table reports an adjusted or unadjusted comparison is not stated, so this is not treated as a finding. Table 9 (t = -3.00, p = 0.00): the Welch t of -3.01 matches within rounding, while the pooled t of -2.78 does not. The variance assumption is not stated.

Qualitative statements. The Results text says students gave "very satisfaction" responses to items 2, 6, 7, 8 and 10. Item 2 has a printed mean of 2.65 on a five-point scale, so the wording does not match the printed mean. Scale anchor labels are not printed, and no kernel mode tests this statement. The Methods state that low frequency scores 0 and high frequency scores 3, but the formula weights four response levels (0, 1, 2 and 3), and the example gives 11 video views as scoring "up to 33". The scoring rule is therefore not fully specified; this is noted and not tested.

## Limitations & Scope of Verdict

This audit covers the cached JATS full text. The PDF was not downloaded, and table layout and footnotes were read from the XML. Tests used the kernel where a check could be bound; several rows were recomputed by hand and are listed as explained or inconclusive rather than sealed. The verdict is provisional: the two sealed findings are arithmetic discrepancies, and both leave the paper's significance decisions unchanged. The largest unresolved discrepancy (Table 5) is reported without a sealed check. The verdict does not evaluate the study design, the intervention, or the correctness of the qualitative coding of WeChat postings. The reported statistics were not checked against the underlying student data, which were not available.

# Audit Report: The Starting Age and Ultimate Attainment of English Learning in the Palestinian Context

- Work ID: `educ-ej1079084`
- Track: `education-policy`
- Journal: English Language Teaching, volume 8, number 10 (2015)
- Authors: Raghad Dwaik and Adnan Shehadeh

## Target Work & Canonical Source Anchors

The source is the open-access PDF of the article, retrieved from `https://files.eric.ed.gov/fulltext/EJ1079084.pdf` (SHA-256 `982301751013baa4f434e1bdd80674265be570ff58028d7d153ef32352685b79`). The PDF has nine pages, and its title and author line match the work record. The study compares English test results of 1846 freshman college students in Palestine: 940 who started English in grade one and 906 who started in grade five. Tables 1 to 4 print group means, standard deviations, t values and p values. Section 5.2 prints a table of sample sizes by skill. No supplement or registration was retrieved, and the article reports no trial registration.

Every number below is printed in the article, derived from printed numbers by arithmetic, or recomputed from them. No figure image was used. Two-tailed p values were computed from printed t values and degrees of freedom with the Student t distribution. Degrees of freedom were derived from printed sample totals (total minus the constant 2). The article does not name its test or its tail convention.

## Audited Claims & Verbatim Quotes

The audited claims are the sample sizes in the Section 5.2 table and the Section 5.3 text, the sample sizes in Table 2, and the t and p values in Tables 1 to 4. Quotes were taken from the PDF text. The writing sample is given as 378 students, with 170 first-grade and 213 fifth-grade starters. The Section 5.2 table gives a first-grade writing row of 85 male and 80 female, with a total of 170. The Section 5.3 text gives a listening sample of about 446 students, of whom 195 started in grade one and 258 in grade five. Table 2 gives reading sample sizes of 908 (first grade) and 940 (fifth grade), and writing sample sizes of 213 (first grade) and 165 (fifth grade). Table 4 gives English One sample sizes of 949 and 975.

## Deterministic Forensic Verification

Checks run: 11 sealed (3 recomputed t-test p values, which reproduce; 2 count-sum checks and 6 matched sample-size comparisons, which fail). Recomputation was also run on 4 further t values and p values that were not sealed, listed below.

Three t-tests reproduce. Listening (t = -0.665, df 446): p = 0.5064, printed 0.506. Reading (t = -3.20, df 1844): p = 0.0014, printed .001. The writing test (t = 1.29, df 376) gives p = 0.1978 at the printed t. Over the half-unit rounding range of t (1.285 to 1.295) the p range is 0.1961 to 0.1996, which contains the printed 0.197, so the row reproduces within rounding.

Two count-sum checks fail. The writing sample is printed as 378, but the printed parts (170 and 213) sum to 383, a difference of 5. The first-grade writing row in the Section 5.2 table has male 85 and female 80, which sum to 165, against a printed total of 170. Each of these counts is an integer, so no rounding tolerance applies.

Six matched comparisons fail. Table 2 prints 908 for reading in the first-grade group, against 940 in Section 5.2, a difference of 32. Table 2 prints 213 for writing in the first-grade group, against 170 in the Section 5.3 text, a difference of 43. For fifth-grade starters, Table 2 prints 940 for reading against 906 in the Section 5.2 table, a difference of 34, and 165 for writing against 213, a difference of 48. Swapping the two Table 2 group labels would bring these rows close to Section 5.2 (940 and 908 for reading, 165 and 213 for writing), but the paper does not say that the labels are swapped. The Section 5.3 text prints 258 fifth-grade starters for listening, while the Section 5.2 table and Table 1 print 253, a difference of 5. Table 3 prints 908 fifth-grade starters for grammar, while the Section 5.2 table prints 906, a difference of 2.

Rows not sealed, with reasons:

- Grammar conclusion: the Abstract says that for grammar and writing "no significant differences were found between the two groups", and the Conclusion names only reading and vocabulary as significant. Section 6.3 and Table 3 report a significant grammar difference in favor of the fifth-grade starters (t = -9.159, p = .000). The printed t value supports Section 6.3. This bears on a headline statement, but the Abstract prints no number for grammar, so no kernel check can bind the two statements and the conflict is listed here.
- Listening total: the text says about 446 students, with groups of 195 and 258 that sum to 453. The total is worded as approximate, so the sum is not a deterministic check. The Section 5.2 table prints 448.
- Speaking, Table 1: t = 0.159 with p = 0.875. The printed means (5.20 and 5.15) and standard deviations (1.19 and 0.74) give t = 0.226 under both pooled and Welch forms. Under the half-unit rounding of the means the range is 0.18 to 0.27, so the printed 0.159 lies outside it. No kernel check tests a t value against printed means and standard deviations, and the printed standard-error column repeats the standard deviations, so the t value is listed as unsealed. The p value also depends on the unstated test form: pooled df 78 gives p = 0.8741, while Welch df 65 gives a range of 0.8738 to 0.8746.
- Vocabulary and grammar, Table 3: t = 11.523 and t = -9.159 with printed p = .000. The printed p cannot be bound to a printed token, so these two tests were not sealed. Recomputed from the printed t values, both p values are below 0.00001. The pooled-form t values (11.61 and -9.12) and Welch-form values (11.70 and -9.14) both fall close to the printed numbers.
- English One, Table 4: t = -0.218 with p = 0.827. The degrees of freedom would be 949 + 975 - 2 = 1922, but that sum is not printed as a token, so the df cannot be bound. The recomputed p is 0.8275, which prints as 0.827.
- Table 4 group sizes: 949 and 975 sum to 1924, which exceeds the study total of 1846. The text says the performance of both groups is reported, but it does not state whether the course records are the study sample, so the population for this count is not defined and the row is unsealed.
- Section 6.1 text: p = 0.098 is given for listening and speaking together. Table 1 prints p = 0.506 for listening and p = 0.875 for speaking, and no statistic in the article yields 0.098. The claim is not testable from printed statistics.
- Abstract: the 40 percent female share cannot be recomputed, because the article prints male and female cells per skill and no overall female total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the writing total, the printed parts sum to 383 and the printed total is 378. If the first-grade writing count were 165, as the Section 5.2 cells give, the parts would sum to 378, matching the printed total. The first-grade total of 170 is therefore the value that disagrees with the table cells. For the first-grade writing row, a male count of 90 would close that row (90 + 80 = 170). For listening, the Section 5.2 table gives the fifth-grade listening count as 253, which with 195 would sum to 448, the printed listening total in that table, so the 258 in the text is the value that disagrees with the table.

The effect of these alternatives on the recomputed p values is small. Each sealed t-test uses a printed total as its degrees-of-freedom source. Using the 940 and 906 group sizes from Section 5.2 instead of Table 2 for reading gives df 1844, the same df as used, and p = 0.0014. For writing, using the Table 2 sizes (213 and 165) gives df 376, the same df as the printed total minus 2, so the result does not depend on the choice.

## Falsification Checks & Alternative Explanations

Each count mismatch was checked against the text and footnotes for an exclusion or missing-data statement. The Section 5.3 text states no exclusion for the writing or listening samples, and the Table 2 and Section 5.2 values carry no footnote. The benign alternatives considered were: (a) some students dropped from the writing test after selection, which would explain a total of 378 below the parts sum of 383, but the paper does not state this; (b) a typographical error in one group count, which would explain one mismatched row; (c) a different denominator for the listening or writing samples, which the paper does not describe. Under (a), the declared excluded count would have to be 5, which is inferred from the mismatch itself and was therefore set to 0. Under (b), the count that closes the first-grade writing row is 90 for males, and the count that closes the 378 total is 165 for first-grade writing. Neither alternative is printed in the article.

The t-tests were checked against both pooled and Welch forms. Only the pooled form reproduces the listening and writing t values at printed precision, so degrees of freedom were derived in pooled form. The paper names no tail convention; two-tailed p values are reported, and the one-tailed listening p is 0.253 for reference.

## Limitations & Scope of Verdict

This verdict covers the printed tables and text of the PDF retrieved on 2026-12-25. It does not cover the underlying test data, the writing scoring rubric, or the speaking interview protocol, none of which were retrieved. The speaking t value, the vocabulary and grammar p values, the English One degrees of freedom and the Table 4 group sizes are unsealed because no kernel check tests them, a printed token is missing, or the population or test form is not stated. The verdict is limited to what follows deterministically from the printed numbers. The count mismatches are arithmetic facts. None of the three recomputed t-test decisions in Tables 1 and 2 depends on them. The conflict over the grammar result is reported as an unsealed contradiction between the Abstract and Section 6.3.

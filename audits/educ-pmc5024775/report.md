# Audit Report: Grappling with the issue of homosexuality: perceptions, attitudes, and beliefs among high school students in Kenya

- Work ID: `educ-pmc5024775`
- Track: `education-policy`
- DOI: `10.2147/prbm.s112421`
- PMCID: `PMC5024775`
- Journal: Psychology research and behavior management

## Target Work & Canonical Source Anchors

- `pmc_pmc5024775` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5024775&retmode=xml` (SHA-256: `da3d9c3ebec57eda25c0a6b65fbf683ad19fda08cb42d27d361d5762272a6b00`)

The target is a cross-sectional questionnaire study of 1,250 Kenyan high school students, published in 2016. The printed sample splits by sex (female n = 664, male n = 586), by school (girls' boarding n = 484, boys' boarding n = 339, coed day n = 427) and by grade (ninth n = 26, tenth n = 327, eleventh n = 721, twelfth n = 176). Each split sums to 1,250. The JATS source prints eight tables of percentages, with chi-square statistics, degrees of freedom and p-values in Tables 4, 6 and 8. The precheck found no figures, no supplements, no retractions and no registry links.

## Audited Claims & Verbatim Quotes

Table 1 prints the overall response distribution: "Practiced 41 59 Type of school All types 33 Boys boarding 43 Girls boarding 20 Coed day 1 None of the schools 3".

Table 3 prints the same items by sex: "Practiced 43 57 34 66 Consequences (expulsion) 46 54 52 48 Type of school All types 44 22 Boys boarding 25 55 Girls boarding 26 15".

The Results text states: "40% claimed that homosexuality is practiced in high schools in Kenya", and it gives the single-sex split as "(41% answered boys' and 21% answered girls' boarding schools; Table 1)". The text therefore gives different figures from Table 1 for the same items.

The statistical methods are described in one sentence: "we conducted chi-square analyses".

## Deterministic Forensic Verification

Two kinds of check were run. The first is subgroup-to-overall conservation. Each Table 1 row that has a counterpart in Table 3 was compared with the sex split, using the printed integer percentages and their half-unit bounds (tolerance 1.00 point on the pooled mean). Twelve rows were run and one was sealed as FINDING_CONFIRMED. Nine rows reproduce within tolerance. Two rows (Boys boarding and Western culture influence) depart from the sex split but were not sealed, for the reasons given below.

The sealed finding concerns Practiced. The printed overall value is 41. The female value is 43 (n = 664) and the male value is 34 (n = 586). The n-weighted mean is 38.78, with bounds 38.28 to 39.28. The gap to 41 is 2.22. The grade split (Tables 5 and 6, n = 26, 327, 721, 176) gives 38.39 and the school split (Table 7, n = 339, 484, 427) gives 38.64, so all three printed partitions of the same 1,250 respondents agree with one another and disagree with Table 1.

The second kind of check recomputes chi-square p-values from printed statistics and degrees of freedom. All 16 printed chi-square statistics were recomputed, and each recomputed p-value rounds to the printed p-value at three decimals. Six of them were sealed as REPRODUCED_CLEAN nhst checks: sex and practice (9.14, df 1, p 0.0025), sex and expulsion (4.12, df 1), grade and practice (14.52, df 3), grade and parents' awareness (17.24, df 3), school and practice (6.14, df 2), and school and expulsion (12.62, df 2). For these six the degrees of freedom match the printed categories. The three type-of-school statistics do not: df 7 (sex), 21 (grade) and 14 (school) each imply eight response categories, while Tables 1, 3, 5 and 7 print five. Their p-values reproduce from the printed df, but they were not sealed.

Sibling rows of the same tables were also checked. Table 2 expulsion (48) gives 48.81 by sex and 48.24 by school. Table 2 teachers' awareness (32) gives 31.51 by school and 31.65 by grade. Table 2 parents' awareness (8) gives 8.35 by grade and 7.95 by school. All of these reproduce within tolerance.

Rows departing from the sex split but not sealed. Boys boarding prints 43 overall; the sex split gives 39.06, the school split 39.88 and the grade split 41.75. If the type-of-school item was answered only by students who said homosexuality is practiced, weighting by those counts moves the grade split to 41.96, within rounding of 42.5. Combined with the df evidence that the item has eight categories, the denominator and coding are undetermined, so this row is inconclusive. Western culture influence prints 35; the sex split gives 36.91, the grade split 32.04 and the school split 35.32. The Table 3 male cause column sums to 105 and the Table 5 tenth-grade cause column sums to 90, which indicates either multiple responses or nonresponse on that item. Its denominators therefore cannot be fixed from the printed tables, and the row is recorded as an unresolved inconsistency. Table 7's coed-day type-of-school column also sums to 96. The text differs from the tables in several places: 40% against 41 (practiced); 41% and 21% against 43 and 20 (single-sex schools); the twelfth-grade teachers figure of 82% against 83 in Table 5; chi-square 9.21 against 9.14 (sex and practice); 4.13 against 4.12 (sex and expulsion); and 90.11 against 90.79 (cause, school). None of these changes a significance decision at alpha 0.05. The Table 8 note repeats the sex counts rather than the school counts.

Rows run: 12 subgroup rows, 16 chi-square statistics and 2 sibling blocks. Rows sealed: 1 subgroup finding and 6 chi-square checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed overall percentage should equal the count-weighted average of the subgroup percentages if the subgroups partition the same respondents. Each printed integer carries a half-unit rounding bound. For Practiced, the sex split implies an overall figure between 38.28 and 39.28. The printed 41 lies 1.72 points above the upper bound.

Holding the male value at 34 and the female n at 664, a printed overall of 41 would require a female value of 47.18, against the printed 43. Holding the female value at 43, it would require a male value of 38.73, against the printed 34.

The main alternative is undisclosed item nonresponse, which would make the true subgroup denominators smaller than the printed n values. For the overall to reach 40.5, the lower rounding edge of 41, females would have to outnumber males among item respondents at least two to one (at least 43% of male answers missing), and at least 69% of twelfth-grade answers would have to be missing. Under every such scenario, with rounding bounds applied, the largest attainable chi-square statistics are 8.25 for sex, 5.26 for grade and 5.39 for school. The printed values are 9.14, 14.52 and 6.14. With the full printed n values the recomputed statistics bracket the printed ones (sex 8.39 to 13.11, grade 12.77 to 16.74, school 4.99 to 8.57). The printed chi-square tests therefore fix the subgroup denominators near the printed n values, which excludes the nonresponse explanation.

## Falsification Checks & Alternative Explanations

For Practiced, grade-count weighting gives 38.39, school-count weighting gives 38.64, and unweighted averages give 38.50 (sex), 32.75 (grade) and 38.33 (school). No alternative lands within 1.00 of 41. Yes and No sum to 100 in every subgroup, so no missing-response category is printed, and the nonresponse scenarios that could reach 41 contradict the printed chi-square statistics. Practiced is a binary item, and its degrees of freedom (1, 3, 2) match the printed categories in all three tests.

The remaining benign alternative is that Table 1 was computed from a different respondent set or data version. The paper does not state a separate denominator for Table 1, and every printed split sums to 1,250, so this cannot be tested from the source. The Results text gives 40%, which also lies outside the subgroup bounds.

## Limitations & Scope of Verdict

The verdict covers the eight printed tables and the chi-square statistics in the JATS source. It does not cover the raw questionnaire data, which are not public, or author-written text beyond the quoted sentences. Percentages are printed as integers, so the bounds above are the full precision available. The type-of-school and cause items have undetermined denominators or category structure, so their subgroup inconsistencies are reported but not sealed. The sealed finding concerns one descriptive overall percentage. The paper's group comparisons rest on the chi-square tests, which reproduce, so the headline impact is recorded as does_not_affect_headline. The finding is provisional pending independent review of the published table values. The audit reports only the arithmetic of the printed values and draws no conclusion about how the figures were produced.

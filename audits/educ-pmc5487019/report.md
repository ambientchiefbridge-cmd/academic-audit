# Audit Report: Developing and validating a scale to measure Food and Nutrition Literacy (FNLIT) in elementary school children in Iran

- Work ID: `educ-pmc5487019`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0179196`
- PMCID: `PMC5487019`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a scale-development study of a food and nutrition literacy instrument for children aged 10 to 12 in Tehran, published in PLoS ONE in 2017 (JATS publication date 2017-01-01). The canonical source is the PMC JATS XML from the efetch endpoint recorded in `source_snapshot.json`, with SHA-256 `e54ed80390fd949197cd865a1dddbfe79153c7ec9cfe15a166e042570b9ab95b`, retrieved 2026-12-13T06:29:30Z.

The design has a qualitative phase, a face and content validity phase, a construct-validity sample of 373 students, a confirmatory sample of 400 students, and a test-retest sample of 30. The source contains six tables. Table 2 reports demographic counts for the construct-validity and confirmatory samples. Tables 3 and 4 report exploratory factor loadings, eigenvalues, and item statistics. Table 5 reports confirmatory factor analysis fit statistics. Table 6 reports Cronbach's alpha and intraclass correlations. The supplementary files S1 and S2 (cited in the text) were not retrieved, and the factor-loading figures were not read for values.

## Audited Claims & Verbatim Quotes

The Table 2 construct-validity block prints "Girls (n = 181) Boys (n = 192)" and, for boys, "(n = 105) (n = 97)" under the grade headings. The two grade counts are quoted from the table cell text: "Grade 5 th Grade 6 th Total Grade 5 th Grade 6 th Total (n = 85) (n = 96) (n = 105) (n = 97)". The audited claim is that the boys' grade counts and the printed boys total describe the same 192 students.

Table 5 prints chi-square, degrees of freedom, and RMSEA for the first-order cognitive model ("192.05 89 ... 0.05"), the first-order skills model ("768.53 320 ... 0.06"), the second-order construct-validity model ("1566.94 814 ... 0.05"), and the second-order confirmatory model ("2120.75 817 ... 0.06"). The methods sentence used as the falsification anchor is "root mean square error of approximation (RMSEA) < 0.08".

## Deterministic Forensic Verification

The reviewer also examined a contingency matrix that used a 2 by 2 grade-by-sex-group matrix built from the printed cells: girls 85 and 96, boys 105 and 97. The printed row totals are 181 and 192. The girls row matches (85 + 96 = 181). The boys row does not: the grade counts sum to 202, which differs from the printed 192 by 10. The district cells for fifth-grade boys sum to 95 and the text grade shares match 95, so a single transcription difference in the 105 cell explains the gap. It is reported as an uncounted discrepancy.

Four `clinical_psych_algebra` checks (chk-2 to chk-5) tested the RMSEA values with the closed-form formula from chi-square, degrees of freedom, and sample size. The sample size was 373 for the construct-validity rows and 400 for the confirmatory row, which is an assignment made from the text, since Table 5 does not label the sample per row. Recomputed RMSEA values with N minus 1 in the denominator are 0.0558 (cognitive, printed 0.05), 0.0614 (skills, printed 0.06), 0.0499 (second-order construct validity, printed 0.05), and 0.0632 (second-order confirmatory, printed 0.06). The kernel flags only deviations above 0.015, and each deviation is below 0.007. Verdict for each: REPRODUCED_CLEAN.

Derived values, computed by hand: the district rows for boys sum to 95 in the 5th grade (33 + 36 + 26) and 97 in the 6th grade (34 + 29 + 34). Their sum of 192 matches the printed boys total. Girls by district sum to 181. The text states that 48.3 percent of participants were in grade 5 and 51.7 percent in grade 6. Those shares equal 180 and 193 out of 373 (48.26 and 51.74 percent), which correspond to a boys 5th-grade count of 95. A count of 105 would give 50.9 percent. Table 6 items sum to 42 (10 + 5 + 10 + 7 + 6 + 4), matching the text. Table 4 explained variances sum to 32.97 percent, matching the text. Table 3 explained variances sum to 23.71 percent, against 23.72 in the text, which is within the rounding bounds of the two printed values.

Discrepancies seen and not counted as defect checks: the text gives the final ICC for the total scale as 0.90, while Table 6 prints 0.89 (0.83 to 0.94). The Table 3 understanding block lists 12 items with two rows showing a dash, while Table 6 lists 10 understanding items and the text reports 15 final cognitive items. Table 5 chi-square over degrees of freedom values of 2.15 and 2.59 would round to 2.16 and 2.60. The printed values are consistent with truncation, and the RMSEA kernel does not test this quantity. The Table 6 critical-subscale ICC of 0.78 has a 95 percent interval of 0.63 to 0.78, so the point estimate equals the upper bound. The Table 2 cell "61(33.7)" lacks a space. These are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the boys row. If the 5th-grade boys count were 95, the row would sum to 192, which equals the printed total and the district sums, and the grade shares in the text would match. If the 5th-grade count of 105 is correct, the boys total would have to be 202, the construct-validity sample would be 383 rather than 373, and the printed grade percentages would change. The printed data cannot establish which of the two is correct. The sensitivity bound is therefore the 10-student gap between the printed grade cells and the printed total. The contingency kernel reports that gap without an estimate of its cause.

Rounding bounds for the RMSEA checks are the half-unit of the second printed decimal, which is 0.005. The largest absolute difference between a recomputed RMSEA and its printed value is for the cognitive model, at 0.0057 to 0.0058 depending on the denominator. That is above the 0.005 half-unit but below the kernel's materiality threshold of 0.015. No value in this section comes from a figure. Printed values come from the table cells and sentences quoted above. Derived values are the sums, shares, rounding intervals, and recomputed RMSEA values.

## Falsification Checks & Alternative Explanations

The RMSEA checks assume that the first-order rows use the 373-student construct-validity sample and that the second-order confirmatory row uses the 400-student sample. The text supports both assignments, but Table 5 does not print a sample size for each row, so a different assignment would change the recomputed values. The kernel uses both the N minus G and the N denominators, and every row remains within tolerance under either. The methods sentence states the RMSEA threshold of 0.08 that the fit statistics are judged against, and the checks do not test that threshold.

For the boys row, three explanations were considered. First, the printed 5th-grade boys count of 105 could be a transcription error, which would be consistent with the district sums and the text shares. Second, the printed boys total of 192 could be a transcription error, which would be inconsistent with the district sums and the text shares. Third, the grade cells could include a student counted under another category, which the table does not state. The district sums and text shares both point to 95 as the 5th-grade count, so the first explanation is the most consistent with the printed numbers. Table 2 has no footnote that addresses the discrepancy.

## Limitations & Scope of Verdict

This audit covers the JATS full text and Tables 2 and 5 for the counts and fit statistics. Individual-level data, the supplementary files S1 and S2, and the Table 3 and Table 4 eigenvalue definitions were not available or not tested. Figure values were not read. The REPRODUCED_CLEAN verdict rests on the four RMSEA checks. The Table 2 boys-row inconsistency is reported as an uncounted discrepancy consistent with a transcription difference. The four RMSEA checks are arithmetic consistency checks on printed fit statistics and do not re-estimate any model. The verdict does not address the validity of the scale, the item content, or the conclusions drawn in the discussion.

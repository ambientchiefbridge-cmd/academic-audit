# Audit Report: How does an evolution instructor revealing as Christian or non-religious affect biology undergraduate students and their perceptions of the instructor?

- Work ID: `educ-pmc12369346`
- Track: `education-policy`
- DOI: `10.1128/jmbe.00016-25`
- PMCID: `PMC12369346`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The target is a research article by Edwards, Barker, Barnes and Brownell, published in August 2025 in the Journal of Microbiology & Biology Education. It reports a randomized survey experiment in one upper-level biology course at a research-intensive university in fall 2022. Students watched one of two lecture videos of an instructor candidate-for-hire. The two videos differed only in whether the instructor said she was Christian or non-religious. After the video, students rated how the reveal affected their perceptions of the instructor and of science. The analyzed sample is 134 students who identified as Christian or non-religious, drawn from 181 complete responses.

The canonical source is the PMC JATS XML record `pmc_pmc12369346`, retrieved from the NCBI E-utilities efetch endpoint. Its SHA-256 digest is recorded in `source_snapshot.json`. Every quotation in this report was extracted from that record with `desk.py quote`. The record contains one table (Table 1, student demographics) and six figures. No value in this report was read off a figure image. All numbers used come either from printed text or Table 1, or from arithmetic performed on those printed values.

## Audited Claims & Verbatim Quotes

The audit covers the demographic counts and percentages in Table 1 and the sample sizes printed in the Methods and Results text. The Methods state the inclusion rule: "We only included students who identified as Christian or non-religious ( n = 134) in our analyses." The Results give the arm and religion totals: "Seventy-three students (54.5%) were randomly assigned to view the Christian instructor, and 61 (45.5%) were randomly assigned to view the non-religious." The Table 1 cells read in part "Christian 50.7% (68) 41.1% (30) 62.3% (38)" and "Biology 88.8% (119) 87.7% (64) 90.2% (55)".

The inferential claims are reported as Mann-Whitney U test P values, for example "P < 0.001" for approachability and "P = 0.190" for the competence item in the Christian-instructor condition. Those claims are not recomputed in this audit, for the reason given in Section 6.

## Deterministic Forensic Verification

Four `contingency` checks were run, one for each block of Table 1: religion, gender, major, and year in school, each cross-tabulated against assigned instructor condition. Each check tests two things. First, the printed cell counts must sum to the printed row totals and to the printed arm totals of 73 and 61. Second, each printed percentage must equal its count divided by its stated denominator, rounded to the printed number of decimals.

The results were as follows. Check chk-1 (religion, 2 by 2, six percentages) showed that 30 + 43 = 73, 38 + 23 = 61, 30 + 38 = 68, and 43 + 23 = 66, and all six percentages were within rounding. Check chk-2 (gender, 3 by 2, eight percentages) showed that 25 + 1 + 47 = 73 and 16 + 1 + 44 = 61, and all eight percentages used were within rounding. Check chk-3 (major, 2 by 2, six percentages) and check chk-4 (year, 3 by 2, nine percentages) both had consistent margins and all listed percentages within rounding. The one printed cell not used in chk-2, the 26.3% for men in the non-religious condition, is discussed in Section 4.

Values in these checks fall into three groups. Printed values are the Table 1 counts and percentages, and the arm and subgroup sizes printed in the Results text and in the figure captions. Derived values are the row and column sums and the exact percentages, for example 30 / 73 = 41.096%. No value came from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 1 counts to the four margin and percentage checks. The checks are the only deterministic computations in the bundle.

Rounding bounds were computed exactly. A one-decimal percentage is consistent with an exact value in the interval from the printed value minus 0.05 to the printed value plus 0.05. An integer-printed percentage is consistent with the interval from the printed value minus 0.5 to the printed value plus 0.5. Two printed values lie outside these intervals. The first is the 26.3% for men in the non-religious condition, which is 16 of 61. The exact value is 26.230%, which lies 0.020 points below the lower bound of 26.25%. No integer count out of 61 falls in the interval from 26.25% to 26.35%. The count 16 gives 26.230% and the count 17 gives 27.869%. The second is the 44% belonging value for non-religious students viewing the non-religious instructor, which is 10 of 23. The exact value is 43.478%, which lies 0.022 points below the lower bound of 43.5%. No integer count out of 23 falls in the interval from 43.5% to 44.5%.

Both differences are below the 0.2-point threshold in the audit rules. They are therefore recorded here as discrepancies and not counted. A related observation is that the printed pair 57% and 44% sums to 101%, while the exact pair 13 of 23 (56.522%) and 10 of 23 (43.478%) sums to 100%. Changing either cell by a single count moves its percentage by about 1.6 points, so no adjacent count reproduces the printed value.

## Falsification Checks & Alternative Explanations

The four margin checks pass, which argues against an undisclosed exclusion that changes a subgroup total. The paper discloses its inclusion rule (more than 95 percent of items answered, an honesty check, and a correct attention check). The subgroup totals in Table 1 match the arm totals printed in the Results text, so no subgroup total was altered in a way visible from the printed values.

For the two sub-threshold cells, the alternative explanations are rounding from an unprinted spreadsheet value, or a different denominator for the subgroup. Neither was tested beyond the integer counts already reported, because the paper does not state a different denominator and the magnitude is below the counting threshold. The printed values are not reproduced by any integer count at their stated denominators, so cell-count rounding alone does not account for them.

The Mann-Whitney P values were not tested. The paper reports only the P values and does not print the U statistics, the z values, the group medians, or the raw Likert responses. The Supplementary Material cited for the U-test output was not part of the cached source. The significance decisions therefore cannot be checked against any test statistic in this audit.

## Limitations & Scope of Verdict

The verdict covers four contingency checks on the demographic Table 1 and the percentages printed in that table. It does not cover the Mann-Whitney tests, the box and violin plots, the summary table in Figure 6, or the Supplementary Material. Supplementary Material 4 (U-test output) and Supplementary Material 5 (full percentage table) were not in the cached source and were not audited.

The paper's response rate of 57.3 percent implies about 316 invited students (181 divided by 0.573 is 315.9). The invitation count is not printed, so this figure was not verified and is not a check. The exclusion of non-Christian religious students from the analyses is disclosed and was not tested. The consistency of Table 1 does not establish the correctness of the inferential results or of the conclusions drawn from them. The verdict is limited to the printed demographic counts and percentages, which are internally consistent at their printed precision, with two sub-threshold rounding differences recorded and not counted.

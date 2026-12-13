# Audit Report: Economic Impacts and Program Involvement in Agricultural Mechanics Competition Projects in Texas

- Work ID: `educ-ej1122357`
- Track: `education-policy`
- Journal: Journal of Agricultural Education, Volume 55, Issue 2 (2014)
- Authors: Hanagriff, Rayfield, Briers, and Murphy

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1122357` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1122357.pdf` (SHA-256: `5701f30101fa27a28bf1c9d54426d9457f72a7485cf41a46600315822b874ba1`)

The target is a survey of Texas agricultural education teachers about agricultural mechanics show projects and SAEs. The printed analytic sample is 491 usable teacher responses, which the paper states represent 50% of the 975 Texas programs. The paper estimates 439 participating programs (45% of 975) and reports a total estimated investment of $5,553,789 and an economic impact of nearly $10 million. The audit used the 12-page PDF text and its tables on journal pages 83 to 86. No figure was used.

## Audited Claims & Verbatim Quotes

The audit tested the printed descriptive statistics and the program-level arithmetic. The methods paragraph states: "Descriptive statistics were primarily utilized to describe results". Table 1 prints the show-project group for the number of teachers as n = 170, M = 2.01, SD = .94, and the show-project group for agricultural mechanic SAE projects as n = 127, M = 14.07, SD = 16.10. Table 1 also prints the FFA membership show-project row as n = 172, M = 89.13, and the student enrollment no-show row as n = 210, M = 141.78. Table 4 prints the machinery and equipment row as "Machinery & Equipment 1,096 30% 4.87" with n = 225 reporting programs. The results text states: "225 of the 491 programs or 45%". The audited claims were the summary statistics for integer count variables, the per-program means, the chapter percentages in Table 3, and the Table 5 cost chain.

## Deterministic Forensic Verification

Seven checks were run. Checks 1 through 4 are GRIM checks on integer count variables with items per score of 1: the number of teachers (n = 170, M = 2.01), SAE projects (n = 127, M = 14.07), FFA membership (n = 172, M = 89.13), and student enrollment (n = 210, M = 141.78). Checks 5 and 6 are GRIMMER checks on the same teacher and SAE rows, testing whether the printed mean and SD pair is arithmetically feasible for the stated n. Check 7 is a GRIM check on the machinery per-program mean at n = 225.

Derived values used in this section were computed from the printed counts. Table 3 percentages of the 225 reporting programs are 51.1, 4.9, 33.8, 30.7, 8.9, 35.1 and 28.4 for machinery, electrical, livestock, trailer, tractor restoration, BBQ pit and wood, which round to the printed 51, 5, 34, 31, 9, 35 and 28. Table 4 frequencies divided by the derived total of 3,643 projects give 30.1, 1.3, 17.8, 4.8, 0.8, 19.2 and 26.1 percent, which round to the printed values. Dividing each Table 4 frequency by 225 gives 4.871, 0.209, 2.880, 0.778, 0.129, 3.102 and 4.222, which round to the printed per-program means.

Table 5 was recomputed from the printed per-program means and mean reported investment costs. Each printed program investment cost equals the per-program mean times the mean reported investment cost, rounded to the dollar. The printed Texas total for each area equals the printed program cost multiplied by 439, and the seven Texas totals sum to the printed $5,553,789. The sum of the seven printed program costs is $12,651, which matches the paper's stated average program spend of $12,651. Using unrounded products instead gives a per-program sum of $12,650.15 and a Texas total of about $5,553,416. The printed total therefore follows from rounded program costs, and the difference of about $373 is a rounding-chain difference that the audit did not count.

Values in this section are printed, derived, or read from text. Printed values are the table entries and the sums the paper states. Derived values are the percentages, per-program quotients, unrounded products and rounding bounds above. No values were read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed Table 1 and Table 4 values to the GRIM and GRIMMER checks and then to the Table 5 cost chain. The Texas total depends on the program count of 439. The paper gives 439 as the estimated number of participating programs, which matches 45% of 975 programs (0.45 times 975 is 438.75, which rounds to 439). The unrounded share of reporting programs is 225 divided by 491, or 45.82%. Applying that share to 975 programs gives 446.8, which rounds to 447. If the program count were 447 and per-program costs were unchanged, the printed Texas total would scale by 447 divided by 439 to about $5,654,997, a derived value that is about $101,000 higher than the printed total. The printed 45% therefore carries a relative sensitivity of about 1.8 percent into the total estimate.

The economic impact figure is also a derived product. Multiplying the printed total by the IMPLAN value of 1.80 gives $9,996,820, about $10.0 million, which matches the paper's phrase "nearly $10 million." Using the rounded text figure of $5.5 million gives $9.9 million. For the teacher row, a mean of 2.01 with n = 170 is feasible only for integer sums of 341 or 342, which is a derived bound.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed means for the count variables are not averages of integers, for example because they were computed from a different denominator. Each of the four GRIM checks and the two GRIMMER checks passed, so the printed means and SDs are feasible for integer data of the stated n. This does not prove the data were integer counts. It shows only that the printed values do not contradict that reading.

The second alternative is that the 45% figure is a rounding of 45.8%. The printed "225 of the 491 programs or 45%" is 45.82% unrounded. Rounding to the nearest whole percent gives 46%, so the printed value is consistent with a truncation pattern. The audit does not count truncation patterns, and the sensitivity to this value is given above. The third alternative is that the Table 5 costs use the unrounded per-program means. The printed Texas totals match exactly only when the rounded program costs are used, which the paper does not state. The difference is about $373 and is recorded below.

## Limitations & Scope of Verdict

The verdict covers seven checks on printed summary statistics and on the printed Table 3, 4 and 5 arithmetic. It does not reproduce the survey responses, the IMPLAN model, the Davis-convention correlation inference, or the total estimated SAE spending, none of which is printed in enough detail to recompute. The two-by-two sample reconciliation in Table 1 was not run as a check because the table notes say responding numbers differ due to missing responses.

Discrepancies seen but not counted, all recorded here: the printed 45% for 225 of 491 programs is a truncation pattern for 45.8%; the Table 5 total differs from the unrounded product by about $373 because it follows rounded program costs; the text attributes low positive correlations to "agricultural mechanics SAE investment," while Table 2 correlates involvement in show projects with the listed variables, a label mismatch that does not change any printed number; and the Table 1 n values for show projects (169 to 172) and no-show projects (208 to 210) sum to roughly 380 teacher responses, against 491 usable responses and 225 involved programs, which the table note attributes to missing responses. None of these changes a checked total or a verdict.

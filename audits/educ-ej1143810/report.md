# Audit Report: The Effect of Meaning-Focused Listening Input on Iranian Intermediate EFL Learners' Productive Vocabulary Size

- Work ID: `educ-ej1143810`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Journal of Education and Practice

## Target Work & Canonical Source Anchors

The target is a 2017 article by Mostafa Azari Noughabi in the Journal of Education and Practice (Vol. 8, No. 15, pp. 141-149). The study assigned 63 first-year Iranian EFL students to a control group (N = 31) and an experimental group (N = 32). Productive vocabulary was measured with the Lex30 test before and after twelve sessions of meaning-focused listening input. Six teachers were also interviewed; those interviews are not audited here.

The single canonical source is the open-access PDF hosted by ERIC: `https://files.eric.ed.gov/fulltext/EJ1143810.pdf`, SHA-256 `d8f9bfe4b03b747c441af259f2a2277aa86471cfa9408f51a7d4f994e90faecd`. The PDF has nine pages and no figures. All quantitative content sits in Tables 1 to 5 and the Results text on pages 4 to 6. The precheck output contained no prior-scrutiny notice.

## Audited Claims & Verbatim Quotes

Three printed test results were audited. Each quotation below was extracted with `desk.py quote` and is verbatim from the PDF text layer.

1. Pretest equivalence, Table 3, page 5: "Equal variances assumed .010 .921 - .343 61 .733 -.175 .511 -1.198 .847".
2. Posttest difference, Table 5, page 5: "Equal variances assumed 4.594 .036 - 16.906 61 .000 -16.980 1.004 -18.989 -14.972".
3. Placement-test equivalence, Results text, page 4: "the obtain ed p value was 0.96>.05 (T(61)= 0.046)".

The text on page 5 also states "T(61)= -16.90" for the posttest comparison. That wording is compared with the table value in the falsification section.

## Deterministic Forensic Verification

Rows run: three kernel checks (`chk-1` regression_consistency on Table 3, `chk-2` regression_consistency on Table 5, `chk-3` nhst on the placement-test statistic). Rows sealed: three of three. All three checks return REPRODUCED_CLEAN.

Before sealing, I recomputed the group statistics from the printed means, SDs and group sizes in Tables 2 and 4 using Python and scipy. Bounds come from the half-unit rounding interval of every printed input, evaluated at the corners and midpoint of that grid. Printed values are quoted as printed. Derived values are computed. The placement-test row uses the printed df of 61 only, so it does not depend on the group sizes, which are not printed for that test.

| Row | Printed | Derived (point) | Derived bounds under input rounding |
|---|---|---|---|
| Pretest mean difference | -0.175 | -0.175 | -0.176 to -0.174 |
| Pretest pooled SE | 0.511 | 0.51121 | 0.51108 to 0.51133 |
| Pretest pooled t, df 61 | -0.343 | -0.34233 | -0.3444 to -0.3403 |
| Pretest Welch t, df 60.853 | -0.343, 60.853 | -0.34278, 60.853 | -0.3448 to -0.3407; df 60.850 to 60.856 |
| Pretest p, two-tailed | .733 | 0.73278 | 0.73278 at t = -0.343 |
| Posttest mean difference | -16.980 | -16.981 | -16.982 to -16.980 |
| Posttest pooled SE | 1.004 | 1.00433 | 1.00421 to 1.00446 |
| Posttest pooled t, df 61 | -16.906 | -16.90771 | -16.9108 to -16.9046 |
| Posttest Welch SE | .999 | 0.99953 | 0.99941 to 0.99966 |
| Posttest Welch t, df 56.962 | -16.987, 56.962 | -16.98896, 56.9615 | -16.9921 to -16.9858; df 56.955 to 56.968 |
| Placement-test p at t = 0.046, df 61 | 0.96 | 0.96346 | 0.96306 to 0.96386 across t in [0.0455, 0.0465] |

Each printed value falls inside its derived bounds. The kernel checks `chk-1` and `chk-2` test the printed mean difference, SE, 95 percent CI bounds and two-tailed p against each other at df 61, and `chk-3` tests the printed p against the printed t and df. In the PDF text layer the minus sign of the Table 3 and Table 5 t values is printed as a separate token ("- .343", "- 16.906"), so the t cells are not bound as inputs; the magnitudes 0.343 and 16.906 agree with the derived ratios of the printed mean differences to their SEs, shown in the table above. Those three checks are the substantive rows counted in the verdict.

Rows that were run but not sealed, because each miss is consistent with truncated display or sits on a rounding boundary, are listed in the falsification section below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a fixed arithmetic chain: group size and printed mean and SD give a pooled standard error, the pooled standard error divides the mean difference into a t value, and the t value with df 61 gives a p value. The diagram shows that chain for the pretest and posttest rows.

Sensitivity is stated in derived quantities only. For the posttest pooled t to lie outside the printed value's rounding window, the printed SE would have to fall outside 1.00421 to 1.00446, or the printed mean difference outside -16.982 to -16.980. Neither was observed. For the pretest pooled t, the printed value -0.343 sits inside the derived window -0.3444 to -0.3403. For the placement-test p value, a t value anywhere in 0.0455 to 0.0465 gives p between 0.96306 and 0.96386, which rounds to the printed 0.96. No value in the audited rows would have to change for the verdict to hold.

## Falsification Checks & Alternative Explanations

Alternative variance assumptions. Both the pooled-variance and Welch forms were recomputed for Tables 3 and 5. The pooled form matches the printed "equal variances assumed" row, and the Welch form matches the "not assumed" row, including the Welch df of 60.853 and 56.962. The two forms agree with the printed values within rounding, so the verdict does not depend on which variance assumption is chosen.

Levene's test. The Levene statistics (F = .010, p = .921 in Table 3; F = 4.594, p = .036 in Table 5) cannot be recomputed from published group summaries. They are recorded as unavailable in the examination inventory.

Placement-test group sizes. The Oxford placement test is reported without group sizes. Its comparison uses the printed df of 61. A derived t from the printed means and SDs, assuming N = 31 and N = 32, is 0.0457 with derived bounds 0.0342 to 0.0572. The printed 0.046 lies inside those bounds. That derivation is supporting only and is not counted.

Rows consistent with truncated display. The following rows were checked and are recorded in the examination inventory rather than sealed. Each either matches its printed value when the last printed decimal is truncated instead of rounded, or lies within 0.0001 of the edge of its rounding interval. The truncation pattern recurs across the means and standard errors in Tables 2 and 4, which points to a display convention rather than an arithmetic defect.

- Integer-sum GRIM at three decimals. Control pretest mean 30.387 (N = 31) is consistent with integer sum 942. Experimental pretest mean 30.562 (N = 32) is consistent only at the half-unit boundary, with sum 978 giving 30.5625. Control posttest mean 30.612 (N = 31) has nearest integer-sum value 949 giving 30.6129, a miss of 0.0009. Experimental posttest mean 47.593 (N = 32) has nearest integer-sum value 1523 giving 47.59375, a miss of 0.00025 beyond the printed interval. Lex30 scores are assumed to be integers.
- Printed SEs against SD divided by the square root of N. Control pretest SE .349 matches 0.34897. Experimental pretest SE .372 is 0.37265, a miss of 0.00015. Control posttest SE .598 is 0.59862, a miss of about 0.0001 against the lower rounding bound. Experimental posttest SE .800 matches 0.80044.
- Posttest mean difference. The printed -16.980 sits on the lower edge of the derived bound -16.982 to -16.980 from the printed means.
- Pretest CI lower limit. With the printed mean difference -0.175, the printed lower limit -1.198 requires an SE of at least 0.51137, whereas the SDs imply at most 0.51133. The gap is 0.00004 in the SE. The CI was not entered into the kernel check.
- Text-to-table rounding. Pretest control mean "30.38" against table 30.387, experimental SD "2.10" against 2.108, and posttest "T(61)= -16.90" against table -16.906. The text values differ from the table by less than 0.01.
- Precheck flag. The precheck flagged the pretest text "T(61)= -0.343, p= 0.73" as MINOR_NHST_DRIFT. The text p of 0.73 agrees with the recomputed 0.7328 at two decimals, and the table gives .733. This is the same printed statistic as `chk-1`, so it is counted once.

Normality wording. Table 1 reports Kolmogorov-Smirnov sig. .001 and Shapiro-Wilk sig. .007, and page 5 describes the collected data as "significantly normal". Both printed p values are below .05, so the test rejects normality at that threshold. This is a wording discrepancy and is not a numeric check. It is recorded in the examination inventory as untested.

Homogeneity wording. The pretest and placement-test results are described as showing homogeneity. A non-significant t test does not by itself establish equivalence, and the audit does not evaluate that interpretation further.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of the printed summary statistics: Tables 2 through 5 and the placement-test statistic in the Results text. It is REPRODUCED_CLEAN because three substantive checks reproduce within printed rounding, which exceeds the minimum of two. It does not evaluate the randomization, the instrument validity, the intervention design, the teacher interviews, or the conclusions about pedagogy. The raw Lex30 observations are not published, so Levene's test and any distributional claim beyond the printed moments cannot be recomputed. The group sizes for the placement test are assumed only in a supporting derivation and do not enter any sealed check. Derived values were computed in Python with scipy. Printed values are quoted from the PDF text layer as extracted.

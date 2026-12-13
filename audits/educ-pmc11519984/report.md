# Audit Report: Variations in online self-regulated learning abilities among Chinese K-12 teachers across different regions and levels

- Work ID: `educ-pmc11519984`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1463287`
- PMCID: `PMC11519984`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11519984` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11519984&retmode=xml` (SHA-256: `b980eeda65947c70cec33a2fbd4d3210489f160bc1949b181dcf1c0b68990de3`)

The paper is a cross-sectional self-report study of 1,443 K-12 teachers in northeastern China, published in 2024. The Methods state that 498 respondents were primary school teachers, 496 were middle school teachers, and 449 were high school teachers, with 394 men and 1,049 women. The analyses reported are independent-samples t-tests (gender and region), a one-way ANOVA across school stage with a Scheffe post hoc comparison, and Pearson correlations of education qualification and years of service with five subscales of online self-regulated learning (OLSE, OLM, OLCS, OLMS, OLRM).

The source is the JATS XML full text. The paper contains five tables and no figures, so no values were read from a figure image. Every value used in this audit is either printed in Tables 1 to 5 or in the Results text, or is derived from those printed values by the recomputations described below. The precheck listed one supplement file; I did not open it, so nothing in this audit relies on it.

## Audited Claims & Verbatim Quotes

The Results report that urban teachers scored higher than rural teachers on OLSE. Table 2 prints the urban row as "858 4.1235 0.86732 5.804 0.000**" and the rural row as "585 3.8570 0.83994 5.840 0.000**". The Results text gives the urban mean as M = 4.12 and the rural mean as M = 3.86.

Table 3 prints the one-way ANOVA results for school stage. The OLSE row reads "6.498*" with the post hoc note "(3) > (1)", and the OLM row reads "3.917*" with the same note. The OLCS row reads "3.487" with no marker, and the OLRM row reads "2.392" with no marker. The Results text states "( F = 6.50, p < 0.05, F = 3.90, p < 0.05)" for OLSE and OLM.

Table 4 prints a correlation of 0.129** between education qualification and OLSE. Table 5 prints -0.126** between years of service and OLSE. Both are marked p < 0.01 in the table footers, and the Results text repeats these coefficients.

The Methods state "A significance level of p < 0.05 was considered statistically significant." Sample composition is stated as "Among the 1,443 K12 teachers, 498 were primary school teachers, 496 were middle school teachers, and 449 were high school teachers", and the Table 1 N of 1,443 agrees with this total.

## Deterministic Forensic Verification

I ran eight deterministic checks, all returning REPRODUCED_CLEAN.

1. chk-1, t-test, Table 2 urban OLSE row: t = 5.804, df = 1441, two-tailed. Printed p is 0.000 and the recomputed p is below 0.001. Verified.
2. chk-2, t-test, Table 2 urban OLMS row: t = -1.276, df = 1441, two-tailed. The recomputed p is 0.2022 and the printed p is 0.202. Verified.
3. chk-3, ANOVA, Table 3 OLSE: F = 6.498 with df (2, 1440). The recomputed p is 0.0016, consistent with the printed single-star marker for p < 0.05. Verified.
4. chk-4, ANOVA, Table 3 OLRM: F = 2.392 with df (2, 1440). The recomputed p is 0.0918, consistent with the absence of a marker. Verified.
5. chk-5, Pearson correlation, Table 4 OLSE: r = 0.129 with n = 1,443 (df = 1441). The recomputed p is below 0.001, consistent with the printed p < 0.01. Verified.
6. chk-6, Pearson correlation, Table 5 OLSE: r = -0.126 with n = 1,443. The recomputed p is below 0.001, consistent with the printed p < 0.01. Verified.
7. chk-7, descriptive pooling, OLSE: the three school-stage subgroups sum to N = 1,443 and their weighted mean is 4.016, which rounds to the printed Table 1 mean of 4.02. The implied pooled SD range is 0.8606 to 0.8714, which contains the printed 0.87. Verified.
8. chk-8, descriptive pooling, OLM: the weighted mean is 4.729, matching the printed 4.73. The implied pooled SD range is 1.4022 to 1.4128. The printed 1.40 covers the rounding interval 1.395 to 1.405, which overlaps this range between 1.4022 and 1.405. Verified within rounding.

Two additional recomputations support these checks without being counted separately. For Table 2, the urban-row t values match a pooled-variance (Student) t computed from the printed N, mean, and SD, and the rural-row t values match a Welch t. The largest absolute difference between a recomputed t and its printed value across the five rows is 0.0014. The printed p values for OLM, OLCS, OLMS, and OLRM agree, to within 0.001, with the two-tailed p values computed from the printed t values with df = 1441.

The pooled Table 1 means and SDs for OLCS, OLRM, OLMS, and OLSE agree with the urban-plus-rural combination of Table 2 when rounded to the printed precision. The percentages in the Results for education qualification (10.1%, 81.5%, 8.4%) and gender (27.3%, 72.7%) match the printed counts of 146, 1,176, 121, 394, and 1,049 out of 1,443.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question for the ANOVA rows is how far the printed means and SDs could move within their printed rounding and still produce the printed F. I took the rounding intervals as plus or minus 0.005 for each mean and plus or minus 0.0005 for each SD, and evaluated the F statistic at all corner combinations and at 200,000 random points. For OLSE, the feasible F range is 5.81 to 7.19, and the printed 6.498 lies inside it. For OLM, the feasible range is 3.49 to 4.14, and the printed 3.917 lies inside it. Across the feasible range, the p value stays below 0.05 for OLSE (0.0008 to 0.0031) and for OLM (0.016 to 0.031), so the printed significance markers do not depend on rounding.

For OLCS, the printed F of 3.487 falls outside the feasible range computed from the same row. The printed means (4.64, 4.63, 4.67) and SDs (0.991, 1.020, 1.037) give an F between 0.106 and 0.316 under the rounding intervals, and the central recomputation gives 0.196. No rounding of the printed values produces 3.487. The printed row carries no significance marker, which agrees with the recomputed value. The text does not discuss OLCS. The reported OLCS F therefore cannot be reproduced from the table's own descriptives, and it is recorded below as a discrepancy rather than a counted check.

The text's F of 3.90 for OLM differs from the Table 3 value of 3.917 at printed precision. The table value rounds to 3.92. Both values lie within the rounding-feasible range of 3.49 to 4.14 computed from the descriptives, and both produce p below 0.05, so the difference does not change the significance statement.

## Falsification Checks & Alternative Explanations

The following items are recorded as discrepancies that I did not count, under the audit's rules.

- Table 3, OLCS F = 3.487. This is a single cell that the other cells of its own row contradict (feasible range 0.106 to 0.316). I did not test Welch or other ANOVA variants for this row. Under the rule for single-cell typos contradicted by other cells, I did not count it. The unstarred marker in the same row agrees with the recomputed value, not with the printed 3.487.
- Results text, F = 3.90 for OLM, versus Table 3 F = 3.917. The text and the table disagree in the second decimal place. The significance statement is unchanged.
- Gender comparison. The Results state that no notable difference was found between male and female teachers, and the Methods list an independent-samples t-test for gender. No table or printed statistic is given for gender, so nothing was recomputed.
- Scheffe post hoc results. The "(3) > (1)" notes are printed, but no pairwise statistics are printed, so these notes were not recomputed.

Alternative explanations considered for the consistent rows: the t values could have been computed with the Welch form for both groups, but the urban rows match the pooled form and the rural rows match Welch, which is the pattern expected from a SPSS output that reports both. The Table 1 pooled values could have been computed from a different partition of the sample, but they agree with the urban-plus-rural partition at printed precision.

## Limitations & Scope of Verdict

The verdict covers eight recomputations: six significance-level checks (two t-tests, two ANOVA F values, two correlations) and two descriptive pooling checks. All were recomputed from printed summary statistics. Individual-level responses are not available in the paper, so the audit cannot test distributional assumptions, the reliability coefficients, or the questionnaire scoring. The paper states that the data followed a normal distribution, which I did not test. The verdict REPRODUCED_CLEAN describes only the checked printed values and does not assess whether the study design supports its causal or policy language. The OLCS F discrepancy and the text-table F difference are recorded above and are outside the counted checks.

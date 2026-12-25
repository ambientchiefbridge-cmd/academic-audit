# Audit Report: School Gardening in Early Childhood Education in Oman: A Pilot Project with Grade 2 Students

- Work ID: `educ-ej1209279`
- Track: `education-policy`
- Journal: Science Education International 30(1), pages 45 onward
- ERIC record: EJ1209279

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1209279` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1209279.pdf` (SHA-256: `bb7f4899e2174f2510f22412598e94e6da2b2ee8ebd56e4273d1c9a511c947ef`)

The target is a quasi-experimental pilot study of school gardens with Grade 2 students in Oman. Students answered a questionnaire before and after the project. It covered science content knowledge, science process skills and attitudes. The paper compares an experimental group, which used a school garden, with a control group, which did not. Table 1 gives content-knowledge means for 279 students, Table 2 gives skills means for 270 students, and Table 3 gives attitude means for 268 students. Each table splits the means by gender and group. The results text prints 14 F-tests from analyses of covariance.

## Audited Claims & Verbatim Quotes

- Analysis method (page 5): "Students' scores on the pre-intervention administration of the instruments were used as the covariate in this analysis"
- Skills interaction test (page 5): "the researchers found no significant interaction effect for science process skills: F (1, 267) = 2.245, p < 0.135"
- Content interaction test (page 5): "F (1, 274) = 0.466, p < 0.496"
- Table titles: "Pre-test and post-test means by gender and group"

## Deterministic Forensic Verification

There are 46 sealed checks: 25 reproduce and 21 do not.

**F-tests (14 checks).** The p-value of each printed F was recomputed from its degrees of freedom. Thirteen checks reproduce. The paper writes "p <" before exact p-values, so 0.496 stands for a computed 0.4954 and 0.67 for a computed 0.6700. All 14 printed partial eta squared values also agree with F / (F + df) at their printed decimals.

The skills interaction test (`chk-4`) does not fit its sample. A gender-by-group analysis of covariance with an interaction term needs at least five parameters: four cells and one covariate. With the 270 students of Table 2 the residual degrees of freedom can be at most 265. The paper prints 267. The same count reproduces the content-knowledge tests exactly, since 279 - 5 = 274. The recomputed p for this test is 0.1352, which rounds to the printed 0.135 but is not below it.

**Weighted means (120 comparisons).** Each total row should equal the average of its parts, weighted by the printed n. For each of the 10 scales, 12 comparisons were run: both gender totals, both group totals, and the grand total by two routes, for the pre-test and the post-test. The group sizes add up exactly in every table.

- Table 1: all 12 comparisons reproduce within 0.001 and are sealed.
- Tables 2 and 3: 108 comparisons were run. 74 reproduce within 0.001. Another 14 exceed 0.001 but involve a mean printed with only one or two decimals, and rounding of that mean can explain them. The remaining 20 exceed what rounding of the printed values allows, and each is sealed:

- `chk-27`: Table 2, Total skill score, post-test: Female total from the experimental and control rows. The printed parts 10.672 (n = 59) and 10.255 (n = 55) give a weighted mean of 10.47082; the paper prints 10.474.
- `chk-28`: Table 2, Total skill score, pre-test: Experimental total from the male and female rows. The printed parts 8.015 (n = 69) and 7.831 (n = 59) give a weighted mean of 7.93019; the paper prints 7.923.
- `chk-29`: Table 2, Total skill score, post-test: Experimental total from the male and female rows. The printed parts 8.829 (n = 69) and 10.672 (n = 59) give a weighted mean of 9.67851; the paper prints 9.687.
- `chk-30`: Table 2, Total skill score, post-test: Grand total from the male and female totals. The printed parts 9.094 (n = 156) and 10.474 (n = 114) give a weighted mean of 9.67667; the paper prints 9.674.
- `chk-31`: Table 2, Total skill score, pre-test: Grand total from the experimental and control totals. The printed parts 7.923 (n = 128) and 7.732 (n = 142) give a weighted mean of 7.82255; the paper prints 7.826.
- `chk-32`: Table 2, Observation skills, post-test: Female total from the experimental and control rows. The printed parts 1.934 (n = 59) and 1.855 (n = 55) give a weighted mean of 1.89589; the paper prints 1.897.
- `chk-33`: Table 2, Prediction skills, post-test: Experimental total from the male and female rows. The printed parts 2.157 (n = 69) and 2.492 (n = 59) give a weighted mean of 2.31141; the paper prints 2.313.
- `chk-34`: Table 2, Measurement skills, post-test: Experimental total from the male and female rows. The printed parts 2.814 (n = 69) and 3.361 (n = 59) give a weighted mean of 3.06613; the paper prints 3.069.
- `chk-35`: Table 2, Measurement skills, post-test: Grand total from the male and female totals. The printed parts 2.906 (n = 156) and 3.285 (n = 114) give a weighted mean of 3.06602; the paper prints 3.065.
- `chk-36`: Table 2, Classification skills, post-test: Male total from the experimental and control rows. The printed parts 2.157 (n = 69) and 2.494 (n = 87) give a weighted mean of 2.34494; the paper prints 2.346.
- `chk-37`: Table 2, Classification skills, post-test: Experimental total from the male and female rows. The printed parts 2.157 (n = 69) and 2.879 (n = 59) give a weighted mean of 2.48980; the paper prints 2.484.
- `chk-38`: Table 2, Classification skills, post-test: Grand total from the male and female totals. The printed parts 2.346 (n = 156) and 2.938 (n = 114) give a weighted mean of 2.59596; the paper prints 2.592.
- `chk-39`: Table 3, Overall attitude, pre-test: Male total from the experimental and control rows. The printed parts 1.567 (n = 67) and 1.554 (n = 86) give a weighted mean of 1.55969; the paper prints 1.556.
- `chk-40`: Table 3, Overall attitude, pre-test: Grand total from the male and female totals. The printed parts 1.556 (n = 153) and 1.851 (n = 115) give a weighted mean of 1.68259; the paper prints 1.685.
- `chk-41`: Table 3, Overall attitude, post-test: Grand total from the male and female totals. The printed parts 1.488 (n = 153) and 1.904 (n = 115) give a weighted mean of 1.66651; the paper prints 1.668.
- `chk-42`: Table 3, Attitude to healthy dietary habits, pre-test: Male total from the experimental and control rows. The printed parts 1.578 (n = 67) and 1.539 (n = 86) give a weighted mean of 1.55608; the paper prints 1.555.
- `chk-43`: Table 3, Attitude to healthy dietary habits, post-test: Female total from the experimental and control rows. The printed parts 2.078 (n = 62) and 1.864 (n = 53) give a weighted mean of 1.97937; the paper prints 1.978.
- `chk-44`: Table 3, Attitude to healthy dietary habits, post-test: Grand total from the male and female totals. The printed parts 1.532 (n = 153) and 1.978 (n = 115) give a weighted mean of 1.72338; the paper prints 1.725.
- `chk-45`: Table 3, Attitude to gardening, post-test: Control total from the male and female rows. The printed parts 1.33 (n = 86) and 1.859 (n = 53) give a weighted mean of 1.53171; the paper prints 1.536.
- `chk-46`: Table 3, Attitude to gardening, post-test: Grand total from the male and female totals. The printed parts 1.341 (n = 153) and 1.819 (n = 115) give a weighted mean of 1.54611; the paper prints 1.548.

The four scales with the most affected totals are total skill score (5), classification skills (3), overall attitude (3) and healthy dietary habits (3). The attitude to science scale has none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the skills interaction, a residual df of 267 would need at least 272 students, two more than Table 2 lists. With df 265 the p-value stays at 0.135, so the decision does not change.

The largest gap between a printed total and its parts is 0.0085 points, for the experimental group's post-test total skill score (printed 9.687, computed 9.6785). The matching pre-test value, 7.923, equals the plain average of the male and female means, (8.015 + 7.831) / 2, and not the average weighted by 69 and 59 students, which is 7.930. The other gaps have no single pattern. All gaps are small compared with the differences between groups that the paper discusses.

## Falsification Checks & Alternative Explanations

- Rounding: each failing mean was tested against the widest gap that rounding of its own printed values allows. Trailing zeros are dropped in the tables, so a value such as 1.33 was given the wider tolerance of two decimals. The closest case is `chk-35`, with a gap of 0.00102 against an allowance of 0.00100.
- Missing answers: the tables print one n per row for both test occasions, and the paper describes no missing data. If some students skipped a scale, the true weights would differ from the printed n. That would explain small gaps, but the paper does not say so.
- Adjusted means: covariate-adjusted means would not have to follow the weighted average. Pre-test means cannot be adjusted for the pre-test, and five of the failing totals are pre-test means.
- Degrees of freedom: extra covariates or excluded students would lower the residual df, not raise it. A one-factor model with one covariate gives 267 for 270 students, but such a model cannot test an interaction.

Items seen and left unsealed, with reasons:

- The skills main-effect tests also print df 267. A one-factor model would give that value, and the paper does not state which model the main effects came from.
- The attitude tests print df 261 for 268 students, while a five-parameter model gives 263. The number of covariates is not stated, and three covariates would give 261.
- The text says the intervention had more influence on female students in content knowledge and skills. The printed interaction tests for both are not significant (p 0.496 and 0.135). No kernel check tests this wording.

## Limitations & Scope of Verdict

The verdict is limited to printed arithmetic in Tables 1 to 3 and the 14 F-tests. The raw student data are not in the source, so the analyses of covariance could not be rerun. No standard deviations are printed, so the F values could not be checked against the means. The interview findings were not examined. The confirmed discrepancies do not change any printed significance decision, and they do not affect the paper's main conclusions. This report describes the printed numbers only and does not assess the study design or explain how the differences arose.

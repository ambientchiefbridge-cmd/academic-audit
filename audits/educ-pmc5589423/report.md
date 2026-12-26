# Audit report: Graduate student-led supplemental course in introductory biology (PMC5589423)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a 2017 study in CBE Life Sciences Education on a voluntary eight-week supplemental course for introductory biology (BIO 104), taught by graduate teaching assistants in the Fall 2014 (BIO 115) and Spring 2015 (BIO 116) semesters. The canonical source is the JATS XML full text cached for PMC5589423. It contains five tables (Tables 1 to 5) and two figures. Table 3 is embedded as an image, which was not retrieved, so its counts are not available to this audit. One supplementary file is listed (survey instruments and Supplemental Tables S1 and S2); it was not downloaded.

The two analysis samples are Fall 2014 (511 students: 54 focal, 457 control) and Spring 2015 (550 students: 44 focal, 506 control). Results text anchors both sample sizes (quoted in the Results section). Table 1 gives the recruitment counts. Table 2 gives repeated-measures ANOVA results for exam score and normalized change. Table 4 gives regression models for Fall 2014, and Table 5 gives the Spring 2015 model. All numbers below are printed in the source, derived by the arithmetic shown, or computed from printed statistics with the stated rounding ranges. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The verdict tests these claims. The quotes are verbatim from the cached source.

1. Recruitment: "only 16.94% of the target cohort enrolled, but also that only 3.07% of students who did enroll were not from the target cohort". The 16.94% reproduces (52 of 307). The 3.07% does not (see below).
2. Recruitment: "only 11.3% of the target cohort enrolled, and that 22.7% of students who did enroll were not from the target cohort". The 22.7% reproduces (10 of 44). The 11.3% does not.
3. Exam-score interactions and normalized-change tests in Table 2 and the Results text, including "F (1, 504) = 18.69, p = 0.0001", "F (2, 504) = 9.19, p < 0.0001", "F (1, 535) = 5.49, p = 0.0152", "F (2, 535) = 4.22, p = 0.0195" and "F (1, 535) = 0.13, p = 0.8762".
4. Spring 2015 global model: "F (3, 16) = 8.10, p = 0.0027".
5. Fall 2014 Model A, lecture section C: "Lecture section (C) 1 -8.00 3.11 -0.41 -0.26 0.0143 1.65".
6. Study hours: "Focal students reported an increase of 2.42 ± 0.67 (mean ± SE) study hours per week" with "t 18 = 3.62, p = 0.0200".
7. McNemar tests: "McNemar’s χ 2 = 7.36, p = 0.0059" and "McNemar’s χ 2 = 9.0, p = 0.1250".

## Deterministic Forensic Verification

Eighteen checks were sealed. Twelve are discrepancies sealed as findings and six reproduce within rounding. Across the paper, the checks cover 4 recruitment percentages, 16 Table 2 F-tests, 11 Table 4 coefficient rows (6 Model A, 5 Model B), 3 global model statistics (Table 4 Models A and B, Table 5), 4 Table 5 coefficient rows, 19 printed t-tests in the Results text (9 Fall, 8 Spring, 2 study hours), 11 text F-tests, and 8 McNemar statistics (6 reproduce within rounding; 2 are unsealed because no degrees of freedom are printed). Each row was recomputed at the printed precision with scipy, with the rounding range of every printed statistic. Rows that fall outside the range are sealed. Rows inside the range are listed as consistent and were not sealed individually.

Sealed discrepancies, all as FINDING_CONFIRMED:

- Fall recruitment, "3.07%": with the printed denominator 54 and the printed count 2 of students outside the target cohort, the value is 3.70% (derived). The printed 3.07 is the same value with its digits transposed. No whole count over 54 rounds to 3.07% (derived).
- Spring recruitment, "11.3%" (Table 1 prints 11.30): with the printed denominator 267, no whole count rounds to 11.3% (30/267 = 11.24% and 31/267 = 11.61%, derived). The paper's own counts give 34 of 267, which is 12.73% (derived).
- Fall normalized change, F(1, 504) = 18.69 with p printed as 0.0001: the exact p is 1.85 × 10⁻⁵ (derived), which is below 0.0001.
- Fall normalized change, F(2, 504) = 9.19 with p printed as "< 0.0001": the exact p is 1.20 × 10⁻⁴ (derived), which is above 0.0001.
- Spring normalized change, F(1, 535) = 5.49 with p = 0.0152: the exact p is 0.0195 (derived). The next clause prints F(2, 535) = 4.22 with p = 0.0195, whose exact p is 0.0152 (derived). The two p-values appear swapped. Both remain below 0.05.
- Spring treatment-by-section, F(1, 535) = 0.13 with p = 0.8762: the exact p at 1 numerator df is 0.7186 (derived). The printed p is reproduced at 2 numerator df (0.8781, derived). The Table 2 section term has 2 df, so the printed numerator df of 1 looks wrong. Both values exceed 0.05.
- Fall Table 2, three-way interaction, F(6, 1004) = 0.52 with p = 0.7886: the exact p is 0.7935 (derived). Across the rounding range of F (0.515 to 0.525) the p runs from 0.7896 to 0.7973 (derived), which excludes the printed value.
- Spring Table 5 global model, F(3, 16) = 8.10 with p = 0.0027: the printed residual df of 16 does not match the 17 cases the text names. With 3 predictors and 17 cases the residual df is 13 (derived). F(3, 13) = 8.10 gives p = 0.00269 (derived), which reproduces the printed p. R-squared of 0.6514 gives F = 8.097 at 13 df (derived) and 9.97 at 16 df (derived).
- Fall Model A, lecture section C: beta -8.00 and SE 3.11 give t = -2.57 (derived), and the printed p of 0.0143 matches that t. The printed t of -0.26 would give p = 0.796 (derived).
- Spring study hours, t(18) = 3.62 with p = 0.0200: the exact two-tailed p is 0.00196 (derived), about one tenth of the printed value. The one-tailed p is 0.00098 (derived). The printed mean and SE give t = 3.61 (derived), which supports the printed t.
- Spring outline content, t(43) = 4.17 with p printed as "< 0.0001": the exact two-tailed p is 1.45 × 10⁻⁴ (derived), which is above 0.0001.

Clean checks, sealed as REPRODUCED_CLEAN: Table 2 treatment terms, Fall exam by treatment F(3, 502) = 12.76 (p < 0.0001) and Spring exam by treatment F(2, 534) = 5.62 (p = 0.0038, derived 0.00384); Table 4 Model A global F(5, 38) = 5.08 (p = 0.00116, derived, rounds to 0.0012); Table 4 Model B global F(4, 49) = 3.42 (p in 0.01513 to 0.01534 across rounding, which contains 0.0151); Table 4 Model A map organization (t = 2.70 derived from 5.99/2.22, p = 0.0103 derived); Spring recruitment 22.7% (10/44 = 22.73%, derived).

Unsealed, because the McNemar degrees of freedom are not printed and several printed p-values match an exact binomial test instead of the chi-square approximation:

- Spring McNemar, study-habit review, chi2 = 7.36 with p = 0.0059: the exact p is 0.00667 (derived). Across the rounding range of the statistic the p is 0.00665 to 0.00669 (derived), which excludes 0.0059. An exact one-sided binomial test on a 10 against 1 split gives both the printed statistic (81/11 = 7.36) and the printed p (0.00586) (derived), so this row is explained.
- Spring McNemar, concept maps, chi2 = 9.0 with p = 0.1250: the exact p is 0.0027 (derived). The printed p corresponds to chi2 = 2.35 (derived). The printed statistic and printed p give different decisions at alpha 0.05. A 3 against 0 split gives an exact one-sided p of 0.125 with a statistic of 3.0, not 9.0 (derived), so the printed statistic may be the cell that is wrong.

Reproduced within rounding and not sealed: all remaining Table 2 F-tests (15 of 16); Table 4 Model B coefficient rows (5); Table 4 Model A coefficient rows other than lecture section C (5); Table 5 coefficient rows (4), which all reproduce at 13 residual df; Fall text t-tests on outline and concept-map scores (df 53) and Fall study hours (df 36); Spring text t-tests (df 38, 41, 42 and 43, other than outline content above); McNemar statistics for Fall (4) and Spring outlines (6.0 with p 0.015, which the three-decimal print contains) and Spring notes (chi2 printed as 0 with p 0.6563, which equals the exact one-sided binomial p for a 3 against 3 split, 0.65625, derived); Fall 16.94% recruitment (52/307).

Text F-tests reproduced within rounding: F(1, 504) = 30.51 (p < 0.0001), F(1, 504) = 0.09 (p = 0.7604), F(1, 504) = 0.90 (p = 0.3444), F(2, 504) = 0.47 (p = 0.6229), F(1, 535) = 6.78 (p = 0.0095), and F(1, 535) = 0.10 (p = 0.7523).

Unsealed items, with reasons:

- Table 5 adjusted R-squared of 0.5170 does not reproduce at either sample size (0.5710 at 17 cases and 0.5860 at 20, derived). No kernel mode covers adjusted R-squared, so it is listed here only.
- The Discussion's motivation adjustment: 8.15 × 0.4 = 3.26 and 4.90 × 0.4 = 1.96 (derived). The printed 4.89 and 2.94 equal 60% of the original values. The paper says 60% of the effect is attributable to motivation, which leaves 40%. No kernel mode covers this arithmetic.
- "Only 17%" of high-risk students enrolled (Discussion): the pooled figure is 86 of 574 = 14.98% (derived). The 17% matches the Fall figure only. The statement does not say which cohort it covers.
- Spring concept maps: the Results state that no concept-map metric changed (map organization t(43) = 0.56, p = 0.5785). The Discussion excepts map organization from the no-change statement. This is a text-to-text conflict with no kernel mode.
- Table 4, Model A, map number of arrows: the coefficient is -0.20 and t is -2.06, but the standardized coefficient is printed as 0.46 without a minus sign. No kernel mode compares the two signs.
- Figure 1 caption reads "Spring 2014 (C and D)" while the data and text refer to Spring 2015. This is a label conflict; figure values were not read.
- Spring quality of linking words is reported as "t 41, p = 0.2438" with no t value, so it cannot be tested.
- Table 3 McNemar counts are in an image that was not retrieved. The two McNemar findings above are unsealed for the reason given, so they are not part of the sealed count.

Counts: 18 checks sealed (12 findings and 6 clean). Rows were recomputed with scipy outside the repository kernel, and the sealed checks are re-run by the repository kernel at seal time. Every row listed above as reproduced was checked at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

The main exam-score mechanism is untouched by the findings. The treatment-by-time and treatment-by-section terms reproduce (Fall, F(3, 502) = 12.76, p < 0.0001; Spring, F(2, 534) = 5.62, p = 0.0038), and the Spring exam effect reproduces at the printed precision. Each sealed finding was rerun under the alternatives the paper does not rule out.

For F(1, 504) = 18.69, moving the denominator df to 503 or 505 gives p = 1.855 × 10⁻⁵ or 1.853 × 10⁻⁵ (derived), and the p runs from 1.849 × 10⁻⁵ to 1.859 × 10⁻⁵ across the rounding range of F (derived). No df choice produces the printed 0.0001 at four decimals.

For the Spring global model, the sensitivity is to the case count. At 17 cases the printed F and R-squared reproduce (derived 8.097 and p = 0.00269). At 20 cases they do not (derived 9.97). The 17 is printed in the text as the number of focal students with survey data.

For the Spring treatment-by-section term, the printed p matches 2 numerator df and not 1 (derived). Both candidates are nonsignificant, so the decision is unchanged.

For the Spring McNemar concept-map test, the printed statistic and printed p imply opposite decisions at alpha 0.05. The paper's Table 3 counts would settle which value is wrong. They were not retrieved. The Discussion uses the no-change result to contrast semesters. The printed p matches an exact test on a small split, which would support the no-change reading (derived).

For the Fall lecture section C coefficient, the printed p and the beta/SE pair agree with each other (p = 0.0142 derived), so the t cell is the likely typo. The coefficient's significance is unchanged.

For the Spring study-hours t-test, the printed p of 0.0200 would still be significant at alpha 0.05, and the exact p of 0.00196 is also significant. The decision is unchanged.

## Falsification Checks & Alternative Explanations

Each sealed discrepancy was tested against the alternatives the paper does not rule out. For the 3.07% value, an alternative denominator would need a count of 5 out of 163 (derived), which matches no printed total. For the 11.3% value, no whole count over 267 gives a rounded 11.3%, so the printed denominator cannot be the cause. For the swapped Spring p-values, the swap is the only single explanation that reproduces both printed p-values at their printed df (derived).

The Spring F(3, 16) finding could be a printed-df error or a case-count error. The printed p and F are both consistent with 13 residual df, which points to the df label, not to the p-value. The paper's text states 17 focal students in that model, so the 16 df label does not match the stated sample. The text does not state a different case count for this model.

The Spring McNemar p-values fit exact one-sided binomial tests, which explains the review row. The concept-map statistic of 9.0 does not fit its printed p under either method (derived). Confirming both readings needs the Table 3 counts, which were not retrieved. The Spring outline test (chi2 = 6.0, p = 0.015) and the Fall tests are consistent with their printed p within the rounding range, so they were not sealed.

The F-tests printed as "p = 0.0001" and "p < 0.0001" may reflect a reporting convention that rounds small p-values. The paper uses "p < 0.0001" elsewhere for values such as 5.3 × 10⁻⁸. The convention explains the wording but not the printed numerical value 0.0001 for 1.85 × 10⁻⁵ or the inequality for 1.20 × 10⁻⁴. These were sealed as minor drift.

No alternative explanation was found for the t-value of -0.26 in Model A. The standard error and the printed p agree with t = -2.57.

## Limitations & Scope of Verdict

The verdict is provisional and applies to the printed values in the cached JATS source. Table 3 is an image and was not retrieved, so its counts and the McNemar tests cannot be recomputed from their cell counts. The supplementary survey file and Supplemental Tables S1 and S2 were not downloaded. Figure data were not read. The 8.15%, 4.90%, 4.89% and 2.94% values in the Discussion are text values and were checked only by arithmetic.

The analysis is restricted to the printed statistics. The study design, the self-selected voluntary enrollment, and the grading procedure are described in the paper and were not audited. Findings concern only the arithmetic and internal consistency of the printed statistics. None of the sealed discrepancies alters the paper's main exam-score comparison, which reproduces within rounding. The unsealed Spring concept-map McNemar result could bear on a secondary contrast between semesters, and the Table 3 counts would settle it.

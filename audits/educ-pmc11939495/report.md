# Audit Report: Linking Career-Related Social Support to Job Search Behavior Among College Students: A Moderated Mediation Model

- Work ID: `educ-pmc11939495`
- Track: `education-policy`
- DOI: `10.3390/bs15030260`
- PMCID: `PMC11939495`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The target is a cross-sectional online survey of final-year college students at two public universities in China, conducted in May and June 2021 during the COVID-19 pandemic. The paper reports 680 questionnaires distributed and 596 valid responses (recovery 87.6 percent), with 166 male (27.9 percent) and 430 female (72.1 percent) respondents, and 153 urban (25.7 percent) and 443 rural respondents. The analysis tests a moderated mediation model in which career decision-making self-efficacy (CDMS) mediates the link between career-related social support (CRSS) and job search behavior (JSB), and employment pressure (EP) moderates both paths.

The only canonical source is the PMC JATS full text (`pmc_pmc11939495`). The precheck found no supplements and no trial registration, so no second source was used. All statistics checked are printed in Table 1, Table 2 or the Results text. Derived values were computed in this audit from those printed values, and no value was read off a figure image. The simple-slope estimates and bootstrap intervals that appear only in Figures 2 to 4 were not used.

## Audited Claims & Verbatim Quotes

The sample statement was verified with `desk.py quote`: "A total of 680 questionnaires were distributed by class units, and 596 valid participants were collected". The analysis-method sentence used as the methods quote for every check was also verified: "used the PROCESS macro 4.0 to examine the research hypotheses model". The sentence stating the moderated path was verified: "The interaction effect of CRSS and employment pressure significantly predicts JSB (β = 0.11, p < 0.01)".

The audited claims are the model F statistics and coefficient t statistics in Table 2 with their significance markers, the starred correlations in Table 1, and the Results text on the mediation effect (0.12 of a 0.29 total, 41.38 percent) and the bootstrap intervals for the two interaction terms.

## Deterministic Forensic Verification

Seven substantive rows were run and sealed as `nhst` checks: two model F statistics from Table 2 (CDMS model and JSB model), four coefficient t statistics from Table 2 (CRSS in the CDMS model; CDMS, CRSS x EP and CDMS x EP in the JSB model), and one correlation from Table 1 (employment pressure with JSB). Each derived p-value is compared with the printed significance marker. Derived values are the upper-tail or two-sided p-values for the stated degrees of freedom, with df2 equal to N minus the number of predictors minus one (596 minus 6 minus 1 is 589 for the CDMS model, and 596 minus 8 minus 1 is 587 for the JSB model). For the correlation, df is N minus 2 (594).

Results. CDMS model F(6, 589) = 35.01 gives p = 3.0e-36. JSB model F(8, 587) = 18.53 gives p = 7.3e-25. CDMS-model CRSS t = 12.21 gives p = 1.0e-30. JSB-model CDMS t = 7.52 gives p = 2.1e-13. JSB-model CRSS x EP t = 3.01 gives p = 0.0027. JSB-model CDMS x EP t = -2.26 gives p = 0.024. Table 1 r = 0.11 (employment pressure with JSB) gives p = 0.0072. All seven reproduce their printed markers. Rows run: 7. Rows sealed: 7.

Derived F from printed R-squared (not counted, because it re-expresses the printed F): the CDMS model R-squared of 0.26 gives F = 34.49, and over its rounding range of 0.255 to 0.265 the F runs from 33.60 to 35.39, which contains the printed 35.01. The JSB model R-squared of 0.20 gives F = 18.34, and over 0.195 to 0.205 the F runs from 17.77 to 18.92, which contains the printed 18.53.

Table 1 starred correlations, not all counted. The printed r = 0.11 with ** gives p = 0.0072 at its printed value, but the rounding range of 0.105 to 0.115 gives p from 0.0049 to 0.0103. The marker holds only for r of at least 0.1054. The printed r = -0.07 with no marker gives p = 0.088, and its rounding range of -0.065 to -0.075 gives p from 0.067 to 0.113, so the absence of a marker is consistent. The other starred correlations (0.45, -0.22, 0.29 and 0.35) all have derived p values well below 0.01 and were not separately counted.

Text-derived values. The text reports a mediation effect of 0.12 against a total effect of 0.29, giving 41.38 percent. The division 0.12 divided by 0.29 gives 41.38 percent exactly. The product of the printed paths 0.45 and 0.27 is 0.12, consistent with the printed indirect effect. The bootstrap interval for the mediation effect, 0.07 to 0.19, contains 0.12. The two interaction bootstrap intervals have midpoints of 0.11 and -0.07, equal to the printed coefficients. The demographic counts reconcile: 166 plus 430 equals 596, 153 plus 443 equals 596, and the percentages reproduce (27.9, 72.1, 25.7). The recovery rate 596 divided by 680 gives 87.6 percent.

Rows that miss or sit near a threshold. The r = 0.11 row sits at the rounding edge described above, where the ** marker depends on the value of r beyond 0.1054. The CDMS x EP row (p = 0.024) is not near 0.01 but is within the * level. The CRSS-EP correlation (p = 0.088) is not near 0.05 once its rounding range is included.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A row flags under the kernel tolerance only when the derived and printed values differ by more than two half-units of the printed precision. For a printed t of 3.01, the half-unit is 0.005 and two half-units is 0.01, so the band runs from 3.00 to 3.02; the derived two-sided p across that band is 0.0026 to 0.0028, which stays below 0.01. For a printed t of -2.26, the band runs from -2.27 to -2.25 and the p is 0.0236 to 0.0248, which stays between 0.01 and 0.05. Neither band changes a marker. For the correlation r = 0.11, the ** marker holds only for r of at least 0.1054, which lies inside the printed rounding interval of 0.105 to 0.115. At the lower rounding bound of 0.105 the derived p is 0.0103, above 0.01, so the marker is sensitive to the rounding of r, although the printed value itself reproduces.

Degrees-of-freedom sensitivity. Shifting df2 by two units in either direction changes the derived p-values in the fourth significant digit or beyond (for example, the JSB-model CRSS x EP p is 0.002725 at df 585, 0.002725 at df 587 and 0.002724 at df 589). No marker decision depends on the df choice within this range.

No value that would reproduce a printed row was needed, because every sealed row reproduces with the printed statistic and the stated sample size.

## Falsification Checks & Alternative Explanations

The first alternative is a different model specification. Figure 2 (Model 4) reports CRSS to CDMS 0.45, CDMS to JSB 0.27 and CRSS to JSB 0.16, while Table 2 (Model 59, with moderators) reports 0.44, 0.32 and 0.15. These are different specifications, so the difference is not a discrepancy. The mediation product 0.45 times 0.27 (0.12) uses the Model 4 values.

The second alternative is rounding in the mediation decomposition. The direct effect 0.16 plus the indirect effect 0.12 gives 0.28, while the printed total is 0.29. Across the printed rounding ranges the direct-plus-indirect sum runs from 0.27 to 0.29 and the total runs from 0.285 to 0.295, which overlap only between 0.285 and 0.29. The total-effect model is not printed in any table, so this decomposition was not counted.

Two significance markers in Table 2 differ from what their printed t values imply. In the CDMS model, the employment pressure coefficient (beta -0.19, t -5.34) carries no marker, but its t with df 589 gives p = 1.3e-07, which the table key would mark as ***. The paper does not state this cell in the text. Because the marker is absent rather than mis-stated, and no other cell of the row or the text contradicts a significant result for this coefficient, I recorded it as a single-cell marker omission and did not count it as a finding; the authors' intent is not inferred. Separately, in the JSB model the Hukou coefficient (beta 0.24, t 2.89) carries one star, the p = 0.0040 from t with df 587 would fall in the ** level, and the decision at 0.05 is unchanged. Both are recorded here; neither is counted.

The third alternative concerns the population. The 596 valid responses are the stated analytic sample, and the df used above depends on that count. The recovery-rate denominator of 680 is stated in the Methods and reproduces.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 statistics and the Results text, with p-values recomputed from printed t, F and r statistics and the stated sample size. No raw data, analysis syntax or supplement was available, so the bootstrap intervals, the simple-slope estimates in Figures 2 to 4, and the PROCESS output could not be recomputed. The seven checks recompute significance levels from printed statistics; they do not test the causal claims, which the paper itself describes as limited by its cross-sectional design. Common method bias, self-report measurement and the choice of control variables are outside this verdict. The two uncounted marker discrepancies are listed above for the reviewer's judgement.

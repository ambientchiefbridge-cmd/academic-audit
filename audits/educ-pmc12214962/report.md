# Audit Report: Physical activity enhances college students' mental health through social adaptability and exercise behavior chain mediation

- Work ID: `educ-pmc12214962`
- Track: `education-policy`
- DOI: `10.1038/s41598-025-07791-z`
- PMCID: `PMC12214962`
- Journal: Scientific Reports (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12214962` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12214962&retmode=xml`

The study is a cross-sectional survey of 525 undergraduates at one university, analysed with correlations, single-predictor regressions and a PROCESS chain-mediation model. The audited source is the cached JATS XML. Figure images were not read. The source record lists no supplementary material. Tables 1 to 6 and the results paragraphs were examined in full.

## Audited Claims & Verbatim Quotes

The audited items are the sample composition (Table 1), the one-sample t-tests against a midpoint of 3 (Table 2), the correlation matrix (Table 3), the single-predictor regressions (Table 4), and the bootstrap decomposition of effects (Table 6). The sealed items include the Table 2 exercise row, which reads "Exercise behavior 2.618 0.895 2.541 2.694 -6.217 ***", and the Table 4 rows for PE and exercise. The Table 4 PE row reads "University Phys. Ed. 0.423 0.019 0.707 *** 22.263 560.17 0.511". The correlations used are from Table 3, for example "Psychological health 0.552 *** 1". The sentence that fixes the regression design, printed below Table 3, reads "PE satisfaction, social adaptability, and physical activity behavior were separately entered as predictors, with mental health as the dependent variable". The two direct-effect shares read "a direct effect of 0.256 (45.43%)" in the Results and "the direct effect accounts for 44.43% of the total effect" in the Discussion.

## Deterministic Forensic Verification

Eight checks were run and sealed: five regression checks, two percentage checks and one text comparison. Six are discrepancies and two reproduce. The regression kernel was run with its default tolerances (CI tolerance 0.03, R-squared tolerance 0.03).

The first check covers the Table 2 exercise row. The printed mean is 2.618 and the midpoint is 3, so the difference is -0.382 (derived by subtraction). The printed CI of 2.541 to 2.694 becomes -0.459 to -0.306 (derived). The printed t of -6.217 implies a standard error of 0.0614 (derived as 0.382 divided by 6.217), and so a 95% half-width of about 0.120. The printed CI half-width is 0.077. The kernel flagged the lower and upper limits as 0.044 and 0.045 away from the implied interval, beyond its tolerance of 0.03. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.

The second check covers the PE row of Table 4. A single-predictor regression with N = 525 and t = 22.263 implies R-squared of 22.263 squared divided by (22.263 squared plus 523), which is 0.487 (derived). The Table 3 correlation of PE with mental health is 0.552, which implies R-squared 0.305 (derived). The kernel flagged this difference of 0.18. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.

The third check covers the exercise row of Table 4. The printed t of 19.471 implies R-squared 0.420 (derived). The Table 3 correlation of exercise with mental health is 0.598, implying 0.358 (derived). The difference of 0.063 exceeds tolerance. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.

The fourth check covers the social adaptability row. The printed t of 17.548 implies R-squared 0.371, against 0.373 from r = 0.611. The difference of 0.003 is within tolerance. Verdict: REPRODUCED_CLEAN.

The fifth check stays inside Table 4. The social adaptability row prints t = 17.548 and an adjusted R-squared of 0.441. At N = 525 that t implies R-squared 0.371, a difference of 0.070. The adjustment is about 0.001 at this sample size. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY. The same comparison for PE (0.487 against 0.511) and exercise (0.420 against 0.438) stays inside the tolerance of 0.03.

The sixth check covers the Table 1 origin rows. 289 of 525 is 55.048 percent, which rounds to 55.05, and the table prints 55.04. 236 of 525 is 44.952 percent, which rounds to 44.95, and the table prints 44.96. Each misses by 0.01. The printed pair sums to 100.00, which could reflect a forced total, but the paper states no such rule. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.

The seventh check covers the gender rows and the first three grade rows of Table 1. All five percentages reproduce. Verdict: REPRODUCED_CLEAN.

The eighth check compares the direct share of the total effect in two places. The Results text and Table 6 give 45.43 percent, and the Discussion gives 44.43 percent. Verdict: CLAIM_CONSISTENCY_MISMATCH.

Counts stated in this report: 8 checks run, 8 sealed (6 discrepancy, 2 pass).

Items checked by hand and not sealed, with the arithmetic (derived values):

- Table 2, one-sample t from the printed mean, SD and N = 525. The standard error is SD divided by the square root of 525, which is 22.913. For PE, 0.542 over 22.913 is 0.0237, and 0.673 over that is 28.45, against the printed 31.737. For psychological health, 18.60 against 22.787. For social adaptability, 30.41 against 31.896. For exercise, -9.78 against -6.217. The exercise row is sealed through its printed interval (first check). For the other three rows the interval comparison stays inside the kernel tolerance of 0.03, so they are reported as unsealed discrepancies.
- Table 4 F-values. For one predictor F equals t squared. PE gives 495.6 against printed 560.17; social adaptability 307.9 against 422.89; exercise 379.1 against 20.267. The kernel's F check requires a printed interval that Table 4 does not give.
- Table 4 standardised betas. In a one-predictor model the standardised beta equals the correlation, but Table 4 gives 0.707, 0.641 and 0.655 against Table 3 correlations of 0.552, 0.611 and 0.598. No kernel mode compares beta with r, so these are unsealed.
- Table 6. The direct effect 0.256 plus the total indirect effect 0.301 gives 0.557, not the total 0.577. Direct as a share of the total is 44.37 percent (printed 45.43); indirect is 52.17 percent (printed 54.57). No kernel mode fits an effect-size split, so this is unsealed.
- Harman single-factor result of 30.90 percent: no eigenvalues or loadings are printed, so it cannot be recomputed.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the printed paths as reported. The printed indirect paths (0.177, 0.068 and 0.056) sum to 0.301, which matches the printed total indirect effect. The sum of direct and total indirect effects is 0.557, which does not equal the printed total of 0.577. The discrepancy cannot be assigned to one component from the printed values alone.

For the regression checks, the sensitivity question is whether a different sample size would remove the mismatch. The printed N is 525 in Table 3 and in the Table 2 header, and the Methods give 525 valid questionnaires. At N = 525 the implied R-squared values were computed. For the t-to-R-squared relation to match the printed correlation, N would need to be about 1,133 for PE (derived: 22.263 squared times (1 minus 0.552 squared) divided by 0.552 squared, plus 2), against 525 stated, which is about 2.2 times the stated size. A sample-size explanation would therefore require a sample that the paper does not describe.

For the Table 2 exercise row, the kernel's tolerance is 0.03. A reference distribution of t with 524 degrees of freedom instead of the normal reference changes the critical value from 1.960 to 1.965, which moves the expected half-width from 0.1204 to 0.1207 (derived). The flag does not depend on that choice.

The direction of every printed effect is the same across the text and tables. The headline conclusion that PE is positively associated with mental health is not changed by the sealed items, because the sealed items concern the size of a few statistics and not their sign.

## Falsification Checks & Alternative Explanations

For each sealed discrepancy the methods were checked. The text below Table 3 states that PE, social adaptability and physical activity were entered separately, and Table 4 prints a separate constant for each, which is the condition under which the t-to-R-squared identity holds. The Table 4 footnote defines the reported R-squared as adjusted, and that is a possible explanation for a small difference. It does not explain the PE and exercise gaps of 0.18 and 0.06, because the adjustment at N = 525 is about 0.001 for one predictor. The Table 4 footnote is therefore checked and does not account for the discrepancy.

A second alternative is that Table 4 and Table 3 use different analysis samples. The Methods state a single sample of 525, and the Table 3 header states N = 525. No alternative sample is stated, so this explanation is recorded as untested.

A third alternative is a transcription error in one of the printed numbers. Each Table 3 correlation is printed once in the matrix, and no other passage gives a value for these three correlations, so a transcription error in the matrix cannot be ruled out or confirmed from the source. The check treats the printed values as the source of truth and reports the mismatch without assigning a cause.

For the social adaptability row, the comparison of t with the Table 3 correlation is passed. This shows the test is not rejecting every regression row, and the pass is recorded as a clean result.

## Limitations & Scope of Verdict

The verdict covers the eight sealed checks and the items listed as hand-checked. The paper's structural equation model, the PROCESS bootstrap and the Table 5 path coefficients were not refitted, because the raw data are not public. The source states that the data are available on reasonable request, and no data were obtained.

The sealed discrepancies concern printed statistics, not the study's conclusions. They do not change the sign of any effect. The Table 2 mean-and-SD mismatches are larger in size, but only the exercise row fails a kernel check, and the others are reported only as unsealed discrepancies.

Figures 1 and 2 were not read. The Harman and Cronbach alpha values were not recomputed, because item-level data are not printed. The verdict is FINDING_CONFIRMED with headline impact does_not_affect_headline.

# Audit Report: A Study Planning Exercise Associated with Decreased Distraction Levels among Introductory Biology Students

- Work ID: `educ-pmc10956610`
- Track: `education-policy`
- DOI: `10.1187/cbe.23-05-0092`
- PMCID: `PMC10956610`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The audited article reports a study-planning exercise in an introductory biology course of 623 students at a private institution in spring 2019. Of the students in the study-habits planning group, 248 consented, and the article asks whether planning to decrease distraction changed later distraction during exam 2 study sessions. The canonical source is the article's full-text JATS XML from PubMed Central. The article prints eight tables and four figures. Supplementary material is referenced by number but is not part of the full-text record.

![Mechanism diagram](diagrams/mechanism.svg)

The audit treats the printed tables as the primary evidence. Table 1 and Table 3 give category counts and percentages on a stated denominator of 246. Tables 2, 4, 5 and 8 give multiple regression output with unstandardized coefficients, standard errors, and two-sided p values for each predictor.

## Audited Claims & Verbatim Quotes

The article states that the most common habit students wanted to change was starting to study earlier, with the printed share 36.8%, and that decreasing distraction was the second most common goal. The footnote to the study-goal table says that the percentages are out of 246. Table 1 prints the starting-earlier row as 93 (36.80%), which is the value repeated in the running text.

The obstacle analysis states that getting distracted was the most common obstacle, with shares of 42.3%, 36.2%, 11.3% and 10.1% across four categories, and its footnote sets the total percentages on n = 246.

The regression claims are the main inferential results. The article reports that setting a distraction goal did not predict exam 2 distraction, that forming a distraction implementation intention lowered exam 2 distraction, and that the aligned-plan effect was significant only through its interaction with exam 1 distraction. Each printed coefficient is quoted in the audit by its table row, and each coefficient-to-p pair is recomputed by hand.

## Deterministic Forensic Verification

The kernel run sealed two checks, both on printed percentage tables. The regression p values were recomputed by hand. For each printed coefficient, t is B divided by SE, and the two-sided p was compared with the printed value using the residual degrees of freedom implied by each table. All ten reproduce at the printed precision, so the p values for the goal, implementation-intention, aligned-plan and specificity terms are internally consistent with their coefficients and standard errors. These rows are recorded as explained rather than sealed, because the article prints no t statistic and the kernel requires each statistic it tests to come from a printed cell.

Two contingency checks cover the percentage tables. The study-goal check covers eleven multi-coded categories on n = 246. Ten printed percentages reproduce at two decimals. The starting-earlier cell does not: 93 of 246 is 37.80%, and the article prints 36.80%. The obstacle check covers the four categories of Table 3, whose counts sum exactly to 246. Two printed percentages are one tenth below the values implied by that denominator: 28 gives 11.38% (printed 11.3%) and 25 gives 10.16% (printed 10.1%). Truncation would give both of these values, but the other two cells are rounded up (42.28 to 42.3 and 36.18 to 36.2; truncation would print 42.2 and 36.1), so no single rounding rule gives all four. The kernel classifies both as percentage mismatches, and the verdicts are sealed as findings.

## Counterfactual Mechanism & Sensitivity Analysis

For the study-goal cell, a printed 36.80% would require a denominator of about 253 (93/253 = 36.76%). Neither the printed 246 nor the 248 who returned responses gives that value; 93/248 = 37.50%. Because the other ten cells reproduce on 246, the discrepancy is confined to one printed value and is not explained by a different denominator.

For the obstacle cells, the two small values reproduce on denominator 247 or 248, but on those denominators 104 gives 42.1% or 41.9% (printed 42.3%) and 89 gives 36.0% or 35.9% (printed 36.2%). No single denominator reproduces all four printed values, so the most consistent reading is a denominator of 246 with two values truncated instead of rounded. Neither finding changes any regression coefficient, standard error, or p value, because the regression tables do not use these percentages as inputs.

The running text repeats the starting-earlier share (36.8%) and the four obstacle shares. Those repeats are counted as part of the same two findings, not as separate checks.

## Falsification Checks & Alternative Explanations

The table footnotes were checked for any alternative denominator. Footnote b says two of 248 students left the question blank and that the percentages are out of 246. This is the only denominator the article gives for Table 1, and it reproduces ten of eleven printed values. Footnote b for Table 3 gives the same n. No footnote yields 36.80 for the study-goal row.

The regression claims were tested against an alternative coding of the dummy variables, because the article labels levels with the "[0]" reference convention. The p values do not depend on that coding, since the kernel tests each coefficient against its own standard error. The predicted values quoted in the Results paragraph after Table 4 do depend on the coding, and they were recomputed from the printed coefficients.

The printed term labels (a "[0]" level, and an interaction written as exam 1 distraction minus 20.0654) fit a model in which the [0] level is coded +1 and the other level -1. On that coding, with the interaction centered as printed, the model predicts 13.8 percent without a distraction plan and 13.5 percent with one at 5% exam 1 distraction, and 39.5 and 27.8 percent at 50%. The text reports 16.3, 11.0, 42.1 and 25.3 percent.

Leaving out the centering, so that the interaction coefficient multiplies raw exam 1 distraction, gives 16.3, 11.0, 42.1 and 25.3, which are the four quoted values. The quoted gap between groups is then 5.3 points at 5% distraction and 16.8 points at 50%, while the centered model gives 0.2 and 11.7 points. The direction is the same and the coefficients and p values are unchanged, but the quoted gaps are larger than the printed model gives. No kernel tests predicted values from a fitted model and the article does not state how it computed them, so this is reported as inconclusive rather than sealed.

One sample size also differs by one student: Table 4 implies 90 students with a distraction plan (214 minus 124), and the later analyses use 91. The Methods say the sample size changes between analyses because they rely on different data, so this is not sealed.

## Limitations & Scope of Verdict

The verdict is limited to what the article's full-text record and printed tables contain. Supplementary files 1 and 2, the box plots in Supplemental Figures 1 and 2, and Supplemental Table 1 are not part of that record and were not checked, so the goal-by-obstacle proportions are verified only where the running text repeats them. Figures 2 to 4 were not read from the images.

The regression recomputation tests internal consistency of printed coefficients, standard errors and p values. They do not test the model specification, the choice of covariates, or whether the residual assumptions reported in the Methods hold. The predicted-value discrepancy is stated as unresolved: omitting the centering reproduces the quoted numbers, but the article does not say how they were computed.

The two percentage findings are small, affect descriptive statistics, and are rated as tier 2 and tier 3 respectively. Neither is part of the headline regression result, so the verdict is FINDING_CONFIRMED with headline impact not affecting the conclusions. Several small-count ratios and kappa values were recorded by hand and are not sealed.

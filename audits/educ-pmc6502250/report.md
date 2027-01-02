# Audit Report: Teacher Math Anxiety Relates to Adolescent Students' Math Achievement

- Work ID: `educ-pmc6502250`
- Track: `education-policy`
- DOI: `10.1177/2332858418756052`
- PMCID: `PMC6502250`
- Journal: AERA Open

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6502250 (source id `pmc_pmc6502250`). All numbers in this report were read from that XML. The three figures are images and were not retrieved. The paper has no supplementary files in the source.

The study uses ninth-grade students from 11 public high schools in five states who were drawn from a national experimental study. Only control-group participants were analysed, 1,886 students in total. Sixty math teachers completed a survey. Structural equation models with school fixed effects and clustered standard errors relate teacher math anxiety to student math GPA, to students' perceptions of the teacher's fixed mindset, to process-oriented teaching practices and to teacher usable knowledge. Table 1 reports descriptive statistics for four main variables.

## Audited Claims & Verbatim Quotes

The audited claims are the three model-fit statistics in the Results, the teacher anxiety descriptive statistics in Table 1, and the main coefficients (b, p and 95% CI) for teacher anxiety, the indirect effects and the falsification test. The three model-fit statements are quoted in full in the check entries, for example "χ 2 (18) = 27.04, p = .08" for the Research Question 2 model. The Table 1 row reads "Teacher math anxiety 60 1.9 0.77 1 4". The Research Question 1 statement reads "b = -.16, p = .007, 95% CI [-.27, -.04]".

## Deterministic Forensic Verification

Four kernel checks were run and sealed, and all four passed:

1. `nhst` chi-square, Research Question 2 model: stat 27.04, df 18. The recomputed upper-tail p is 0.0782, which rounds to .08, the printed value.
2. `nhst` chi-square, Research Question 3 model: stat 33.69, df 18. The recomputed p is 0.0138, which rounds to .01, the printed value.
3. `nhst` chi-square, overall model: stat 36.93, df 19. The recomputed p is 0.00810, which rounds to .008, the printed value.
4. `sprite_milp`, teacher math anxiety: n 60, scale 1 to 5 (the response options printed in the Measures section), mean 1.9, SD 0.77. A feasible integer distribution exists. The check passed with sample and population SD alike, so the sample-or-population choice, which the paper does not state, does not change the result.

Four sealed checks from four kernel runs, 4 passed, 4 sealed.

Derived checks, not sealed. The P values for four coefficients were checked against their printed estimates and intervals under rounding bounds, using a symmetric Wald interval. No standard error is printed, so no kernel test of these values exists.
- Research Question 1 coefficient, b = -.16, 95% CI [-.27, -.04], printed P .007: point P 0.0064. The rounding-bound range is 0.0057 to 0.0114, which contains .007. Consistent within rounding.
- Research Question 2 indirect effect, b = -.02, CI [-.03, -.002], printed P .03: the interval midpoint is -.016, and the point P from the printed estimate is 0.0051. The rounding-bound range is 0.019 to 0.033, which contains .03, but only for estimates near the interval midpoint. This is close to a threshold and depends on an unstated interval method.
- Research Question 3 indirect effect, b = .08, CI [.02, .14], printed P .007: range 0.004 to 0.016, which contains .007.
- Overall-model indirect effect, b = .04, CI [.01, .07], printed P .005: range 0.002 to 0.025, which contains .005.

The Research Question 3 indirect effect appears in both the Research Question 3 and Overall Model paragraphs with identical values, so it counts once.

Table 1 arithmetic, derived. Sixty teachers at an average of 21 students give a total of about 1,230 to 1,290 students after rounding. The Table 1 student counts are 1,553 (perception of fixed mindset), 1,549 (process-oriented practices) and 1,613 (GPA). The text does not state whether the "students assigned" count covers the same students, so this is reported as unsealed. It is not sealed as a mismatch, because the paper does not show that the two counts describe the same students.

The percentages 65% (39 of 60 teachers) and 48% (905 of 1,886 students) are arithmetically feasible. The race percentages listed in the Students paragraph sum to 92%, with the rest described as multiracial or not self-identified, so they are not a partition and raise no finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the proposed pathways in the paper: teacher math anxiety to student GPA directly, and through process-oriented practices and perceived fixed mindset. Sensitivity of the conclusions to the pathway estimates is limited by the missing standard errors for most coefficients. The sealed checks show that the model-fit statistics are arithmetically consistent with their printed p values. They do not test whether the mediation conclusions hold.

No counterfactual value is needed for a kernel failure, since none was found. The indirect-effect P values are the only values near a threshold, and each is reproducible within rounding bounds. The Research Question 2 indirect effect is the most fragile of the four, because its printed P value can be reproduced only for estimates near the interval midpoint. A different interval method would change the derived range, and the paper's statement of the interval method would settle this.

## Falsification Checks & Alternative Explanations

The paper runs a falsification test: teacher anxiety should not predict the same students' eighth-grade GPA, and the paper reports b = -.11, p = .35. No interval or standard error is printed for this coefficient, so it is untested here.

The methods statement gives the standard errors as delta-method standard errors, adjusted for clustering. The paper does not state the interval method for the indirect effects, so the symmetric Wald assumption used above is an assumption, not a verified property of the paper. The paper states that control-group participants were used to avoid treatment effects, which explains why each teacher's students are a control-group count.

Alternative explanations for the result include teacher-level selection into math anxiety, shared school or classroom characteristics (the paper includes school fixed effects), and measurement of teacher math anxiety by a single item. The paper acknowledges that its evidence is correlational. These explanations concern interpretation, not the arithmetic reproduced here.

## Limitations & Scope of Verdict

The verdict covers the four sealed checks: three model-fit chi-square tests and one feasibility test on the teacher math anxiety row of Table 1. It covers the derived coefficient P-value ranges only as noted. It does not test the structural coefficients themselves, the indirect-effect intervals, the usable-knowledge coefficients, the falsification coefficient, or the three figures, which were not retrieved. The student-count question in Table 1 is unresolved and is reported as unsealed.

The verdict is REPRODUCED_CLEAN, limited to the arithmetic consistency of the printed model-fit statistics and the descriptive row tested, under the stated assumptions. It is not a judgment on the causal interpretation or on the study design.

# Audit Report: The Validity and Reliability of Rhythm Measurements in Automatically Scoring the English Rhythm Proficiency of Chinese EFL Learners

- Work ID: `educ-ej1075420`
- Track: `education-policy`
- DOI: `10.5539/elt.v8n6p80`
- Journal: English Language Teaching, Vol. 8, No. 6 (2015)

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF of the article by Chen, Lin and Li, recorded in `source_snapshot.json` with its SHA-256 hash. The PDF runs nine pages and about 5,227 words. The study records seven rhythm measures for 30 Chinese EFL learners and 5 British native speakers reading ten sentences, groups the learners into proficiency levels A, B and C by teacher scoring, tests the measures with one-way ANOVA, and fits a multiple regression to score rhythm proficiency. The precheck found no retraction notice, no PubPeer or Expression of Concern notice, no registration identifier, and no supplement. The precheck flagged no prior scrutiny. The PDF text layer was used for all values, and the page images of Tables 2 to 5 were inspected against it.

## Audited Claims & Verbatim Quotes

Section 3.1 states that six rhythm measures differ across the four groups, for example "The mean results of consonant interval variability (ΔC) were significantly different, F (3, 16) = 6.133, p = .006". The same section reports F(3, 16) values of 15.055, 1.686, 5.162, 4.435 and 5.815 for the other measures. Section 2.3.2 reports a paired t-test between the two teachers: "t (29) = 1.682, p = .103)". These seven printed statistics are the claims checked deterministically.

Section 3.2 and the Abstract make the headline reliability claim. The Abstract states that "The correlation coefficient between the autoscores and the scores made by experienced teachers reached 0.866." Section 3.2.1 gives Equation (6), with coefficients β1 = -38.679, β2 = -21.036, β3 = -9.216, β3 = 0.013, β4 = -3.556 and β0 = 5.529. Section 3.2.2 gives eight autoscores (3.941, 2.672, 3.515, 2.789, 3.379, 3.167, 0.771, 3.341) and eight human scores (4, 3, 3, 3, 3, 3, 2, 3). These headline claims were compared with the printed equation and the printed pairs.

## Deterministic Forensic Verification

Seven nhst checks were run with the repository nhst kernel. Each printed F or t statistic, with its printed degrees of freedom, was converted to an exact p-value and compared with the printed p at the printed precision. Rows run: 7. Rows sealed: 7. Rows released: 0. Every check returned REPRODUCED_CLEAN.

Printed values are the F and t statistics, the degrees of freedom and the p-values as they appear in the text. Derived values are the exact p-values from the F distribution with 3 and 16 degrees of freedom, and from the t distribution with 29 degrees of freedom (two-tailed). The results are: delta C, F = 6.133, printed p .006, derived .00560; delta V, F = 15.055, printed p .000, derived .00006; VarcoDeltaC, F = 1.686, printed p .210, derived .21000; VarcoDeltaV, F = 5.162, printed p .011, derived .01098; nPVI, F = 4.435, printed p .019, derived .01889; rPVI, F = 5.815, printed p .007, derived .00694; and the teacher t-test, t = 1.682, printed p .103, derived .10331. The degrees of freedom (3, 16) match four groups of five speakers, and 29 matches 30 paired scores.

Two headline items were recomputed as descriptive reconciliations and are not counted. First, the printed Pearson r of .866 with eight pairs implies t(6) of about 4.24 and a two-tailed p of .0054, which matches the printed p of .005. Second, the printed r does not reproduce from the eight printed autoscore and human score pairs. The recomputed Pearson r is .877 (p = .004). Spearman rho is .764 and Kendall tau is .681. None of the three equals the printed .866. The difference of .011 is far outside the rounding of the printed scores, which are given to three decimals.

Discrepancies seen but not counted, as the audit rules require, are listed here:

1. Equation (6) does not reproduce the printed autoscores. With the printed coefficients, the eight test rows give values from -365.9 to -565.8, not the printed 0.771 to 3.941. The row 1 value is 5.529 - 38.679 x 0.045012 - 21.036 x 0.029763 - 9.216 x 40.09857 + 0.013 x 48.52905 - 3.556 x 0.03186 = -365.9, computed. The coefficient list also labels two coefficients β3, and the second should presumably be β4. No kernel mode recomputes regression predictions from printed coefficients, so this is recorded and not counted.
2. As one computed substitution only, replacing the VarcoDeltaV coefficient -9.216 with -0.009216 gives 3.310 for row 1 and 1.879 for row 2, against printed 3.941 and 2.672. The substitution does not reproduce the printed values, and it is not an inference about the authors' model.
3. Table 5 lists six level-A rows (samples 2, 3, 4, 5, 6 and 8), one level-B row, and one native row, with no level-C row. Table 2 and Section 2.3.2 state five speakers per group, and Section 2.3.2 states that the 15 non-native samples were drawn across three groups. Six level-A test rows cannot come from a five-speaker group, so the composition of the test set conflicts with the stated design.
4. The Abstract and Section 3.2.2 give r = .866 for autoscores against teacher scores. The paper also says Pearson correlation was used. The printed pairs do not reproduce this value under Pearson, Spearman or Kendall.
5. The inter-rater correlation of .693 is given without a p-value and without per-learner scores, so it could not be tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the seven checked statistics is a fixed distribution function. An F statistic with its numerator and denominator degrees of freedom gives a right-tail p-value, and a t statistic with its degrees of freedom gives a two-tailed p-value. The diagram shows this path.

The repository kernel flags a p-value only when the exact p differs from the printed p by more than the half-unit of the printed precision. At three decimals that bound is 0.0005. The closest case is delta C: the printed .006 and the exact .00560 differ by .00040, which is inside the bound but near it. The next closest are the t-test (.10331 against .103, a gap of .00031) and nPVI (.01889 against .019, a gap of .00011). All seven gaps are inside the bound.

The degrees of freedom are sensitive to the design. Four groups with five speakers each (20 speakers) give 3 between-groups and 16 within-groups degrees of freedom, which match the printed F(3, 16). A different group count or size would change the printed df, and the printed df reproduce only with 20 speakers in four groups. This is a derived observation from the printed df, not a new analysis.

For the autoscoring equation, the only counterfactual computed is the single coefficient substitution described in item 2 of the verification section. It changes the first two predictions to 3.310 and 1.879 and does not match the printed autoscores. No sensitivity on the regression itself is claimed beyond that.

## Falsification Checks & Alternative Explanations

Each of the seven sealed checks carries the methods sentence "After the data were collected, one-way ANOVA was conducted by using SPSS 17.0 to find out the valid measurements" for the F tests, and "Pearson correlation and T-test were conducted" for the teacher t-test. The methods statements name the tests, so the p-values are compared with the named tests.

The first alternative explanation for the ANOVA p-values is a corrected or Welch degrees of freedom. The printed df are integer values (3 and 16) that match the design, and the paper names one-way ANOVA, so no correction is implied. The second alternative is a one-tailed t-test. The printed p of .103 matches a two-tailed test, and the paper describes a standard paired test, so a one-tailed reading is not supported.

The autoscoring discrepancies have three alternative explanations that were considered. The first is that the printed coefficients were typeset with the wrong scale or the wrong labels. This is consistent with the duplicated β3 label and the magnitude of the VarcoDeltaV coefficient, but the single scaling test in item 2 did not reproduce the printed values. The second is a different sample for the correlation than the eight pairs printed in Table 5. The paper states eight testing samples, and no other pairing is printed. The third is a different correlation statistic. Spearman and Kendall were tested and do not reproduce .866. Because the paper's own equation and pairs do not reproduce its headline values, these items are reported and not counted, and this audit does not establish which explanation applies.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only seven printed inferential statistics: six one-way ANOVA F tests and one paired t-test. It does not verify the Equation (6) autoscoring model, the r = .866 reliability claim, the group means in Tables 2 to 4, or the claim that the measures are valid beyond the p-values. The within-group standard deviations needed to recompute the ANOVAs are not printed, so the F statistics could only be checked against their own p-values.

The verdict is therefore narrower than the paper's headline. The headline autoscoring result does not reproduce from the printed equation or the printed pairs, and the Table 5 test composition conflicts with the stated design. Those items are recorded in the verification section and in the examination inventory with status inconclusive. Readers should not take this verdict as confirmation of the autoscoring model or of the reported autoscore reliability; those results were not reproduced from the printed equation and score pairs.

No supplement was listed or examined. No figure was used for any value. The article's Appendix A reading sentences were not used for any recomputation.

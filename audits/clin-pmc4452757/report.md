# Audit Report: Effects of Hormone Therapy on Cognition and Mood in Recently Postmenopausal Women: Findings from the Randomized, Controlled KEEPS-Cognitive and Affective Study.

- Work ID: `clin-pmc4452757`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1001833`
- PMCID: `PMC4452757`
- Journal: PLoS Medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC4452757, cached for this audit. The precheck counted three tables, two figures, eight supplement files, two trial registration identifiers (NCT00154180 and NCT00623311), and one academic editor. The editorial metadata record a received date of 2014-05-04, an accepted date of 2015-04-22, and a published date of 2015-06-02, which the tool computes as a turnaround of 353 days. No data deposit URL was found. The supplement files were listed but not retrieved, so no supplement content is part of this audit.

The study is a randomized trial of two hormone therapy arms, o-CEE and t-E2, against placebo, with cognitive and mood outcomes analysed by linear mixed-effects models across visits at baseline, 18, 36, and 48 months. The audited material is Table 3, which reports beta estimates and confidence intervals for the cognitive factor scores, the 3MS score, and the POMS mood subscales.

## Audited Claims & Verbatim Quotes

The body text reports the depression-dejection estimate as: "The model estimate for the depression subscale was -5.36 × 10 -2 (95% CI, -8.27 × 10 -2 to -2.44 × 10 -2; ES = 0.49, p < 0.001)". The same numbers appear in the Table 3 row for the depression-dejection subscale, whose column header reads "99% CI". The table row reads "Depression-dejection d -5.36 × 10 -2 1.49 × 10 -2 <0.001 -8.27 × 10 -2 -2.44 × 10 -2". The table footnote states that "Models were estimated using restricted maximum likelihood and robust standard errors" and defines SE as standard error. The footnote does not state a confidence level.

The methods state the model class: "MHT effects were analyzed using linear mixed-effects (LME) models, which make full use of all available data from each participant". The second audited row is the tension-anxiety subscale, which reads "Tension-anxiety c -3.01 × 10 -2 1.06 × 10 -2 0.004 -5.09 × 10 -2 -9.34 × 10 -3". Each quote was extracted with the desk quote command, and the locators in proof.json point to the Table 3 and methods elements of the cached XML.

## Deterministic Forensic Verification

Two regression_consistency checks were counted. Each uses the printed beta and standard error, the printed interval bounds, and a critical value at 100000 degrees of freedom, which approximates the normal quantile. The verifier compares the interval it computes from beta and standard error with the printed bounds and flags a mismatch when the deviation exceeds the tolerance. The tolerance of 0.0004 was set from a rounding grid, described below, rather than the verifier default of 0.03, which is too coarse for effect sizes on the order of 0.01. Both checks use the 95% level, which is the level the body text attaches to these intervals.

Check chk-2 tests the depression-dejection row. The printed values are beta -0.0536, standard error 0.0149, and bounds -0.0827 and -0.0244. The expected 95% bounds are -0.082804 and -0.024396, derived from beta plus or minus 1.96 times the standard error. The deviations are 0.000104 and 0.000004, both derived. The check reproduces.

Check chk-3 tests the tension-anxiety row. The printed values are beta -0.0301, standard error 0.0106, and bounds -0.0509 and -0.00934. The expected bounds are -0.050876 and -0.009324, derived. The deviations are 0.000024 and 0.000016, both derived. The check reproduces.

The rounding bound was computed on a grid of half-unit perturbations of the printed beta, standard error, and both bounds at the printed precision. The largest deviation at 95% over that grid was 0.000302, derived, and the tolerance of 0.0004 was chosen above that maximum. The verbal learning row was also checked by hand at 95%, with expected bounds of -0.009934 and 0.004334 against printed bounds of -9.94e-3 and 4.34e-3, derived deviations of 0.000006 on each side. That row was not counted.

A labelling discrepancy was observed and not counted. The Table 3 column header reads "99% CI", while the body text labels the same depression-dejection bounds as 95%. The printed half-width divided by the printed standard error gives a multiplier of 1.956 for the depression-dejection row and 1.960 for the tension-anxiety row, both derived, which correspond to two-sided 95% intervals. At 99% the expected depression-dejection bounds would be -0.091981 and -0.015219 (derived), which do not match the printed bounds. The printed numbers are therefore consistent with 95% intervals, and the header label is inconsistent with the body text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed beta and standard error to the expected interval, and then to the comparison with the printed bounds. For both counted rows, the printed bounds are reproduced at the 95% level within the rounding tolerance, so no counterfactual value is required. The verdict is not sensitive to the tolerance choice: the largest counted deviation is 0.000104, well below both the grid bound and the verifier default.

For the header label, the counterfactual question is which value would have to change for a 99% interval to be consistent. The printed standard error would need to be about 0.01132 (derived as the printed half-width of 0.02915 divided by 2.576), which lies outside its rounding interval of 0.01485 to 0.01495. Smaller degrees of freedom would widen the expected interval further. The label and the bounds are therefore not reconciled by rounding, and the most direct reading is that the header label differs from the level actually computed.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods quote for the model class, "MHT effects were analyzed using linear mixed-effects (LME) models", and the table footnote was read; it describes restricted maximum likelihood with robust standard errors and does not state a confidence level. Robust standard errors change the printed SE values, but the checks use the printed SE, so this does not alter the algebra. The printed bounds are symmetric about the printed beta to the printed precision, which is the pattern a Wald-type interval produces, so a profile-likelihood or bootstrap interval is not indicated.

For the uncounted header label, the alternatives are a typographical error in the header, or an intended 99% level (for example to allow for multiple outcomes) with 95% bounds printed in error. The body text supports the 95% reading. Because a labelling error is a benign explanation that the audit cannot exclude, the mismatch is reported as a discrepancy and not as a finding.

## Limitations & Scope of Verdict

The verdict covers two regression checks on Table 3 and one uncounted hand check on the verbal learning row. It does not cover the model specification, the randomization procedure, the attrition in Table 2, the demographic table in Table 1, the eight supplement files, or the trial registration records. The supplements were listed but not retrieved. No values were read off figure images. Every number in this report is printed in the cached XML, derived by arithmetic on printed values, or a rounding bound computed on the grid described above.

The REPRODUCED_CLEAN verdict means that the checked Table 3 rows are internally consistent at the 95% level. The Table 3 header label of 99% does not match the printed bounds or the body text; this is reported for reader assessment and is not counted. The verdict is not a statement about the trial's conclusions or the direction or size of the treatment effects.

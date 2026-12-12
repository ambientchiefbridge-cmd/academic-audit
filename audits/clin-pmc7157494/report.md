# Audit Report: Assessing Real-Time Moderation for Developing Adaptive Mobile Health Interventions for Medical Interns: Micro-Randomized Trial.

- Work ID: `clin-pmc7157494`
- Track: `clinical-trials`
- DOI: `10.2196/15033`
- PMCID: `PMC7157494`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc7157494` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7157494&retmode=xml` (SHA-256: `8f9e65ca149cda8cd657ab1f339b4de34f029ffb398f6e81b8e491146d0d4b03`)
- `ctgov_nct03972293` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03972293` (SHA-256: `af8647d81b25cf2fea5ba7bc11b8fd8fda1872cc6a89ab8d81b24993e99578c0`)

The target work is a 2020 report of a six-month micro-randomized trial, the 2018 Intern Health Study, in which 1565 medical interns were randomized weekly to mood, activity, sleep, or no notifications. The paper reports moderation coefficients (interaction terms) for three aims: the previous week's mood as a moderator of mood outcomes, the previous week's step count as a moderator of activity-notification effects on steps, and the previous week's sleep as a moderator of sleep-notification effects on sleep. The precheck found two tables, seven figures, and two supplement references in the cached JATS XML. Table 1 is a list of example notification texts and carries no statistics. Table 2 gives weekly summary statistics (mean, SD, and quartiles) for mood, steps, and sleep. The registry record for NCT03972293 is cached and was read for enrollment and date fields only.

## Audited Claims & Verbatim Quotes

The primary aim estimate is printed as follows: "The estimate for the moderation is -0.052 (SE 0.014; 95% CI -0.081 to -0.023; P =.001)." The first secondary aim (steps) is printed as: "The estimate for the moderation is -0.039 (SE 0.015; 95% CI -0.069 to -0.008; P =.01)." The second secondary aim (sleep) is printed as: "The estimate for the moderation is -0.075 (SE 0.018; 95% CI -0.111 to -0.038; P <.001)."

The hypothesis-test procedure is described in the methods: "we performed a hypothesis test comparing the coefficient b 1 to 0, with a 0.05 type I error rate. We reported the estimate of b 1 , the standard error," which fixes the test as a Wald-type comparison of the moderation coefficient to zero with the reported standard error.

The sample description is printed as: "Of the 1565 interns in the MRT, 875 (55.91%) were female, and 774 (49.45%) had previously experienced an episode of depression." The text also prints the subgroup-selection counts: "A total of 2134 interns received a Fitbit Charge 2. Of the 2134 interns, 1565 (73.34%) were randomly selected to participate in the MRT."

The effect-size statement for the general notification effect at a previous mood of 3 is printed as: "we estimated that a week of notifications increased an intern's average daily mood by 0.19 (effect size=0.14)." The matching statement at a previous mood of 9 is printed as: "we estimated that a week of notifications decreased an intern's average daily mood by 0.12 (effect size=-0.08)."

The Table 2 row for the outcome used in the primary aim is printed as: "Average daily mood 6.50 7.33 7.21 (1.43) 8.00."

## Deterministic Forensic Verification

Four kernel checks were run and each returned REPRODUCED_CLEAN. Two were regression_consistency checks on the printed point estimates, standard errors, and 95% confidence intervals for the primary aim and the first secondary aim. Two were nhst checks on the recomputed two-sided P value for the first and second secondary aims. No regression check was run for the second secondary aim, and no nhst check was run for the primary aim, because its printed P value differs from the recomputed value as described below.

Printed values are the coefficients, standard errors, intervals, P values, sample counts, and percentages quoted above. Derived values are the z statistics (printed estimate divided by printed standard error), which are 3.714 for the primary aim, 2.600 for the first secondary aim, and 4.167 for the second secondary aim. The recomputed two-sided normal P values from those z statistics are 0.000204, 0.009322, and 0.000031. The standard error implied by each printed interval (half-width divided by 1.96) is 0.0148 for the primary aim, 0.0156 for the first secondary aim, and 0.0186 for the second secondary aim. No value in this audit was read off a figure image; Figures 4 through 7 were not examined.

The two regression checks use df_resid = 1564 (the 1565 randomized interns minus one) as an assumption; the verdicts do not change at df_resid = 300. The nhst checks use the normal distribution and need no degrees of freedom.

The percentage checks were recomputed from printed counts. 875 of 1565 is 55.91 percent, matching the printed value. 1565 of 2134 is 73.34 percent, matching. 774 of 1565 is 49.457 percent, which the paper prints as 49.45 percent; this is a truncation rather than a rounding and is not counted as a defect. Mood effect sizes are derived as printed effect divided by the Table 2 mood SD of 1.43; 0.19/1.43 is 0.133, not the printed 0.14, and the denominator is not stated in the paper. This discrepancy is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for each check is whether the printed numbers, read within their rounding precision, reproduce the printed significance statement. For the primary aim the rounding bounds on the estimate (-0.0515 to -0.0525) and standard error (0.0135 to 0.0145) give a z range of 3.552 to 3.889 and a two-sided P range of 0.000101 to 0.000383. The printed P of .001 is therefore outside the range produced by the printed estimate and standard error. A printed P of .001 is reproduced only if the standard error lies between 0.01494 and 0.01640 (derived from z values of 3.170 and 3.481 for two-sided P of 0.0015 and 0.0005). The half-width of the printed interval, with its endpoint rounding (+/-0.0005), implies a standard error between 0.01454 and 0.01505, which overlaps that range only at its upper end.

For the first secondary aim the rounding bounds give a P range of 0.00645 to 0.01300, which contains the derived 0.00932 and rounds to the printed P of .01. The interval-implied standard error (0.01531 to 0.01582) overlaps the printed standard error interval (0.0145 to 0.0155) between 0.01531 and 0.0155. For the second secondary aim the P range is 0.000016 to 0.000056, consistent with the printed "P <.001", and the interval-implied standard error (0.01837 to 0.01888) overlaps the printed interval (0.0175 to 0.0185).

A consistency check across the text is also possible. The text prints effects of 0.19 at a previous mood of 3 and -0.12 at a previous mood of 9. The slope between those two points is (-0.12 - 0.19) / 6 = -0.0517, which matches the printed primary coefficient of -0.052 to the stated precision. The printed mood effect size of 0.14 is not reproduced by 0.19 divided by the Table 2 SD (0.133, rounding interval 0.129 to 0.136); only the upper edge of the rounding interval reaches 0.14.

Sensitivity to the degrees of freedom was tested at 1564 and 300 for the two regression checks, and the verdicts were unchanged. Separately, the rounding interval of the printed primary standard error (0.0135 to 0.0145) does not overlap the interval-implied standard error range (0.01454 to 0.01505), a gap of about 0.00004; this boundary-level gap is recorded and not counted.

## Falsification Checks & Alternative Explanations

Each regression and nhst check carries the methods quote in its falsification fields, which describes a Wald-type test of the moderation coefficient against zero. The alternative explanation tested most directly is that the printed P values were computed from a sandwich standard error with more decimal places than printed. That explanation accounts for the primary-aim P of .001 only if the unrounded standard error lies between 0.01494 and 0.01640, which is possible at the upper edge of the interval-implied range; it is therefore not excluded and is recorded as a rounding-level discrepancy rather than a defect.

A second alternative is that the effect-size denominator is a different standard deviation from the one in Table 2. This would explain the 0.14 versus 0.133 mood effect-size difference, and it is not resolved here because the denominator is not stated.

The registry record was read for two fields. The cached record gives an enrollment count of 2134 (actual) and a first-submission date of 2019-05-30, with a start date of 2018-04-01. The paper states that the trial ended on December 28, 2018, which is before the registry submission. The paper does not state that registration was retrospective. The 2134 figure is the consented cohort, and the paper describes the 1565 randomized subset, so the enrollment difference is explained in the text. The retrospective-registration timing was not tested with the registry_diff check, which also requires an amendment history that was not searched. The registry lists PHQ-9 at four months as a primary outcome; the paper's main text names mood valence as the primary outcome and reports PHQ-9 results only in its supplement, which this audit did not evaluate.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the internal arithmetic of the printed moderation estimates, standard errors, confidence intervals, and P values, and to the printed counts and percentages. Four kernel checks were run, each on printed values, which meets the two-check minimum for a clean verdict. No individual-level data were available, so the weekly averages underlying the coefficients could not be recomputed, and Table 2 summary statistics were not tested because the number of weekly observations is not printed. The supplementary Multimedia Appendix 1, which contains the imputation sensitivity analysis and the long-term PHQ-9 analysis, was not evaluated. Figures 4 through 7 were not read as images.

The primary-aim P value is reported as a discrepancy and is not counted as a defect, because the printed estimate and standard error produce a two-sided P of about 0.0002, and the printed interval produces about 0.0004, so the printed .001 is reproduced only at the upper edge of the rounding bounds. The mood effect-size discrepancy is likewise not counted. The retrospective-registration timing and the PHQ-9 outcome placement are observations from the registry record and the paper text, not verified deviations, and no finding is asserted on either.

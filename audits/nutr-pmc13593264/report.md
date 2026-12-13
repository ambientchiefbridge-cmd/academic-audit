# Audit Report: Preoperative Frailty Predicts Mechanical Complications After Adult Spinal Deformity Surgery: A Retrospective Study

- Work ID: `nutr-pmc13593264`
- Track: `nutrition-epi` (from the scaffold)
- DOI: `10.1227/neuprac.0000000000000299`
- PMCID: `PMC13593264`
- Journal: Neurosurgery Practice

## Target Work & Canonical Source Anchors

The target is a retrospective cohort of 185 patients who underwent long-segment adult spinal deformity surgery. Patients were classified by the five-item modified Frailty Index (mFI-5): 55 frail (mFI-5 of 3 or more) and 130 nonfrail. The paper compares mechanical and medical complications between the two groups and reports univariate and multivariable logistic regression. The canonical source anchor is the JATS XML full text, `pmc_pmc13593264`, stored in the desk cache. The bundle's source snapshot records its hash.

The precheck summary reported seven tables, no figures, and no supplements, with no flagged NHST, fabrication, or fragment items. The methods state that categorical variables were compared with the Fisher exact test and that odds ratios were reported with 95% confidence intervals. The bivariate Fisher comparisons in Tables 1 and 2 and the age-stratified comparisons in Table 7 can be recomputed from printed counts. The multivariable models in Tables 4 and 6 cannot be recomputed because patient-level data are not provided.

## Audited Claims & Verbatim Quotes

Four checks are counted. Each quote below comes from `desk.py quote` and is the source locator of its check.

1. Results, age 65 and older, pseudarthrosis: "frailty and pseudarthrosis was particularly evident among patients aged 65 years or older (OR, 3.60; 95% CI, 1.41-9.16; P = .009)". This supplies the printed P of .009 for the 16 of 35 versus 11 of 58 comparison.
2. Results, age 65 and older, hardware failure: "frail patients had significantly higher odds of hardware failure compared with nonfrail patients (OR, 2.86; 95% CI, 1.20-6.86; P = .027)". This supplies the printed P of .027 for the 19 of 35 versus 17 of 58 comparison.
3. Table 1, comorbidities: "Diabetes mellitus, n (%) 39 (21.1) 15 (11.5) 24 (43.6) <.001". This supplies the printed counts and the printed P below .001 for diabetes.
4. Table 1, comorbidities: "COPD, n (%) 22 (11.9) 5 (3.8) 17 (30.9) <.001". This supplies the printed counts and the printed P below .001 for COPD.

The methods statement used as the falsification field reads: "Categorical variables are presented as number (percentage) and were compared using the Fisher exact test."

## Deterministic Forensic Verification

Each counted check is a two-sided Fisher exact test on a 2x2 table built from printed counts, computed with SciPy 1.18.1, together with the printed percentages for each row. The contingency check reports a match when one of the verifier's p-value variants agrees with the printed P at the printed precision.

Printed values used: frail and nonfrail counts for patients aged 65 or older (19 of 35 and 17 of 58 for hardware failure; 16 of 35 and 11 of 58 for pseudarthrosis); frail and nonfrail counts for diabetes (24 of 55 and 15 of 130) and COPD (17 of 55 and 5 of 130). The reported P values are .027, .009, below .001, and below .001.

Derived values: Fisher two-sided p = 0.0273 (hardware, aged 65 or older) and 0.0091 (pseudarthrosis, aged 65 or older), both matching the printed P at three decimals. Fisher p for diabetes is 3.0e-6 and for COPD is 1.2e-6, both below .001. Derived percentages are 54.29, 29.31, 45.71, 18.97, 43.64, 11.54, 30.91 and 3.85, which round to the printed values 54.3, 29.3, 45.7, 19.0, 43.6, 11.5, 30.9 and 3.8.

Derived odds ratios from the same counts agree with the printed subgroup ORs: 2.864 with a Woolf interval of 1.20 to 6.86 for hardware failure in patients aged 65 or older, and 3.598 with an interval of 1.41 to 9.16 for pseudarthrosis in the same age group. These ORs are derived and were not used as check parameters.

No values were read from figure images. The mechanism diagram contains no numbers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is an exact Fisher recomputation followed by comparison at printed precision. The result depends on individual cell counts. For the pseudarthrosis comparison in patients aged 65 or older, changing the nonfrail event count from 11 to 12 (of 58, with the frail counts unchanged) gives Fisher p = 0.0187, which would print as .019 and would not match the printed .009. The printed P is therefore sensitive to a single cell, and the match is evidence that the printed counts are the ones analysed.

For the hardware comparison in the same age group, changing one nonfrail count from 17 to 18 gives Fisher p = 0.0310, which prints as .031 and would not match the printed .027. The sensitivity to a single count is the same order of magnitude in both comparisons.

Rounding bounds: each printed one-decimal percentage has a rounding interval of plus or minus 0.05 around the printed value. All eight derived percentages fall inside their intervals; for example 15 of 130 gives 11.538, inside the interval 11.45 to 11.55 that prints as 11.5. The printed P values are given to three decimals, so each has a rounding interval of plus or minus 0.0005. The Fisher values for the two age-stratified comparisons fall inside those intervals.

## Falsification Checks & Alternative Explanations

The printed P values for the overall complication comparisons do not match the Fisher exact test that the methods name. Table 2 prints P = .034 for any hardware failure, where the Fisher p is 0.0311. It prints P = .020 for rod fracture, where the Fisher p is 0.0172, P = .023 for pseudarthrosis, where the Fisher p is 0.0208, and P = .546 for screw pullout, where the Fisher p is 0.4272. The chi-square values with Yates continuity correction are 0.0345, 0.0199, 0.0226 and 0.5464, which match the printed values to the printed precision for three of the four (hardware sits on a rounding boundary). Each mismatch is within the same significance decision at alpha 0.05, so these items are recorded as discrepancies and not counted.

The paper is also internally inconsistent on the same comparisons. Table 3 prints P = .031 for hardware failure (matching Fisher) and .017 for rod fracture (Fisher 0.0172), and the univariate results text prints P = .021 for pseudarthrosis (Fisher 0.0208). Table 2 prints different values for the same comparisons, so the two tables do not use one p-value scheme. This is noted as a discrepancy, not counted.

A third alternative is that the printed P values are for a different test. The Yates explanation above accounts for three of four overall values, but the paper names the Fisher test, so it is not treated as a rule-out. Because the significance decisions are unchanged, none of these alternatives alters the verdict.

Printed-truncation or cap patterns were not found in the counted statistics. The multivariable ORs in Tables 4 and 6 and the Mann-Whitney comparisons of continuous variables were not recomputed because patient-level data are not available.

## Limitations & Scope of Verdict

The verdict covers four printed P values from 2x2 counts: two age-stratified comparisons and two diabetes and COPD comparisons from Table 1. It does not cover the multivariable logistic regression models, the continuous comparisons based on the Mann-Whitney test, the operative-time and blood-loss comparisons, or the age-stratified rows other than the two counted above. The Table 2 P values that differ from Fisher are recorded but not counted, so the verdict does not rest on them.

The verdict does not evaluate the frailty measure, the case selection, the follow-up procedures, or the causal interpretation. It states only that four counted P values agree with their printed 2x2 counts under the Fisher exact test at printed precision, and that the remaining printed differences do not change significance decisions.

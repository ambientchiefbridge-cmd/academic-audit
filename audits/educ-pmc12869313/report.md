# Audit Report: The job stress and subjective well-being among Chinese primary and secondary school teachers: the role of marital quality and social support

- Work ID: `educ-pmc12869313`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1625960`
- PMCID: `PMC12869313`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12869313` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12869313&retmode=xml` (SHA-256: `e9d22e11d2410cfa2ab9ff79864c25cea90a22946509506b8893bdc361aba89d`)

The target is a cross-sectional questionnaire study of 189 married primary and secondary school teachers in Shandong and Xinjiang, China. The sample came from 251 valid responses, and 62 unmarried teachers were excluded. The authors tested whether marital quality and social support mediate the link between job stress and subjective well-being. They used hierarchical regression in SPSS 26 and a saturated structural equation model in Mplus 8.3, with 5,000 bootstrap samples for the indirect effects. The cached source is the full-text JATS XML listed above. It contains four tables and two figures. The supplement and the figure images were not retrieved, and no item-level or raw data are in the cache, so no model was refitted. Every check below uses only the printed numbers.

## Audited Claims & Verbatim Quotes

1. Table 1, gender rows: "Gender Male 107 56.6 1.433 (0.497) Female 82 43.4"
2. Table 1, age rows: "Age 18-25 6 3.2 3.508 (0.976) 26-30 20 10.6 31-40 63 33.3 41-50 72 38.1 51-60 28 14.8"
3. Table 1, education rows: "Education levels High school or below 2 1.1 2.926 (0.455) Vocational college degree 20 10.6 Bachelor’s degree 158 83.6 Master’s degree 8 4.2 Doctoral degree 1 0.5".
4. Table 1, teaching level rows: "Teaching level Primary 122 64.6 1.355 (0.480) Secondary 67 35.4"
5. Methods, sample: "yielding a final analytic sample of 189 married teachers"
6. Results, mediation model 1: "indirect effect = −0.103, SE = 0.030, 95% CI [−0.169, −0.053]".
7. Figure 2 alt text: "weakly associated with subjective well-being (0.08)".

## Deterministic Forensic Verification

The audit ran 6 checks and sealed 6: 2 record a discrepancy and 4 reproduce.

Discrepancies, both in the Table 1 mean column:

- find-gender-mean: the printed mean is 1.433. With male coded 1 and female coded 2, 107 and 82 people give 271 / 189 = 1.43386, which rounds to 1.434. No whole-number total over 189 rounds to 1.433 (270 gives 1.4286), so the result does not depend on the coding.
- find-teaching-level-mean: the printed mean is 1.355. With primary coded 1 and secondary coded 2, 122 and 67 people give 256 / 189 = 1.354497, which rounds to 1.354. No whole-number total over 189 rounds to 1.355 (257 gives 1.3598).

The age mean (3.508), the education mean (2.926) and all four standard deviations reproduce from the counts by hand.

Checks that reproduce, all on Table 1 counts and percentages:

- pass-t1-gender: 107 and 82 with n = 189 give 56.61% and 43.39%, which round to the printed 56.6% and 43.4%. The counts sum to 189.
- pass-t1-age: 6, 20, 63, 72 and 28 sum to 189. The exact percentages are 3.17, 10.58, 33.33, 38.10 and 14.81, which round to the printed 3.2, 10.6, 33.3, 38.1 and 14.8.
- pass-t1-education: 2, 20, 158, 8 and 1 sum to 189. The exact percentages are 1.06, 10.58, 83.60, 4.23 and 0.53, which round to the printed 1.1, 10.6, 83.6, 4.2 and 0.5.
- pass-t1-teaching-level: 122 and 67 sum to 189. The exact percentages are 64.55 and 35.45, which round to the printed 64.6 and 35.4.

The following items were checked by hand and are not sealed, because the paper leaves the comparison ambiguous or does not print the inputs:

- Table 2 scoring ranges. The well-being range is printed as 34 to 116, and the Methods give a possible range of 18 to 124. The marital quality range is printed as 243 to 453, and the Methods give 110 to 550. Both printed ranges lie inside the possible ranges and would fit observed scores. The column is headed "Scoring range" and does not say which is meant, so no discrepancy is established.
- Figure 2 alt text. It gives the marital quality to well-being path as 0.08 and the social support to well-being path as 0.31, while the text gives 0.31 and 0.13. Table 3 (0.309 and 0.125) supports the text. The job stress to social support path derived from the Table 2 correlations is 0.075, which rounds to 0.08. The alt text therefore appears to attach the figure's values to the wrong paths. The figure image was not examined.
- Regression arithmetic. Table 3 is internally consistent. The F statistic for step 2 is 87.65 against a printed 87.524, which is within rounding. The change in R squared is 0.118, as printed.
- Mediation products. The products of the printed paths reproduce both printed indirect effects: -0.33 times 0.31 is -0.1023 (printed -0.103), and -0.33 times 0.25 times 0.13 is -0.0107 (printed -0.011).
- Correlation significance. The t statistics for each correlation match its printed star level (|t| of 4.83, 0.12, 3.20, 2.81, 8.57 and 12.86 for the six pairs with 187 degrees of freedom).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed path values. The indirect effect through marital quality alone is the product of job stress to marital quality (-0.33) and marital quality to well-being (0.31), giving -0.102. The sequential indirect effect runs job stress to marital quality (-0.33), then marital quality to social support (0.25), then social support to well-being (0.13), giving -0.011. The second route is small, and its interval is close to zero. The figure's alt text gives 0.08 for the marital quality to well-being path. That value would make the first indirect effect -0.026 (derived), which does not match the printed -0.103, so the text value is the consistent one.

## Falsification Checks & Alternative Explanations

- Rounding of the two means. Cutting off after three decimals would give 1.433 for gender but 1.354 for teaching level. Rounding twice would give 1.355 for teaching level but 1.434 for gender. No single convention gives both printed values.
- Rounding of the percentages. The nearest exact value to a rounding tie is 64.5503 for the primary row, which lies above the tie at 64.55, so it rounds to 64.6 under half-up or half-even rounding. The secondary row, 35.4497, lies below its tie at 35.45 and rounds to 35.4 under either convention.
- Alternative denominators. Every Table 1 block sums to 189, the stated analytic n, so no other denominator is needed.
- Alternative explanation for the scoring ranges. Table 2 may list observed ranges for these two scales. For job stress and social support the printed ranges equal the possible ranges, which could also be observed values. The paper does not say, so the rows stay unsealed.
- Alternative explanation for the figure values. The alt text may have mislabelled the paths. The derived job stress to social support path (0.075) and the printed indirect effects both support this reading.
- Alternative explanation for the Discussion wording. "Social support did not mediate" refers to the single-mediator model (not significant). The sequential model (significant) is the one the Conclusion relies on.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on two Table 1 means that are off by one unit in the third decimal. They describe the sample and do not enter the regression or mediation results. The verdict does not extend to the regression coefficients, the mediation estimates or the correlations, because the raw data are not available and the models cannot be refitted. The design is cross-sectional, so the mediation paths are associations and not causal effects. The sample is a convenience sample from two regions. All constructs were entered as observed variables, and the structural model is saturated, so no model fit indices are reported. The supplement and the figure images were not read. The meaning of the two Table 2 ranges is not stated in the paper.

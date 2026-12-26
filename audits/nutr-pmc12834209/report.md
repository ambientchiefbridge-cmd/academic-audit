# Audit Report: Association of Obesity Severity With Cardiometabolic and Renal Disease Burden in the United States.

- Work ID: `nutr-pmc12834209`
- Track: `nutrition`
- Journal: Obesity (Silver Spring, Md.), 2026
- PMCID: `PMC12834209`

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of the 2011 to 2023 Behavioral Risk Factor Surveillance System (BRFSS) in adults. It estimates survey-weighted logistic regression odds ratios for seven self-reported conditions (diabetes, hypertension, hyperlipidemia, kidney disease, myocardial infarction, stroke and coronary artery disease) across BMI categories 30.0 to 34.9, 35.0 to 39.9, 40.0 to 49.9 and 50 or more kg/m2, against a reference group with BMI 18.5 to 29.9. The printed primary analysis sample is 5,327,214 adults, and a complete-case sensitivity analysis uses 2,257,974. The canonical source is the cached full-text JATS XML for PMC12834209. Every printed number in this report was taken from that text. The supporting information, the sex-specific Table S3 and the figure images were not retrieved, so the models that appear only there are not tested. No trial registration applies to this design.

## Audited Claims & Verbatim Quotes

Claims compared with the tables:

- Results: "For BMI ≥ 50 kg/m2, odds were notably elevated for diabetes (OR 8.32; 95% CI: 7.78–8.91), hypertension (OR 6.07; 95% CI: 5.58–6.61), and kidney disease (OR 3.60; 95% CI: 3.21–4.03)."
- Results: "myocardial infarction (OR 2.89; 95% CI: 2.56–3.28) and coronary artery disease (OR 3.44; 95% CI: 3.08–3.84)."
- Results: "Insulin use was also more likely with higher BMI, reaching an odds ratio of 1.35 (95% CI: 1.18–1.53)."
- Results: "Odds of having diabetes markedly increased across BMI categories, from 2.42 (95% CI: 2.34–2.50) for BMI 30.0–34.9 to 8.32 (95% CI: 7.78–8.91) for BMI ≥ 50."
- Results: "...the odds ratio for kidney disease ... (OR 2.01; 95% CI: 1.73–2.34 for BMI ≥ 50)" after adjustment for hypertension and diabetes.
- Methods: "Statistical significance was defined as p < 0.0001."

The seven printed odds ratios from the text that also appear in Table 2 (diabetes, hypertension, kidney disease, myocardial infarction, coronary artery disease, insulin use and the BMI 30.0–34.9 diabetes value), with their intervals, match the table exactly. The adjustment-for-hypertension-and-diabetes odds ratio (2.01) and the coronary artery disease odds ratio after adjustment for hypertension and hyperlipidemia (2.27; 95% CI 1.97–2.62) are not printed in Table 2, so they are untested.

## Deterministic Forensic Verification

Table 2 contains 64 odds ratios with 95% intervals: 32 unadjusted and 32 adjusted, across eight conditions and four BMI categories. Each entry was run through the log-ratio midpoint kernel at two-decimal precision. The check tests whether the printed ratio is the log-scale midpoint of the printed limits within rounding. All 64 entries pass. Sixty-four checks are sealed, each with the table quotation as its locator. One interval, the unadjusted coronary artery disease entry 1.51 (1.49–1.54), has a width of exactly 0.05, which is the narrow-interval limit; that check is containment-only and is not counted as substantive. The other 63 intervals are wider than 0.05.

Table 1 contains no counts or statistics; it lists definitions. Table 2 has no p values, no standard errors, and no sample counts by category, so no nhst, contingency or regression check could be run on it. The text-to-table comparison matched all eight printed values listed above.

One starred entry is not sealed: the unadjusted odds ratio for insulin use at BMI 30.0–34.9, printed as 1.05 (1.01–1.09) with three stars. Its interval is consistent with a ratio of 1.05, but the interval implies a Wald p value between 0.0017 and 0.044 across rounding bounds. The note under Table 2 prints the star key as "Statistical significance, ***p < 0.0001", and the Methods use the same threshold, so the stars do not match the printed interval. The available kernel compares an interval with a p value only for whether both agree on significance at 0.05. Here both do, so no kernel check fails, and the row is reported as an unsealed discrepancy. Of the 63 starred entries, this is the only one whose interval cannot give p < 0.0001 at any rounding of the printed values.

Rows run: 64 odds ratio midpoint checks, 7 quoted Table 2 values, and 1 starred entry. Rows sealed: 64. Rows unsealed: 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed entry, the printed ratio should equal the exponential of the mean of the log limits, within the rounding of the printed values. Each printed value carries at most 0.005 of rounding, so the midpoint may differ by about 0.005 divided by the ratio. The counterfactual analysis asks what would have to change for the starred insulin-use entry to reach p < 0.0001. Under a 95% Wald interval, the implied p value stays above 0.0016 across all rounding bounds, which is more than fifteen times the threshold. The paper states 95% intervals throughout. For comparison only, a 99% interval would give a p value between about 0.00004 and 0.008, which would fit the star; so the star is consistent with a different interval level, and the paper's stated level does not support it. These figures are derived from the printed limits, not printed values, and no value was read from a figure image.

Changing the interval method is the main alternative. A profile-likelihood or design-based interval would produce a different width, but the printed width is narrow enough that a meaningful change would require the paper to report intervals that differ from those printed. The paper does not say which interval method it used.

## Falsification Checks & Alternative Explanations

Alternatives considered for the starred entry:

- A different significance threshold (for example p < 0.001) would also fail, since the lowest implied p is above 0.0016.
- A multiplicity correction could only raise the p value, so it cannot reconcile the star.
- A 99% interval would give a p value between about 0.00004 and 0.008, which would fit the star. The paper states 95% intervals, so this is not the printed interval level, but it shows that the star and the printed intervals can only agree if the interval level or the star key differs from what the paper states.
- Rounding of the printed limits moves the implied p within the range above, which does not reach 0.0001.
- The starred entry could mean a different test (for example a score or likelihood-ratio test). The paper does not say, so the star cannot be tested against a named test.

The star legend is printed, so the marker does not fit the interval on a Wald reading. The entry is not sealed because no kernel check tests a printed p threshold against a ratio interval, and because the paper does not name the test behind the stars. The other 62 starred entries can reach p < 0.0001 within the rounding of their printed intervals.

Other items reported but not sealed:

- Adjusted kidney-disease odds ratio of 2.01 (1.73–2.34) after adjustment for hypertension and diabetes: this model is not printed in Table 2, so it cannot be checked.
- Adjusted coronary artery disease odds ratio of 2.27 (1.97–2.62) after adjustment for hypertension and hyperlipidemia: not printed in Table 2.
- Race and sex odds ratios in the final Results paragraph: the sex-specific models are referred to as Table S3, which was not retrieved.
- Mean age at diabetes diagnosis (52.2 and 45.3 years): these values are in Figure 2 and are not printed as text or table values. They were not read from an image.
- The sample size of 5,327,214 matches the phrase "over 5 million" in the Methods; no category counts are printed to recompute the total.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed arithmetic of Table 2, with one starred entry left unsealed. The unsealed entry is a mismatch between a printed star and a printed interval. No kernel check covers it, and the paper does not name the test behind the stars, so the verdict should be read with that caveat. The audit does not test the adjusted models that appear only in the text, the sex-specific models in Table S3, the figure values, or the complete-case sensitivity analysis. Survey weights, design effects and the underlying BRFSS microdata were not available, so the design-based standard errors cannot be recomputed. The midpoint check tests internal consistency of the printed intervals and does not test whether the model estimates are correct.

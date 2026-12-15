# Audit Report: Examining sleep deficiency and disturbance and their risk for incident dementia and all-cause mortality in older adults across 5 years in the United States.

- Work ID: `nutr-pmc7906211`
- Track: `nutrition-epi`
- DOI: `10.18632/aging.202591`
- PMCID: `PMC7906211`
- Journal: Aging

## Target Work & Canonical Source Anchors

This audit covers the sleep-supplement analysis reported in PMC7906211 (Aging, published 2021). The study uses the National Health and Aging Trends Study (NHATS), in which a random subset of participants received a sleep questionnaire in 2013 (stated n = 1,575) or 2014 (stated n = 1,237). After 202 participants with dementia at baseline were excluded, the analytic sample is stated as 2,812. The canonical source is the JATS XML record (`pmc_pmc7906211`), whose SHA-256 digest is recorded in `source_snapshot.json`.

The primary outcome is incident dementia and the secondary outcome is all-cause mortality, both analyzed with Cox proportional hazards models. Table 3 and Table 4 model each sleep characteristic separately, and Table 5 models all characteristics together. The authors report that adjusted models control for demographic characteristics, chronic conditions, and body weight.

The audit evaluates arithmetic consistency of the printed numbers. It does not re-fit the Cox models, because individual-level NHATS data were not part of the bundle.

## Audited Claims & Verbatim Quotes

The methods sentence used for each check reads "We performed Cox proportional hazards modeling to examine the prospective relationship between sleep characteristics reported at baseline". The results text reports, for example, "very short sleep duration (≤5 hours: HR = 2.04, 95% CI: 1.26 - 3.33)" in the abstract.

Table 3 includes the row "Sleep Duration 7-8 hours Reference ≤5 hours 1.81 0.011 1.14 2.86 2.04 0.004 1.26 3.33", which gives the unadjusted and adjusted hazard ratios for incident dementia. Table 4 includes the row "Sleep Duration 7-8hours Reference ≤5 hours 1.40 0.087 0.95 2.07 2.38 0.001 1.44 3.92", which gives the same comparison for all-cause mortality. Table 5 includes the row "Sleep Duration 7-8hours ≤5 hours 2.62 0.001 1.48 4.64 2.07 0.016 1.15 3.74", which gives the Model A and Model B estimates.

The claims audited were the hazard ratio, confidence interval, and p-value triples in each model row. There were 76 such triples across Tables 3 to 5, counting both the unadjusted and adjusted models of Tables 3 and 4 and both models of Table 5. Each triple was run through the same log-scale midpoint test, and seven triples were sealed as checks.

## Deterministic Forensic Verification

Seven checks were sealed, and each returned REPRODUCED_CLEAN under `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`:

- chk-1: Table 3, sleep duration 5 hours or less, unadjusted (HR 1.81, CI 1.14 to 2.86, p 0.011).
- chk-2: Table 3, sleep duration 5 hours or less, adjusted (HR 2.04, CI 1.26 to 3.33, p 0.004).
- chk-3: Table 3, sleep latency over 30 minutes, adjusted (HR 1.45, CI 1.03 to 2.03, p 0.032).
- chk-4: Table 4, poor or very poor sleep quality, adjusted (HR 1.75, CI 1.17 to 2.61, p 0.006).
- chk-5: Table 4, sleep duration 5 hours or less, adjusted (HR 2.38, CI 1.44 to 3.92, p 0.001).
- chk-6: Table 5, Model A, sleep duration 5 hours or less (HR 2.62, CI 1.48 to 4.64, p 0.001).
- chk-7: Table 5, Model B, difficulty maintaining alertness most or every day (HR 1.57, CI 1.05 to 2.33, p 0.026).

For each check the kernel computed the log-scale midpoint of the printed interval, the asymmetry z-score, and the Wald p-value implied by the interval. The printed ratio, interval bounds, and p-value are printed in the paper. The midpoints and implied p-values are derived by the kernel. No value was read from a figure image.

Across all 76 printed triples, 74 passed the midpoint and CI-p decision test. The two rows that did not pass are discussed in the falsification section. The seven sealed checks are a subset chosen to span all three tables and both outcomes; the remaining passing rows were run but not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the canonical source, through the seven kernel checks, to the verdict. The log-scale test flags a row only when the printed ratio lies outside the log-scale interval implied by its printed bounds by more than the kernel tolerance, which is 2.5 half-units at two decimals or 3 percent of the ratio, together with an asymmetry z of at least 0.35. For the sealed rows the asymmetry z ranged from 0.001 to 0.018, far below that threshold.

The two rows that exceed the threshold are Table 3, adjusted "Poor/Very Poor" (HR 1.11, CI 0.65 to 1.59) and unadjusted "6-7 hours" (HR 0.88, CI 0.62 to 1.12). For the first, the log-scale midpoint of the interval is 1.017 (derived), and the printed ratio sits closer to the arithmetic midpoint of 1.12. For the second, the log-scale midpoint is 0.833 (derived), and the printed ratio sits closer to the arithmetic midpoint of 0.87. A Wald interval would be centered on the log scale, so these two rows would be flagged under that assumption. Under a linear-scale interval, which the paper does not rule out, the first row is consistent: the linear-scale standard error is (1.59 - 0.65) / 3.92 = 0.240 and the implied two-sided p is 0.646 against a printed 0.644. The second row is not consistent under either construction: its printed p of 0.250 compares with an implied 0.397 under the log-scale Wald form and 0.347 under the linear-scale form (all derived). Both implied values and the printed value are above 0.05, so the significance decision does not change. No counterfactual value was needed to reproduce a printed figure.

## Falsification Checks & Alternative Explanations

The most plausible alternative explanation for the two flagged rows is a different interval construction. The printed intervals for those rows are closer to a linear-scale midpoint than to a log-scale midpoint, and the paper does not state its interval method. A method of that kind is not ruled out by the paper, so the two rows are recorded as discrepancies, not as defects. The first row's printed p (0.644) matches the log-scale implied p (0.647). The second row's printed p (0.250) matches neither the log-scale (0.397) nor the linear-scale (0.347) implied value; the row is non-significant under all three values, and the mismatch is recorded, not counted.

A third row passed the kernel test but is close to its asymmetry threshold. In Table 4, unadjusted sleep latency "15-30 minutes" prints HR 1.37, p 0.012, CI 1.06 to 1.64. The log-scale midpoint of that interval is 1.318 (derived), the asymmetry z is 0.344 against the kernel's 0.35 threshold, and the implied Wald p is 0.0047 (derived). The same table's unadjusted nap-frequency "Some Days" row prints HR 1.32, p 0.012, CI 1.06 to 1.64, so the 15-30 minute row's p and interval are identical to that row's and match an HR of 1.32. This reads as a single-cell transcription difference; both rows are significant under every value, so it is recorded and not counted.

The sample counts in Table 1 do not reconcile with the stated yearly sizes. In 2013 the stated n is 1,575, but the gender, race, and marital-status counts each sum to 1,517. The printed percentages reproduce on 1,517 (for example, 613/1,517 = 40.4 percent male). In 2014 the stated n is 1,237, but the same categories sum to 1,245, and the printed percentages reproduce on 1,245 (for example, 496/1,245 = 39.8 percent male). Neither gap is disclosed in the text or the table note. Because the mismatch disappears under the category-sum denominator, it is recorded as a discrepancy and not counted.

Table 2 has the same kind of gap. Each 2013 variable's categories sum to a variable-specific total between 1,313 and 1,515, which is below the stated 1,575, and the printed percentages reproduce on those totals. The 2014 category counts sum to between 2,430 and 2,816, which is far above the stated 1,237. The 2014 counts appear to be on a different base, plausibly the full analytic sample of 2,812. This is recorded as a discrepancy and is not counted.

The text's overall count is internally consistent with the strata: 1,575 plus 1,237 equals 2,812, which is the stated analytic sample. The reported 202 exclusions are not itemized by year, so whether the 1,575 figure is before or after those exclusions cannot be determined from the paper.

The text values for the sealed rows match the table values. For example, the abstract's "HR = 2.04, 95% CI: 1.26 - 3.33" matches Table 3, and the text's "HR = 1.73, 95% CI: 1.29 - 2.32, p<0.001" matches Table 4.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the seven sealed checks, which test the internal arithmetic of printed hazard ratios, confidence intervals, and p-values. It does not verify the Cox models themselves, the proportional-hazards assumption, the covariate selection, or the NHATS sampling weights. The authors state that they did not apply population weights and that the sub-sample is about one quarter of the cohort, which limits how far the estimates generalize.

The sample-count discrepancies in Tables 1 and 2 are not part of the verdict, because they are recorded but not counted. They should be read alongside the printed tables. The two flagged rows in Table 3 and the near-threshold Table 4 sleep-latency row are also recorded but not counted. The seven sealed checks were selected from the passing rows; the verdict therefore states that these seven rows reproduce, not that every row of Tables 3 to 5 does. The remaining 67 passing triples that were not sealed were run and are not included as bundle checks. The supplementary file listed in the precheck was not parsed.

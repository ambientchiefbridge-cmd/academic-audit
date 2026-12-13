# Audit Report: Residential Proximity to Oil and Gas Development and Birth Outcomes in California: A Retrospective Cohort Study of 2006-2015 Births.

- Work ID: `nutr-pmc7268907`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp5842`
- PMCID: `PMC7268907`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of California births from 2006 to 2015, linking residential geocoded birth records to oil and gas well records. The canonical source is the PMC JATS XML retrieved from the efetch endpoint recorded in `source_snapshot.json`, with SHA-256 `e0ec9866b8fff6b2e9f0720c61f91e6c42a6c60e6b498ce949db4247b72b6401`, retrieved 2026-12-13T06:20:04Z. The JATS metadata lists publication on 2020-06-03.

The text states a final study population of 2,918,089 births (N = 2,718,629 term births). The JATS source contains one table, Table 1, which reports neonate, maternal, and area-level characteristics by production-volume category. The precheck found two supplement files (Tables S1 to S13 are cited in the text), four figures, and no registry identifiers. Supplementary tables were not retrieved and were not audited. No figure image was read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

Five adjusted odds ratios from the rural and urban stratified results were audited for log-scale confidence-interval symmetry. The LBW and SGA ratios for moderate exposure come from the sentence "odds ratio for LBW was 1.11 [95% confidence interval (CI): 0.97, 1.27] (Table S4) and the OR for SGA was 1.07 (95% CI: 0.97, 1.19) (Table S6)". The high-exposure rural ratios come from "Exposure to high production volume was associated with an OR of 1.40 (95% CI: 1.14, 1.71) for LBW and an OR of 1.22 (95% CI: 1.02, 1.45) for SGA in rural areas". The third-trimester urban preterm-birth ratio comes from "high production volume was associated with decreased odds of PTB in urban areas ( OR = 0.82 ; 95% CI: 0.77, 0.88)".

The Table 1 percentage claims were audited for denominator consistency. The Table 1 row for the area-level income index reads "ICE Quartile 1-poverty 731,431 (25) 25 31 27 < 0.0001 Quartile 2 731,403 (25) 25 23 19 Quartile 3 730,283 (25) 25 19 23 Quartile 4-wealth 724,972 (25) 25 27 31 Missing b 217". The table header prints a total of 2,987,429 births. Footnote b states: "Distribution of missingness across categories of production volume rather than percent missing in each production volume category."

## Deterministic Forensic Verification

Five checks used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with decimals set to 2. Each returned no anomaly. The geometric midpoints implied by the printed bounds are 1.110, 1.074, 1.396, 1.216, and 0.823, against printed ratios of 1.11, 1.07, 1.40, 1.22, and 0.82. Each printed ratio lies within the half-step rounding tolerance of 0.005. The log-scale asymmetry statistics are 0.0012, 0.0784, 0.0262, 0.0353, and 0.1131, all below the kernel threshold of 0.35. These checks confirm arithmetic consistency of the printed ratios and intervals. They do not re-estimate any model. Verdict for each: REPRODUCED_CLEAN.

The reviewer also tested the four printed income-quartile percentages against the table header total of 2,987,429, with a denominator-rounding tolerance of 0.5 percentage points. Recomputed percentages are 24.484 (Quartile 1), 24.483 (Quartile 2), 24.445 (Quartile 3), and 24.267 (Quartile 4). All four are below 24.5, so none prints as 25 under the header total. The contingency kernel flags all four under that denominator. Under the text's stated population of 2,918,089, the same four counts give 25.065, 25.064, 25.026, and 24.844, each of which prints as 25. Because the text population and the quartile counts agree, the header total is an alternative denominator rather than a defect in the percentages, and this comparison is reported but not counted.

Additional derived values, computed by hand from the printed counts: the quartile counts sum to 2,918,089, and adding the 217 missing births gives 2,918,306. The header total minus that sum is 69,123. The text population minus the header total is 69,340, which is 2.32 percent of the header total. The other categorical blocks of Table 1 (sex, birth month, birth year, maternal education, age, race/ethnicity, Kotelchuck index, parity, air basin, and the exposure-group counts) each sum exactly to 2,987,429. The smoking and prepregnancy BMI blocks sum to 2,667,099, which matches footnote c. Text percentages for low birth weight (148,100), preterm birth (199,460), and SGA (337,943) round to the printed 5, 7, and 12 percent when the denominator is 2,918,089. Against 2,987,429, the SGA share is 11.31 percent, which would print as 11.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the two denominators through the income-quartile block. Under the header total, the four counts would print as 24 percent. The printed value of 25 is reproduced only by denominators in the interval from 2,868,357 to 2,959,069, computed from the four counts and the rounding interval of 24.5 to 25.5 percent. The text population of 2,918,089 lies inside that interval, and the header total of 2,987,429 lies outside it, by about 28,360 births. This is a sensitivity bound on the printed percentages, not an estimate of the true denominator.

For the ratio checks, the half-step tolerance at two decimals is 0.005. The differences between printed ratios and implied midpoints are 0.000, 0.004, 0.004, 0.004, and 0.003, all within tolerance. No value in this section is read off a figure. Printed values are the table cells and text sentences quoted above. Derived values are the sums, percentages, rounding intervals, and implied midpoints computed in the deterministic section.

For the birth-weight sentence in the text (2 g and 11 g lower), the printed means are integers 3,316, 3,318, and 3,327. Under half-gram rounding of each printed mean, the high-versus-moderate difference lies between minus 3 and minus 1 grams, and the high-versus-reference difference lies between minus 12 and minus 10 grams. The text values of 2 and 11 grams fall within those bounds.

## Falsification Checks & Alternative Explanations

The odds-ratio checks cite the methods sentence "Logistic regression models adjust for inactive well count", which establishes that the ratios come from adjusted logistic models. The checks confirm only the printed intervals, not the model specification or the adjustment set.

The income-quartile discrepancy has three candidate explanations that this audit could not exclude. First, the income-quartile block may be tabulated over the 2,918,089 births with complete covariates while the header total of 2,987,429 reflects an earlier extract. The text's sequential exclusion percentages (5, 3, 4, 4, 4, 4, 3, and 2 percent) are not additive, so they do not yield an exact count and this explanation could not be tested. Second, a transcription error could account for the mismatch, but it would have to affect all four quartile percentages in the same direction, and the printed pattern makes that less likely. Third, the footnote-b missingness wording does not apply to the quartile rows, because it describes only how missing values are distributed across categories. Footnote b therefore does not explain the mismatch.

A separate printed-value typesetting issue was seen but not counted. The "Did not smoke" cell prints as "257,7903". The footnote-c total of 2,667,099 minus the printed smoked (49,461) and missing (39,735) counts implies 2,577,903, which matches the printed 97 percent. This is a transcription artifact and is not a defect check.

## Limitations & Scope of Verdict

This audit covers the JATS full text and Table 1 only. It did not retrieve or audit supplementary Tables S1 through S13, which hold the stratified and trimester estimates. Individual-level data and the analysis code were not available. Every figure was described from its caption only.

The verdict REPRODUCED_CLEAN rests on the five odds-ratio checks. The income-quartile percentages match a different denominator from the one printed in the table header; this is reported as an uncounted discrepancy. It does not assess the exposure definitions, confounding control, causal interpretation, or any inference drawn in the discussion. The five odds-ratio checks are clean arithmetic checks and do not re-estimate any model.

# Audit Report: Control-Oriented and Escape-Oriented Coping: Links to Social Support and Mental Health in Early Adolescents.

- Work ID: `psyc-pmc12468446`
- Track: `psych-behavior`
- DOI: `10.3390/ejihpe15090172`
- PMCID: `PMC12468446`
- Journal: European journal of investigation in health, psychology and education

## Target Work & Canonical Source Anchors

The target paper reports a cross-sectional study of 274 early adolescents aged 10 to 14 in four schools in the Darjeeling Himalayas, India. Data were collected between 8 September and 31 October 2023. The paper tests a two-factor structure of the Kidcope coping inventory, reports regression models for emotional, behavioral, wellbeing, and resilience outcomes, and reports a structural equation model for the share of social support effects that runs through coping. The canonical source is the PMC JATS XML record `pmc_pmc12468446` (`jats_xml`), retrieved from the NCBI efetch endpoint, with SHA-256 `31a31bb54ee0ae4b6f154aa2864b6a7122072efe60a97c69bcfc43004b20d223` as recorded in `source_snapshot.json`. The JATS metadata lists received 2025-05-28, accepted 2025-08-20, and published 2025-08-27. The precheck counted five tables and two figures. Tables 1 through 5 were parsed from the XML and used for every value in this report. The figures were not read, and no value in this report was taken from a figure image. The paper states that de-identified data are available on request and that no supplement is attached, so no raw data were available to this audit.

## Audited Claims & Verbatim Quotes

The audit examines five kinds of printed claim. First, the Methods and Results state that a two-factor control-oriented and escape-oriented structure fits best, and the Results give fit indices in the text. Table 1 prints fit indices for five candidate models. The Table 1 row for the selected model reads "S.-T. Cheng and Chan ( 2003 ) 2 54.29 40 <0.001 0.036 0.055 0.93 0.91", where the spaces around parentheses come from the flattened JATS markup. The Results text reads "(CFI = 0.97, TLI = 0.96, RMSEA = 0.032, and SRMR = 0.039", which does not match the table row. The Methods read "Model fit was evaluated using established criteria".

Second, Table 2 prints item-level t-tests by gender and age group. The gender row for "I stayed by myself" reads "2.52 (0.10) 2.84 (0.10) 2.31 0.022 *", and the row for "I blamed myself for causing the problem" reads "2.44 (0.09) 2.76 (0.09) 2.40 0.017 *". The Methods state that means were "compared by gender and age group using t -tests". The age row for the first item reads "2.77 (0.10) 2.89 (0.09) -3.13 0.002 **" with a total of "2.68 (0.07)". The Results text gives the same item as "t = 2.32; p = 0.022", which differs from the table statistic.

Third, Table 4 prints a note reading "Mental Wellbeing: R 2 = 0.03; p = 0.350 for M1". The Results text says "3% of the variance in mental wellbeing" was explained in Model 1.

Fourth, the Discussion reads that control-oriented coping "partially mediated the effect of social support on both difficulties (20%) and resilience (14%)". The Abstract gives 23% and 15% for the same two quantities, and Table 5 prints the total, direct, and indirect effects from which these shares are derived.

Fifth, the Methods read "Statistical significance was assessed at the p ≤ 0.001 level for all study results", while the tables print thresholds at 0.05 and 0.01 and several p-values above 0.001.

## Deterministic Forensic Verification

Two checks were run with the desk nhst kernel and both are counted. Checks chk-2 and chk-3 use the Table 2 gender-row t-statistics of 2.31 and 2.40 with 272 degrees of freedom. The degrees of freedom are derived from the printed total N of 274 minus two groups, and the kernel confirms the stated sample size. Recomputed two-sided p-values are 0.0216 and 0.0171, which round to the printed 0.022 and 0.017, so both return REPRODUCED_CLEAN.

A chi-square row in Table 1 was also recomputed and is recorded here but not counted. The row for the two-factor model labelled after S.-T. Cheng and Chan (2003) prints a chi-square of 54.29 with 40 degrees of freedom and the p-value "<0.001". The upper-tail chi-square survival probability is 0.0653, and it stays between 0.0652 and 0.0653 across the rounding interval of the printed statistic. The printed RMSEA of 0.036 for the same row reproduces from the printed chi-square, degrees of freedom, and N = 274 (computed 0.0362), so the statistic and degrees of freedom agree with each other and the difference sits in the p-value cell. The rows above it all print "<0.001", and a copy of that entry into this row is a typo-level transcription that the printed values cannot exclude. For that reason the row is reported as an observation and not as a defect check.

The following values were computed but not counted as checks. For Table 1, the RMSEA formula sqrt((chi2 - df) / (df (N - 1))) with N = 274 reproduces the printed RMSEA values of 0.071, 0.061, and 0.036 for the three rows with complete entries. The text RMSEA of 0.032 would instead require a chi-square of about 50.8 to 51.5 at 40 degrees of freedom. The text CFI (0.97), TLI (0.96), and SRMR (0.039) also differ from the Table 1 row (0.93, 0.91, and 0.055). No kernel check consumes these indices, so they are reported only.

For Table 2, the item "I stayed by myself" has age-group means of 2.77 (SE 0.10) and 2.89 (SE 0.09). Their difference of -0.12 with a combined standard error of 0.135 implies a t-statistic near -0.89, with rounding bounds of -1.02 to -0.78. The printed value is -3.13, and the implied two-sided p-value at 272 degrees of freedom is about 0.37, against the printed 0.002. The printed total of 2.68 also lies below the smaller age-group mean of 2.77, so no weighting of the two age-group means can produce it, even allowing for rounding of each mean to two decimals (bounds 2.675 to 2.685 against a minimum of 2.765). The gender row for the same item does reproduce: the printed means imply t near 2.26, and rounding of the printed means and standard errors spans roughly 2.09 to 2.46, so the printed 2.31 is consistent. The text repeats the value -3.13 for the age comparison. Because this discrepancy depends on means and standard errors rather than on a printed test statistic, it is reported here and not counted.

For Table 4, Model 1 for mental wellbeing has two predictors (age and sex) and N = 274. An R-squared of 0.03 gives F(2, 271) near 4.19 with a p-value near 0.016, with bounds of 0.008 to 0.032 across the printed rounding interval of R-squared. The printed p-value of 0.350 would require an R-squared near 0.008. This F statistic is derived from the printed R-squared, so it is not counted. The other Model 1 p-values in Tables 3 and 4 fall within the rounding bounds implied by their printed R-squared values.

For Table 5, the printed indirect and total effects give indirect-to-total shares of 0.03/0.13 = 23.1% (bounds 18.5% to 28.0%) and 0.07/0.48 = 14.6% (bounds 13.4% to 15.8%). Both the Abstract values and the Discussion values fall inside these bounds, so no discrepancy is counted between them.

Two further printed-value discrepancies were seen. The Results text gives p = 0.003 for the mental wellbeing coefficient of social support from significant others (b = 0.81), while Table 4 prints p = 0.005. The printed b and SE (0.81 and 0.29) give t = 2.79 and a two-sided p-value of about 0.006 at 271 degrees of freedom, consistent with the table value and not the text. Separately, 15 of 274 participants is 5.47 percent, while the Results text prints 5.1 percent for Class 10. No rounding of the count can produce 5.1 percent, so this is noted. The other grade, gender, and locale percentages match their counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sketches the uncounted chi-square observation. It uses only the printed statistic, degrees of freedom, and p-value. Under the chi-square reference distribution, a p-value below 0.001 at 40 degrees of freedom requires a chi-square of at least 73.40. Holding the printed chi-square at 54.29, a p-value of 0.001 would require about 26 degrees of freedom. Rounding of the printed statistic (54.285 to 54.295) changes the recomputed p-value only from 0.06522 to 0.06533, so rounding does not account for the difference. Rounding therefore does not account for the difference, which lies between the printed statistic and the printed p-value; this observation is not part of the verdict.

For the t-tests in chk-2 and chk-3, the sensitivity to rounding is small. The printed t-statistic 2.31 spans 2.305 to 2.315, which gives p-values from 0.0214 to 0.0219, all rounding to 0.022. Likewise 2.40 gives p-values that round to 0.017. The Results text value of t = 2.32 for the same item gives p = 0.0211, which would round to 0.021 and not 0.022, so the table value is the one that reproduces.

## Falsification Checks & Alternative Explanations

The counted t-test checks each carry the verbatim Methods sentence stating that means were compared by gender and age group using t-tests (methods_quote). The recomputation used the Student t reference distribution with the derived 272 degrees of freedom and two tails, matching the two-group comparison described in the Methods.

For the uncounted chi-square observation, the Methods name no robust, scaled, or adjusted chi-square and no estimator, and the recomputation used the printed pair without adjustment. A chi-square exact-fit p-value is upper-tail only.

The most direct benign explanation is a transcription error in the p-value cell, for example a copy of the "<0.001" entry from the rows above it. The printed values cannot exclude that explanation, which is why the row is not counted as a defect. A second explanation would be that the printed chi-square was produced by a different model or estimator than the one whose fit indices appear in the text. The text fit indices differ from the table row, which is consistent with more than one set of model output being reported, but the audit cannot determine which. A third possibility is that the degrees of freedom are misprinted. A value of about 26 would be needed at the printed chi-square to reach p = 0.001, and the audit has no independent source for the model's degrees of freedom beyond the printed value.

The Table 2 age-row discrepancy has its own benign reading, namely that the age-group columns were transposed or taken from a different item. That reading is not tested here, and it is not counted. The Abstract and Discussion mediation shares are consistent with the printed table values under rounding, so their difference is not treated as a defect.

## Limitations & Scope of Verdict

The verdict covers only the printed text and tables in the PMC JATS XML for PMC12468446. No raw survey data, no supplementary files, and no analysis code were available, so no model was re-estimated and no coefficient was recomputed from microdata. The Results text, Abstract, Discussion, and Table 4 note were compared against each other only where the same printed quantity appears in more than one place. The figures were not read, and no value was taken from a figure image.

The verdict is REPRODUCED_CLEAN on two counted checks, both of which reproduce. The Table 1 chi-square p-value, which does not match its printed statistic, is recorded as an uncounted observation because a typographical error in that cell cannot be excluded, and the same applies to the other discrepancies listed above. The audit makes no statement about the intent behind any printed value, and it draws no conclusion about the validity of the Kidcope structure beyond the printed statistics. The derived R-squared, t-statistics, and RMSEA values are computations from printed quantities and are labeled as such above.

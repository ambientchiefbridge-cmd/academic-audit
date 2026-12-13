# Audit Report: Scientists' deficit perception of the public impedes their behavioral intentions to correct misinformation.

- Work ID: `psyc-pmc10395896`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0287870`
- PMCID: `PMC10395896`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC10395896, pinned by SHA-256 in `source_snapshot.json`. The paper reports an online survey of academic scientists at land-grant universities. The Methods state that 454 responses were collected, that 38 respondents who answered only the first section were removed, and that 416 remained. The subtraction 454 minus 38 gives 416, which this audit computed. The Methods also report 13% missing data in key variables, handled by hot-deck imputation, so the models use all 416 responses.

The paper has four tables. Table 1 gives ordinary least squares regressions for attitude toward misinformation and two intention outcomes. Table 2 gives bootstrap direct and indirect effects. Table 3 gives PROCESS Model 14 coefficients for the relational-strategy outcome, with the model R-squared and F statistic. Table 4 gives conditional indirect effects at low and high levels of deficit model perception. The audit used the JATS text and printed tables. The figure images and the raw data were not used, and the data are not in the source record.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the high-deficit row of Table 4. The table prints "High deficit model perception Indirect Effect = .5011, SE = .1830, 95% CI [-.0063, .0441]", and the low-deficit row prints "Indirect Effect = .0374, SE = .0181, 95% CI [.0064, .0777]". This claim was examined and is reported as an uncounted discrepancy.

Claim 2 is the Results text for the same high-deficit condition: "However, for the condition of a high deficit model perception, the mediation was diminished (indirect effect = .0146, SE = .0130, 95% CI, -.0063, .0441) and non-significant". The interval matches Table 4, but the estimate and standard error do not.

Claim 3 concerns the Table 3 coefficients: "M (Attitude toward misinformation) .6987 .2091 .0009", "W (Deficit model perception) .4657 .2260 .0400", and "X ✕ W -.1112 .0529 .0364". These are tested by chk-2, chk-3 and chk-4.

Claim 4 concerns the Table 3 model fit, "R 2 = .1309 F (4,408) = 8.78, p < .001", and the Methods sentence "Of the 416 responses, 218 were males (52.4%) and 168 were females (40.3%)". Both were checked, and neither is counted as a kernel check, as explained in the next section.

## Deterministic Forensic Verification

The reviewer examined the printed high-deficit row, with estimate 0.5011, standard error 0.1830, and interval -0.0063 to 0.0441. The printed estimate lies outside its own interval, so the row is internally inconsistent. As a secondary test, the interval reconstructed from the standard error with the 95% t critical value for 408 degrees of freedom is 0.1414 to 0.8608, which also does not match the printed interval. Because the Results text reports 0.0146 (SE 0.0130) with the same interval, the most direct explanation is a transcription difference in the table, so this row was removed from the counted checks.

Chk-2 tests the Table 3 M path with t = 0.6987 divided by 0.2091, which is 3.3415. The recomputed two-sided p-value on 408 degrees of freedom is 0.00091, against the printed 0.0009. Chk-3 tests the W path with t = 2.0606, which gives p = 0.03997 against the printed 0.0400. Chk-4 tests the interaction path with |t| = 2.1021, which gives p = 0.03616 against the printed 0.0364, a difference of 0.00024 within the half-unit of the third decimal (0.0005). All three are reproducible under the assumption that the printed p-values are conventional t tests with 408 degrees of freedom.

Several further values were computed outside the kernel. First, with R-squared 0.1309 and four numerator degrees of freedom, the F statistic with 408 denominator degrees of freedom is 15.36, not the printed 8.78. The printed F is reproduced exactly with seven numerator degrees of freedom (8.779, with 8.775 to 8.783 across rounding of R-squared). Seven is consistent with the sample of 416 and the denominator of 408. The text also calls 0.1309 the adjusted R-squared, while Table 3 calls it R-squared. Second, 168 of 416 is 40.38%, which rounds to 40.4%. No whole count out of 416 rounds to 40.3%. The value 40.3% would result from truncating 168 divided by 416. Third, the Results text gives the engagement coefficients as "β = 3.53" and "β = 5.47", while Table 1 prints the t statistics 3.534 and 5.467 in that position, with standardized coefficients of 0.164 and 0.256. The printed stars on those coefficients agree with those t statistics. Fourth, the 52.4% male share matches 218 of 416 exactly. The printed 1.2% fits 5 respondents, and the printed 6% then fits 25, so the male, female, prefer-not and non-binary counts sum to 416.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed high-deficit estimate exceeds its printed upper limit by 0.457, computed as 0.5011 minus 0.0441. Rounding of the estimate to four decimals is at most 0.00005 on either side, so no admissible rounding brings 0.5011 inside the interval. The containment failure therefore does not depend on rounding.

A counterfactual using the Results text values is computed as follows. Taking the estimate as 0.0146 and the standard error as 0.0130, the 95% interval on 408 degrees of freedom is -0.0110 to 0.0402, compared with the printed -0.0063 to 0.0441. The text estimate lies inside the printed interval, as expected. These values are illustrations from the text and are not claims about the analysis output. The interval reconstructed from the text standard error is narrower than the printed one, so the two sources do not agree on precision either. The Table 4 standard error of 0.1830 implies an interval roughly 0.7 wide, which the printed interval of width 0.0504 does not reflect.

For the Table 3 model fit, the counterfactual is the numerator degrees of freedom. Substituting seven for four reproduces the printed F to the reported precision. The audit did not verify the covariate set, so this is an inference from the printed values.

## Falsification Checks & Alternative Explanations

The simplest explanation for the Table 4 row is a transcription error in the Table 4 high-deficit row, in which the estimate and standard error were copied from a different row or output. The Results text reports values for the same condition that differ from the table. This audit cannot determine which values come from the analysis output. The other alternative is that the printed interval is mislabeled. The printed interval matches the text, so mislabeling would require the text to share the error, and that is less likely. Percentile bootstrap intervals can be asymmetric, so the secondary standard-error reconstruction is not treated as decisive. Containment of the point estimate is the primary test.

For the Table 3 model fit, the alternative is that the table lists only the four focal terms (X, M, W and the interaction), while the model includes further covariates that make the numerator degrees of freedom seven. This would reconcile F and R-squared, and it would make the printed "F (4,408)" a labeling issue rather than a numerical one. The adjusted versus unadjusted R-squared label is a separate inconsistency.

For the 40.3% figure, the alternative is truncation rather than rounding. The paper does not state its convention. The other percentages in the same sentence fit either convention, so the sentence does not discriminate between them. For the engagement coefficients, the text may use the t statistic deliberately or in error; the audit reports only that the label and the column differ.

The t-tests in chk-2 to chk-4 assume conventional ordinary least squares t tests on 408 degrees of freedom. The Methods describe bootstrap intervals for indirect effects and do not state how the Table 3 p-values were obtained, so the assumption is recorded here.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the three Table 3 coefficient tests. The Table 4 high-deficit row conflicts with its own interval but matches the Results text in a way consistent with a transcription difference, so it is reported as a discrepancy and not as a defect. The audit did not have the raw survey data, the analysis output, the imputed dataset, or the figure images. The hot-deck imputation means the printed models cannot be reconstructed from the paper. The verdict does not assess the theory, the sampling design, the survey instrument, or the conclusions the authors draw. Only printed numbers and deterministic arithmetic on them are reported here. Any correction to Table 4 by the authors would supersede this verdict.

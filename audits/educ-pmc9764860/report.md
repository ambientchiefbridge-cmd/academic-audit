# Audit Report: Measuring self-as-context in Chinese college students: Validity and reliability of the Chinese version of self-as-context scale (C-SACS)

- Work ID: `educ-pmc9764860`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.1051661`
- PMCID: `PMC9764860`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited paper reports a validation study of a Chinese version of the Self-as-Context Scale (C-SACS). The canonical source is the PMC JATS XML record for PMC9764860, retrieved for this audit and identified by the SHA-256 digest recorded in `source_snapshot.json`. The paper contains five tables and one figure. The figure was not used in any check.

The printed text reports 766 SACS responses received and 708 valid responses after excluding invalid questionnaires under the catch-question rule. It reports 158 male and 550 female participants. The first data batch contained 369 respondents who completed the SACS and the validation questionnaires, of whom 343 were valid. The 343 is the stated sample for the correlation table (Table 4). The methods state that the 708 responses were randomly divided into two subsamples of N = 354. The first subsample was used for item analysis and exploratory factor analysis, and the second for confirmatory factor analysis. The cross-gender invariance models in Table 3 use the full N = 708.

Numbers in this report are labelled as printed (taken from the paper's text or tables), derived (computed here from printed values), or read off a figure image (none were used).

## Audited Claims & Verbatim Quotes

The paper states that convergent validity was tested with Pearson correlations, and the verbatim methods sentence is recorded as the `methods_quote` field of each sealed check in `proof.json`. The printed sample statements (708 total, 158 male, 550 female, 343 valid in the first batch) are recorded with their source locators in the same file.

Three cells of Table 4 were audited. The SWLS row reports a Centering correlation of 0.44 with three asterisks. The Transcending column reports -0.15 with two asterisks for DASS-Stress, and -0.20 with three asterisks for DASS-Depression. The table footnote defines one asterisk as p < 0.05, two as p < 0.01 and three as p < 0.001. The table is titled as correlations of the SACS with other scales, with N = 343.

Table 3 reports separate male and female fit statistics: a chi-square of 37.97 with 22 degrees of freedom, RMSEA 0.068, and a chi-square of 93.69 with 22 degrees of freedom, RMSEA 0.077. It also reports multigroup configural, metric, scalar and strict models with RMSEA values of 0.075, 0.070, 0.069 and 0.064.

Table 1 reports item means, standard deviations, item-level t values and correlations for ten items. The footnote labels the SD column as standard error, which is a labelling inconsistency. The text describes the t values as comparisons between high-scoring and low-scoring groups defined by the 27 percent extremes. The group-level data needed to recompute those values are not printed.

## Deterministic Forensic Verification

Three checks were sealed. Each is of the `nhst` type, applied to a printed Pearson correlation with df = N - 2 = 341 and the stated N = 343.

Check chk-1 (Centering with SWLS, printed r = 0.44, three asterisks). The derived two-tailed p is below 0.001, which matches the starred level. The check reproduces.

Check chk-2 (Transcending with DASS-Stress, printed r = -0.15, two asterisks). The derived two-tailed p is 0.0054, which is below 0.01 and matches the two-asterisk level. The check reproduces.

Check chk-3 (Transcending with DASS-Depression, printed r = -0.20, three asterisks). The derived two-tailed p is 0.00019, which is below 0.001 and matches the starred level. The check reproduces.

These three checks test only the significance level implied by the asterisks. They do not test the magnitudes of the coefficients.

Two further recomputations were done by hand and are not sealed, because the kernel has no RMSEA check type. Using RMSEA = sqrt((chi-square - df) / (df x (n - 1))) with the group sizes printed in the text, the male group gives a derived RMSEA of 0.0680 (printed 0.068) and the female group gives 0.0770 (printed 0.077). Both match. The group sizes 158 and 550 sum to the printed total of 708.

The multigroup RMSEA values in Table 3 do not reproduce with the total N = 708. The derived values are 0.0531 (configural), 0.0493 (metric), 0.0491 (scalar) and 0.0524 (strict), against printed values of 0.075, 0.070, 0.069 and 0.064. With n - 1 = 353, which corresponds to N = 354 (the size of each subsample), the derived values are 0.0751, 0.0697, 0.0695 and 0.0741. Under that denominator the configural and metric values match the printed ones, the scalar value sits on the rounding boundary, and the strict value (0.074 derived, 0.064 printed) does not match. The denominator the authors used for the multigroup rows is not stated, so this mismatch was not counted.

Table 3 also shows a degrees-of-freedom increment of 1 from the scalar model (58) to the strict model (59). A strict model constrains residual variances, and with nine retained items a larger increment would be expected. The parameterization used may differ from the one assumed here, so this is recorded as an open question and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The one printed significance claim that does not reproduce under a two-tailed test is the AAQ-II correlation in the Transcending column, printed as -0.10 with one asterisk. Using df = 341, the derived two-tailed p is 0.064 and the derived one-tailed p is 0.032. The derived critical absolute correlation for two-tailed p < 0.05 at df = 341 is 0.106. Rounding the printed coefficient to two decimals gives an interval of -0.105 to -0.095. The derived two-tailed p over that interval runs from 0.052 to 0.079, so no value in the rounding interval is significant at two-tailed 0.05. The starred claim is consistent only under a one-tailed test. The methods do not state whether tests were one- or two-tailed, so this row is reported as a discrepancy and was not counted.

For a two-tailed test at |r| = 0.10 to reach p < 0.05, the derived minimum sample is 385 (df = 383). The printed table sample is 343, and the paper does not report a smaller subsample for this column. A sample-size explanation therefore does not account for the starred value under a two-tailed test.

For the multigroup configural row, the derived n - 1 that reproduces the printed 0.075 lies between about 349 and 359, using the rounding interval 0.0745 to 0.0755. The total printed N = 708 lies outside that range, so the printed configural value is not consistent with the stated total sample under the standard formula.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the starred AAQ-II value reflects a one-tailed test. This is consistent with the printed star, and the paper does not rule it out. Because tailedness is unstated, the row is not counted as a finding.

Alternative explanation two: the AAQ-II correlation was computed on a smaller subsample. The derived minimum sample for a two-tailed star at |r| = 0.10 is 385, which exceeds the 343 printed for the table. A subsample of the printed sample therefore cannot produce a two-tailed significant value at that magnitude.

Alternative explanation three: the multigroup RMSEA values use a denominator other than N = 708. A denominator of about 354 reproduces the configural, metric and scalar values and does not reproduce the strict value. The authors' denominator is not described, so the mismatch was not counted as a finding.

Alternative explanation four: the Table 1 labelling of SD as standard error is a typographical slip. Its consequences for recomputation are limited, because the item-level t values depend on group-level data that are not printed.

The automated lookups found no retraction, no data-deposit URL, no supplementary file and no linked code repository. The citation-integrity lookup returned HTTP 429 (too many requests) and did not complete, so the reference list was not checked for retracted or altered citations. The falsification fields required for a REPRODUCED_CLEAN verdict are completed for each sealed check.

## Limitations & Scope of Verdict

The verdict covers three sealed significance-level checks on Table 4, which meets the minimum of two substantive checks for a REPRODUCED_CLEAN verdict. Two manual RMSEA recomputations are reported but not sealed. The verdict does not assess the factor structure, the choice of sample split, the reliability coefficients, or the validity of the scale as a measure.

The cached record contains no raw data and no supplementary files. The Table 1 item t values, the Table 2 loadings, and the multigroup chi-square differences therefore could not be recomputed from first principles. Table 5 reports standardised coefficients and changes in R-squared without standard errors or t values, so the regression-consistency check was not applicable.

The starred AAQ-II value and the multigroup RMSEA values are reported as unresolved discrepancies. Neither was counted as a finding. The verdict describes only what the printed numbers reproduce under the stated methods.

# Audit Report: Evaluating employees' positive functioning at work: Adaptation and validation of the PERMA+4 scales in the Italian context.

- Work ID: `psyc-pmc13472440`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0355712`
- PMCID: `PMC13472440`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The audited work is a psychometric validation study of the Italian adaptation of the Positive Functioning at Work scales, a 29-item long version (PFW-29) and a 9-item short version (PFW-9). The sample is 673 employees after the removal of eight participants who failed attention checks and additional multivariate outliers identified by Mahalanobis distance. The paper reports confirmatory factor analysis, measurement invariance, item response theory for the short form, and criterion validity against well-being and work-outcome measures.

The source anchor is the PubMed Central JATS XML for PMC13472440, retrieved through the NCBI efetch endpoint and cached by the desk tool. Its SHA-256 digest is recorded in `source_snapshot.json` in this bundle. The precheck found seven tables, six figures, and no retracted references.

Every number in this report is one of three kinds. Printed values are numbers quoted from the paper. Derived values were computed by the audit from printed values with standard formulas and the scipy library. No values were read off figure images. The factor diagrams in Figures 1 to 4 were not used.

## Audited Claims & Verbatim Quotes

Two groups of printed fit statistics were tested. The first is the single-factor model of the short version, which the text reports as "χ²(27) = 197, p < .001; SRMR = .038; RMSEA = .097, 90% CI [.084,.110], p < .001; CFI = .954; TLI = .938". The same values appear in Table 5 as df 27, χ² 197, RMSEA 0.097 with 90 percent bounds 0.084 and 0.110. The second group is the same chi-square statement, tested as a significance claim. The third group is the RMSEA printed in Table 5 for three models of the 29-item long version: hierarchical (df 368, χ² 1467, RMSEA 0.067), bifactor (df 350, χ² 1002, RMSEA 0.053) and correlated (df 341, χ² 1287, RMSEA 0.064). Each quote was retrieved with `python tools/desk.py quote` and its locator is recorded in `proof.json`.

The methods reference for the long-version checks is the Data analysis statement of the model-fit criteria, which names the RMSEA. The methods reference for the two short-version checks is the sentence "the 9-item version of the PF-W scale was assessed through single factor model", which identifies the model family. The sample size used for the RMSEA is the final sample stated in the Data analysis section, "yielding a final sample of 673 individuals".

## Deterministic Forensic Verification

Check 1, RMSEA consistency for the short single-factor model. The RMSEA formula sqrt(max(chi2 - df, 0) / (df × (N - 1))) with chi2 = 197, df = 27 and N = 673 gives 0.09680, which rounds to the printed 0.097. The audit also computed the 90 percent confidence interval from the noncentral chi-square distribution, which gives 0.0844 to 0.1097. These round to the printed 0.084 and 0.110. Both the point estimate and the interval are derived values that match the printed values. The check is recorded as REPRODUCED_CLEAN.

Check 2, chi-square significance. The derived upper-tail p-value for chi-square 197 on 27 degrees of freedom is 9.2 × 10^-28, which is below the printed threshold of .001. The check is recorded as REPRODUCED_CLEAN. This check is not independent of Check 1, because both use the same printed chi-square and degrees of freedom, but it tests a separate printed claim.

Derived arithmetic that was not counted as a check. The paper reports a PFW-29 mean of 4.62 and a set of nine dimension means in Table 4. The unweighted mean of the nine printed dimension means is 4.603. The overall score may be weighted by item count across dimensions, which the printed values do not state, so this comparison is not a discrepancy and is not counted. The GRIM and GRIMMER tests were not applied to the PFW-29 mean, because the scale is an average over items on a 1 to 7 scale, and the integer-sum assumption those tests need does not hold without the item count.

Checks 3 to 5, RMSEA consistency for the long-version models. With N = 673 and the same formula, the derived RMSEA is 0.0667 for the hierarchical model (printed 0.067), 0.0527 for the bifactor model (printed 0.053) and 0.0643 for the correlated model (printed 0.064). Each is recorded as REPRODUCED_CLEAN. These checks use separate printed chi-square values and degrees of freedom, so they are independent of Checks 1 and 2. Because all four models reproduce at N = 673, the printed fit statistics are consistent with every CFA model having been estimated on the full final sample. The one-factor long-version model (df 377, χ² 6064, RMSEA 0.150, derived 0.1498) also reproduces but was not sealed as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit path from the canonical source, through the short-version fit checks, to the stated scope; the three long-version RMSEA checks follow the same path and are not drawn separately. It does not represent the psychological constructs or the validity arguments in the paper, which the audit does not test.

The sensitivity value computed is the sample size at which the RMSEA would change. With chi-square 197 and 27 degrees of freedom, the RMSEA rounds to 0.097 for N between 664 and 677 inclusive. If the model had been estimated on 600 participants, the RMSEA would be 0.103, and at 700 it would be 0.095. The printed sample of 673 therefore matters for the third decimal place. This is a derived sensitivity. It does not establish that a different N was used, and no counterfactual value is asserted for the paper.

## Falsification Checks & Alternative Explanations

Two alternative explanations for the RMSEA were considered. The first is that the 673-participant sample is the full data set and the short-version model was estimated on a subsample, such as a single country group or a complete-case subset. The text does not state the sample for the short-version model separately, so the audit assumed N = 673. If the model used a smaller N, the RMSEA would be larger, so the printed value would be inconsistent with that smaller N. The second is that the RMSEA was computed with a different formula, for example one with N rather than N - 1 in the denominator. The difference is small at this sample size, and the printed value matches the N - 1 formula.

The chi-square claim depends on the same assumptions. A printed chi-square that is internally consistent with its degrees of freedom and RMSEA is not evidence that the model fits well, and the paper itself describes the RMSEA as elevated and reports that the model leaves latent complexity uncaptured. The audit does not treat the fit statistics as evidence of validity.

## Limitations & Scope of Verdict

The verdict covers five deterministic checks: on the short-version confirmatory factor analysis, the RMSEA and its 90 percent interval and the chi-square significance claim; and the printed RMSEA of the hierarchical, bifactor and correlated long-version models in Table 5. It does not cover the other long-version fit indices (SRMR, CFI, TLI), which need the baseline model chi-square or residuals that are not printed, the measurement invariance tests, the graded response model for the short form, the Cronbach and McDonald reliability values, the correlation matrix in Table 4, or the regression models for the outcomes. Those require the raw item-level data, which were not available to the audit, or they are not recomputable from the printed summaries.

The verdict does not assess whether the scale is valid in the Italian context, whether the factor structure is theoretically appropriate, or whether the criterion-validity conclusions hold. Those are psychometric and interpretive questions that a deterministic check cannot settle. The REPRODUCED_CLEAN verdict applies only to the five sealed checks, and the unweighted dimension-mean comparison is recorded as a derived observation rather than a discrepancy.

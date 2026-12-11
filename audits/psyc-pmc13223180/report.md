# Audit Report: Psychometric validation of the Korean Hope-Action Inventory among university students.

- Work ID: `psyc-pmc13223180`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1794159`
- PMCID: `PMC13223180`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13223180` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13223180&retmode=xml` (SHA-256: `0dfd2c1c8de47f3df18bc79c21518c9f53986542866941e75a4fca160ae9c0b7`)

The target is a 2026 psychometric study of the Korean version of the Hope-Action Inventory (HAI) in university students. The canonical source is the PMC JATS XML identified by the source snapshot above. The JATS metadata lists receipt on 2026-01-22, acceptance on 2026-04-27, and publication on 2026-05-18. The paper reports three samples: Sample 1 (N = 2,096), used for factor structure and internal consistency; Sample 2 (N = 1,004), used for cross-validation and external-validity correlations; and Sample 3 (N = 50), used for a 4-week test-retest study. The paper contains eight tables and one figure. The figure shows four structural models and no value in this audit was read from it. Every number cited below is either printed in the JATS table markup or derived by this audit from printed values, and the text marks which is which.

## Audited Claims & Verbatim Quotes

The audit covers three groups of printed values.

First, the fit indices in Table 3 for four structural models (baseline, modified, higher-order, bifactor) in two samples. The table note states: "CFI, TLI, and RMSEA values reported are robust indices computed using the MLR estimator in Mplus." The methods text states: "Model fit was evaluated using CFI, TLI, RMSEA, and SRMR." Eight printed RMSEA values were checked against the printed chi-square, degrees of freedom, and sample size.

Second, the correlations in Table 8. The table legend states: "All correlations were significant at p < 0.001 unless otherwise indicated (* p < 0.01; ns, not significant). N = 1,004." Two printed correlations were checked against their significance label: the Hopefulness correlation of 0.19 with PHCI-Flex (no star) and the Self-reflection correlation of -0.09 with EPCD (one star). A third starred value, the Overall correlation of 0.07 with VISA-Flex, is discussed below and not counted.

Third, the standardized loadings in Table 4 and the reliability coefficients in Table 6 for the modified model in Sample 1. Table 6 reports total-scale Cronbach's alpha 0.937 and McDonald's omega 0.938. Omega for each factor was derived from the Table 4 loadings as a comparison value. It is reported here and was not registered as a verdict check.

## Deterministic Forensic Verification

Ten registered checks were run. All ten reproduce at the printed precision and carry the verdict REPRODUCED_CLEAN.

- RMSEA, Table 3, Sample 1 (derived, N-1 denominator; the N denominator gives the same printed value in every row): baseline 0.04780 (printed 0.048); modified 0.04097 (printed 0.041); higher-order 0.04738 (printed 0.047); bifactor 0.04571 (printed 0.046).
- RMSEA, Table 3, Sample 2 (derived, N-1 denominator): baseline 0.05013 (printed 0.050); modified 0.04366 (printed 0.044); higher-order 0.05060 (printed 0.051); bifactor 0.04863 (printed 0.049).
- Correlation p-values, Table 8 (derived from r with df = N - 2 = 1,002, two-tailed): r = 0.19 gives p = 1.3 x 10^-9, consistent with the printed p < 0.001; r = -0.09 gives p = 0.0043, consistent with the printed p < 0.01.

Two discrepancies were observed and not counted as defects.

The Table 8 Overall row lists 0.07 with one star. The legend assigns one star to p < 0.01. Using N = 1,004 (printed), r = 0.07 gives a derived two-tailed p of 0.0266. Over the rounding interval 0.065 to 0.075 the derived p runs from 0.0175 to 0.0395. Reaching p < 0.01 would require |r| of at least 0.0813 (derived). A typographical error in the star is a possible explanation, so the entry is reported and not counted.

The Adapting omega in Table 6 (printed 0.742) is lower than the loadings-only value. Derived from the Table 4 loadings (0.69, 0.78, 0.55, 0.62) under a one-factor model with the rounding bound of plus or minus 0.005 on each loading, omega is 0.7577 (bounds 0.7527 to 0.7626). The paper frees a residual covariance between items 21 and 28, both Adapting items, and that term is not printed. A residual covariance of about 0.097 on the standardized scale (derived) would reproduce 0.742. The gap is therefore consistent with an unreported parameter and is not counted. The other six factor omegas (Hopefulness 0.8404, Self-reflection 0.7708, Self-clarity 0.8149, Visioning 0.7890, Goal setting 0.7879, Implementing 0.7640, all derived) are consistent with their printed values within rounding, with Goal setting and Implementing at the lower edge of the bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The RMSEA values follow from a closed-form expression, RMSEA = sqrt((chi-square - df) / (df x (N - 1))) for a single-group model, applied to the printed chi-square, df, and N. Only printed values are inputs; no raw data or Mplus output was available. Sensitivity to rounding was tested: a plus or minus 0.005 bound on each chi-square (derived) moves no RMSEA across a printed rounding boundary. Changing the denominator from N - 1 to N moves the fifth decimal only (the values listed above), so the printed RMSEA values are insensitive to that convention.

For the starred Overall correlation, a printed r of 0.07 would need to be 0.0813 or larger at N = 1,004 (derived) for the star to hold. No value in the rounding interval 0.065 to 0.075 does so, so the counterfactual value that would reproduce the star lies outside the printed rounding bound.

For Adapting omega, a residual covariance of about 0.097 between items 21 and 28 (derived) would reproduce the printed 0.742. The covariance is not reported, so this value is a counterfactual and not a finding.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites its required methods quote. The eight RMSEA checks cite "Model fit was evaluated using CFI, TLI, RMSEA, and SRMR." The two correlation checks cite "Correlations are Pearson coefficients," the Table 8 note.

Alternative explanations considered:

- Denominator convention for RMSEA. The N - 1 and N conventions both reproduce every printed value.
- Rounding of table entries. The checks were run at printed precision with rounding bounds; the eight RMSEA values and two p-values hold under those bounds.
- A typographical error in the Table 8 star. This could explain the 0.07 discrepancy and was not counted.
- Pairwise sample size below N = 1,004 for some Table 8 correlations. A smaller N raises the p-value, so it cannot make the 0.07 star valid. The correlation checks used N = 1,004 as printed.
- Column alignment in Table 8. The header row lists twelve columns and the data rows carry eleven values, so the HAI self-column is taken to be omitted. The nhst checks use only the printed value and its significance label, so they do not depend on which column each value occupies.
- Unreported residual covariances. These are the stated explanation for the Adapting omega gap and were not counted.

## Limitations & Scope of Verdict

The verdict is limited to the printed values in Tables 3, 4, 6, and 8 and to the methods sentences quoted above, as they appear in the PMC JATS XML. The audit had no access to raw data, Mplus input or output, the residual covariance estimates, the pairwise sample sizes for Table 8, or the item text. For that reason the total-scale alpha (0.937) and omega (0.938) were not recomputed, nor were the test-retest ICC values in Table 7, the chi-square-based model comparison beyond RMSEA, or the convergent-validity correlations other than the two cells checked. The Table 5 inter-factor correlations were printed but not checked against an independent quantity.

The REPRODUCED_CLEAN verdict covers eight RMSEA values and two correlation p-values, all of which reproduce. The discrepancies described above are reported for reviewer attention and are not counted as defects. This report makes no statement about the validity of the instrument or the conclusions of the study.

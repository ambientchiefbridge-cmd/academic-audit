# Audit Report: Evaluating the Effect of National Background Check Program on Nursing Home Deficiency Citations.

- Work ID: `appl-pmc13140987`
- Track: `applied-econ`
- DOI: `10.1111/1475-6773.70108`
- PMCID: `PMC13140987`
- Journal: Health services research

## Target Work & Canonical Source Anchors

The target is a difference-in-differences study of US nursing homes from 2009 to 2016, estimated with the Callaway and Sant'Anna (CSDID) estimator. The canonical source is the PMC JATS XML, `pmc_pmc13140987`, retrieved from the NCBI efetch endpoint and pinned by SHA-256 `5c89b3172adb915f1253926210ddadec8ee82ddbd3802fe91eff71643d63ff68`. The abstract describes 18 treatment states, 24 control states, and eight excluded pilot states, with 96,261 nursing home-year observations. The regression tables report N = 88,680 for the main specification.

The XML contains three tables and one figure. This audit used Table 1, which gives 2009 descriptive statistics for 11,333 nursing homes split into NBCP and non-NBCP states (5,200 and 6,133 observations, printed). Tables 2 and 3 were read for their printed coefficients, standard errors, and star levels. The figure was not used, and no value was read from a figure image.

## Audited Claims & Verbatim Quotes

The abstract states that NBCP implementation was associated with a reduction in health deficiencies of "−0.760, p < 0.01", and with reductions in the probability and number of abuse, neglect, and exploitation citations of "−0.029, p < 0.01; −0.048, p < 0.01". Table 2 Model 1 prints the same three coefficients, so the abstract and table agree.

The four Table 1 rows that were recomputed are quoted here as printed in the XML:

- Number of beds: "108.04 99.46 115.32" (full, NBCP, non-NBCP)
- Number of health deficiencies: "7.66 8.48 6.97"
- Probability of citation for abuse, neglect, and exploitation: "0.27 0.29 0.25"
- Metropolitan (%): "71.55 73.25 70.11"

The Table 1 observation row prints "11,333 5200 6133".

## Deterministic Forensic Verification

Four checks of type `table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`, were run. Each check takes the printed NBCP and non-NBCP means and the printed observation counts (5,200 and 6,133), derives the observation-weighted mean, and tests whether the rounding interval of the printed full-sample mean overlaps the derived rounding bounds, that is, whether the two differ by no more than 0.01. Each printed subgroup mean is treated as rounded to two decimals, so its half-width is 0.005.

Printed values are the subgroup means, the full-sample means, and the subgroup counts. Derived values are the weighted means, the rounding bounds, and the count sum. The count sum 5,200 + 6,133 = 11,333 matches the printed full-sample N.

| Row | Printed full mean | Derived weighted mean | Derived bounds | Result |
|---|---|---|---|---|
| Number of beds | 108.04 | 108.0428 | [108.0378, 108.0478] | consistent |
| Number of health deficiencies | 7.66 | 7.6628 | [7.6578, 7.6678] | consistent |
| Probability of citation (abuse, neglect, exploitation) | 0.27 | 0.2684 | [0.2634, 0.2734] | consistent |
| Metropolitan (%) | 71.55 | 71.5508 | [71.5458, 71.5558] | consistent |

The largest absolute gap between a derived weighted mean and its printed full-sample mean is 0.00284 (beds and deficiencies). All four gaps are below the combined rounding allowance of 0.01. The regression coefficients were not recomputed. The paper prints coefficients and standard errors but no t statistics, confidence intervals, or data, so no check of them was substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each row, the printed full-sample mean fails the check only if it differs from the derived weighted mean by more than the combined rounding allowance of 0.01, so that its own rounding interval does not overlap the derived bounds. For the number of beds (derived 108.0428), a printed full-sample value of 108.03 or 108.06 would be flagged, while 108.04 and 108.05 are consistent. For the number of health deficiencies (derived 7.6628), a printed value of 7.65 or 7.68 would be flagged, while 7.67 would not. For the probability row (derived 0.2684), a printed 0.28 would be flagged (gap 0.0117), while 0.26 would not (gap 0.0084), so this row has the least discriminating power of the four. These thresholds are derived from the printed subgroup means and counts only. They show that the printed full-sample means are consistent with the subgroup means at the printed precision, and that the check is sensitive to a change of one to two units in the last printed digit.

## Falsification Checks & Alternative Explanations

Each check cites the same methods statement as its falsification check: the abstract sentence stating that the study includes nursing homes from 18 treatment states and 24 control states. An alternative explanation for a mismatch would be a different denominator for a row with missing values. For the four rows checked, the printed full-sample means agree with the observation-weighted averages to within 0.003, which is what a common denominator of 11,333 produces. A different denominator would not have produced this agreement for these rows, so the alternative was not supported by the printed values.

Four discrepancies were noted and not counted:

1. Table 3 subgroup counts do not sum to the overall N. The High ADRD and Low ADRD counts printed as 53.547 and 34,828 sum to 88,375, which is 305 below the printed overall N of 88,680. The Metropolitan and Nonmetropolitan counts sum to 88,673, which is 7 below 88,680. The printed "53.547" uses a decimal separator where a thousands separator appears elsewhere in the table, which may be a typographical cell error. The paper does not state how facilities with missing ADRD or metropolitan classification were handled, so the shortfall is recorded here rather than counted.
2. The "Full sample average" label gives different values in the two tables for the same overall specification. Table 2 prints 7.66, 0.27, and 0.35, which match the 2009 full-sample column of Table 1. Table 3 prints 6.908, 0.238, and 0.357 for the overall column, which has the same N of 88,680 and coefficients as Table 2 Model 1. The two averages may use different samples, but the paper does not say so.
3. The starred significance levels in Tables 2 and 3 were checked against a normal reference using the ratio of each printed coefficient to its standard error. All starred cells are consistent with that reference. The one marginal cell is the High ADRD probability coefficient of -0.026 (SE 0.010), with t = -2.60. Its normal two-sided p is 0.0093, which supports the printed three stars. Under a t reference with 41 degrees of freedom, p is about 0.013, which would support two stars. The paper does not state its cluster count or inference method, so this was not counted.
4. The regression tables print standard errors without confidence intervals or t statistics for direct testing, so the starred cells were not treated as substantive checks.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of four rows of Table 1. It does not test the causal claim, the parallel-trends assumption, the covariate choices, or the CSDID estimates in Tables 2 and 3. The regression microdata were not available to this audit, so the regression results could not be recomputed. The checks depend on the printed rounding of two-decimal means, and a single printed value can only be tested against the bounds derived from its subgroup means and counts. The verdict is REPRODUCED_CLEAN because four substantive checks passed. It is not a statement that the policy effect is correctly estimated.

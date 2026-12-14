# Audit Report: Welfare Reform and the Quality of Young Children's Home Environments.

- Work ID: `appl-pmc12680971`
- Track: `applied-econ`
- DOI: `10.1215/00703370-11037907`
- PMCID: `PMC12680971`
- Journal: Demography

## Target Work & Canonical Source Anchors

- `pmc_pmc12680971` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12680971&retmode=xml` (SHA-256: `d5c82cafc1f0f243aeea64e6bc2046908c63d305f8510f62ebdfb7b1a33d6cc1`)

The canonical source is the PMC JATS XML for PMC12680971. The paper estimates whether state welfare reform (WR) changed the HOME-SF home-environment scores of children aged 0 to 5 in the 1979 cohort of the National Longitudinal Survey of Youth (NLSY79). Its main comparison group is low-educated, unmarried mothers. The audited tables are Table 3 and Table 4. Each reports difference-in-differences (DD) coefficients for a standard estimator and a stacked estimator, with the number of observations and the baseline mean printed beneath each column. Table 3 covers the full low-educated, unmarried sample. Table 4 splits that sample into children aged 0 to 2 (panel A) and children aged 3 to 5 (panel B). Only printed table values and the printed sample sentence were used. No supplement, microdata, or figure image was read.

## Audited Claims & Verbatim Quotes

The printed observation counts for the standard estimator in Table 4 add up to the Table 3 totals. The Table 4 rows read "Number of observations 689 677 613 2,032 1,998 1,811" for ages 0 to 2 and "Number of observations 1,027 950 923 2,945 2,714 2,674" for ages 3 to 5. Table 3 reads "Number of Observations 1,716 1,627 1,536 4,998 4,733 4,508" and "Baseline Mean 87.73 90.31 89.75 87.49 90.15 89.64". The sample sentence in Methods reads "We use restricted data from the 1979 cohort of the National Longitudinal Survey of Youth (NLSY79)". The printed baseline means in Table 4 are "Baseline mean 87.95 91.39 89.55" for ages 0 to 2 and "Baseline mean 87.5948 89.5510 89.8793" for ages 3 to 5 (standard estimator, overall, cognitive, emotional).

## Deterministic Forensic Verification

Three checks were sealed, one for each standard-estimator outcome (overall, cognitive, emotional). Each check uses the printed subgroup counts and baseline means from Table 4 and tests whether their count-weighted average matches the printed Table 3 total.

Printed values: subgroup counts, subgroup baseline means, and total counts and means. Derived values: the count-weighted means and their rounding intervals, computed by the auditor. Figure-read values: none.

For the overall outcome, the subgroup counts sum to 1,716, which equals the printed total. The count-weighted mean is 87.7374 (derived). Its rounding interval given the printed subgroup means is 87.7354 to 87.7395 (derived). The printed total of 87.73 has an interval of 87.725 to 87.735. The two intervals do not overlap: the lowest possible weighted mean lies 0.0004 above the upper edge of the printed interval (derived). The sealed check uses the tool tolerance of two times the rounding half-width (0.01), so it passes. This 0.0004 gap is below the 0.2-point threshold in the audit rules and is recorded here as a discrepancy that was not counted.

For the cognitive outcome, the subgroup counts sum to 1,627, which equals the printed total. The count-weighted mean is 90.3162, with a rounding interval of 90.3141 to 90.3183 (derived). The printed total of 90.31 has an interval of 90.305 to 90.315, and the two overlap.

For the emotional outcome, the subgroup counts sum to 1,536, which equals the printed total. The count-weighted mean is 89.7479, with a rounding interval of 89.7459 to 89.7499 (derived). The printed total of 89.75 has an interval of 89.745 to 89.755, and the two overlap.

The three checks rest on the assumption that the printed baseline means are unweighted sample means. Table 1 labels its means as weighted, but Tables 3 and 4 do not state a weighting scheme. The reconciliation is consistent with the unweighted reading.

Separately, the effect sizes in SD units printed in Table 3 and Table 7 equal the printed coefficient divided by the matching standard deviation from Table 1, rounded to two decimals. This holds for all 24 printed effect-size cells in those two tables (derived). No check type in the audit schema covers this ratio, so it is reported here and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arithmetic path from the two printed age-subgroup rows to the printed Table 3 total for the standard overall outcome. The gap in that check is driven by a single rounding step. If the ages 0 to 2 baseline mean were printed as 87.94 instead of 87.95, the count-weighted mean would be 87.7334 (derived), which falls inside the printed total's interval. The change is 0.01 point in one printed subgroup mean, so it is a rounding-scale difference and was not counted.

The stacked estimator does not reconcile in the same way. Its age-subgroup counts sum to 4,977, 4,712, and 4,485 for the overall, cognitive, and emotional outcomes. The printed totals are 4,998, 4,733, and 4,508, so the gaps are 21, 21, and 23 observations (derived). The count-weighted subgroup baseline means are 87.5144, 90.2121, and 89.6238 (derived), against printed totals of 87.49, 90.15, and 89.64. To close the gap, the 21 or 23 observations missing from the subgroup rows would need baseline means of about 81.7, 76.2, and 92.8 respectively (derived). These values are not impossible, but the paper does not say which observations are missing, so the gap cannot be assigned to a cause.

## Falsification Checks & Alternative Explanations

Each sealed check uses the methods sentence on the NLSY79 sample as its methods quote. The checks test arithmetic consistency between printed subgroup rows and printed totals. They do not test the regression coefficients, the standard errors, or the causal design.

Alternative explanations for the stacked-estimator count gap include: observations without a recorded child age that are counted in the totals but absent from the age-subgroup rows; differences in how the stacked samples were built, since the text describes stacks by treatment year and control states dropped as counterfactuals; and differences in the age variable used for the stacked sample. The paper does not disclose which, if any, applies. Because none can be confirmed from the printed values, the gap is recorded as a discrepancy and left out of the checks.

Other printed features were noted but not counted. The Table 4 baseline means and coefficients use mixed decimal places (for example 87.5948 and -4.078), which is a formatting pattern. The Table 2 bracketed p-values were not recomputed, because the degrees of freedom for the state-clustered inference are not printed. The Table 5 and Table 6 "p value for difference" entries were not recomputed, because the covariance between the interacted terms is not printed. The Table 4 age-subgroup effect sizes use standard deviations that are not printed, so they were not checked against Table 1.

## Limitations & Scope of Verdict

The verdict covers three arithmetic checks on printed subgroup counts and baseline means for the standard DD estimator in Tables 3 and 4. It does not confirm any regression coefficient, standard error, p-value, or significance star. The stacked-estimator count gap is unresolved and is the one item a reviewer with access to the paper's data appendix could settle. The precheck counted one supplement file, which was not reviewed. The verdict is limited to printed values and does not extend to the underlying NLSY79 microdata, which is described in the paper as restricted.

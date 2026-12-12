# Audit Report: The impact of pharmaceutical innovation on the burden of disease in Canada, 2000-2016.

- Work ID: `appl-pmc6698939`
- Track: `applied-econ`
- DOI: `10.1016/j.ssmph.2019.100457`
- PMCID: `PMC6698939`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc6698939` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6698939&retmode=xml` (SHA-256: `370824d2da433905f50c9834af3f4afd3a53209253ba8e1825a21311c29bd146`)

The target is a single-author econometric paper, "The impact of pharmaceutical innovation on the burden of disease in Canada, 2000-2016," published in SSM - Population Health (DOI in the header). The model is a first-difference regression of the 2000 to 2016 change in log disease burden on the change in log cumulative drug launches, estimated for each lag k from 0 to 20 years. The printed tables are Table 1 (DALYs lost and population by age group), Table 2 (lag estimates for DALYs, YLLs and YLDs), Table 3 (lag estimates for discharges and average length of stay), and Appendix Tables 1 to 4 (cause-level rates, cause-level chemical substance counts, discharges and length of stay, and a semi-logarithmic variant of the Table 2 model). Metadata lists Merck Canada Inc as a funder; no check in this audit depends on funding.

Values in this report are printed unless marked derived. Derived values were computed in scratch files from printed values only. No figure was read; the precheck counted eight figures, and none of them enters a check.

## Audited Claims & Verbatim Quotes

Claim A: Table 1 population counts by age group sum to the printed 2000 and 2016 totals (30,735 and 36,291 thousand). Claim B: three printed lag estimates in Tables 2 and 3 have t statistics and p-values consistent with their printed standard errors and sample sizes. The methods paragraphs state that the regressions are weighted least squares. Each claim is located by a verbatim source_locator in proof.json, produced by the desk.py quote command against the cached JATS XML.

The regression tables in this paper report N as a count of diseases, and the model in equation (4) has two estimated parameters, an intercept and the slope beta k. The degrees of freedom of each row are therefore N minus 2, which is a methodological consequence of the stated specification rather than an assumption. The methods text, which the audit quotes, states that equation (4) and equations (6) and (7) are estimated by weighted least squares.

## Deterministic Forensic Verification

Chk-1 (contingency) entered the Table 1 population counts for seven age groups in 2000 and in 2016, with the printed totals as row totals. Derived sums are 30735 and 36291, which match. Verdict REPRODUCED_CLEAN.

Chk-2 (nhst, t) tested the lag 9 DALY estimate, with printed t of -3.51 and p of 0.001 and df of 122. Derived t is -3.520, with a rounding range of -3.552 to -3.490. Derived two-tailed p is 0.00063, with a range of 0.00054 to 0.00067, which rounds to the printed 0.001. Verdict REPRODUCED_CLEAN.

Chk-3 (nhst, t) tested the lag 0 DALY estimate, with printed t of -2.44 and p of 0.016 and df of 131. Derived t is -2.432, with a rounding range of -2.447 to -2.418. Derived two-tailed p is 0.01602, with a range of 0.01574 to 0.01699, which rounds to the printed 0.016. Verdict REPRODUCED_CLEAN.

Chk-4 (nhst, t) tested the lag 3 average length of stay estimate, with printed t of -3.36 and p of 0.001 and df of 59. Derived t is -3.371, with a rounding range of -3.389 to -3.353. Derived two-tailed p is 0.00137, with a range of 0.00126 to 0.00140, which rounds to the printed 0.001. Verdict REPRODUCED_CLEAN.

Wider arithmetic scan, not counted as checks. Across the 126 regression rows in Tables 2 and 3 and Appendix Table 4, each printed t value lies inside the rounding range of its printed estimate divided by its printed standard error, each printed p value lies inside the rounding range implied by df of N minus 2, and each printed product column (estimate times mean regressor) matches the product of the printed values within rounding. Across the 201 cause rows of Appendix Table 1, each printed DALY value equals its printed YLL plus YLD within 0.1. Three one-decimal roundings can differ by up to 0.15 in total, the largest observed gap is 0.1, which occurs in several rows (for example 2016 all causes, where 21,463.0 is printed against 11,121.2 plus 10,341.9, or 21,463.1) and lies inside the rounding allowance.

Cross-table consistency, derived and not counted as checks. The Table 1 total DALY rate of 25.1 per 100 in 2000 and 24.5 in 2016 reproduces from the printed counts. The age-standardized rates in Table 1 (25.1 and 21.5) match Appendix Table 1 all-cause DALYs of 25,087.3 and 21,463.0 per 100,000 after dividing by 1,000. The printed 14 percent decline in age-standardized DALYs equals 1 minus 21,463.0 over 25,087.3, which is 14.4 percent. The share of population aged 60 and over, printed as 17 percent in 2000 and 23 percent in 2016, derives from the printed counts as 16.7 and 22.9 percent. The text states that drug launches reduced 2016 DALYs by 2.31 million, which the audit reads as 21 percent of the counterfactual total; the derived share is 2.31 over (8.896 plus 2.31), or 20.6 percent.

Printed-value discrepancies not counted. The text states that excluding one disease reduced beta 15 by 36 percent, from -0.414 to -0.265. The derived reduction is 36.0 percent, which matches. The 2016 Table 1 rate for ages 0 to 4 is printed as 11.1. Exact counts give 11.042, but the integer rounding of the thousands counts allows a range of 11.011 to 11.070 that overlaps 11.05 to 11.15, so the printed value is within rounding and was not counted. The Table 1 DALY sums differ from the printed totals by one (2000) and two (2016) units, which is consistent with seven rounded cells each within 0.5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used in this audit: printed tables and methods text, the deterministic kernels, and the verdict. Derived values are computed from printed values only.

Sensitivity of the nhst checks: the p-value is computed with df equal to N minus 2. Under a different df, for example N minus 10, the derived p-values for the three regression rows change by less than the printed rounding unit. For chk-2, df of 114 gives 0.00064 and df of 122 gives 0.00063, both of which round to 0.001. For chk-4, df of 51 gives 0.00148 and df of 59 gives 0.00137, both of which round to 0.001. The printed p-values therefore do not depend on the exact df assumption at the printed resolution.

Sensitivity of the contingency check: a change of one thousand in any population cell changes a printed row total by one thousand, which is detectable because the printed totals are exact integers.

Counterfactual for the printed t statistics: for chk-3, a t of -2.44 at df 131 gives p of 0.016. A t of -2.40 would give a p of 0.018, so the printed p of 0.016 pins the t statistic to roughly the printed value within rounding. This is derived from the t distribution, not read from a figure.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the printed t and p values come from a different degrees-of-freedom convention, such as robust standard errors with a different df. The sensitivity analysis above shows that the printed p values match across the plausible df range N minus 10 to N minus 2 at the printed resolution, so the check does not depend on this choice.

Alternative explanation 2: the Table 1 rate of 11.1 for ages 0 to 4 reflects a different denominator. The population counts in thousands are integers, so the rate range is bounded by integer rounding, and 11.1 lies within that range. No inconsistency is established.

Alternative explanation 3: the cross-table agreement is coincidental. The age-standardized rates in Table 1 and the all-cause rates in Appendix Table 1 both use the printed counts and both reproduce at one decimal, which is consistent with a common source. The audit does not establish the source of the figures beyond the printed values.

Each REPRODUCED_CLEAN check carries a methods_quote falsification field, and each was located with the desk.py quote command.

## Limitations & Scope of Verdict

The audit covers Tables 1 to 3 and Appendix Tables 1 to 4 as printed in the cached JATS full text, with the methods and results paragraphs quoted in the checks. The eight published figures were not read, and the drug-launch counts, the regression inputs, and the cumulative drug series behind equation (4) were not available, so the coefficients cannot be re-estimated. The checks test the arithmetic internal to the printed tables: the sums, the t and p algebra, the product column, and cross-table rate conversions. They do not test the causal interpretation, the choice of weights, the disease classification, the sample construction, or the counterfactual simulations in the text, such as the 2.31 million DALY and the 16 percent hospital stay figures, whose inputs are not printed. The verdict REPRODUCED_CLEAN means four deterministic checks passed within the stated rounding bounds, and that the wider scans found no inconsistency within rounding.

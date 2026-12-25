# Audit Report: Household Income and Children's Unmet Dental Care Need; Blacks' Diminished Return.

- Work ID: `appl-pmc6023279`
- Track: `applied-econ`
- DOI: `10.3390/dj6020017`
- PMCID: `PMC6023279`
- Journal: Dentistry journal

## Target Work & Canonical Source Anchors

- `pmc_pmc6023279` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6023279&retmode=xml` (SHA-256: `44ffbf8e96690612325ce25f240d0fe1c677060f8f1d70fdbcf21f4221a0bcba`)

The target is a cross-sectional analysis of the 2003 National Survey of Children's Health, restricted to non-Hispanic White and non-Hispanic Black children. The methods state that the data were analysed with survey weights and Taylor-series variance estimation, that "all percentages and means reported in this study are weighted", and that logistic regression models reported odds ratios (OR), 95% confidence intervals (CIs) and p values. Precheck found four JATS tables and no supplement, no trial registration, no retraction notice and no external scrutiny flags. No unweighted sample sizes are printed beside Tables 1 and 2.

## Audited Claims & Verbatim Quotes

The auditable content is the set of logistic-regression odds ratios in Table 3 (pooled sample, Models 1 and 2) and Table 4 (White and Black families, Models 3 and 4). Each printed OR, 95% CI and p value was quoted from the JATS source with `desk.py quote` and then tested as a separate row. The quote for the methods is "From logistic regression models, odds ratios (OR), 95% confidence intervals (CIs), and p values were reported". The row-level quotes are stored in `proof.json` as `source_locator` objects, each with its anchored numbers.

## Deterministic Forensic Verification

Rows run: 27. Rows sealed as substantive checks: 27. Every check is a `table_ratio_and_subgroup` check in the `log_ratio_ci_midpoint` mode with `ratio_kind` OR, `ci_level` 0.95, `decimals` 2 and `p_decimals` 3. Each check tests two things: whether the printed OR sits at the log-scale midpoint of its printed CI within the half-unit rounding tolerance, and whether the printed p agrees with the interval. Each OR is one printed statistic, so no OR is counted twice.

The verifier returned REPRODUCED_CLEAN for every row. I also computed the rounding bounds myself, outside the kernel. For each row I varied the printed OR and both CI bounds by plus or minus half a unit in the second decimal, then recomputed the log-scale midpoint and the Wald p implied by the interval. The printed value falls inside the reachable range in all 27 rows. Seven rows need the rounding allowance to reach the printed value, and they are listed below.

Rows that depend on rounding (values derived by me from the printed bounds; ranges cover every combination of unrounded values that keeps the odds ratio at the log-scale midpoint):

- Table 3, Model 1, Uninsured (OR 1.49, CI 1.19 to 1.88, p below 0.001). The midpoint of the printed bounds is 1.496, which rounds to 1.50. The rounding range of the bounds includes values that round to 1.49.
- Table 3, Models 1 and 2, Child Age (OR 0.98, CI 0.97 to 1.00). The Wald p from the printed bounds is about 0.009, against printed p values of 0.041 and 0.039. The interval is narrow, so rounding matters a great deal: the range is about 0.003 to 0.14, which contains both.
- Table 3, Model 1, Female (OR 0.90, CI 0.78 to 1.02, p 0.106). The Wald p from the printed bounds is about 0.124. The range is about 0.103 to 0.110, which contains the printed value.
- Table 4, Model 4, Child Age (OR 1.02, CI 0.99 to 1.06, p 0.115). The Wald p from the printed bounds is about 0.256. The range is about 0.104 to 0.273, and the printed value lies near its lower end.
- Table 4, Model 4, More than high school (OR 0.45, CI 0.27 to 0.77, p 0.004). The Wald p from the printed bounds is about 0.0028. The range is about 0.0030 to 0.0038, whose upper part rounds to 0.004.
- Table 4, Model 4, Poverty status (OR 0.92, CI 0.87 to 0.97, p 0.001). The Wald p from the printed bounds is about 0.0027. The range is about 0.0007 to 0.0053, whose lower part rounds to 0.001.

No row fails the kernel. All of the rows above are inside the rounding tolerance, so none is a finding.

Table 1 percentages and means are survey-weighted, so they were not used as conservation checks. As an observation only, the implied all-family mean of poverty status, computed from the printed race shares and the printed White and Black means, lies between 5.392 and 5.402 over the rounding bounds. The printed all-family value is 5.39. The overlap is narrow, and the weights are survey weights, so the comparison is not a deterministic check and I did not seal it. The child-age comparison gives 9.164 to 9.174 against a printed 9.17, which is consistent. Row sums in Table 1 (for example White 82.81 plus Black 17.19 equals 100.00) are partition sums and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual mechanism for an OR row is simple. If the printed OR moved to the log-scale midpoint of its CI, the row would be internally consistent. The sensitivity test perturbs each printed value by its own half-unit rounding interval, so a row is flagged only if no combination of values within those intervals reproduces the printed OR, the CI and the p together. All 27 rows have such a combination. The values in the list above are derived from the printed numbers and the rounding bounds. None of them is a value read from a figure image. No figure was printed in the source, so no value was read from an image.

## Falsification Checks & Alternative Explanations

The methods statement that the models are survey-weighted logistic regressions was used as the methods quote for each check, because the kernel's CI midpoint test does not depend on the weighting. A different weighting or a different variance estimator would change the standard errors and the p values, so the Wald p comparison above is a test against the printed interval only. If the authors used design-based variance estimates with a different degrees-of-freedom convention, the implied p values would shift. The methods do not state the degrees of freedom, so the p-value comparison uses the normal reference only. A rerun under a t reference would not change the OR-midpoint results.

Alternative explanations for the rows near a threshold are rounding of the printed bounds, rounding of the odds ratio itself, and asymmetric interval construction. The methods do not state an asymmetric interval method, so the symmetric log-scale midpoint is the default. The check does not depend on the sample size, which is not printed for these models.

## Limitations & Scope of Verdict

The verdict covers the 27 odds ratios in Tables 3 and 4. It does not cover the regression coefficients, the sample sizes, the descriptive percentages in Table 1, the correlations in Table 2, or any claim in the abstract or text, which were recorded in the examination inventory as explained or untested. No sample sizes are printed for the models, so no count-based conservation test was possible. The paper's survey weights, the design-based standard errors and the degrees of freedom are not reproduced here. The verdict is REPRODUCED_CLEAN for the printed odds ratios at the stated rounding, and it is not a statement about the substantive conclusions of the paper.

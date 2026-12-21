# Audit Report: Impacts of two-year multisectoral cash plus programs on young adolescent girls' education, health and economic outcomes: Adolescent Girls Initiative-Kenya (AGI-K) randomized trial.

- Work ID: `appl-pmc8613919`
- Track: `applied-econ`
- DOI: `10.1186/s12889-021-12224-3`
- PMCID: `PMC8613919`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC8613919 (source id `pmc_pmc8613919`), retrieved for this bundle and hashed in `source_snapshot.json`. The paper reports a two-year follow-up of a randomized trial in Kibera and Wajir, Kenya, with four study arms (V-Only, VE, VEH, VEHW) and analytical samples of N = 2190 (Kibera, Tables 2 and 4) and N = 1909 (Wajir, Tables 3 and 5). The paper contains five printed tables. Table 1 reports program uptake by site and arm, with an Overall column. Tables 2 and 3 report baseline balance. Tables 4 and 5 report intent-to-treat estimates with 95% confidence intervals. Precheck found no retracted references, no PubPeer or editorial flags, and no registered trial numbers in the source. The only scope for this audit is the printed tables and the table footnotes.

## Audited Claims & Verbatim Quotes

The footnote to Table 1 defines the Overall column as "Overall average across applicable study arms (VEH and VEHW for health intervention and VEHW for wealth creation intervention)". This sentence is the methods quote used in every sealed check. It defines the denominator for the Overall values. For the education rows, which the footnote does not name, the applicable arms were taken to be VE, VEH and VEHW, because the V-only arm is printed as 0.0 for every education row. The Table 1 Overall N values (2390 Kibera, 2147 Wajir) include V-only and are not used as denominators; the sealed checks use the sum of the applicable arm sizes instead.

The sealed checks cover the 14 Table 1 Overall rows with two or three applicable arms (4 education rows and 3 health rows, each at two sites). The four wealth-creation rows have only one applicable arm (VEHW), so their Overall value equals the VEHW value by construction. The printed values confirm this for all eight wealth-creation cells (for example Kibera financial education meetings 10.5 and 10.5; Wajir savings incentive 83.6 and 83.6). These eight cells were not run as kernel checks because the kernel requires two or more subgroups.

## Deterministic Forensic Verification

Fourteen subgroup weighted-mean checks were run with the `subgroup_weighted_mean_conservation` mode of `table_ratio_and_subgroup`. Each row was run at both sites, so no site or row was run selectively. All 14 returned REPRODUCED_CLEAN. The n-weighted means derived from the printed arm values fall within the printed rounding interval, or overlap it when the arm rounding is taken into account. For example, Kibera cash transfers received (out of 12) gives a derived weighted mean of 9.4972 against a printed Overall of 9.5, and Wajir health and life skills group meetings gives 25.9326 against a printed 26.0, with derived rounding bounds [25.883, 25.983] that overlap the printed rounding interval [25.95, 26.05]. Full values are in the `counterfactual_summary` of each check.

The table-difference identities in Tables 4 and 5 were checked outside the kernel. The kernel has no mode for differences of regression estimates, so these identities are not sealed as checks. For each of the 21 Table 4 rows and 18 Table 5 rows, the three difference columns (VEH vs VE, VEHW vs VE, VEHW vs VEH) were compared with the differences of the printed estimates. Every comparison falls within the 0.0015 bound implied by three-decimal rounding of both operands. Table 1 N values reconcile to the arm sums (2390 and 2147). Table 2 and Table 3 sample-by-arm counts reconcile to N = 2190 and N = 1909. These sums were derived by hand, and no kernel verdict was assigned to them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown in the diagram is the one used by the sealed checks. Printed arm means and arm sizes are combined by n-weighting over the applicable arms, and the result is compared with the printed Overall value under the rounding interval implied by one decimal place. The sensitivity of each check to the applicable-arm assumption was examined by also computing the 4-arm (V-only included) mean for the education rows. Those values are far from the printed Overall (for example, Kibera cash transfers, a 4-arm mean of about 7.1 against a printed 9.5), so the printed Overall column is consistent only with the three-arm reading. No counterfactual value was needed for any check, because every check reproduced.

The kernel tolerance for this mode is 2 times the half-unit of the printed decimal. Under that tolerance, Kibera school fee payments gives a derived mean of 4.933 against a printed 5.0, a gap of 0.067. The exact interval test also passes for this row, so it reproduces under both tests. Every sealed row also satisfies the exact interval test, so the kernel tolerance is not the sole basis for any check.

## Falsification Checks & Alternative Explanations

The main alternative explanation for an Overall value that does not match the three-arm or two-arm weighting is a different denominator, such as the full sample including V-only, or a denominator based on the number of girls with non-missing data. Both alternatives were examined. The full-sample alternative fails for education rows, and it is ruled out by the footnote. A non-missing-data denominator is not disclosed and cannot be tested from printed values, so it is recorded as an open assumption rather than a finding.

Several printed values sit close to a threshold. They are listed here as observations. In Table 4, the Kibera VEHW vs VE estimate for gender equitable attitudes is 0.114 with a printed asterisk (single star, p < 0.05) and a CI of [0.00, 0.23], so its p-value is near 0.05. In Table 4, the Kibera VEHW estimate for experienced violence is -0.059 with a single star and a CI of [-0.12, 0.00]. In Table 5, the Wajir SRH knowledge estimate for VE is 0.344 with a single star and a CI of [0.08, 0.60]; the p-value implied by the CI is about 0.008 to 0.011, so the star level sits at the 0.01 boundary. These are containment-level observations. Standard errors are not printed, so they were not tested as substantive checks.

The Table 5 Wajir wealth-creation summary index has a printed VEHW estimate of 2.852 (CI 2.14 to 3.56), against 0.517 for the Kibera counterpart in Table 4. The components of that index are printed separately, but the index scale is not stated in the paper, and the value cannot be recomputed from the printed components. It is reported here as an observation for the reader, and no kernel verdict is assigned to it.

## Limitations & Scope of Verdict

This verdict covers only the printed numbers in Tables 1 to 5 and their footnotes in the PMC JATS XML. It does not cover raw data, the trial protocol, the statistical analysis plan, supplementary material, or the regression models beyond what is printed. No p-value, F-test or regression coefficient was recomputed from raw data, and none could be recomputed from printed means without standard errors. Figures were not used for any value. The 14 sealed checks establish only that the Table 1 Overall column is arithmetically consistent with its printed arm values and its footnote definition. They do not establish that the underlying program data are accurate, that the intent-to-treat estimates are correctly specified, or that the conclusions are supported. Four wealth-creation Overall cells are equal to their single applicable arm by construction and were not tested.

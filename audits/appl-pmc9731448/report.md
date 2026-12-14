# Audit Report: Measuring voluntary responses in healthcare utilization during the COVID-19 pandemic: Evidence from Taiwan

- Work ID: `appl-pmc9731448`
- Track: `applied-econ` (see `proof.json` work metadata)
- PMCID: `PMC9731448`
- Journal: PloS one (the table identifiers in the XML use the `pone.0271810` prefix)

## Target Work & Canonical Source Anchors

- `pmc_pmc9731448` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9731448&retmode=xml` (SHA-256: `36898d0a114c0fedeb8d94dff471312d94fa34073fa59a21bcb3bb8ac0907b92`)

The paper estimates how the 2020 COVID-19 outbreak in Taiwan changed outpatient visits and inpatient admissions per 100,000 population, separately for influenza-like illness (ILI) diseases and non-ILI diseases. The design is a county-by-week difference-in-differences with Poisson regression, using weekly data for 2014 to 2020. Table 1 gives summary statistics for the treated year (2020) and the untreated years (2014 to 2019), split into pre-outbreak weeks (the first three weeks of a year) and post-outbreak weeks. Table 2 reports incidence-rate ratios (IRR) for the 2020 post-outbreak coefficient, and Table 3 reports IRRs for the pandemic period and the COVID-free period. Each table cell gives the IRR and a 95 percent confidence interval in square brackets.

The audit used only the cached JATS full-text XML for the anchor above. The XML contains three tables and seven figures. Figure readings, the supplementary S2 File coefficient tables, and the linked code repository flagged by the precheck were not used in any check.

## Audited Claims & Verbatim Quotes

The text states several IRR-based percentages in the Results. Each was compared with the printed IRR and CI in the tables. The verified quotes used are as follows.

For Table 2, Panel A, column 8, the text reads: "The estimate in Column (8) of Panel A indicates that the COVID-19 outbreak reduced total inpatient admissions by 4% (IRR = 0.96, 95% CI 0.90 to 1.01)." For Panel B, column 8, the text reads: "Compared to the trend in previous years, the number of ILI admissions declined by 40% (IRR = 0.6, 95% CI 0.54 to 0.68) during the pandemic period in 2020 (see Panel B)." For Table 3, Panel A, column 4, the text reads: "total outpatient visits during the pandemic period in 2020 significantly decreased by 19% (IRR = 0.81, 95% CI 0.78 to 0.85)." For Table 3, Panel A, column 8, the text reads: "the COVID-19 outbreak did indeed significantly reduce total inpatient admissions by 10% (IRR = 0.9, 95% CI 0.84 to 0.95)."

Each percentage in these quotes equals one minus the printed IRR, and the printed IRR and CI in each quote match the table cell. The methods paragraph states the standard error approach: "Throughout our analysis, we use the multiway clustering approach proposed by Cameron, Gelbach, and Miller [ 59 ] to calculate standard errors clustered at both the year-week and the county levels." The table footnotes state the same clustering and the 95 percent CI convention.

## Deterministic Forensic Verification

Eight IRR cells were checked with the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode. The printed inputs are the ratio and the two CI bounds, each to two decimals, with ci_level 0.95. The kernel tests whether the geometric midpoint of the CI, which is the implied log-scale ratio under symmetric Wald intervals, can equal the printed ratio once each printed value is allowed its rounding half-unit of 0.005. Each derived value below is computed from the printed bounds.

- Table 2, Panel A, column 4: printed 0.87, CI [0.84, 0.90]. Derived geometric midpoint 0.8695. Feasible range 0.8645 to 0.8745 overlaps the printed rounding bin [0.865, 0.875).
- Table 2, Panel A, column 8: printed 0.96, CI [0.90, 1.01]. Derived 0.9534. Feasible range 0.9484 to 0.9584 overlaps the bin [0.955, 0.965) only from 0.9550 upward.
- Table 2, Panel B, column 8: printed 0.60, CI [0.54, 0.68]. Derived 0.6060. Feasible range 0.6009 to 0.6110 overlaps the bin [0.595, 0.605) from 0.6009 to 0.6050.
- Table 2, Panel C, column 8: printed 0.98, CI [0.92, 1.05]. Derived 0.9829. Feasible range 0.9778 to 0.9879 overlaps the bin [0.975, 0.985).
- Table 3, Panel A, pandemic period, column 4: printed 0.81, CI [0.78, 0.85]. Derived 0.8142. Feasible range 0.8092 to 0.8193 overlaps the bin [0.805, 0.815).
- Table 3, Panel A, pandemic period, column 8: printed 0.90, CI [0.84, 0.95]. Derived 0.8933. Feasible range 0.8883 to 0.8983 overlaps the bin [0.895, 0.905) only from 0.8950 upward.
- Table 3, Panel B, pandemic period, column 8: printed 0.59, CI [0.51, 0.69]. Derived 0.5932. Feasible range 0.5882 to 0.5983 overlaps the bin [0.585, 0.595).
- Table 3, Panel C, pandemic period, column 8: printed 0.92, CI [0.86, 0.98]. Derived 0.9180. Feasible range 0.9130 to 0.9231 overlaps the bin [0.915, 0.925).

All eight cells pass. The kernel is a feasibility test with a coarse tolerance, so a pass shows only that the printed ratio and CI can coexist under rounding. It does not confirm a tight match.

Table 1 outcome components were checked as additive subgroups. Each printed total equals the sum of its ILI and non-ILI components within 0.01, the rounding limit for two-decimal printed values. For example, outpatient visits in the 2020 pre-outbreak period are 2,745.49 + 18,941.15 = 21,686.64, which matches exactly. These additive identities were verified by hand and are not counted as checks, because no kernel mode for additive counts is available for non-integer rates.

The Table 1 observation counts are 66 + 1,078 + 396 + 6,468 = 8,008, which matches the Observation row of Table 2. This is a count reconciliation without printed percentages, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the implied percentage change from each printed IRR. The percentage change equals one minus the IRR, so a printed IRR of 0.81 implies a 19 percent decline, and the text reports 19 percent. Applying the same conversion to the other IRRs quoted in the text gives 40 percent (IRR 0.60), 10 percent (IRR 0.90), 41 percent (IRR 0.59), 39 percent (IRR 0.61), 8 percent (IRR 0.92), and 9 percent (IRR 0.91). Each of these conversions matches the text, so these are consistent statements rather than separate checks.

The sensitivity of each conversion to rounding is about plus or minus 0.5 percentage points, because each IRR is printed to two decimals. No percentage in the text falls outside that window for the IRRs checked here.

Two text statements do not match the table cell they describe. The Discussion of non-ILI diseases states a 13 percent reduction in outpatient visits. The non-ILI outpatient cell in Table 2, Panel C, column 4 is 0.90, which is a 10 percent reduction. The 13 percent figure matches the all-disease outpatient cell in Table 2, Panel A, column 4, which is 0.87. The same paragraph states an insignificant 4 percent decrease in non-ILI inpatient admissions. The non-ILI inpatient cell in Table 2, Panel C, column 8 is 0.98, a 2 percent decrease. The 4 percent figure matches the all-disease inpatient cell in Panel A, column 8, which is 0.96. These are recorded as discrepancies and not counted, because the paper's supplementary coefficient tables were not available to resolve which specification the sentences refer to.

## Falsification Checks & Alternative Explanations

The methods_quote for each REPRODUCED_CLEAN check is the verified sentence stating the two-way clustered standard error method. The main alternative explanation tested is that the printed CIs were built from a non-symmetric method, such as a bootstrap or an asymmetric profile interval. If that were the case, the log-scale midpoints would not be expected to sit near the printed ratios. All eight cells remain feasible under rounding, which is consistent with the symmetric Wald construction the methods describe. The kernel's asymmetric_method_disclosed flag was left false, so the asymmetry test was applied to every cell.

A second alternative is that the Table 3 interval for Panel C, pandemic period, column 5 is printed as [0.91, 0.91]. This interval has zero width at two decimals while its point estimate is 0.91. A narrow interval rounds to this form whenever both true limits lie in [0.905, 0.915), which a Poisson model fitted to 8,008 observations can produce; the neighbouring column 5 intervals are also only 0.01 wide ([0.88, 0.89] in Table 3 Panel A and [0.97, 0.98] in Table 2 Panel C). The printed cell is therefore consistent with rounding and is not treated as an error. It was not sealed as a check because a degenerate printed interval gives the midpoint test almost no power, and it is recorded here as an observation rather than a discrepancy.

A third alternative is that the non-ILI percentages in the Discussion refer to a specification in S2 File, which was not part of the cached source. That is the reason those two sentences are not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed values and text in the cached JATS XML. The audit did not re-estimate the Poisson models, because the county-by-week microdata are not in the paper and were not part of the cached source. It did not verify the robust standard errors, the population weights, or the fixed-effect structure. The figure readings in the Results, such as the 30 to 65 percent declines in Figure 2, were not used. The supplementary S2 File tables of raw coefficients, the Figure A4 mask data, and the linked code repository were not examined.

The four checks in the Table 2 and Table 3 sets were chosen because the text cites them. The remaining cells were not sealed as checks, and the feasibility results above apply only to the eight sealed cells. The REPRODUCED_CLEAN verdict states only that these eight printed IRR and CI pairs are consistent under rounding, and that the Table 1 components and Table 1 counts reconcile to their printed totals. It does not assess the causal design, the choice of covariates, or whether the estimates are correct. No statement about intent or character is made or implied.

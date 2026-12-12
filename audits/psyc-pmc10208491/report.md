# Audit Report: Primary and reproductive healthcare access and use among reproductive aged women and female family planning patients in 3 states.

- Work ID: `psyc-pmc10208491`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0285825`
- PMCID: `PMC10208491`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target paper reports descriptive results from two cross-sectional surveys in each of Arizona, Iowa and Wisconsin, fielded between 2018 and 2021. One survey is the Survey of Women (SoW), a representative sample of female residents aged 18 to 44. The other is the Family Planning Clinic-Site Survey (FPCP), a sample of patients seeking family planning care at publicly funded sites. The canonical source is the PMC JATS record, anchored as `pmc_pmc10208491` (`jats_xml`) with SHA-256 `3f4c0195bb3cffd1b1fc113723bddbaf0e17bcf3c7cb8d62d7ecbfda27d6b3fd`.

The printed analytic sample sizes in the Methods are 2,313 (Iowa SoW), 2,026 (Arizona SoW) and 2,004 (Wisconsin SoW) for the SoW, and 1,224 (Iowa), 1,751 (Arizona) and 2,165 (Wisconsin) for the FPCP after restriction to ages 18 to 44. The only table of inferential statistics is Table 4, which reports crude and adjusted odds ratios (ORs) for uninsured versus insured respondents, with 95% confidence intervals, for each of the six state-by-survey populations. The Data Availability statement says the underlying survey data are restricted to approved researchers, so no microdata were available to this audit and no regression was re-estimated.

## Audited Claims & Verbatim Quotes

The audited claims are the twelve printed ORs in Table 4 and their confidence intervals. The first printed row of the table, as extracted by the quote tool from the table wrap `pone.0285825.t004`, reads: "Arizona 2.0 (1.2 - 3.1) 2.0 (1.3 - 3.1) 2.8 (1.5 - 4.9) 2.2 (1.2 - 4.1)". The Iowa row reads "Iowa 3.4 (2.0 - 5.9) 3.6 (2.0 - 6.2) 3.8 (1.9 - 7.4) 3.4 (1.4 - 8.2)" and the Wisconsin row reads "Wisconsin 1.7 (0.9 - 3.0) 1.4 (0.8 - 2.6) 4.8 (2.5 - 9.3) 4.3 (2.2 - 8.2)". The column order in the printed table is FPCP crude OR, FPCP adjusted OR, SoW crude OR, SoW adjusted OR.

The Methods state that the associations were estimated with logistic regression for each survey, with listwise deletion for the adjusted models, and that the analysis used the Stata svy command. The Methods do not state that any asymmetric interval method (for example profile likelihood or exact intervals) was used. The Results text states that uninsured respondents had greater crude odds in every population except Wisconsin FPCP patients, and that the significant bivariate associations held after adjustment.

The Results text also states several ranges that were compared with Tables 1 and 2. These comparisons are reported in the falsification section and are not counted as checks.

## Deterministic Forensic Verification

Each of the twelve printed ORs was checked with the `table_ratio_and_subgroup` kernel in mode `log_ratio_ci_midpoint`, using one decimal place for the printed values and a 95% level. For a logistic-model OR with a symmetric log-scale interval, the geometric mean of the two bounds should equal the OR up to rounding. All twelve checks returned REPRODUCED_CLEAN, meaning no anomaly was flagged. The printed table gives no p-values, so the confidence-interval versus p-value decision check did not run.

- Arizona FP crude: printed OR 2.0 (95% CI 1.2 to 3.1); derived geometric midpoint 1.929; midpoint range under one-decimal bound rounding 1.873 to 1.984; the two intervals overlap: yes.
- Arizona FP adjusted: printed OR 2.0 (95% CI 1.3 to 3.1); derived geometric midpoint 2.007; midpoint range under one-decimal bound rounding 1.953 to 2.062; the two intervals overlap: yes.
- Arizona SoW crude: printed OR 2.8 (95% CI 1.5 to 4.9); derived geometric midpoint 2.711; midpoint range under one-decimal bound rounding 2.652 to 2.770; the two intervals overlap: yes.
- Arizona SoW adjusted: printed OR 2.2 (95% CI 1.2 to 4.1); derived geometric midpoint 2.218; midpoint range under one-decimal bound rounding 2.158 to 2.278; the two intervals overlap: yes.
- Iowa FP crude: printed OR 3.4 (95% CI 2.0 to 5.9); derived geometric midpoint 3.435; midpoint range under one-decimal bound rounding 3.377 to 3.492; the two intervals overlap: yes.
- Iowa FP adjusted: printed OR 3.6 (95% CI 2.0 to 6.2); derived geometric midpoint 3.521; midpoint range under one-decimal bound rounding 3.463 to 3.579; the two intervals overlap: yes.
- Iowa SoW crude: printed OR 3.8 (95% CI 1.9 to 7.4); derived geometric midpoint 3.750; midpoint range under one-decimal bound rounding 3.687 to 3.811; the two intervals overlap: yes.
- Iowa SoW adjusted: printed OR 3.4 (95% CI 1.4 to 8.2); derived geometric midpoint 3.388; midpoint range under one-decimal bound rounding 3.317 to 3.459; the two intervals overlap: yes.
- Wisconsin FP crude: printed OR 1.7 (95% CI 0.9 to 3.0); derived geometric midpoint 1.643; midpoint range under one-decimal bound rounding 1.584 to 1.702; the two intervals overlap: yes.
- Wisconsin FP adjusted: printed OR 1.4 (95% CI 0.8 to 2.6); derived geometric midpoint 1.442; midpoint range under one-decimal bound rounding 1.383 to 1.501; the two intervals overlap: yes.
- Wisconsin SoW crude: printed OR 4.8 (95% CI 2.5 to 9.3); derived geometric midpoint 4.822; midpoint range under one-decimal bound rounding 4.761 to 4.883; the two intervals overlap: yes.
- Wisconsin SoW adjusted: printed OR 4.3 (95% CI 2.2 to 8.2); derived geometric midpoint 4.247; midpoint range under one-decimal bound rounding 4.186 to 4.308; the two intervals overlap: yes.

The printed values are the ORs and interval bounds in Table 4. The derived values are the geometric midpoints and the rounding ranges, all computed by the kernel from those printed values. No figure image was read in this audit, so no value in this report comes from a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram plots each printed OR as a point with its printed 95% interval on a log scale. A symmetric log-scale interval places the point at the geometric midpoint of the bounds, so the diagram shows how far each printed point sits from the centre of its interval. The largest gap between the derived midpoint and the printed OR is 3.56% for the Arizona FP crude row, where the midpoint is 1.929 against a printed 2.0. The largest asymmetry statistic is 0.1499 standard errors, for the Arizona FP crude row. The kernel flags a row only when that statistic is at least 0.35 and the rounding intervals of the midpoint and the printed OR do not overlap. No row met both conditions, and all 12 of 12 rows have overlapping intervals.

The widest printed interval is the Wisconsin SoW crude row (printed 2.5 to 9.3) and the narrowest printed width is 1.8 (ties include the Arizona FP adjusted row, printed 1.3 to 3.1). These widths reflect the sample sizes in each population and are reported only as printed. Sensitivity to rounding was assessed by comparing the midpoint range with the printed-OR rounding interval, as shown in the per-row list above. A counterfactual reproduction of a printed OR would require a midpoint outside its rounding interval; none of the twelve rows requires one, so the printed ORs are the values that reproduce the printed bounds within one-decimal rounding.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that some rows were estimated with an asymmetric interval method. Such intervals would not be symmetric on the log scale, and a flagged row would then be benign. The Methods do not disclose such a method, and the kernel was run with the disclosure flag set to false. Every row passed the symmetry test regardless, so this explanation was not needed to clear any row.

The second alternative explanation is that survey-design standard errors could make the printed intervals asymmetric for reasons unrelated to rounding. Design-based standard errors for a logistic model still produce log-symmetric Wald intervals, and the printed values show no asymmetry above the kernel threshold.

Text-to-table comparisons were also run. These are listed as discrepancies and were not counted as defect checks, because no check type in the audit kernel set compares prose statements against printed tables.

- Patient-centered care. The Results text gives 49 to 58% for family planning site patients and 57 to 81% for statewide women. Table 2 gives site patients 57 to 81% (AZ 57, IA 81, WI 66) and statewide women 49 to 58% (AZ 49, IA 58, WI 57). The two population ranges appear swapped.
- Born outside the United States. The text gives 5% for Wisconsin women of reproductive age. Table 1 gives 8% for Wisconsin SoW and 5% for Wisconsin FPCP.
- Married. The text gives 43 to 46% for statewide women. Table 1 gives 43 to 48%. The text gives 11 to 27% for site patients; Table 1 gives 11 to 26%.
- American Indian or Alaska Native. The text gives 2% for Arizona site patients and fewer than 1% for all other populations. Table 1 gives 1% for Arizona site patients, 2% for Arizona SoW, and 1% for Wisconsin site patients.
- Unemployment. The text gives 5 to 18% unemployed across populations. Table 1 gives 3 to 18% (lowest is Wisconsin SoW at 3%).
- Analytic sample sizes. The FPCP sizes in the Methods are 1,224 (IA), 1,751 (AZ) and 2,165 (WI). Table 1 unweighted n is 1,226, 1,754 and 2,166, differences of 2, 3 and 1. The Iowa SoW size in the Methods is 2313; Table 1 gives 2331, a difference of 18.
- Iowa adjusted odds. The text says the odds for Iowa increased slightly after adjustment. Table 4 shows the FPCP OR rising from 3.4 to 3.6 and the SoW OR falling from 3.8 to 3.4.

The Results text range of 8% to 36% for time without insurance matches the derived range from the Table 1 None row (IA SoW 8%, AZ FP 36%), and was therefore not listed.

The discrepancies above may reflect differing denominators, weighting or table-versus-text drafting, and the audit cannot determine which. No reason is inferred from them.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the twelve Table 4 odds-ratio interval checks. Those checks test arithmetic symmetry on the log scale within one-decimal rounding. They do not test the regression estimates themselves, the covariate sets, the weighting, the standard errors, or the sample composition, because the microdata are restricted and the Methods do not print the coefficients.

Tables 1 through 3 report weighted percentages without printed weighted denominators, so percentages in those tables were not recomputed and do not contribute to the verdict. The text-to-table discrepancies listed in the falsification section are reported as unresolved and are not counted as findings. The supplementary material attached to the record was not examined in this audit.

The verdict is limited to the printed values in the cached JATS record as retrieved for this audit. It makes no claim about the underlying survey data or about the conclusions the authors draw from them.

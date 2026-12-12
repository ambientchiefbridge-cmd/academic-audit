# Audit Report: City-level impact of extreme temperatures and mortality in Latin America.

- Work ID: `nutr-pmc9388372`
- Track: `nutrition-epi`
- DOI: `10.1038/s41591-022-01872-6`
- PMCID: `PMC9388372`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text of PMC9388372, source id `pmc_pmc9388372`, retrieved from the NCBI E-utilities efetch endpoint. The recorded SHA-256 in `source_snapshot.json` is `9daf8b00099ee5b51d695093b71ac4dc6b29fb8d55f55c2ecac94a6eff308074`.

The study is a multi-city analysis of all-cause and cause-specific mortality associated with daily mean temperature in 326 Latin American cities. The Methods describe a two-stage design: city-specific distributed-lag conditional Poisson models, followed by a random-effects meta-regression across cities. Pooled relative risks (RR) are reported at the 5th and 95th percentiles of city-specific daily temperatures. Table 1 gives the city counts by country as printed: Argentina 28, Brazil 152, Central America 10, Chile 21, Mexico 92 and Peru 23. Summing these six rows gives 326, which matches the printed total (derived). The Central America row is a group of four countries (Guatemala, Panama, Costa Rica and El Salvador), so the rows cover nine countries (derived), matching the nine-country count in the study description.

The precheck recorded two tables, five figures, two supplementary files and two GitHub data-deposit links. The supplementary files, the GitHub repositories and the figure images were not fetched or read in this audit.

## Audited Claims & Verbatim Quotes

Three pooled relative risks and the excess death fraction (EDF) values in Table 2 were selected for recomputation.

1. Pooled RR at the city-specific 95th percentile, all ages: "was 1.057 (95% CI 1.049-1.067)."
2. Pooled RR at the city-specific 5th percentile, cold, all ages: "was 1.192 (95% CI 1.173-1.211)."
3. Pooled RR per 1 °C in extreme cold: "was 1.034 (95% CI 1.028-1.040)."
4. Table 2, all-cause, all ages: "5.75 (5.35, 6.12)" for the total EDF, "0.67 (0.58, 0.74)" for all heat, and "5.09 (4.64, 5.47)" for all cold. The text gives "5.75% (95% CI 5.31-6.07%)" for the same total.

The Methods sentence "We also report the pooled RR at the 5th and 95th percentiles of city-specific daily temperatures" is used as the methods reference for the RR checks.

## Deterministic Forensic Verification

Three `table_ratio_and_subgroup` checks were run in mode `log_ratio_ci_midpoint` with `decimals` 3, `ci_level` 0.95 and `ratio_kind` RR. Each check compares the printed ratio with the midpoint of the printed interval on the log scale.

- Check chk-1 (RR 1.057, CI 1.049 to 1.067): the log-scale deviation of the point from the interval midpoint is -0.000909. Across the rounding corners (each printed value shifted by plus or minus 0.0005) the deviation lies between -0.001855 and 0.000036. The half-width of the log interval is 0.008507.
- Check chk-2 (RR 1.192, CI 1.173 to 1.211): the deviation is 0.000127, with a rounding-corner range of -0.000712 to 0.000966. The half-width is 0.015941.
- Check chk-3 (RR 1.034, CI 1.028 to 1.040): the deviation is 0.000017, with a rounding-corner range of -0.000950 to 0.000984. The half-width is 0.005803.

All three checks show deviations that are small relative to their interval half-widths and fall within the rounding range. The checks therefore report no arithmetic impossibility.

Table 2 additivity was computed directly, and it is not a kernel check type. For each of the eight total rows, the printed total should equal the sum of the all-heat and all-cold components. Each total reconciles within the rounding of the three printed values. For example, the all-cause all-ages row gives 0.67 + 5.09 = 5.76 from the components, a sum range of 5.75 to 5.77 after rounding, which overlaps the total's rounding range of 5.745 to 5.755.

The text and Table 2 disagree on two intervals. The text gives 5.31 to 6.07 for the all-cause all-ages total, and Table 2 gives 5.35 to 6.12. The lower bounds differ by 0.04 and the upper bounds by 0.05. For the all-cold component, the text gives 4.66 to 5.42 and Table 2 gives 4.64 to 5.47, a difference of 0.02 at the lower bound and 0.05 at the upper bound. Two printed values of one quantity, each rounded to two decimals, can differ by at most 0.01 from rounding alone, so rounding does not account for these differences. No kernel check type compares text intervals with table intervals, so this discrepancy is recorded here and is not counted as a defect check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for each RR check is which point estimate the printed interval implies. Taking the midpoint of the two printed log bounds and exponentiating gives 1.057962 for the 95th-percentile RR (printed 1.057), 1.191849 for the 5th-percentile cold RR (printed 1.192), and 1.033983 for the per-degree extreme-cold RR (printed 1.034). Across the rounding corners, the implied point ranges from 1.057462 to 1.058462, from 1.191349 to 1.192349, and from 1.033483 to 1.034483. Each implied range overlaps the rounding range of its printed point, so the printed point and its interval agree at printed precision. Zero also lies inside each rounding range of the point deviation listed above.

The scale of the midpoint test is set by the log-scale half-widths, which are listed above. The largest absolute rounding-corner deviation across the three checks is 0.001855, in the first check. For the EDF table, each two-decimal printed value carries rounding error up to 0.005, so a printed total and the sum of its two components can differ by up to 0.015 through rounding alone. The text-to-table interval differences listed above are 0.02 to 0.05, which exceed that limit. The printed values alone do not determine which location holds the intended interval.

The figure of city-specific RR values (Figure 3) and the temperature-response curves were not read for values. All numbers in this report are printed in the text or tables, or computed from them as stated.

## Falsification Checks & Alternative Explanations

For each RR check, an alternative explanation is an asymmetric interval produced by a profile-likelihood, a percentile bootstrap, or a pooled estimator whose log-scale midpoint differs from the printed point. The printed numbers do not show such an offset at three decimals, since every deviation lies within its rounding range. The Methods state a random-effects meta-regression but do not name the interval procedure for each reported RR, so the analysis cannot confirm which interval method was used. The methods reference used in the falsification field is the sentence quoted above.

The point estimate 1.057 is printed for two different quantities: the RR at the 95th percentile (interval 1.049 to 1.067) and the RR per 1 °C above the 95th percentile (interval 1.046 to 1.067). These are different estimands with different intervals, so they are not compared as a conflict.

For the Table 2 interval differences, the alternatives include a different resampling run or interval procedure for the text and the table, or a transcription difference in one location. The paper does not identify which interval is intended, and this audit does not choose among them. The discrepancy is reported as printed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies only to the three RR midpoint checks and to the arithmetic checks described above. It does not evaluate the causal reading of the results, the model specification, the knot placement, the temperature imputation, or the cause-specific grouping. Those components are described in the Methods and were not recomputed.

The midpoint test uses only the printed estimates and bounds at three decimals. It cannot detect a misreported point and interval that are internally consistent. The supplementary files, Supplementary Table 1, the Extended Data figures and the GitHub repositories listed in the source metadata were not examined. No figure value was used in any number in this report.

The text-to-table interval discrepancy for the EDF total and the all-cold component is recorded in the verification section and is not counted in the verdict. A reader who weights that discrepancy should treat the verdict as limited to the checks listed.

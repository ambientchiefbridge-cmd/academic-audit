# Audit Report: Tumor mutational burden and survival on immune checkpoint inhibition in >8000 patients across 24 cancer types.

- Work ID: `appl-pmc11815411`
- Track: `applied-econ`
- DOI: `10.1136/jitc-2024-010311`
- PMCID: `PMC11815411`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study published in the Journal for immunotherapy of cancer in 2025. It reports real-world overall survival for 8440 adults with advanced cancer across 24 tumor types who received single-agent immune checkpoint inhibitor therapy, comparing patients with tumor mutational burden (TMB) below 10 mutations per megabase against patients at 10 or more. The canonical anchor is the JATS XML full text retrieved from the NCBI efetch endpoint, recorded in `source_snapshot.json` as `pmc_pmc11815411` with SHA-256 `504e22cacc89a18c6da53999a0dbb1233e9c224a7e4e36c410f53a347656137f`.

The cached XML contains one table (Table 1, cohort summary), five figures, and one supplementary file. This audit used the Table 1 cells, the Results text, and the Methods text. The figure images and the supplementary file were not used, so no value in this report was read from a figure image. The printed group sizes are N=5411 for TMB<10, N=3029 for TMB 10+, and N=8440 in total. The article also carries a correction notice about the labels in Figure 4, which lies outside the checks performed here.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. The first group is the chi-square p-values in Table 1 for sex, ECOG performance status, practice type, EHR-abstracted race, and socioeconomic status, each printed to three decimal places. The second group is the adjusted hazard ratios for TMB bands in the pan-tumor Cox model, together with the exploratory ICI plus chemotherapy hazard ratios, each printed with a 95% confidence interval and a p-value. The third group is the per-tumor-type hazard ratio for small cell lung cancer, which the Results text gives as "HR 0.89, 95% CI 0.44 to 1.09".

Each quoted value was located with `python tools/desk.py quote` and is stored in `proof.json` as a verified `source_locator`. The Methods state that "Multiple comparison adjustments were not performed; two-tailed p values are reported", and that time-to-event differences were assessed with "Cox proportional hazard (PH) models".

## Deterministic Forensic Verification

Eleven checks were run. A printed value is a number that appears in the paper. A derived value was computed in this audit from printed values. Rounding bounds were computed for every comparison.

Checks chk-1 to chk-5 are contingency checks with the verdict REPRODUCED_CLEAN. Each recomputes a chi-square p-value from the Table 1 counts without a continuity correction. The derived values are 0.5877 for sex (printed 0.588), 0.1621 for ECOG performance status (printed 0.162), 0.01729 for practice type (printed 0.017), 0.09936 for EHR-abstracted race (printed 0.099), and 0.1636 for socioeconomic status (printed 0.164). Each derived value rounds to its printed value. The row totals (5411 and 3029) and the column totals of each table match the printed totals, and the TMB-group columns sum to the printed N=8440. With a Yates continuity correction, the sex p-value would be 0.6035, so the printed value matches the uncorrected test.

Checks chk-6 to chk-10 are interval checks with the verdict REPRODUCED_CLEAN. Each compares the printed ratio with the log-scale midpoint of its printed interval, the square root of the product of the bounds. The derived midpoints are 0.9528 for HR 0.95, 0.7877 for HR 0.79, 0.5221 for HR 0.52, 1.0352 for the ICI plus chemotherapy HR 1.04, and 0.9391 for HR 0.94. Each rounds to its printed ratio at two decimals. As a further derived check, a Wald-type p-value was reconstructed from each printed interval. For HR 0.95 the reconstruction gives p = 0.140, against a printed p = 0.153. Its rounding envelope is 0.078 to 0.219, which contains the printed value. For the ICI plus chemotherapy band 5 to under 10, the reconstruction gives p = 0.4255, against a printed p = 0.436, with an envelope of 0.346 to 0.506. These reconstructions are approximations and are not counted as independent proof of the printed p-values.

One further value is recorded as an uncounted observation rather than a check. The printed small cell lung cancer interval, 0.44 to 1.09, is not centred on the printed hazard ratio of 0.89 on the log scale. The derived log-scale midpoint is 0.6925. The log half-width below the estimate is 0.704, and the log half-width above it is 0.203. Under two-decimal rounding of all three printed values, the log-scale midpoint lies between 0.687 and 0.698. On review this value was removed from the counted checks, for the reasons in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed small cell lung cancer interval (solid bar, point at HR 0.89) above the two symmetric alternatives implied by the printed values (dashed bar, 0.73 to 1.80), on a logarithmic hazard ratio axis. The dashed interval is derived, not printed.

Keeping the printed point estimate of 0.89 and the printed lower bound of 0.44, a log-symmetric interval would have an upper bound of 1.80 (derived). Keeping the printed point estimate and the printed upper bound of 1.09, the symmetric lower bound would be 0.73 (derived). Neither symmetric interval matches the printed interval. Rounding sensitivity was computed across all combinations of the printed values at their rounding limits. The half-width below the estimate varies between 0.688 and 0.721, and the half-width above varies between 0.193 and 0.213. The asymmetry therefore survives rounding. The value that would reproduce a symmetric interval is not determined by the paper, because the printed point estimate and both printed bounds cannot all be satisfied by one symmetric log-scale interval.

A second interval was checked and is not counted. The ICI plus chemotherapy band at 20 or more reports HR 0.65 with a 95% CI of 0.54 to 0.77. Its log-scale midpoint, derived from the bounds, ranges from 0.640 to 0.650 across rounding limits, and the printed ratio ranges from 0.645 to 0.655. The two ranges overlap only at their edges, so the printed value is consistent within rounding but at the limit of that range.

## Falsification Checks & Alternative Explanations

The uncounted small cell lung cancer value has three benign explanations that the paper does not exclude. First, a transcription or typographical discrepancy in one of the three printed values would produce the same pattern (for example a lower bound of 0.73, which centres at 0.89, or a point estimate of 0.69). The forest plot in Figure 3A was not read, so the printed bounds could not be compared with the plot. Second, the per-tumor-type models may use a non-Wald interval, such as profile likelihood, an exact method, or a bootstrap percentile interval, which can be asymmetric on the log scale; the Methods do not state the interval method for these models. Third, the small cell lung cancer model is an exploratory analysis with a small number of events, which the Results sentence itself sets apart from the adequately powered tumor types. Because a single printed value with these open explanations does not meet the bar for a confirmed finding, it is not counted.

The rounding analysis rules out a rounding explanation for the small cell lung cancer value. It does not rule out a transcription error or a non-Wald method.

The clean checks were also tested against alternatives. The contingency p-values match the uncorrected chi-square test, which is consistent with the Methods statement that no multiple-comparison adjustment was applied. The statements in the Results that other tumor types have point estimates and confidence intervals below 1 depend on Figure 3A and were not checked. The Results statement that adjusted outcomes significantly favoured TMB 10 or higher in 9 of 10 cancer types with prespecified power also depends on per-type estimates that appear only in the figures, and was not checked.

## Limitations & Scope of Verdict

This audit covers the Table 1 cells, the Results text, and the Methods text of the cached full-text XML. It does not cover the figure images, the online supplemental tables and figures, or the supplementary PDF, which was listed in the media manifest but not used. The data availability statement says the individual-level records are not available for public release, so no record-level recomputation was possible. The Wald-type reconstructions assume a log-scale normal approximation to the printed intervals and are not re-fits of the Cox models.

The overall verdict is REPRODUCED_CLEAN. It rests on the five contingency checks and five hazard-ratio interval checks, which reproduce within rounding. The small cell lung cancer interval is recorded as an uncounted observation. These results do not evaluate the causal or clinical interpretation of the hazard ratios, the choice of TMB thresholds, or the handling of confounding by prognosis.

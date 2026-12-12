# Audit Report: Inverse Probability of Treatment Weighting Using the Propensity Score With Competing Risks in Survival Analysis

- Work ID: `appl-pmc11803134`
- Track: `applied-econ`
- DOI: `10.1002/sim.70009`
- PMCID: `PMC11803134`
- Journal: Statistics in Medicine

## Target Work & Canonical Source Anchors

The audited article is Austin and Fine, published in Statistics in Medicine in 2025 (DOI 10.1002/sim.70009; PMCID PMC11803134). The canonical source is the PMC JATS XML record `pmc_pmc11803134`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11803134&retmode=xml` with SHA-256 `bd6c984fe57314df2ac7962aa5fdf37d108e34002251bb88599d00ada9805c9d`.

The article has three parts: a methods description of inverse probability of treatment weighting with competing risks, a case study of statin prescribing at hospital discharge, and a Monte Carlo simulation. The case study (JATS section `sim70009-sec-0007`) reports its numbers in running text. Section 4.1 states that 10,063 patients discharged alive from hospital were analysed, of whom 3,359 (33.4%) received a statin prescription at discharge and 2,966 (29.5%) died within five years. The JATS file contains no table-wrap element for the case study, and the precheck found no tables. The simulation results (Figures 2 to 9) appear only as figures.

Values in this report fall into three groups. Printed values are numbers that appear in the article text. Derived values are numbers I computed from printed values with Python in a scratch script outside the repository. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Three printed interval estimates from the case study were selected for the deterministic check, because the methods text states how each interval was constructed.

The first is the cause-specific hazard ratio for cardiovascular death in the weighted sample, quoted as "The estimated cause-specific hazard ratio for cardiovascular death was 0.779 (95% confidence interval: 0.689, 0.880)". This value is printed. The article's methods state that the weighted cause-specific model was fitted with a marginal model and a robust variance estimator.

The second is the IPTW-IPCW relative risk at five years, quoted as "...and 0.807 (0.729, 0.894) at 1 through 5 years post-discharge". This value is printed. The methods state that the IPTW-IPCW intervals were built from the delta method on the log-relative-risk scale with normal-theory limits.

The third is the weighted Aalen-Johansen relative risk at three years, quoted as "0.778 (0.688, 0.880)". This value is printed. The methods state that these intervals were percentile bootstrap intervals with 2,000 bootstrap samples, so symmetry on the log scale is not assumed by the method and the check below tests whether the printed interval is nonetheless consistent with symmetry.

Additional printed values used only in arithmetic that the kernel does not cover are the NNT series (48, 36, 30, 27, 29 for the weighted Aalen-Johansen estimates; 45, 34, 29, 26, 27 for IPTW-IPCW), the risk differences (for example -0.022 (-0.034, -0.010) at one year for IPTW-IPCW), and the 22.1% relative reduction in the text.

## Deterministic Forensic Verification

Three checks used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with three decimals of rounding.

Check chk-1 (IPTW-IPCW relative risk, five years) used ratio 0.807 with interval 0.729 to 0.894. The derived log-scale midpoint is 0.80730, with a rounding band of 0.80679 to 0.80780 from the three-decimal printing of the endpoints. The printed 0.807 falls inside the band. Verdict: consistent with the delta-method interval.

Check chk-2 (cause-specific hazard ratio) used ratio 0.779 with interval 0.689 to 0.880. The derived log-scale midpoint is 0.77867, with a rounding band of 0.77816 to 0.77917. The printed 0.779 falls inside the band. Verdict: consistent with a symmetric log-scale interval.

Check chk-3 (weighted Aalen-Johansen relative risk, three years) used ratio 0.778 with interval 0.688 to 0.880. The derived log-scale midpoint is 0.77810, with a rounding band of 0.77760 to 0.77860. The printed 0.778 falls inside the band. Because this interval comes from a percentile bootstrap, the agreement is a consistency test with symmetry rather than a derivation from the stated method.

Derived arithmetic outside the kernel. Each printed NNT equals the rounded reciprocal of the printed risk difference at every time point for both estimators. For example, 1/0.021 gives 47.62, which rounds to 48, and 1/0.022 gives 45.45, which rounds to 45. Propagating the half-unit rounding of each printed risk difference gives an NNT band for each row; the band for the one-year weighted Aalen-Johansen value is 46.51 to 48.78. In all ten rows the band overlaps the integer's rounding cell, and for the five-year weighted Aalen-Johansen value (printed 29) the overlap is limited to 28.50 to 28.99. The count of 3,359 patients at 33.4% gives 33.38%, the count of 2,966 deaths gives 29.47%, and the split of deaths into 1,818 cardiovascular (61.3%) and 1,148 non-cardiovascular (38.7%) matches the printed 61% and 39%. The product 3 x 5 x 3 x 3 gives the 135 scenarios printed in Section 5.5. The coverage band for 1,000 replicates at nominal 0.95 is 0.93649 to 0.96351, matching the printed thresholds 0.9365 and 0.9635.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the computation used in each kernel check. A printed interval is converted to a log-scale midpoint by taking the square root of the product of its endpoints, then compared with the printed point estimate after allowing each printed value a half-unit rounding band of 0.0005.

Sensitivity to rounding is small for all three ratios. For the hazard ratio, the only three-decimal value inside the derived band is 0.779, so no alternative printed value would have reproduced the midpoint. The same holds for the five-year IPTW-IPCW relative risk, where 0.807 is the only three-decimal value in its band. For the weighted Aalen-Johansen three-year relative risk, the band is 0.77760 to 0.77860, which contains only 0.778.

The one-year weighted Aalen-Johansen relative risk of 0.759 (0.634, 0.898) has a derived log-scale midpoint of 0.75454 with a rounding band of 0.75403 to 0.75505, so the printed point differs from the midpoint by about 0.0045 and lies outside the band. This asymmetry is what a percentile bootstrap interval can produce, so it was not counted as a discrepancy and no check was built on it.

For the risk differences, the mechanism is additive rather than multiplicative. The IPTW-IPCW intervals are close to symmetric around their point estimates at three decimals, for example -0.022 with -0.034 and -0.010. The kernel for ratios does not take risk differences, so those intervals were not counted as verified checks.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the interval for the hazard ratio was built by a method other than the robust-variance Wald form stated in the methods. The article reports a percentile bootstrap interval of 0.698 to 0.870 for the same hazard ratio. The log-scale midpoint of that interval is 0.77927, which also rounds to 0.779. The bootstrap therefore does not separate the two readings, and the check was recorded as consistent with the stated method only.

The second alternative explanation concerns the delta-method intervals for IPTW-IPCW. The article reports that bootstrap intervals for the same estimator differed from the delta-method intervals by at most 0.004 at the endpoints. That statement could not be verified because the bootstrap output is not printed.

The third point is a textual inconsistency that was noted but not counted. Section 4.2 describes the AIPTW-IPCW estimator and its delta-method standard errors, while Section 4.3 states that the function for the AIPTW-IPCW estimates did not run and that only the weighted Aalen-Johansen and IPTW-IPCW estimates are reported. No AIPTW-IPCW numbers appear in the case study, so no check depends on that estimator.

Use of unrounded risk differences to compute the printed NNT values is consistent with the rounding bands computed above, and no further separation was attempted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed case-study values only. It establishes that the three intervals checked are arithmetically consistent with the printed point estimates under the methods the article states. It does not verify the point estimates themselves, because the EFFECT cohort data are not available in the cached material and the Monte Carlo output is printed only as figures.

The simulation results (Sections 5 and 6) were not recomputed. Re-running the design (135 scenarios, 1,000 replicates each) would require the data-generating code and the R packages named in the article, which were not part of this audit. No figure image was read, so no value in this report is taken from a figure.

Two of the three kernel checks test ratio intervals. The risk-difference intervals were checked only for internal consistency in the derived arithmetic. The report makes no claim about the correctness of the statistical method, the choice of estimator, or the handling of censoring.

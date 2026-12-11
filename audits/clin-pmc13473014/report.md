# Audit Report: Adaptive deep brain stimulation for dynamic gait control in Parkinson's disease: a randomized feasibility trial.

- Work ID: `clin-pmc13473014`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04434-2`
- PMCID: `PMC13473014`
- Journal: Nature Medicine (2026)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13473014, retrieved as `pmc_pmc13473014` (the cached source is the JATS file named in the snapshot). The paper reports a randomized feasibility comparison of adaptive deep brain stimulation for gait in Parkinson's disease, with five patients, comparing clinical DBS (cDBS) with two adaptive strategies (RU-aDBS and RD-aDBS). The registry records cited are NCT03582891 and NCT04675398. The Results report group-level tests on gait metrics, a Kruskal-Wallis comparison of cadence across three conditions, and odds ratios from a cumulative link model for patient-reported falls, stiffness, dyskinesia and tremor.

The cached text includes three tables and eight figure images. Precheck reported tables=3. No figure image was read, and no values were taken from the supplementary tables, which were not part of the cached source. All values below come from the running text, the figure legends, and the printed table cells.

## Audited Claims & Verbatim Quotes

Four checks were run on statistics whose printed values allow a deterministic recomputation:

1. Kruskal-Wallis cadence comparison: "H(2) = 5.89, P = 0.0525" (text). The Methods sentence in the figure legend reads "Comparison between stimulation therapies was performed using a two-sided Kruskal-Wallis test".
2. Falls odds ratio: "(OR) = 4.35, P = 0.047, 95% CI = 1.07, 20.22" (text). The legend describes this as "a cumulative link model".
3. Step-length asymmetry: "n = 383, versus n = 423, Wilcoxon's W = 109,982, P < 0.001" (text).
4. Step-time asymmetry: "n = 390 versus n = 476, W = 100,426, P < 0.05" (text).

For checks 3 and 4 the Methods state "Comparisons were performed using a two-sided Wilcoxon's rank-sum test" and "Gait metrics represent repeated measures nested within n = 5 patients."

## Deterministic Forensic Verification

Checks 1 and 2 were passed to the repository kernels as printed. Checks 3 and 4 use a z statistic derived from the printed W and sample sizes with the normal approximation (z = 8.779 and z = 2.0768, both derived), passed to the `nhst` kernel with test type z. Results:

| Check | Printed | Recomputed p | Kernel verdict |
|---|---|---|---|
| chk-1 | H(2) = 5.89, P = 0.0525 | 0.0526 | REPRODUCED_CLEAN |
| chk-2 | OR 4.35 (1.07, 20.22), P = 0.047 | 0.0499 (Wald, from CI) | REPRODUCED_CLEAN |
| chk-3 | W = 109,982, n = 383 and 423, P < 0.001 | 1.6e-18 (derived z) | REPRODUCED_CLEAN |
| chk-4 | W = 100,426, n = 390 and 476, P < 0.05 | 0.0378 (derived z) | REPRODUCED_CLEAN |

The four checks show no decision change and no drift beyond the kernel threshold. The overall verdict is REPRODUCED_CLEAN, with four verified checks, which meets the two-check minimum.

Several printed values were examined and not counted. These are listed in the falsification section below, with the reason each was excluded.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the falls odds ratio, the printed CI (1.07, 20.22) gives a log-scale midpoint of 4.65, and the printed OR of 4.35 lies close to it (log-asymmetry z = 0.089, derived). The Wald p from the printed CI is 0.0499 (derived), which is within 0.003 of the printed 0.047. Rounding the printed OR and CI to their printed precision gives a Wald p between 0.0493 and 0.0505 (derived), which straddles the 0.05 threshold. The printed significance is within the rounding interval but is not robust to it.

For the stiffness odds ratio reported for RU-aDBS, the printed OR of 0.114 with CI (0.01, 0.60) implies a Wald p of 0.0376 (derived). Across the rounding bounds of the OR (0.1135 to 0.1145), the lower CI bound (0.005 to 0.015), and the upper bound (0.595 to 0.605), the implied Wald p ranges from 0.0205 to 0.0765 (derived). The printed P of 0.018 (text) or 0.017 (legend) lies below that range. The implied asymmetry z ranges from 0.19 to 0.61 (derived), so the printed CI sits on the boundary of the kernel's asymmetry rule (threshold 0.35). The CI method is not stated in the paper, so the Wald reference and the asymmetry rule cannot both be applied with confidence. This discrepancy was therefore recorded and not counted.

For the four checked statistics, the sensitivity to rounding is small. Across the two-decimal bounds of H (5.885 to 5.895), p ranges from 0.05247 to 0.05273 (derived). Half-unit changes in W move the derived z by less than 0.001 for both rank-sum checks, leaving the implied p-values at about 1.6e-18 and 0.0378 (derived), so those checks are insensitive to rounding of W.

## Falsification Checks & Alternative Explanations

For the four counted checks, the methods quote is the stated test (Kruskal-Wallis, cumulative link model, or two-sided Wilcoxon rank-sum). The rank-sum checks carry a caveat. The Methods say the gait metrics are repeated measures nested within five patients, so observations are not independent. The normal approximation therefore describes the arithmetic of the printed p-value given the printed W, but it does not validate the p-value. The check is not evidence that the nested data were analysed correctly.

Three discrepancies were seen but not counted. First, the cadence increase for patient 2 (+10.79 steps per minute) is described as significant at P = 0.045 in one passage and as not significant with H(2) = 5.89 and P = 0.0525 in another. The passages may refer to different comparisons, which the text does not clarify, so the conflict was not assigned to a single test. Second, the falls odds ratio is printed as P = 0.047 in the text and P = 0.04 in a figure legend. The legend value is a truncation of the text value rather than a different test, so the difference is noted only. Third, the stiffness odds ratio for RU-aDBS is printed with an upper CI of 0.60 in the text and 0.59 in a figure legend, with P = 0.018 in the text and P = 0.017 in the legend. The stiffness p-value was discussed above. The RD-aDBS stiffness CI lower bound is printed as 0.00, which cannot be log-transformed, so that row was excluded from the kernel.

The n = 5 variability tests (W = 18 to 22, P = 0.056 to 0.310) do not state the sample size for each test, so they could not be recomputed.

## Limitations & Scope of Verdict

This audit uses only the printed text, legends and table values from the cached JATS source. Supplementary tables, the figures, and patient-level data were not used. Two of the four counted checks rest on a derived z statistic, not on a printed test statistic, and their rank-sum independence assumption is not met by the design as described. The overall verdict REPRODUCED_CLEAN is limited to these four arithmetic checks. It does not assess the adequacy of the five-patient design, the adaptive algorithm, the outcome definitions, or the clinical interpretation of the group-level effects.

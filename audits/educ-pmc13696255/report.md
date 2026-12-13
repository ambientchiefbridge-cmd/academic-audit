# Audit Report: Perceived AI exercise support, exercise self-efficacy, autonomous motivation, and exercise adherence among university students

- Work ID: `educ-pmc13696255`
- Track: `education-psych`
- DOI and PMCID: see the work metadata in `proof.json`
- Source: PMC JATS XML, canonical source `pmc_pmc13696255`

## Target Work & Canonical Source Anchors

The target is a three-wave observational survey of 438 university students in China (final analytic sample, from 684 students who completed the baseline survey). The study tests a serial mediation model in which perceived exercise support from AI health tools at baseline (T1) predicts later exercise adherence at week 4 (T3), through exercise self-efficacy at week 2 (T2) and autonomous motivation at T3. The canonical source is the PMC JATS XML record `pmc_pmc13696255`. Its numeric content was audited in full: Table 1 (sample characteristics and attrition), Table 2 (measurement model fit), Table 3 (longitudinal invariance), Table 4 (descriptives and correlations), Table 5 (structural paths), and Table 6 (bootstrap effects), together with the matching numbers in the Results text.

Values are labelled as printed (appearing in the paper), derived (computed here from printed values), or read from a figure image. No figure values were used. Supplementary files were not present in the cache.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the structural paths in Table 5 and the Results text. The table row reads "T1 Perceived AI exercise support → T3 Exercise adherence 0.11 0.05 0.028", and the text states the direct path "(β = 0.11, p = 0.028)". Four further rows, "T1 Perceived AI exercise support → T2 Exercise self-efficacy 0.36 0.05 < 0.001", "T2 Exercise self-efficacy → T3 Autonomous motivation 0.41 0.06 < 0.001", "T3 Autonomous motivation → T3 Exercise adherence 0.29 0.05 < 0.001" and "T1 Exercise adherence → T3 Exercise adherence 0.47 0.05 < .001", are the other checked paths.

Claim 2 concerns the bootstrap effects in Table 6. The total effect is printed as "0.15 0.05 [0.05, 0.25] 0.004", the direct effect as "0.11 0.05 [0.01, 0.21] 0.028", and the serial indirect effect as "0.04 0.01 [0.02, 0.06]".

Claim 3 concerns the attrition comparison. The Results state that the groups did not differ on the baseline variables (all ps above 0.05). The Table 1 rows carry the statistics for that comparison, for example "Perceived AI exercise support (T1), M (SD) 4.96 (0.88) 4.84 (0.91) t = 1.35 0.177".

Claim 4 concerns the sample flow. The text states that 684 students completed T1, 438 formed the final analytic sample, and the retention rate was 64.0 percent.

The methods sentence "the hypothesized serial mediation model was tested using structural equation modeling" is recorded as the methods basis for the checks.

## Deterministic Forensic Verification

Five `nhst` checks were run on the Table 5 structural paths. Each z statistic is the printed standardized coefficient divided by the printed standard error (derived). Each two-tailed normal p-value was compared with the printed p-value at its printed precision. The direct path gives z = 2.2 (derived), p = 0.0278, which matches the printed 0.028. The other four paths give z values of 7.20, 6.83, 5.80 and 9.40 (derived), each with p below .001, matching the printed "< .001" statements. All five reproduce.

A second set of arithmetic checks, not run as schema checks, all agree with the printed values. The retention rate 438 / 684 is 64.0 percent (derived). The continuity counts 397 / 438 and 374 / 438 give 90.6 and 85.4 percent (derived). The Table 1 categorical percentages reproduce at one decimal from the printed counts (derived; for example 286 / 438 = 65.3 percent and 132 / 246 = 53.7 percent). The Table 4 correlation ranges quoted in the text match the table (for example 0.31 to 0.43, 0.46 to 0.48), and the Table 4 means and standard deviations match the corresponding Table 1 rows. The text values for the five-factor CFA and the structural model match Table 2 and the structural paragraph.

RMSEA was recomputed from each printed chi-square divided by degrees of freedom as sqrt((chi2/df - 1) / (N - 1)) with N = 438 (derived). All eight printed RMSEA values reproduce at three decimals: 0.055 (five-factor), 0.069, 0.079, 0.109 (alternative models), 0.057, 0.055 and 0.054 (invariance models), and 0.052 (structural model). The printed delta-CFI and delta-RMSEA values in Table 3 equal the successive differences of the printed values (derived). The serial indirect effect equals the product of the three printed serial paths, 0.36 x 0.41 x 0.29 = 0.043 (derived), which rounds to the printed 0.04, and the total effect equals the direct plus total indirect effect, 0.11 + 0.04 = 0.15 (derived).

Discrepancies seen but not counted, under the brief's exclusion rules:

- The Results text gives the T2-to-T3 path as "β =.041". Table 5 prints 0.41. This single-cell typo is contradicted by the table and is not counted.
- Table 1 t statistics for perceived AI exercise support at T1 (printed t = 1.35, p = .177) and baseline exercise adherence (printed t = 1.02, p = .309) do not reproduce from the printed means and standard deviations. Pooled-variance recomputation gives t = 1.69 (p = .091) and t = 1.47 (p = .143), with Welch values close to these. The rounding bounds on the printed means and SDs (derived) give t between 1.54 and 1.84 for perceived AI support and between 1.27 and 1.66 for adherence, so the printed statistics fall outside them. No significance decision changes, so these are not counted.
- Table 1 chi-square statistics for sex (printed 0.95), school (0.41) and undergraduate status (1.34) do not match the recomputed Pearson (1.05, 0.16, 1.08), Yates-corrected (0.88, 0.11, 0.85) or likelihood-ratio (1.04, 0.16, 1.10) values. All printed p-values stay above .05, so these are not counted.
- The age (printed t = 1.21, rounding interval 1.18 to 1.31) and BMI (printed 0.86, interval 0.79 to 0.87) t statistics reproduce within rounding bounds (derived). All seven printed p-values in Table 1 are above .05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The recomputation path is printed coefficient and standard error to z, then to a two-tailed normal p-value compared with the printed p. Rounding bounds were computed for the path p-values rather than asserted. For the direct path, the printed coefficient and SE each carry half a unit of their last printed decimal, and the resulting p-value range is 0.0106 to 0.0563 (derived), which contains the printed 0.028. For the covariate paths, the midpoint p-values differ from the printed p-values for several rows (for example self-rated health, printed .037, midpoint .024, bounds .007 to .059; duration of AI use, printed .091, midpoint .046, bounds .009 to .116), but every printed value falls within its rounding interval (derived). These are not counted.

For the bootstrap effects in Table 6, the total-effect p-value of .004 has a midpoint of 0.0033 and a rounding interval of 0.0014 to 0.0068 (derived). The direct-effect p-value of .028 has a midpoint of 0.031 and an interval of 0.018 to 0.050 (derived). The total indirect CI of [0.02, 0.07] is asymmetric around its printed point estimate of 0.04 (midpoint 0.045). Bias-corrected bootstrap intervals are not symmetric by construction, and the printed point estimate lies inside the rounding range of the CI midpoint, so this is not counted.

The one sensitivity that changes a conclusion is the choice of test on the path p-values. Under the normal reference the direct path reproduces at the printed precision. The paper does not state the reference distribution for the SEM paths, so this is an inference.

## Falsification Checks & Alternative Explanations

Three alternatives were examined. First, a typographical error in one path coefficient would break the coefficient-to-p agreement for that row. The direct path and the four other checked paths agree, so no such error is indicated for them. The text's ".041" is an exception and is treated as a typo contradicted by Table 5. Second, the Table 1 statistics could come from a different subsample or test variant. The printed Table 1 statistics do not match any variant tested here, and that is reported above as an uncounted discrepancy rather than resolved. Third, the bootstrap intervals could be computed on a different model than the printed paths. The serial indirect effect equals the product of the printed serial paths, which supports the same model across Tables 5 and 6.

The falsification field for each check records the methods sentence on the structural equation model.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five structural-path p-values in Table 5. It is not a verdict on the Table 1 statistics, which are reported above as uncounted discrepancies, and it is not a verdict on the causal design, the longitudinal sample, the common-method-bias test, or the discriminant-validity claims beyond the printed fit indices.

Only numeric content in the XML was used. The Figure 2 heatmap and Figure 3 path diagram were not read, so no figure values are used. The supplementary materials were not present in the cache. The full bootstrap distributions and the raw survey data are not available, so the bootstrap intervals and the Table 1 test statistics could not be recomputed from individual-level data.

The reference distribution for the path checks is an inference from the printed p-values. If the authors used a different reference, the check results would hold only for that reading.

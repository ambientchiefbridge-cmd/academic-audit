## Target Work & Canonical Source Anchors

The target is Garcia, Kazemitabar and Habibi Asgarabad, "The 18-item Swedish version of Ryff's psychological wellbeing scale: psychometric properties based on classical test theory and item response theory," Frontiers in Psychology (2023), DOI 10.3389/fpsyg.2023.1208300, PubMed Central record PMC10580072. The canonical source is the PMC JATS XML retrieved from the NCBI E-utilities endpoint and recorded in source_snapshot.json. The sample is 768 Swedish participants (279 women and 489 men), as stated in the Methods. The cached record has seven tables; Tables 4 and 5 carry the fit and invariance statistics audited here, and Table 6 carries the correlation matrix.

Prior scrutiny: the precheck found a corrigendum notice linked to this article (Crossref, dated 2023-11-03 by the precheck; DOI 10.3389/fpsyg.2023.1324006; PMC10656605). Only its title and identifiers appear in the cached XML, so this audit does not state what the corrigendum changed. It is recorded in prior_scrutiny in proof.json.

The desk precheck reported no retraction, no expression of concern, no newer published version and no linked code repository. The five figures were not used as a source of any value. Every number in this report is printed in the XML text or derived from printed numbers by the computation described below.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Six checks were sealed and all six reproduce at printed precision: three chi-square difference tests from Table 5 (chk-1, Mo2 vs Mo1 with delta chi2 11.703 on 10 df; chk-2, Mo3 vs Mo2 with delta chi2 3.128 on 10 df; chk-3, Mo4 vs Mo3 with delta chi2 16.350 on 15 df); one text comparison of M4 with M7 that reports delta chi2 = 318 with delta df = 40 and p < 0.0001 (chk-4); and two RMSEA values from Table 4 for the six-factor oblique model M4 and the final five-factor oblique model M7 (chk-5 and chk-6).

The Methods state that "the fit indices (except for SRMR) of all models were corrected using the Satorra-Bentler scaled chi-square test statistic," and that "Satorra-Bentler χ 2 statistics was used to compare all constraint models presented in Table 5 with the staring model (Mo 1)." Those two sentences are the methods quotes attached to the sealed checks.

The Table 4 row for M5 reads "0.067 (0.062-0.073) 0.58 597.04 (129) 4.62 551.77 (9)." The Results describe M5 as a six-factor first-order model with a one-factor second-order factor and name the five-factor oblique model M7 as the final model. M5 was run and is discussed below; it is not among the sealed checks.

## Deterministic Forensic Verification

Recomputed values were calculated in Python. RMSEA was computed as the square root of max(chi2 minus df, 0) divided by df times (N minus 1), with N = 768 and the Satorra-Bentler chi-square as printed. Chi-square tail probabilities were computed with scipy (scipy.stats.chi2.sf). Printed values are the chi-square, df, RMSEA, chi2/df and Pr(>chi2) values as they appear in the XML. Recomputed values are derived.

Rows run: Table 4 RMSEA, 8 rows; Table 4 chi2/df, 8 rows; Table 5 chi-square differences, 4 rows; Table 5 RMSEA, 5 rows; text chi-square comparison, 1 row. Rows sealed: 6 (chk-1 to chk-6), all REPRODUCED_CLEAN.

| Model | S-B chi2 (df) | Printed RMSEA | Recomputed RMSEA | Outcome |
|---|---|---|---|---|
| M0 | 1148.81 (120) | 0.106 | 0.1057 | matches at printed precision; not sealed |
| M1 | 1018.18 (135) | 0.092 | 0.0924 | matches at printed precision; not sealed |
| M2 | 966.9 (134) | 0.090 | 0.0900 | matches at printed precision; not sealed |
| M3 | 2684.58 (135) | 0.16 | 0.1569 | matches at printed precision; not sealed |
| M4 | 666.76 (120) | 0.077 | 0.0771 | sealed as chk-5 |
| M5 | 597.04 (129) | 0.067 | 0.0688 | misses printed rounding by 0.0013; inside kernel tolerance; not sealed |
| M6 | 882.6 (136) | 0.085 | 0.0846 | matches at printed precision; not sealed |
| M7 | 348.76 (80) | 0.066 | 0.0662 | sealed as chk-6 |

M5. The recomputed RMSEA is 0.06878 at N minus 1 and 0.06873 at N. The printed 0.067 has a rounding interval of [0.0665, 0.0675), so the recomputed value lies about 0.0013 above it, and the absolute gap is 0.0017 to 0.0018. The desk kernel for this statistic (`sem_cfa_fit_consistency`) flags an RMSEA only when the gap exceeds 0.015, and it returns REPRODUCED_CLEAN for this row. The fit indices are described as Satorra-Bentler corrected, and robust RMSEA variants that use the scaling factor differ from the plain formula by amounts of this size; no scaling factor is printed, so the robust value cannot be recomputed. The row is therefore not a kernel failure and is described here rather than sealed.

Table 4 chi2/df column. Six of eight printed ratios equal the truncation, not the rounding, of the recomputed ratio (M2 7.21 vs 7.2157, M3 19.88 vs 19.8858, M4 5.55 vs 5.5563, M5 4.62 vs 4.6282, M6 6.48 vs 6.4897, M7 4.35 vs 4.3595). M0 (9.57 vs 9.5734) and M1 (7.54 vs 7.5421) match on either convention. This is a printed-truncation pattern and is not counted.

Table 5 chi-square differences. Four rows were run. Three reproduce at printed precision and are sealed.

| Comparison | Delta chi2 (delta df) | Printed Pr(>chi2) | Recomputed | Outcome |
|---|---|---|---|---|
| Mo2 vs Mo1 | 11.703 (10) | 0.305 | 0.3054 | sealed as chk-1 |
| Mo3 vs Mo2 | 3.128 (10) | 0.978 | 0.9782 | sealed as chk-2 |
| Mo4 vs Mo3 | 16.35 (15) | 0.359 | 0.3592 | sealed as chk-3 |
| Mo5 vs Mo4 | 4.095 (5) | 0.535 | 0.5358 | matches only if truncated; not sealed |

Table 5 RMSEA values. Table 5 reports measurement invariance across gender, which is a two-group model. Computed as a single-group model at N = 768 the five printed values do not match, but under the two-group convention (RMSEA multiplied by the square root of the number of groups, with N minus G in the denominator) they come within 0.0021 to 0.0031:

| Model | S-B chi2 (df) | Printed RMSEA | One-group, N = 768 | Two-group convention |
|---|---|---|---|---|
| Mo1 | 695.12 (160) | 0.091 | 0.0660 | 0.0934 |
| Mo2 | 712.41 (170) | 0.089 | 0.0645 | 0.0913 |
| Mo3 | 715.55 (180) | 0.086 | 0.0623 | 0.0881 |
| Mo4 | 737.69 (195) | 0.083 | 0.0602 | 0.0852 |
| Mo5 | 741.26 (200) | 0.081 | 0.0594 | 0.0841 |

The two-group values are inside the kernel tolerance, but the paper does not state which multigroup convention its software used, so these rows are not sealed.

Text comparison (chk-4): M4 minus M7 gives 666.76 minus 348.76 = 318.00 on 120 minus 80 = 40 df, which matches the printed delta chi2 of 318 and delta df of 40. The derived p is far below the printed bound of 0.0001.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism under test is the link between the printed chi-square, its degrees of freedom, the stated sample size and the printed RMSEA, and between each printed chi-square difference and its printed p-value. The fit statistics are not a test of the authors' conclusions, and a passing check does not establish that the measurement model is correct.

For M5, the recomputed RMSEA at N = 767, 768 and 769 is 0.06882, 0.06878 and 0.06873. An N of about 809, or a df of about 134, would reproduce 0.067 with the plain formula; neither is printed. The gap is small relative to the kernel tolerance and is plausibly explained by the robust-RMSEA computation implied by the Satorra-Bentler correction.

Sensitivity of the sealed checks. For the three Table 5 comparisons the recomputed p values are 0.30543, 0.97825 and 0.35918, each of which rounds to the printed value at three decimals. The RMSEA values for M4 (0.07707) and M7 (0.06618) round to the printed 0.077 and 0.066.

## Falsification Checks & Alternative Explanations

The sealed chi-square comparisons use the printed delta df, which equal the differences of the printed model df values (170 minus 160, 180 minus 170 and 195 minus 180). The S-B difference statistics are used as printed, and the Results state that the Satorra-Bentler chi-square was used for those comparisons. The sealed RMSEA values for M4 and M7 reproduce under the plain formula with the stated N of 768, so their pass does not depend on an assumed denominator.

The alternatives considered for the rows that are not sealed are the robust-RMSEA computation (M5), the two-group RMSEA convention (Table 5), and printed truncation (chi2/df column and the Mo5 vs Mo4 p-value). Each is consistent with the printed values and is not ruled out by the paper, so none of these rows is a finding.

An earlier draft of this report treated the M5 RMSEA as a provisional finding. That draft compared the gap with two printed half-units (0.001) rather than with the kernel tolerance, and it did not test the two-group convention for Table 5. Review corrected both points; the proof file never contained the M5 row as a check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the six sealed checks. It does not evaluate the scale's reliability coefficients, the omega values, the item-level statistics in Table 3, the correlation-matrix significance stars in Table 6, the IRT parameters in Table 7, or the gender differential-item-functioning analysis. The RMSEA confidence intervals were not recomputed.

The corrigendum linked to the article was not parsed for content. The supplementary files were not parsed, and the figures were not used as a source of any value.

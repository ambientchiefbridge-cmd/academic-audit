# Audit Report: Foliar pathogen epidemic slows decomposition of invasive plant litter.

- Work ID: `appl-pmc13063362`
- Track: `applied-econ`
- DOI: `10.1002/ecy.70374`
- PMCID: `PMC13063362`
- Journal: Ecology

## Target Work & Canonical Source Anchors

- `pmc_pmc13063362` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13063362&retmode=xml` (SHA-256: `5bdab6864c38fe237e08e9c67dc192d5c5879e413e6983e7965c2dc7044c2759`)

The target is a 2026 Ecology article on decomposition of Microstegium vimineum litter, an invasive annual grass, with and without Bipolaris leaf spot disease. The study used a year-long common-garden experiment. Naturally senesced litter was collected in late October and early November 2019 from five infected sites, five healthy sites, and one healthy common-garden site. Litter bags were placed in five blocks at the common-garden site on December 10, 2019, and one replicate bag per source per block was collected at roughly two-month intervals through December 2020, giving 55 bags per collection date.

The canonical source is the PMC JATS XML for PMC13063362, cached in the audit folder and anchored above. The main text reports the statistical tests on which this audit relies. The primary inferential table is Table 1, an ANOVA of the mixed model `lmer(Response ~ Infection x Month + (1|Block) + (1|Source))` for overall mass, leaf mass, stem mass, lignin, and C:N ratio, with denominator degrees of freedom from Satterthwaite's method. Appendix S1 (Tables S1 to S10 and Figures S1 to S2) is cited throughout the text but is not part of the cached XML, so this audit does not use it. The main text does not print the group sizes behind the leaf-material Cohen's d, and it does not print test statistics for the Tukey post hoc comparisons.

## Audited Claims & Verbatim Quotes

The audit tests the printed F-statistics and p-values in Table 1 for the infection terms that bear on the paper's main claims. The quotes below were extracted with the desk quote tool and are verbatim from the cached JATS XML.

Table 1 rows used as checks (verbatim table text, in the order checked):

- Leaf Infection:Month: "Infection:Month 3 175.14 3.1206 0.02741", printed F(3, 175.14) = 3.1206, p = 0.02741.
- Stem Infection:Month: "Infection:Month 3 175.06 1.1493 0.3307", printed F(3, 175.06) = 1.1493, p = 0.3307.
- Overall Infection:Month: "Infection:Month 5 270.65 1.4484 0.2072", printed F(5, 270.65) = 1.4484, p = 0.2072.
- Stem Infection: "Infection 1 7.941 1.1348 0.3181", printed F(1, 7.941) = 1.1348, p = 0.3181.
- Lignin Infection:Month: "Infection:Month 6 313.17 0.2944 0.9394", printed F(6, 313.17) = 0.2944, p = 0.9394.

Text claims read against Table 1:

- Results, leaf material: "Post hoc analysis revealed 53.6% ± 5.30% of leaf material from healthy sites remained undecomposed in June" and, in the same sentence, the infected-site value of 80.3% ± 6.16%, with "Cohen's D = 1.006" printed alongside "Tukey post hoc p = 0.0002".
- Abstract: "By summer, 54% of leaf tissue from healthy sites remained compared to 80% of leaf material from diseased litter."
- Methods, degrees of freedom: "Degrees of freedom were calculated with Satterthwaite's method." This sentence is recorded as the `methods_quote` for each check.

## Deterministic Forensic Verification

Five `nhst` checks were run. Each recomputes the p-value of an F-test from the printed F statistic, the printed numerator and denominator degrees of freedom, and the upper tail of the F distribution. Recomputed values were obtained with scipy's F survival function. The rounding range column shows the p-values implied by the F statistic at its printed precision (plus or minus 0.00005), which is a bound and not an assertion of the paper's exact value.

| Check | Printed F (df1, df2) | Printed p | Recomputed p (point) | Range from F rounding | Verdict |
|---|---|---|---|---|---|
| Leaf Infection:Month | 3.1206 (3, 175.14) | 0.02741 | 0.027411 | 0.027409 to 0.027413 | REPRODUCED_CLEAN |
| Stem Infection:Month | 1.1493 (3, 175.06) | 0.3307 | 0.330741 | 0.330721 to 0.330760 | REPRODUCED_CLEAN |
| Overall Infection:Month | 1.4484 (5, 270.65) | 0.2072 | 0.207154 | 0.207136 to 0.207171 | REPRODUCED_CLEAN |
| Stem Infection | 1.1348 (1, 7.941) | 0.3181 | 0.318069 | 0.318059 to 0.318079 | REPRODUCED_CLEAN |
| Lignin Infection:Month | 0.2944 (6, 313.17) | 0.9394 | 0.939375 | 0.939351 to 0.939400 | REPRODUCED_CLEAN |

All five printed p-values match the recomputed values at the printed number of decimal places. The leaf Infection:Month test is the only one of the five with a printed p below 0.05. Its recomputed p stays below 0.05 across the whole rounding range, so the significance decision the text reports for leaf material is reproduced. Values in the table are printed (F, df, p) or derived (recomputed p and rounding ranges). None were read from a figure.

Derived quantities from the main text, not counted as checks: the June difference between infected and healthy leaf material is 80.3 minus 53.6, which is 26.7 percentage points (26.6 to 26.8 from the half-unit rounding of the two printed means). The printed Cohen's d of 1.006 cannot be recomputed from the main text because no group sizes are printed. Under a simple two-group model with equal n and standard deviations derived from the printed standard errors, d = 1.006 would correspond to about 21 bags per group. That figure depends on an assumption the mixed model does not state, so it is not a verified count. The Tukey p = 0.0002 has no test statistic printed and is not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual is the printed F value itself. Each recomputed p-value matches the printed p at the printed precision without any change to the printed F or df, so no alternative statistic is needed to reproduce the table. Changing a printed F by its rounding half-unit moves the recomputed p by no more than the ranges in the table above, which is a bound computed from the F distribution and not an observed variation.

For the leaf Infection:Month test, the printed p of 0.02741 falls inside the range 0.027409 to 0.027413. Across that range the p remains below 0.05, so the claim that the interaction is significant does not depend on rounding. For the four non-significant infection terms, the recomputed p values lie between 0.207 and 0.940, so no rounding bound approaches the 0.05 decision threshold.

The df are printed to two or three decimals and were used as printed. This audit did not test sensitivity to the df rounding, because the Satterthwaite df are not reproducible from the printed model output.

## Falsification Checks & Alternative Explanations

Each check records the Satterthwaite methods sentence as the `methods_quote`. A different df method (for example Kenward-Roger, or integer df) would generally produce different p-values for the same printed F. The five checks reproduce with the printed Satterthwaite df, so a different df scheme is not indicated for these five tests. This does not test the mixed model's random-effect structure, the transformations, or the residual diagnostics the paper describes.

Discrepancies seen but not counted, per the audit rules:

1. Leaf Infection, F(1, 7.97) = 2.0716, printed p = 0.18817. The recomputed point value is 0.188157 and the rounding range is 0.188152 to 0.188162. The printed value lies about 0.000008 above the top of that range, a one-unit difference in the fifth decimal. The decision (not significant) is unchanged. This test was left out of the checks.
2. Lignin Infection, F(1, 8.00) = 2.5246, printed p = 0.1508. The recomputed point value is 0.150746 and the rounding range is 0.150743 to 0.150750. The printed value is reached only at the top edge of the range. The decision (not significant) is unchanged. This test was left out of the checks.
3. C:N Infection, F(1, 7.98) = 0.0519, printed p = 0.8256. The recomputed point value is 0.825518, which rounds to 0.8255 at four decimals. The printed value lies inside the F rounding range of 0.825436 to 0.825601. The decision (not significant) is unchanged. This test was left out of the checks because the point value differs from the printed value in the last digit.
4. Overall mass, Infection, F printed as 0.00 with p = 0.9971. Any F in [0, 0.005) gives p between 0.9453 and 1.0, so the printed p is consistent with the printed F. No recomputation beyond that bound is possible from the printed value.
5. Timing wording. The abstract says "By summer" and the results give the June values (53.6% and 80.3%). The numbers match after rounding (54% and 80%), but the time label differs. This is a wording difference and was not counted.

No whole-row duplication was found in Table 1. Each row has its own F and p values, so no cloned-tuple finding was considered.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that five printed F-test p-values in Table 1 match the F statistics and degrees of freedom printed beside them, at the printed precision. It does not verify the mixed model, the data, the random-effect specification, the transformations, or the Tukey post hoc results. It does not cover the PERMANOVA and ANCOMBC2 analyses, the ASV tables, the lignin or C:N values reported in Appendix S1, or the Cohen's d values, because those are not recomputable from the main text. Appendix S1 was not available in the cached XML, and the precheck reports one supplement. The main-text figures were not used for any value in this audit. The bundle's `track` and `subfield` fields are set by the routine and do not match the paper's ecology subject; this audit did not change them. The audit makes no statement about intent, and it describes only printed values and the deterministic recomputations above.

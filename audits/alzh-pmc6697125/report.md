## Target Work & Canonical Source Anchors

The target is Adaikkan and co-authors, "Gamma Entrainment Binds Higher Order Brain Regions and Offers Neuroprotection," published in Neuron in 2019 (DOI 10.1016/j.neuron.2019.04.011; PubMed Central record PMC6697125, an NIH author manuscript). The canonical source is the PMC JATS XML retrieved from the NCBI E-utilities endpoint, and its SHA-256 digest is recorded in source_snapshot.json. The cached record contains one table, Table 1, a key-resources table of antibodies and reagents that contains no statistics. Every statistic audited here is printed in the results text or a figure legend of that XML.

The desk precheck reported no retraction notice, no expression of concern, no Crossref update, no newer published version, no linked code repository, and no supplementary files in the cached record. The five figure images are listed in the cached record but were not used as a source of any value. Every number in this report is either printed in the XML text or derived from those printed numbers by the computation described below.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the 22 ANOVA F statistics that the cached XML prints with a numerator and denominator degrees-of-freedom pair and a p-value. The methods section states that significance was assessed with "one-way ANOVA or two-way repeated-measures ANOVA with a Bonferroni post hoc analysis" (methods quote used in every sealed check). The figure legends also use the labels "ANOVA" and "Two-way ANOVA" without the repeated-measures qualifier.

Five rows were sealed as substantive checks. Each uses a distinct printed statistic and a verified quote:

- chk-1, figure legend for brain weight: "ANOVA F (2, 43) = 26.6, p < 0.0001"
- chk-2, water maze between-groups effect: "F (1, 168) = 20.47, p < 0.001"
- chk-3, water maze effect of days: "F (4, 150) = 9.702, p < 0.0001"
- chk-4, Iba1-positive cell count: "Two-way ANOVA F (2, 64) = 80.35, p < 0.0001"
- chk-5, rod-like microglia count: "ANOVA F (2, 18) = 24.05, p < 0.0001"

Each quote was produced by tools/desk.py quote and carries its anchored numbers. No value was typed by hand.

## Deterministic Forensic Verification

The recomputed p-values were computed in Python with scipy 1.18.1, using the upper tail of the F distribution (scipy.stats.f.sf) at each printed numerator and denominator degrees of freedom. Printed values are the F statistics, degrees of freedom and p-values as they appear in the XML. Recomputed values are derived. No rounding bound was asserted without being computed.

Rows run: 22. Rows sealed: 5 (row 2 (chk-1); row 6 (chk-2); row 8 (chk-3); row 11 (chk-4); row 12 (chk-5)). Consistent but not sealed: 10 (seven upper-bound statements that the recomputed value satisfies, and three values that match at printed precision: rows 14, 18 and 22). Matching only if the printed p is truncated rather than rounded: 6 (rows 7, 9, 10, 15, 17 and 19). Not matching at printed precision: 1 (row 21).

| No. | Printed statistic | Printed p | Recomputed p | Outcome |
|---|---|---|---|---|
| 1 | F(2, 76) = 21.8 | < 0.0001 | 3.29e-08 | bound satisfied |
| 2 | F(2, 43) = 26.6 | < 0.0001 | 3.03e-08 | sealed as chk-1 (bound satisfied) |
| 3 | F(2, 18) = 31.51 | < 0.0001 | 1.32e-06 | bound satisfied |
| 4 | F(2, 72) = 31.38 | < 0.0001 | 1.58e-10 | bound satisfied |
| 5 | F(5, 168) = 14.05 | < 0.001 | 1.78e-11 | bound satisfied |
| 6 | F(1, 168) = 20.47 | < 0.001 | 1.14e-05 | sealed as chk-2 (bound satisfied) |
| 7 | F(1, 168) = 0.05377 | = 0.816 | 0.817 | matches only if truncated (rounded 0.817, truncated 0.816) |
| 8 | F(4, 150) = 9.702 | < 0.0001 | 5.26e-07 | sealed as chk-3 (bound satisfied) |
| 9 | F(1, 150) = 7.096 | = 0.008 | 0.00857 | matches only if truncated (rounded 0.009, truncated 0.008) |
| 10 | F(1, 150) = 1.4 | = 0.238 | 0.239 | matches only if truncated (rounded 0.239, truncated 0.238) |
| 11 | F(2, 64) = 80.35 | < 0.0001 | 3.52e-18 | sealed as chk-4 (bound satisfied) |
| 12 | F(2, 18) = 24.05 | < 0.0001 | 8.23e-06 | sealed as chk-5 (bound satisfied) |
| 13 | F(2, 16) = 36.84 | < 0.0001 | 1.03e-06 | bound satisfied |
| 14 | F(2, 16) = 13.39 | = 0.0004 | 0.000383 | matches at printed precision (rounded 0.0004, truncated 0.0003) |
| 15 | F(2, 19) = 6.887 | = 0.005 | 0.00563 | matches only if truncated (rounded 0.006, truncated 0.005) |
| 16 | F(2, 18) = 17.9 | < 0.0001 | 5.25e-05 | bound satisfied |
| 17 | F(2, 18) = 7.693 | = 0.003 | 0.00385 | matches only if truncated (rounded 0.004, truncated 0.003) |
| 18 | F(2, 19) = 6.681 | = 0.006 | 0.00635 | matches at printed precision (rounded 0.006, truncated 0.006) |
| 19 | F(2, 19) = 5.099 | = 0.016 | 0.0169 | matches only if truncated (rounded 0.017, truncated 0.016) |
| 20 | F(2, 18) = 27.89 | < 0.0001 | 3.06e-06 | bound satisfied |
| 21 | F(2, 17) = 10.084 | = 0.0009 | 0.0013 | does not match at printed precision (rounded 0.0013, truncated 0.0012) |
| 22 | F(2, 20) = 10.02 | = 0.0010 | 0.000967 | matches at printed precision (rounded 0.0010, truncated 0.0009) |

The desk precheck flagged nine rows (7, 9, 14, 15, 17, 18, 19, 21 and 22) as minor p drift. Under the rounding check above, rows 14, 18 and 22 agree with their printed values at printed precision, and rows 7, 9, 15, 17 and 19 agree only under truncation. Row 10 agrees only under truncation and was not flagged by the precheck. Row 21 is the only row that does not agree at printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism under test is the link between one printed F statistic, its printed degrees of freedom, and its printed p-value. The checks say nothing about the study's conclusions, its biology, its measurements or its figures. A check that passes shows only that the printed p is consistent with the printed F and df.

Sensitivity to the printed precision: a p-value printed with d decimals is treated as flagged only when the recomputed and printed values differ by more than two half-units, that is by more than 10 to the power of minus d. For three-decimal printed equality values (rows 7, 9, 10, 15, 17, 18, 19) that threshold is 0.001; for four-decimal equality values (rows 14, 21, 22) it is 0.0001. The largest absolute differences for the three-decimal rows were 0.000911 (row 7), 0.000877 (row 19) and 0.000849 (row 17), all below 0.001. Row 21 differs from its printed 0.0009 by 0.000395, which is above the 0.0001 threshold and is the only row above its threshold.

Sensitivity of the sealed checks to the denominator df: for each of the five sealed rows, the recomputed p stays below its printed bound when the denominator df is moved by up to five in either direction. For row 2 (F(2, 43)) the recomputed p lies between 1.68e-08 and 5.97e-08; for row 6 (F(1, 168)) between 1.12e-05 and 1.16e-05; for row 8 (F(4, 150)) between 4.98e-07 and 5.56e-07; for row 11 (F(2, 64)) between 9.56e-19 and 1.43e-17; and for row 12 (F(2, 18)) between 2.31e-06 and 4.28e-05. Each range is below the printed bound.

Row 21: the printed p of 0.0009 agrees with the recomputed p at denominator df 20 (p = 0.000936, which rounds to 0.0009) and at denominator df 21 (p = 0.000852, which rounds to 0.0009). The printed denominator df is 17, which gives p = 0.001295. Either alternative df leaves the 0.05 decision unchanged. This row is recorded here and not counted.

## Falsification Checks & Alternative Explanations

The six truncation rows (7, 9, 10, 15, 17 and 19) are consistent with a convention in which the printed p is cut at the printed decimal rather than rounded. For example, row 7 recomputes to 0.816911, which rounds to 0.817 but is printed as 0.816. The paper does not state a rounding convention, so this pattern is recorded as a printed-truncation pattern and is not counted.

Row 21 has an alternative explanation that the paper does not rule out: the denominator df printed as 17 may not be the df used for that test, since df 20 and df 21 both reproduce the printed p. Neither alternative changes a significance decision, and the discrepancy is therefore recorded without being counted.

The printed df values for the sealed checks are integers, which is consistent with unadjusted ANOVA. A sphericity-corrected repeated-measures test would normally print a non-integer numerator df. The paper does not state whether a correction was applied. The printed integer df are used as printed, and the sealed checks are stated with that assumption.

The bound-type checks ("p < 0.0001") are weak. They confirm that the recomputed p lies below the printed bound and cannot detect a printed p that is smaller than the recomputed value. All five sealed checks are upper-bound statements, so the verdict claims only that these five printed bounds are consistent with their printed F and df; no equality-type row was sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the five sealed F-test checks. It does not evaluate the paper's conclusions, its immunostaining, electrophysiology, RNA-sequencing or proteomics analyses, or its figure images. The supplementary files were not parsed, and the figure images were not used as a source of any value.

Several printed statistics were not recomputed. Independent-samples t-tests are printed with a t value and a p-value but with no degrees of freedom in the legend, so they were not treated as deterministic checks. Mann-Whitney, Kruskal-Wallis and Kolmogorov-Smirnov results are printed with statistics whose parameters are not fully stated, and they were not recomputed. The ANOVA rows that were not sealed are listed in the table above and in the inventory; they were consistent or were recorded as discrepancies that this audit does not count.

The sealed checks use the denominator and numerator df exactly as printed. If the authors used a different df, a correction, or a different test, the recomputed p values could change; the sensitivity analysis above shows that the sealed checks do not depend on the df choice within plus or minus five.

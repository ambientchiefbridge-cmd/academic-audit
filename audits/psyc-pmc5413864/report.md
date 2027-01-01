# Audit Report: Dopamine transients are sufficient and necessary for acquisition of model-based associations

- Work ID: `psyc-pmc5413864`
- Track: `psych-behavior`
- DOI: `10.1038/nn.4538`
- PMCID: `PMC5413864`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of the PMC author manuscript (`pmc_pmc5413864`, SHA-256 `00475661d5b24ad452e6132269abecb72bc65e7691b2ae2093a7c05de0b62ffe`). The paper reports two rat experiments on sensory preconditioning and optogenetic manipulation of VTA dopamine neurons, with ANOVA results given in the Results text and in the figure legends. The cached source contains no table elements, so every printed statistic checked here comes from running text or a legend. Two supplementary files are listed in the source but were not downloaded; the supplementary information is therefore not checked. The cached text describes the Experiment 1 laser as lasting 2 s. A later author correction states that it lasted 1 s, so the cached copy predates that correction.

## Audited Claims & Verbatim Quotes

The Experiment 2 results paragraph reads: "due to a significant difference in responding to cues A and B in the NpHR group ( F (1,39) =4.952, p =0.012) that was not present in the eYFP group ( F (1,39) =0.742, p =0.483)." The Experiment 2 preconditioning paragraph reads: "revealed no main effect ( F (1,39) = 1.88, p = 0.177) nor any interaction with group ( F (3, 117) = 0.425, p = 0.736)." Both passages are quoted from the cached source through the verified quote extraction, so the spacing inside the parentheses is the source's own.

The same three statistics appear again in the Figure 5 legend, and other Results statistics repeat in figure legends. Each row below was recomputed once from the printed F value and its printed degrees of freedom.

## Deterministic Forensic Verification

Precheck flagged 28 entries, several of them repeats. Most flags came from setting the p-value precision one digit too high (for example, reading "p = 0.46" as if it had three decimals), so they are not findings. All 27 unique F statements in the text were rerun here with each p-value rounded to its printed decimals. F statistics were treated as upper-tail tests, as SciPy's F survival function computes them, and the interval for each recomputed p was taken over the half-unit rounding of the printed F. Three rows fail. The sealed checks are the three failing rows. Counted from the table below after the final edit: 27 rows run, 24 passed, 3 failed and sealed. No passing row was sealed as a separate check.

The recomputation used SciPy's F survival function. 
| # | Printed statistic | Printed p | Recomputed two-sided p (rounding interval) | Result |
|---|---|---|---|---|
| 1 | F(4,140)=1.52 | 0.2 | 0.1996 [0.1982, 0.2011] | pass |
| 2 | F(4,140)=0.276 | 0.893 | 0.8931 [0.8928, 0.8934] | pass |
| 3 | F(3,105)=39.71 | <0.0001 | p below 0.0001 | pass |
| 4 | F(1,35)=0.553 | 0.46 | 0.4621 [0.4601, 0.4641] | pass |
| 5 | F(3,105)=0.13 | 0.94 | 0.9421 [0.9390, 0.9451] | pass |
| 6 | F(1,35)=4.372 | 0.044 | 0.0439 [0.0439, 0.0439] | pass |
| 7 | F(1,35)=0.001 | 0.982 | 0.9750 [0.9693, 0.9823] | pass |
| 8 | F(1,35)=0.287 | 0.595 | 0.5955 [0.5952, 0.5959] | pass |
| 9 | F(1,35)=4.599 | 0.039 | 0.0390 [0.0390, 0.0390] | pass |
| 10 | F(1,35)=4.154 | 0.049 | 0.0491 [0.0491, 0.0492] | pass |
| 11 | F(1,35)=8.52 | 0.006 | 0.0061 [0.0061, 0.0061] | pass |
| 12 | F(1,35)=0.006 | 0.94 | 0.9387 [0.9362, 0.9413] | pass |
| 13 | F(1,35)=0.153 | 0.698 | 0.6981 [0.6976, 0.6985] | pass |
| 14 | F(1,35)=5.277 | 0.028 | 0.0277 [0.0277, 0.0277] | pass |
| 15 | F(1,8)=0.028 | 0.871 | 0.8713 [0.8701, 0.8724] | pass |
| 16 | F(1,8)=2.802 | 0.133 | 0.1327 [0.1327, 0.1327] | pass |
| 17 | F(1,8)=6.777 | 0.031 | 0.0315 [0.0315, 0.0315] | pass |
| 18 | F(1,8)=13.425 | 0.006 | 0.0064 [0.0064, 0.0064] | pass |
| 19 | F(1,39)=1.88 | 0.177 | 0.1782 [0.1776, 0.1787] | FAIL |
| 20 | F(3,117)=0.425 | 0.736 | 0.7354 [0.7351, 0.7358] | pass |
| 21 | F(3,105)=43.181 | <0.0001 | p below 0.0001 | pass |
| 22 | F(1,39)=0.094 | 0.761 | 0.7608 [0.7602, 0.7614] | pass |
| 23 | F(1,39)=1.113 | 0.298 | 0.2979 [0.2978, 0.2980] | pass |
| 24 | F(1,39)=5.94 | 0.019 | 0.0195 [0.0194, 0.0195] | pass |
| 25 | F(1,39)=4.68 | 0.037 | 0.0367 [0.0366, 0.0368] | pass |
| 26 | F(1,39)=4.952 | 0.012 | 0.0319 [0.0319, 0.0319] | FAIL |
| 27 | F(1,39)=0.742 | 0.483 | 0.3943 [0.3941, 0.3944] | FAIL |

The three failing rows are:

1. F(1,39) = 4.952, printed p = 0.012. The printed F and df give p = 0.0319, which rounds to 0.032. The recomputed value is 0.0199 higher than the printed one, and the rounding interval of F (4.9515 to 4.9525) does not bring it within the printed tolerance.
2. F(1,39) = 0.742, printed p = 0.483. The printed F and df give p = 0.3943, which rounds to 0.394.
3. F(1,39) = 1.88, printed p = 0.177. The printed F and df give p = 0.1782 at its midpoint. Over the rounding interval of F (1.875 to 1.885), p lies between 0.1776 and 0.1787, so the printed 0.177 sits outside the range (its own half-unit tolerance ends at 0.1775). The gap is small, which is why this row is classed as minor rounding.

Each failing row is sealed as a `nhst` check with its verbatim source quote and the falsification fields the kernel requires.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three failing rows, the values that would reproduce the printed p-values are derived, not printed. At df2 = 39, the F value that gives p = 0.012 is 6.945, the F that gives p = 0.483 is 0.502, and the F that gives p = 0.177 is 1.890. The printed F would have to change by about 2.0 in the first row (4.952 to 6.945), by 0.24 in the second (0.742 to 0.502), and by 0.01 in the third (1.88 to 1.890).

Sensitivity to the degrees of freedom was tested over df2 from 30 to 49 for the first two rows, with no match. For the third row, df2 from 43 to 49 reproduces 0.177, but the same paper's cue and group tests in the same design give df2 = 39, which corresponds to 41 rats. So df2 = 43 to 49 is not a plausible alternative here.

Under a one-tailed test derived from the t statistic (t = sqrt(F)), the p-values would be 0.016, 0.197 and 0.089 for the three rows. None of these reproduces the printed p-value.

For the first two rows the printed direction and significance are unchanged. The recomputed p of 0.032 for the NpHR comparison is still below 0.05, and the recomputed p of 0.394 for the eYFP comparison is still above 0.05. The third row is a non-significant main effect in both cases. The significance decision is therefore not changed by any of the three rows.

## Falsification Checks & Alternative Explanations

Alternative explanations were checked against the text. The Statistical Analyses section says that simple main effects "were planned and orthogonal and therefore did not necessitate controlling for multiple comparisons", so no correction was applied to the first two rows. A correction would only raise p, so it cannot turn 0.032 into 0.012. Greenhouse-Geisser or Huynh-Feldt corrections do not apply because df1 = 1. The analyses were run in SPSS as mixed-design repeated-measures ANOVAs, with no adjustment described for the main effect in the third row.

Several benign alternatives do not reproduce the printed values: other df2 values, one-tailed tests, and rounding of the F value. The printed p-values in the first two rows are therefore not explained by a stated method.

Some other statements in the paper could not be sealed as checks, and are listed here without a verdict.

- The Experiment 2 conditioning day effect is printed as F(3,105) = 43.181, with p < 0.0001. The same three-factor ANOVA prints df2 = 39 for its other tests, which corresponds to 41 rats, and the repeated-measures error df for day would then be 117. The p-value is far below 0.0001 under either df, so no decision is affected, but the df are not reconciled in the text.
- The Experiment 1 Subjects paragraph says 37 rats were used and six were removed before analysis, which would leave 31. The analysed df of 35 and group sizes of 18 and 19 both imply 37 rats. The text does not reconcile these counts.
- The Results contain a typo, F(1.39) = 0.008, for the cue effect in Experiment 2 conditioning. The intended df is presumably (1,39).
- The Figure 5 legend defines "**" as significance "at the p<0.012". That threshold does not match the stated alpha of 0.05 and is not checked here.
- The Supplementary Information was not downloaded, so Figures S1 to S4 are untested.

Prior scrutiny: two published notices exist. A corrigendum (2017-08-01) corrects duplicated and mis-scaled histograms in Figures 2c and 5c and one plotted data point. An author correction (2018) corrects the Experiment 1 laser duration from 2 s to 1 s. Neither notice changes the F statistics or p-values audited here.

## Limitations & Scope of Verdict

This audit covers only the printed statistics in the Results text and figure legends of the cached JATS source. It does not cover the figures themselves, which were not read for values, or the supplementary files, which were not downloaded. The source has no tables, so there is no table-level reconciliation.

Only three rows are sealed as failing checks. The other 24 F statements were recomputed with SciPy and are reported in the table above, but they are not sealed as separate checks. The kernel's `nhst` check tests unadjusted p-values, and the paper describes its simple-effects tests as planned and uncorrected, so that condition holds for the sealed rows.

The verdict concerns only whether the printed p-values follow from the printed F and df. It says nothing about whether the underlying experiment or its conclusions are correct. The paper's data statement says the data are available on reasonable request, so raw data were not examined.

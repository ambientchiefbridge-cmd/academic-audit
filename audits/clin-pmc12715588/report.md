# Audit Report: Updated Meta-Analysis of Catheter Ablation Versus Medical Therapy in Atrial Fibrillation With Heart Failure With Preserved Ejection Fraction

- Work ID: `clin-pmc12715588`
- Track: `clinical-trials`
- DOI: `10.1002/joa3.70236`
- PMCID: `PMC12715588`
- Journal: Journal of Arrhythmia (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12715588` (`jats_xml`): the full-text JATS XML cached from PubMed Central for PMC12715588, used as the canonical source for every quote and figure in this audit.
- The registration of the included trial AMPERE is listed as NCT04282850 in the discussion. The paper's own registration is PROSPERO CRD420251069889.

The target is a systematic review and random-effects meta-analysis of 12 studies: four randomized controlled trials and eight propensity-score-matched cohort studies. The pooled sample is 43,584 individuals, of whom 14,206 received catheter ablation and 29,378 received medical therapy. Outcomes are the primary composite of mortality or heart failure hospitalization, heart failure hospitalization, all-cause mortality, atrial fibrillation recurrence, cardiovascular mortality, all-cause hospitalization, and stroke. Pooled hazard ratios are given with 95 percent confidence intervals and two-sided p-values.

## Audited Claims & Verbatim Quotes

The Results and Abstract report the composite as "HR, 0.53; 95% CI, 0.41-0.68; p < 0.01". The AF recurrence outcome is reported as "0.64 (95% CI: 0.38-1.10; p = 0.11)". All-cause mortality is reported as "0.64 (95% confidence interval: 0.45-0.91; p = 0.01)". Cardiovascular mortality is reported as "0.41 (95% CI: 0.18-0.90; p = 0.03)". The methods state that "random-effects models (DerSimonian-Laird) were employed to synthesize the studies". All locators in the proof file were generated with the desk quote tool.

## Deterministic Forensic Verification

Four checks were run on pooled hazard ratios. Values are labelled as printed (read from the paper), derived (computed here from printed values), or read from a figure (none in this audit). The meta-analysis has no per-study outcome data, so heterogeneity statistics and subgroup comparisons could not be recomputed from the printed content.

Check chk-1 (composite, printed HR 0.53, CI 0.41 to 0.68, p < 0.01). The geometric mean of the printed CI bounds is 0.5280 (derived), which lies inside the rounding range [0.5229, 0.5332] (derived from rounding each printed bound by plus or minus 0.005). The kernel log-ratio check returned no midpoint anomaly, so the verdict is REPRODUCED_CLEAN. The Wald p-value from the printed CI is below 1e-5 (derived), consistent with p < 0.01.

Check chk-2 (AF recurrence, printed HR 0.64, CI 0.38 to 1.10, p = 0.11). The geometric mean of the printed CI bounds is 0.6465 (derived), with rounding range [0.6408, 0.6522] (derived). The printed HR of 0.64 lies in the overlap of this range with the printed rounding band, so the check is consistent within rounding. The Wald z is -1.646 and the two-sided p is 0.0998 (derived), with a p range of [0.0886, 0.1117] across rounding of the CI bounds and the HR (derived). The printed p of 0.11 lies inside that range. Verdict REPRODUCED_CLEAN.

Check chk-3 (all-cause mortality, printed HR 0.64, CI 0.45 to 0.91, p = 0.01). The Wald z from the printed CI is -2.484 (derived), with a two-sided p of 0.01298 (derived). The p range across rounding is [0.00963, 0.01710] (derived). The printed p of 0.01 is consistent at two decimal places. Verdict REPRODUCED_CLEAN.

Check chk-4 (cardiovascular mortality, printed HR 0.41, CI 0.18 to 0.90, p = 0.03). The geometric mean of the printed CI bounds is 0.4025 (derived), with rounding range [0.3958, 0.4092] (derived). The printed HR of 0.41 lies inside this range. The two-sided p is 0.02989 (derived), with range [0.02461, 0.03590] (derived), which contains the printed 0.03. Verdict REPRODUCED_CLEAN.

Sample-size bookkeeping in Table 1 was recomputed and is not counted as a kernel check. The 12 ablation counts sum to 14,206 and the 12 control counts sum to 29,378 (derived), which together give 43,584 and match the Results text exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed pooled HR relates to its CI on the log scale. Each pooled estimate is consistent with the geometric midpoint of its printed CI within the rounding bounds described above, so no counterfactual value is needed to reproduce a printed estimate. For the composite, the printed HR of 0.53 would need to lie outside [0.5229, 0.5332] to be inconsistent with the printed CI, and it does not. For AF recurrence the midpoint sensitivity is larger because the CI is wide, and the printed 0.64 is reproduced only at the edge of the rounding band (derived bounds [0.6408, 0.6522]).

Rounding sensitivity is the main constraint. A printed p of 0.01 for all-cause mortality is reproduced only with the p-range [0.00963, 0.01710] (derived), so the printed value is consistent but close to the lower edge. The two subgroup hazard ratios from the study-design stratification, observational 0.46 (0.36 to 0.60) and randomized 0.65 (0.49 to 0.86), give a between-subgroup z of -1.784 and a two-sided p of 0.0745 (derived from the printed CIs). The paper does not report this subgroup test, so it is noted here and not counted.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN verdict carries the methods quote required by the schema. The methods state that random-effects models with the DerSimonian-Laird estimator were used, which is the estimator assumed in the recomputations. Alternative explanations such as a different pooling estimator (for example, a Hartung-Knapp adjustment, which the methods mention only for meta-regression) would change the CI widths and would not be detected by the midpoint checks. The midpoint checks test internal log-scale symmetry, which holds for a Wald interval regardless of the estimator, so they are not sensitive to the choice of estimator.

Several printed statements were compared to each other and were not counted as kernel checks. The methods formula for the standard error is printed as "SE = ln(upper 95% CI) - ln(lower 95% CI)/2 x 1.96", which read literally does not give the standard error. The reading (ln upper minus ln lower) divided by (2 times 1.96) reproduces the printed p-values in chk-1 through chk-4 (derived). The AF recurrence result is described in the Results as "the p-value indicates a strong overall treatment effect favoring catheter ablation", while the printed p is 0.11 and the printed CI of 0.38 to 1.10 includes 1.0. The Table 1 entry for Xie (2024) reports baseline LVEF as "63 (59-60)", a median outside its printed interval. The Table 2 risk-of-bias table lists a cohort study "Nor M 2025" that does not appear in Table 1, which lists "Long (2025)" in that position. The text cites Arora 2020 and Tsuda 2013, while Table 1 and Table 2 give Arora 2021 and Tsuda 2023. The composite is defined as mortality or heart failure hospitalization in the Discussion, but as hospitalizations and disease progression in the Results.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on four substantive checks of pooled hazard ratios and their confidence intervals, with the Table 1 study-level sample sizes reconciled as a separate bookkeeping check. The audit could not recompute heterogeneity statistics (I squared, Q), the random-effects weights, the leave-one-out sensitivity results, the funnel plot, or the subgroup test, because the per-study estimates and standard errors are not printed in the cached source. The supplementary Table S1 and Figure S1 through S4 were not in the cached source and were not examined.

The checks confirm internal arithmetic consistency between each printed pooled estimate and its printed interval and p-value, within the rounding bounds described. They do not confirm that the included studies were correctly extracted, that the risk-of-bias ratings are accurate, or that the pooled estimates are unbiased. The verdict does not assess the clinical conclusions, which the paper itself describes as hypothesis-generating because most included studies are observational. The discrepancies listed in the falsification section are reported descriptively and are not counted as defects.

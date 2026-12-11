# Audit Report: Calcium and vitamin D supplementation impact on survival in patients with moderate concomitant aortic and mitral valve disease.

- Work ID: `nutr-pmc11921181`
- Track: `nutrition-epi`
- DOI: `10.21037/cdt-24-324`
- PMCID: `PMC11921181`
- Journal: Cardiovascular diagnosis and therapy

## Target Work & Canonical Source Anchors

The target is a brief report of a retrospective observational cohort. The paper describes 3,257 adults with moderate concomitant aortic and mitral valve disease seen at one center between January 2010 and December 2020, of whom 984 (30%) were recorded as taking calcium with vitamin D. The primary composite outcome is all-cause mortality or heart failure hospitalization, and the analysis uses Kaplan-Meier curves, log-rank tests and Cox hazard ratios. The article was received 2024-07-26, accepted 2024-11-20 and published 2025-02-25.

The canonical source is the PMC JATS XML, `pmc_pmc11921181`, with SHA-256 `29e9affb7c17f287913d419a5375f62581724bdb2d81a7d1e6756f569c7f1856` as recorded in `source_snapshot.json`. Table 1 is the only table. The four Kaplan-Meier figures were not used as numeric inputs, so no value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit tested the arithmetic consistency of four hazard-ratio statements and of the printed counts and totals in Table 1. The quoted fragments below are the numeric spans located with `desk.py quote`.

1. All-cause mortality, supplemented versus not: `HR, 1.114; 95% CI: 1.003-1.237, P=0.043`.
2. Aortic stenosis subgroup: `HR, 1.203; 95% CI: 1.017-1.425, P=0.03`.
3. Aortic regurgitation subgroup: `HR, 1.044; 95% CI: 0.913-1.193, P=0.53`.
4. Heart failure hospitalization: `HR, 1.003; 95% CI: 0.884-1.139, P=0.96`.
5. Table 1, diabetes row: `Diabetes 879 (27.0) 387 (37.0) 492 (22.2) 1,690 (74.4) 688 (69.9)`. The columns are total, aortic stenosis, aortic regurgitation, no supplement and supplement.

## Deterministic Forensic Verification

Four checks were counted. Each check's parameters are stored in `proof.json`.

Checks chk-2 to chk-5 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) tested each hazard ratio against its printed interval and printed p-value. The log-scale midpoint of each interval equals the printed ratio within 0.0007 (for example sqrt(1.003 x 1.237) = 1.1139 against the printed 1.114, derived), and each p-value implied by the interval agrees with the printed p. The implied p-values are derived as a two-sided Wald test on the log scale with 1.96 as the critical value. Rounding the interval endpoints by plus or minus 0.0005 gives these ranges:

- All-cause mortality: derived p = 0.0436, range 0.0418 to 0.0454, printed 0.043.
- Aortic stenosis: derived p = 0.0317, range 0.0309 to 0.0325, printed 0.03.
- Aortic regurgitation: derived p = 0.528, range 0.5219 to 0.5341, printed 0.53.
- Heart failure hospitalization: derived p = 0.963, range 0.9567 to 0.9693, printed 0.96.

Each printed p-value lies inside its derived range, and all four checks returned REPRODUCED_CLEAN. The hazard ratios and intervals are printed values; the Wald standard errors, implied p-values and midpoints are derived.

The Table 1 diabetes row was also tested for margin consistency and was not counted, for the reason given in the next section. As printed, the row reads 879 (27.0) for the total, 387 and 492 for the valve subgroups, and 1,690 (74.4) and 688 (69.9) for the no-supplement and supplement columns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the diabetes row of Table 1. The valve-subgroup entries 387 and 492 sum to 879 (derived), matching the total column. The supplement-column entries 1,690 and 688 sum to 2,378 (derived), which exceeds 879. Their complements within each column, 2,273 minus 1,690 = 583 and 984 minus 688 = 296, sum to 879 exactly (derived), and the printed percentages 74.4 and 69.9 agree with 1,690 and 688 over their column sizes. The most specific explanation the numbers support is that the two supplement cells report the non-diabetes count rather than the diabetes count. A label inversion of this kind is a reporting error that leaves the underlying data intact, so the row is recorded as an uncounted discrepancy and not as a finding. The text does not state which reading applies.

For the counted hazard-ratio checks, no counterfactual value is needed, and the rounding ranges above show the printed p-values are stable across the printed precision.

A second arithmetic observation is reported but not counted. Using the printed age means for the valve subgroups, 74.6 years (n = 1,045) and 70.5 years (n = 2,212), the derived weighted mean is 71.815, with an interval of 71.765 to 71.865 under one-decimal rounding. The printed total mean of 71.73 lies just outside that interval. The supplement-group split reproduces the printed total mean (derived 71.732). The precheck also reported a baseline-distribution lead for Table 1 from the Carlisle-Stouffer method; it was not counted, because allocation in this observational comparison was not randomized.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods statement: "Cox proportional hazard analyses were performed to consider the association between potential predictors and survival outcomes, reporting hazard ratios (HRs), and 95% confidence intervals (CIs)." The checks assume Wald-type intervals on the log scale, and the close agreement of midpoints and p-values with the printed values supports that assumption. These checks do not test whether the Cox models were adjusted, which covariates were included, or whether the proportional-hazards assumption held.

For the uncounted diabetes row, the alternatives considered were a label inversion in the two supplement cells, a single transcription error, and different definitions or analysis populations across columns. A single transcription error would not explain why both supplement cells fail in the same direction while their complements sum exactly to the total. The table footnote states only the data format and abbreviations, so it does not settle the question. Because a benign labelling explanation fits the printed numbers exactly, no defect is asserted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the four hazard-ratio statements and their intervals and p-values. It makes no claim about the correctness of the survival models or the effect of supplementation on mortality. The audit did not use raw data, which the paper does not provide. Two supplement PDF files were listed in the source but were not parsed. Kaplan-Meier curves were not digitized, and no value was read off a figure image. The Table 1 diabetes row, the valve-subgroup age mean, and the Carlisle lead are reported above for reader assessment and are not counted. Each value in this report is either printed in the source or derived by the arithmetic shown.

# Audit Report: Exposure to lead and incidence of Alzheimer's disease and all-cause dementia in the United States.

- Work ID: `nutr-pmc12895363`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71075`
- PMCID: `PMC12895363`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

The target is a prospective cohort analysis that links baseline lead measurements from the National Health and Nutrition Examination Survey (NHANES) to Medicare claims and National Death Index records, then estimates incident Alzheimer's disease (AD) and all-cause dementia with survey-weighted Cox models. The single canonical source is the PMC JATS XML record, recorded in the source snapshot as `pmc_pmc12895363` (`jats_xml`, SHA-256 `85d4aea3d5761e87900d3587260571ec221bd56a5f6418c63b845503b7474a4c`). Every quote in the proof file was produced by `desk.py quote` against that cached file.

The printed sample sizes used in this audit are 8,038 participants in continuous NHANES 1999 to 2016 with measured blood lead (Table 1), of whom 1,260 developed all-cause dementia and 587 developed AD. The estimated bone lead subsample is 4,824 participants, with 443 AD cases and 922 all-cause dementia cases (text and Table 2 note). NHANES-III, with a separate blood lead sample of 6,217, was not audited in this bundle.

The scaffold metadata gives a 2026 publication year, DOI 10.1002/alz.71075, and no received, accepted, or published dates. No timeline check was run on those fields, and the precheck reported no timeline flags. The precheck found three printed tables, two figures, and two supplementary files. The figures were not read, and no value in this report was taken from a figure image.

## Audited Claims & Verbatim Quotes

Five checks are recorded in `proof.json`. Three are ratio checks on hazard ratios printed in Table 2 and the Results text: the per-doubling hazard ratio for estimated patella lead and all-cause dementia (1.82, 95% CI 1.26 to 2.63), the per-doubling hazard ratio for estimated patella lead and AD (1.74, 95% CI 1.00 to 3.01), and the per-doubling hazard ratio for blood lead and AD (0.90, 95% CI 0.80 to 1.02). Two are count checks on the blood lead quartile tables: AD cases by quartile (101, 127, 152, 207) against the quartile participant totals (1,706, 1,792, 2,075, 2,465), and all-cause dementia cases by quartile (204, 239, 330, 487) against the same totals.

The methods claim the checks depend on is the survey-weighted Cox model, which the methods section states in the form recorded in each check's `methods_quote` field. The verbatim anchors for the numeric claims are the Table 2 and Results text passages recorded in each check's `source_locator`.

## Deterministic Forensic Verification

The kernel `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode returned REPRODUCED_CLEAN for the three hazard ratio checks, with no anomalies. The kernel `contingency` returned REPRODUCED_CLEAN for both count tables. For each count table, the computed row totals (587 and 7,451, and 1,260 and 6,778) and column totals (1,706, 1,792, 2,075 and 2,465) match the printed values, and the grand total is 8,038.

The following values were derived from printed numbers and were not printed by the paper. Non-AD counts per blood lead quartile are 1,605, 1,665, 1,923 and 2,258, summing to 7,451. Non-dementia counts are 1,502, 1,553, 1,745 and 1,978, summing to 6,778. Both sums agree with the printed Table 1 totals. In the bone lead subsample, the patella quartile AD counts (14, 54, 137, 238) sum to 443, the tibia quartile AD counts (13, 55, 126, 249) sum to 443, the patella dementia counts (40, 121, 257, 504) sum to 922, and the tibia dementia counts (34, 121, 245, 522) sum to 922. The participant totals for both bone lead measures sum to 4,824. These agree with the subsample counts in the text. Non-dementia and non-AD counts in that subsample are 3,902 and 4,381.

For the three hazard ratio checks, the geometric midpoint of the printed confidence interval was computed for each. For 1.82, the midpoint is 1.8204 (rounding range 1.8150 to 1.8257). For 1.74, it is 1.7349 (1.7292 to 1.7407). For 0.90, it is 0.9033 (0.8983 to 0.9084). Each rounding range overlaps the printed value's rounding window.

Two p-values were compared with a Wald-type calculation from the printed hazard ratio and confidence interval, with the p-value grid over printed rounding and design degrees of freedom from 1 to 2,000. The p-value of 0.004 for the all-cause patella hazard ratio is reproduced by a t-based Wald test with about 10 to 16 degrees of freedom. The p-values of 0.91 (tibia AD) and 0.01 (tibia all-cause) are also reproduced. The p-value of 0.03 for the patella AD hazard ratio falls outside the range of every degree-of-freedom value tested (about 0.046 to 0.051), and the p-value of 0.14 for the blood lead AD hazard ratio falls outside the range (about 0.05 to 0.12). These two differences were not counted as findings, because the paper does not state which test produced its p-values, and likelihood-ratio or score tests can differ from Wald-type values with few events. The kernel tests only whether the interval and the p-value agree on significance, and both of these pairs agree on that.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The paper's counterfactual is a population attributable fraction (PAF). Table 3 and the text report that lowering estimated patella lead to the 25th percentile of 19.5 µg/g would correspond to 18% (95% CI 2% to 32%) of all-cause dementia cases. This PAF was printed, not recomputed. The calculation depends on each participant's exposure value and on the fitted contrasts, and neither the individual exposure distribution nor the per-participant predictions are published. The printed reference concentration is consistent with the second patella quartile's printed lower bound of 19.51 µg/g, a difference of 0.01 µg/g that is within the rounding of the printed values.

The sensitivity analysis is limited to rounding. Printed hazard ratios and interval bounds are given to two decimals, so each printed bound can shift by up to 0.005. For the patella AD interval, the printed lower bound of 1.00 corresponds to a value between 0.995 and 1.005. The null value of 1 therefore lies inside or at the edge of the interval depending on the unpublished digits, and the printed digits cannot settle whether the interval excludes 1. The reported p-value of 0.03 is consistent with an interval excluding 1, but not with any Wald-type test tested above for this interval.

## Falsification Checks & Alternative Explanations

Each check carries the required `methods_quote` field, a verbatim statement that the analysis used survey-weighted Cox proportional hazards models. The count checks confirm that the tables reconcile with each other and with Table 1, so the printed case counts are not contradicted by their own totals.

Two alternative explanations were considered for the two p-value differences. The first is that the p-values come from a likelihood-ratio, score, or Rao-Scott test rather than a Wald test on the printed interval, which the paper does not state. The second is a rounding or transcription difference in the printed p-values, which cannot be separated from the first explanation with the printed values alone. Neither was tested further, because the required inputs (individual-level data and the test specification) are not in the cache. The paper's Table S11 competing-risk results and supplementary tables were not examined.

The checks do not address whether the hazard ratios are causally interpretable, whether the bone lead values, which are model predictions from the Normative Aging Study, are accurate for NHANES participants, or whether the Medicare-based outcome ascertainment is complete. Those questions are outside the scope of a deterministic reproduction of the printed numbers.

## Limitations & Scope of Verdict

This verdict covers five printed numeric checks: three hazard ratio intervals and two case-count tables from the cached JATS XML. It does not cover the NHANES-III analysis, the supplementary tables, the Kaplan-Meier figures, the population attributable fraction, or the competing-risk and sensitivity analyses. No individual-level data were available, so no hazard ratio, PAF, or p-value was recomputed from raw data. The rounding ranges quoted above were computed from printed digits only. The two p-value differences described in the deterministic section are reported as observations and do not change the verdict. The verdict applies to the internal consistency of the printed tables and text for the checks listed, not to the validity of the study design or conclusions.

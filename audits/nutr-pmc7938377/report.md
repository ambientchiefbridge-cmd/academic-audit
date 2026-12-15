# Audit Report: Diagnosis of non-consensus transient ischaemic attacks with focal, negative, and non-progressive symptoms

- Work ID: `nutr-pmc7938377`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31961-9`
- PMCID: `PMC7938377`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports findings from the Oxford Vascular Study (OXVASC) comparing 570 patients with non-consensus transient ischaemic attacks (TIAs), 1021 patients with classic TIAs, and 1287 patients with minor ischaemic stroke (total 2878 patients recruited between April 1, 2002, and March 31, 2018). The canonical anchor is the JATS full-text XML (`pmc_pmc7938377`), hashed in `source_snapshot.json`. No ClinicalTrials.gov identifier is linked to this prospective population-based observational cohort. The XML contains two tables (`tbl1` and `tbl2`) and four figure captions. Precheck reference lookups returned HTTP 429, so reference-level citation checks were not performed.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to `pmc_pmc7938377`. First and second, Table 2 (`tbl2`) reports baseline arterial stenosis of 50% or greater among 467 imaged patients with non-consensus TIA as `55/467 (12%)` in the anterior circulation and `84/467 (18%)` in the posterior circulation, followed by five symptom subgroup rows (`23/169`, `7/45`, `9/83`, `5/45`, and `9/125` for anterior; `35/169`, `14/45`, `15/83`, `6/45`, and `13/125` for posterior). Third, Table 1 (`tbl1`) reports sex counts and percentages (`281 [49%]` male, `289 [51%]` female for non-consensus TIA; `499 [49%]` male, `522 [51%]` female for classic TIA; `p=0·87`). Fourth and fifth, the Results and Abstract report the posterior-stenosis odds ratio (`2·21, 95% CI 1·59-3·08; p<0·0001`) and the 90-day stroke hazard ratio (`0·87, 95% CI 0·64-1·19; p=0·43`).

## Deterministic Forensic Verification

1. `chk-t2-nonconsensus-anterior-margins` (`contingency`): The five non-consensus TIA subgroup denominators (`169 + 45 + 83 + 45 + 125`) sum exactly to 467. However, the five printed anterior-stenosis numerators (`23 + 7 + 9 + 5 + 9`) sum to 53 rather than the printed parent total of 55. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t2-nonconsensus-posterior-margins` (`contingency`): Across the same 467 patients, the five printed posterior-stenosis numerators (`35 + 14 + 15 + 6 + 13`) sum to 83 rather than the printed parent total of 84. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-sex-and-p` (`contingency`): Sex counts sum exactly to 570 and 1021, all four percentages reproduce at zero decimals, and the uncorrected chi-square p value is 0.867, matching `p=0·87`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-posterior-stenosis` (`table_ratio_and_subgroup`): The geometric midpoint of 1.59 and 3.08 is 2.2130, matching 2.21 and `p<0·0001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-90day-stroke` (`table_ratio_and_subgroup`): The geometric midpoint of 0.64 and 1.19 is 0.8727, matching 0.87 and `p=0·43`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Results text, the five non-consensus TIA symptom groups in the full 570-patient cohort are mutually exclusive (`210 + 157 + 99 + 57 + 47 = 570`), and in Table 2 their imaged denominators (`169 + 45 + 83 + 45 + 125 = 467`) match the parent denominator of 467 exactly. The Results also report `126 of 467 [27%]` patients with any arterial stenosis of 50% or greater, and the Table 2 footnote reports 13 non-consensus TIA patients with both anterior and posterior stenosis; `55 + 84 - 13 = 126`, confirming that 55 and 84 are the exact parent counts used in the text. Under that constraint, the five subgroup columns contain an unexplained shortfall of 2 anterior cases and 1 posterior case.

## Falsification Checks & Alternative Explanations

All 11 Table 1 unadjusted chi-square p values comparing non-consensus TIA (`n=570`) with classic TIA (`n=1021`) were recomputed from the printed counts and match the printed Table 1 p values (`0.099`, `0.24`, `0.22`, `<0.0001`, `0.85`, `<0.0001`, `0.17`, `0.038`, `0.015`, `0.053`, and `0.040`). Two minor Table 1 integer-percentage discrepancies were observed but not counted as primary findings: coronary heart disease in non-consensus TIA (`66/570 = 11.58%`, printed as `11%`, consistent with truncation) and antihypertensive medication in classic TIA (`555/1021 = 54.36%`, printed as `55%`). Because Methods state that missing data were reported and no data were imputed, and because the chi-square p value (`0.0526`, printed `0.053`) matches the full denominator `1021`, these two Table 1 cells reflect minor rounding differences. By contrast, no missing-category or dual-territory adjustment can explain why the five exhaustive Table 2 subgroup rows sum to 467 in the denominator while summing to 53 instead of 55 and 83 instead of 84 in the numerators.

## Limitations & Scope of Verdict

This audit examines printed counts, percentages, chi-square p values, and effect ratios in the JATS XML. Kaplan-Meier survival curves, age-adjusted p values, and online appendix tables were not recomputed from individual patient records. The verdict `FINDING_CONFIRMED` is confined to the two Table 2 subgroup-numerator deficits (2 anterior and 1 posterior case) while the primary cohort totals, Table 1 test statistics, and prognosis ratios remain intact.

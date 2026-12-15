# Audit Report: General and abdominal adiposity and hypertension in eight world regions: a pooled analysis of 837 population-based studies with 7·5 million participants

- Work ID: `nutr-pmc7616775`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01405-3`
- PMCID: `PMC7616775`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the NCD Risk Factor Collaboration (NCD-RisC) pooled individual-participant analysis of 837 population-based studies across eight world regions, published in The Lancet (DOI `10.1016/s0140-6736(24)01405-3`, PMCID `PMC7616775`). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc7616775`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because the work pools observational population health surveys.

The manuscript evaluates body-mass index (BMI), waist-to-height ratio (WHtR), and hypertension prevalence among adults aged 20–64 years across 181 countries. Table 1 prints C-statistics and continuous net reclassification improvement (NRI) values for logistic models using BMI, WHtR, and both measures by region and sex, while the Results text prints mutually adjusted odds ratios per SD and mixed-effects regression BMI adjustments relative to the high-income western region.

## Audited Claims & Verbatim Quotes

Five claims were anchored verbatim to the JATS XML. First, in Data (`S9`), the study coverage statement reads: `"Of the 837 studies with data on BMI and WHtR, 710 (85%) also had data on hypertension."` Second, third, and fourth, in Results (`S12`), the mutually adjusted logistic regression statement reads: `"BMI had a slightly larger OR per SD (1·39 [1·38–1·40] for BMI vs 1·33 [1·32–1·34] for WHtR for women; 1·38 [1·37–1·39] for BMI vs 1·32 [1·32–1·33] for WHtR for men)."` Fifth, in Results (`S12`), the South Asia mixed-effects linear regression difference reads: `"2·79 kg/m 2 (95% CI 2·31–3·28) lower for women and 1·28 kg/m 2 (1·02–1·54) lower for men"`.

## Deterministic Forensic Verification

Five deterministic checks were run via the repository verification kernel:

1. `chk-studies-htn-coverage` (`contingency`). The count of 710 studies with hypertension data out of 837 total studies implies 127 studies without hypertension data (`710 + 127 = 837`), and `710 / 837 = 84.83%`, which reproduces the printed `85%` at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-or-women-bmi` (`table_ratio_and_subgroup`). The geometric midpoint of `[1.38, 1.40]` is `1.3900` (asymmetry z = `0.0071`), reproducing the printed OR of `1.39`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-or-women-whtr` (`table_ratio_and_subgroup`). The geometric midpoint of `[1.32, 1.34]` is `1.3300` (asymmetry z = `0.0074`), reproducing the printed OR of `1.33`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-men-bmi` (`table_ratio_and_subgroup`). The geometric midpoint of `[1.37, 1.39]` is `1.3800` (asymmetry z = `0.0071`), reproducing the printed OR of `1.38`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-bmi-adj-south-asia-women` (`regression_consistency`). The printed mixed-effects difference of `2.79 kg/m2` lies inside `[2.31, 3.28]` and matches the interval midpoint `2.795` within 2-decimal rounding. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additional printed estimates in Results (`S12`) were checked directly in Python and confirmed consistent with their 95% CIs. For men's mutually adjusted WHtR (`1.32 [1.32–1.33]`), the geometric midpoint is `1.3250`, which lies on the upper edge of the 2-decimal rounding interval `[1.315, 1.325]` for `1.32` because large pooled sample sizes (millions of participants) compress the standard error below `0.005`. All other mixed-effects BMI differences printed in Results (`1.28 [1.02–1.54]` midpoint `1.280`; `2.61 [2.24–2.98]` midpoint `2.610`; `0.77 [0.57–0.98]` midpoint `0.775`; `2.55 [2.16–2.94]` midpoint `2.550`; `0.60 [0.38–0.81]` midpoint `0.595`) match their printed midpoints within `0.005`. In Table 1, every C-statistic and NRI for the combined model (`Both`) is at least as large as the corresponding single-predictor model (`BMI` or `Waist-to-height ratio`), as expected for nested logistic regressions.

## Falsification Checks & Alternative Explanations

In mixed-effects models with multi-million participant samples, two-decimal rounding of confidence limits can produce zero-width or half-ULP intervals (such as `1.32–1.33`). Checking both the rounding tolerance (`0.005`) and log-scale asymmetry z-score prevents false positives on high-precision pooled estimates.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the study-coverage percentage, the printed logistic odds ratios with 95% CIs, and the mixed-effects regression differences verified from the JATS XML. Because Table 1 prints C-statistics and NRIs without standard errors or confidence intervals, and individual-participant NCD-RisC microdata are not bundled in the JATS XML, the underlying logistic and linear mixed-effects regressions were not re-estimated.

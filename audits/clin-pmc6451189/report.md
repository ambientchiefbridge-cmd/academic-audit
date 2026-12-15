# Audit Report: Increasing the dose intensity of chemotherapy by more frequent administration or sequential scheduling: a patient-level meta-analysis of 37 298 women with early breast cancer in 26 randomised trials

- Work ID: `clin-pmc6451189`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)33137-4`
- PMCID: `PMC6451189`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an individual patient-level meta-analysis by the Early Breast Cancer Trialists' Collaborative Group (EBCTCG) published in The Lancet in 2019 (DOI `10.1016/s0140-6736(18)33137-4`). The canonical source anchor is the JATS full-text XML (`pmc_pmc6451189`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The study pools individual participant records from 26 of 33 identified trials, covering 37 298 (93%) of 40 070 randomised women with early breast cancer. The JATS file contains zero inline XML tables and six figures; figure images were not digitized. All audited claims come from the Abstract, Methods, Results, and Figure 1 footnotes in the JATS XML.

## Audited Claims & Verbatim Quotes

Five statistical claims were extracted and verified:

1. Any breast cancer recurrence across all 26 trials: `10-year recurrence risk 28·0% vs 31·4%; RR 0·86, 95% CI 0·82-0·89; p<0·0001`.
2. Breast cancer mortality across all 26 trials: `10-year breast cancer mortality was similarly reduced (18·9% vs 21·3%; RR 0·87, 95% CI 0·83-0·92; p<0·0001)`.
3. All-cause mortality across all 26 trials: `all-cause mortality (22·1% vs 24·8%; RR 0·87, 95% CI 0·83-0·91; p<0·0001)`.
4. Death without recurrence across all 26 trials: `4·1% vs 4·6%; figure 4C ), although this difference was only of borderline significance (RR 0·88, 95% CI 0·78-0·99; p=0·034)`.
5. Unknown-cause deaths without recurrence: `264 [1·4%] of 18 623 vs 278 [1·5%] of 18 750`.

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-rr-recurrence-all26` (table_ratio_and_subgroup): The geometric midpoint of `[0.82, 0.89]` is `0.8543`. Under 2-decimal bound rounding (`[0.8493, 0.8593]`), it overlaps the printed RR `0.86` rounding interval `[0.855, 0.865]`, and the interval strictly excludes `1.0` consistent with `p < 0.0001`.
2. `chk-rr-bc-mortality-all26` (table_ratio_and_subgroup): The geometric midpoint of `[0.83, 0.92]` is `0.8738`, rounding directly to the printed `0.87`, with interval excluding `1.0` consistent with `p < 0.0001`.
3. `chk-rr-allcause-mortality` (table_ratio_and_subgroup): The geometric midpoint of `[0.83, 0.91]` is `0.8691`, rounding directly to `0.87`, consistent with `p < 0.0001`.
4. `chk-rr-death-no-recurrence` (table_ratio_and_subgroup): The geometric midpoint of `[0.78, 0.99]` is `0.8787`, rounding to `0.88`, and the implied Wald p value (`0.033`) matches the printed `p = 0.034`.
5. `chk-deaths-unknown-cause` (contingency): The counts `264/18 623 = 1.418%` and `278/18 750 = 1.483%` round cleanly to `1.4%` and `1.5%`. The arm denominators sum to `37 373`, exceeding `37 298` by `75`, which matches Figure 1's disclosure that 75 control patients in two three-way trials are counted twice for balance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four pooled rate ratios rely on stratified log-rank calculations whose confidence intervals are symmetric on the log scale. Across all 17 subgroup and pooled rate ratios reported in the Abstract and Results prose (not all individually listed above), log-scale geometric midpoints fell within rounding tolerance of every printed point estimate. For the death-without-recurrence check, the implied Wald p (`0.033`) agrees closely with the printed log-rank p (`0.034`), confirming that both figures arise from the same underlying test statistic.

## Falsification Checks & Alternative Explanations

Before counting `18 623 + 18 750 = 37 373` against `37 298` unique participants, we checked whether the 75-patient discrepancy reflected an error. Figure 1's footnote explicitly explains: `For balance, the 75 control patients in the two 3-way trials count twice in subtotal (C) and in final total of events/patients.` Subtracting `75` from `37 373` recovers `37 298` exactly. Likewise, missing-data completeness fractions in Results (`33 937/34 715 = 97.8% -> 98%`, `22 840/37 298 = 61.2% -> 61%`, `35 929/37 298 = 96.3% -> 96%`, `18 673/37 298 = 50.1% -> 50%`, `6963/37 298 = 18.7% -> 19%`) all match integer rounding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the pooled rate ratios, confidence intervals, and reported counts in the JATS text. It does not assess trial-specific counts, Kaplan-Meier survival curves, or subgroup plots embedded inside Figures 1 to 6 or the online appendix, which were not stored as structured JATS tables. The precheck bibliography lookup returned HTTP 429, so reference DOIs were not checked externally.

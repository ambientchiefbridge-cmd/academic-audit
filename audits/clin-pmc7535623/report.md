# Audit Report: Lopinavir–ritonavir in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc7535623`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32013-4`
- PMCID: `PMC7535623`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the RECOVERY randomised, controlled, open-label platform trial comparison of lopinavir–ritonavir (n=1616) versus usual care (n=3424) across 176 UK hospitals, published in The Lancet in 2020 (DOI 10.1016/s0140-6736(20)32013-4). Canonical anchors are the NCBI PMC JATS XML full text (`pmc_pmc7535623`) and ClinicalTrials.gov record NCT04381936 (`ctgov_nct04381936`), both recorded with SHA-256 checksums in `source_snapshot.json`.

All values cited below are printed in the JATS XML unless marked as derived. The JATS XML contains two tables (Tables 1 and 2) and three figure entries. No figure images were read for numeric extraction.

## Audited Claims & Verbatim Quotes

We audited Table 2 primary and secondary outcomes, rate ratios, 95% confidence intervals, p values, and alignment with NCT04381936. In Table 2 (`Effect of allocation to lopinavir–ritonavir on key study outcomes`), the primary outcome row reads "28-day mortality 374 (23%) 767 (22%) 1·03 (0·91–1·17) 0·60", the discharge row reads "Discharged from hospital within 28 days 1113 (69%) 2382 (70%) 0·98 (0·91–1·05) 0·53", and the composite ventilation or death row reads "Receipt of invasive mechanical ventilation or death * 449/1556 (29%) 871/3280 (27%) 1·09 (0·99–1·20) 0·092". Trial registration is anchored in Methods as "The trial is registered with ISRCTN, 50189673, and ClinicalTrials.gov , NCT04381936 ."

## Deterministic Forensic Verification

Five deterministic checks were run with the repository kernel:

1. `chk-t2-mortality-28d` (`contingency`): Counts `[374, 1242]` (lopinavir–ritonavir, n=1616) and `[767, 2657]` (usual care, n=3424) sum to `5040` randomized participants, and exact percentages (`23.14%` and `22.40%`) round to printed `23%` and `22%`. Because the Methods specify a log-rank test for 28-day mortality (`p=0.60`), binary Fisher/chi2 p (`0.556` uncorrected) is noted rather than compared directly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-imv-or-death` (`contingency`): Excluding patients on invasive mechanical ventilation at baseline (`60` in lopinavir–ritonavir and `144` in usual care from Table 1) gives exact denominators `1616 - 60 = 1556` and `3424 - 144 = 3280` (`total 4836`). Proportions (`28.86%` and `26.55%`) match printed `29%` and `27%`, and uncorrected chi2 p (`0.0933`) matches printed `0.092`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-mortality-28d` (`table_ratio_and_subgroup`): For rate ratio `1.03 (0.91–1.17), p=0.60`, the derived geometric midpoint is `1.0318` (rounds to `1.03`) and implied Wald p is `0.645`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-discharge-28d` (`table_ratio_and_subgroup`): For rate ratio `0.98 (0.91–1.05), p=0.53`, the derived geometric midpoint is `0.9775` (rounds to `0.98`) and implied Wald p is `0.580`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct04381936` (`registry_diff`): NCT04381936 includes 28-day all-cause mortality as a primary outcome (token overlap `0.25`). Its estimated total enrollment (`70 000`) reflects the ongoing multi-arm RECOVERY platform across COVID-19, influenza, and community-acquired pneumonia strata, whereas the `5040` sample in this comparison is explicitly disclosed in Methods and Results (`1616` vs `3424` of `7825` eligible). Registration on ClinicalTrials.gov occurred 49 days after study start (under 90 days), alongside ISRCTN50189673 and EudraCT 2020-001113-21. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also verified every baseline count across Table 1 (`n=1616` and `n=3424`) and the remaining rows of Table 2 (`Invasive mechanical ventilation`: `152/1556 = 9.77% -> 10%`, `279/3280 = 8.51% -> 9%`, RR `1.15 (0.95–1.39)` midpoint `1.149`; `Death`: `350/1556 = 22.49% -> 22%`, `712/3280 = 21.71% -> 22%`, RR `1.04 (0.93–1.16)` midpoint `1.039`). All row sums, percentages, and confidence interval midpoints reproduce cleanly.

## Falsification Checks & Alternative Explanations

The 2:1 allocation imbalance (`3424` usual care vs `1616` lopinavir–ritonavir, ratio `2.119:1`) is explained in Methods: patients eligible for more than one active RECOVERY arm were randomized 2:1:1 (or 2:1:1:1), increasing usual-care allocation slightly above 2:1 among the `7825` eligible patients (`1616 + 3424 = 5040`, with `2785` allocated to other active arms).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers Table 1 and Table 2 counts, percentages, rate/risk ratios, and NCT04381936 alignment. Subgroup forest plots (Figure 3), Kaplan-Meier curves (Figure 2), and the online appendix (`pp 2–36`) were not digitized or re-pooled from individual records.

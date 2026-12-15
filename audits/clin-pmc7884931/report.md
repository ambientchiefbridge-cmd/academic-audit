# Audit Report: Azithromycin in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc7884931`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00149-5`
- PMCID: `PMC7884931`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the RECOVERY platform trial evaluation of azithromycin versus usual care in patients admitted to hospital with COVID-19, published in *The Lancet* (2021). The canonical source anchors are the PMC JATS XML full text (`pmc_pmc7884931`) and the ClinicalTrials.gov APIv2 record `NCT04381936` (`ctgov_nct04381936`), both verified by SHA-256 hashes in `source_snapshot.json`. The paper also reports registration in ISRCTN (`50189673`).

Between April 7 and Nov 27, 2020, 9433 of 16 442 patients enrolled in RECOVERY were eligible for the azithromycin comparison, with 2582 randomly allocated to azithromycin and 5181 to usual care alone (2:1 allocation ratio). Table 1 summarizes baseline characteristics and Table 2 summarizes 28-day primary, secondary, and subsidiary clinical outcomes. No values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Six claims across Tables 1 and 2 and the registration section were extracted and verified using `desk.py quote`:

1. Table 1 (`tbl1`) baseline sex counts: `"Sex Men 1604 (62%) 3215 (62%) Women † 978 (38%) 1966 (38%)"`.
2. Table 2 (`tbl2`) primary 28-day mortality counts and rate ratio: `"Primary outcome 28-day mortality 561 (22%) 1162 (22%) 0·97 (0·87-1·07) 0·50"`.
3. Table 2 (`tbl2`) rate ratio `0·97 (0·87-1·07)` with `p=0·50`.
4. Table 2 (`tbl2`) composite secondary outcome of invasive mechanical ventilation or death among patients not on invasive mechanical ventilation at randomisation: `"Receipt of invasive mechanical ventilation or death * 603/2430 (25%) 1273/4881 (26%) 0·95 (0·87-1·03) 0·24"`.
5. Table 1 (`tbl1`) baseline diabetes prevalence: `"Previous diseases Diabetes 700 (27%) 1433 (28%)"`.
6. Methods (`cesec70`) registration statement: `"This trial is registered with ISRCTN, 50189673, and ClinicalTrials.gov , NCT04381936 ."`.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum to `1604 + 978 = 2582` (azithromycin) and `3215 + 1966 = 5181` (usual care), total `7763`, and all four percentages (`62.12% -> 62%`, `37.88% -> 38%`, `62.05% -> 62%`, `37.95% -> 38%`) reproduce at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-primary-mortality-counts` (`contingency`): Primary 28-day mortality counts yield `561/2582 = 21.727%` (`22%`) and `1162/5181 = 22.428%` (`22%`), and the derived unadjusted chi-square p value (`0.484`) is consistent with the printed log-rank p value (`0.50`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-primary-mortality` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.87` and `1.07` is `0.9648`. Bound-rounding propagation (`0.9598` to `0.9698`) overlaps the rounding interval for `0.97` (`0.965` to `0.975`), and the derived Wald p value is `0.564` (consistent with `0.50`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-secondary-imv-death` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.87` and `1.03` is `0.9466` (matching `0.95`), and the derived Wald p value is `0.234` (printed `0.24`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-diabetes-by-arm` (`contingency`): Baseline diabetes prevalence (`700/2582 = 27.11% -> 27%` vs `1433/5181 = 27.66% -> 28%`) reproduces Table 1, with derived Fisher exact p value `0.630`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-registry-nct04381936` (`registry_diff`): NCT04381936 lists an estimated platform enrollment of `70 000`, start date `2020-03-19`, and first submission `2020-05-07` (49 days after start, below the 90-day retrospective threshold, with parallel ISRCTN `50189673` registration). The `7763` analyzed cohort reflects the azithromycin comparison subset of `16 442` concurrently enrolled patients, explicitly disclosed in the trial profile and Results. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Cross-checking Table 1 and Table 2 denominators confirms exact subgroup conservation: subtracting baseline invasive mechanical ventilation counts in Table 1 (`152` azithromycin, `300` usual care) from arm totals (`2582 - 152 = 2430` and `5181 - 300 = 4881`) reproduces the exact denominators printed in Table 2 for `Receipt of invasive mechanical ventilation or death` (`603/2430 [25%]` and `1273/4881 [26%]`), and `152` and `300` also match the denominators for `Successful cessation of invasive mechanical ventilation` (`54/152 [36%]` and `96/300 [32%]`).

## Falsification Checks & Alternative Explanations

We scanned all percentages across Tables 1 and 2 and all secondary rate and risk ratios in Table 2; every printed percentage matches its integer denominator within `+-0.5` percentage points, and every log-scale confidence interval midpoint agrees with its printed ratio. In `NCT04381936`, the current primary outcome labels reflect the later expansion of RECOVERY to community-acquired pneumonia and influenza (`All-cause mortality ... Within 28 days after randomisation`), preserving `0.25` Jaccard overlap with `28-day all-cause mortality` and disclosed platform scope.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks across Tables 1 and 2 and `NCT04381936`. Subgroup analyses presented only in Figure 3 and supplementary appendix tables were not recomputed, and individual participant survival data were not accessed.

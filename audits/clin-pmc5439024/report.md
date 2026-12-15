# Audit Report: Neurokinin 3 receptor antagonism as a novel treatment for menopausal hot flushes: a phase 2, randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc5439024`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30823-1`
- PMCID: `PMC5439024`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a phase 2, randomised, double-blind, placebo-controlled, single-centre crossover trial of the oral neurokinin 3 receptor antagonist MLE4901 in postmenopausal women with hot flushes (DOI 10.1016/s0140-6736(17)30823-1). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc5439024`) and ClinicalTrials.gov record NCT02668185 (`ctgov_nct02668185`). Of 68 screened women, 37 were randomly assigned and received study medication (intention-to-treat set) and 28 completed both 4-week crossover periods (per-protocol set: 16 in group 1 and 12 in group 2).

## Audited Claims & Verbatim Quotes

Four claims were extracted for deterministic verification: (1) Table 1 blood pressure counts (`Normotensive 15 (94%) 10 (83%) Hypertensive 1 (6%) 2 (17%)`); (2) Table 1 hysterectomy counts (`No 11 (69%) 12 (100%) Hysterectomy 4 (25%) 0 Hysterectomy and bilateral salpingo-oophorectomy 1 (6%) 0`); (3) 16 continuous baseline variables across Tables 1 and 2 (`Body-mass index (kg/m 2 ) 27·0 (4·2) 24·7 (3·7)`, etc.); and (4) trial registration `NCT02668185`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t1-bp-by-arm` (`contingency`): REPRODUCED_CLEAN. Blood pressure counts (`15 + 1 = 16` and `10 + 2 = 12`) sum to the 28-participant per-protocol set, and all four percentages (94%, 6%, 83%, 17%) match exact 0-decimal rounding.
2. `chk-t1-hysterectomy-by-arm` (`contingency`): REPRODUCED_CLEAN. Hysterectomy counts (`11 + 4 + 1 = 16` and `12 + 0 + 0 = 12`) sum to arm sizes and match 69%, 25%, 6%, and 100%.
3. `chk-baseline-carlisle-t1-t2` (`baseline_carlisle`): REPRODUCED_CLEAN. Across 16 continuous baseline variables from Tables 1 and 2 (`n1 = 16, n2 = 12`), the independent Stouffer z-score is `0.818` (`p = 0.413`) and the correlation-adjusted Stouffer z-score (`max_corr = 0.5`) is `0.281` (`p = 0.779`), consistent with balanced random allocation.
4. `chk-registry-nct02668185` (`registry_diff`): REPRODUCED_CLEAN. NCT02668185 was submitted on 2016-01-26 (6 days before the 2016-02-01 start date), registered `Total Number of Hot Flushes During the Final Week of Each 4 Weeks Treatment Period`, and recorded actual enrollment of 37 matching the 37-patient intention-to-treat set.

## Counterfactual Mechanism & Sensitivity Analysis

Two minor numerical artifacts were checked outside the four formal checks. First, in the Summary and Results prose, the placebo adjusted mean is printed as `49·01 [95% CI 40·81-58·56]`, whereas Table 3 prints `49·01 (40·81 to 58·86)`. Computing the log-scale midpoint confirms that `sqrt(40.81 * 58.86) = 49.0110` matches `49.01`, whereas `sqrt(40.81 * 58.56) = 48.8859`, indicating a single-digit typographical slip (`58·56` for `58·86`) in the prose. Second, in the Carlisle baseline check, excluding screening progesterone (`0·9 (0·0)`) and oestradiol (`69 (0)`)—which had zero variance due to assay detection limits—avoids degenerate division and leaves all 16 measurable baseline variables well within expected sampling variation.

## Falsification Checks & Alternative Explanations

In Table 1 smoking status for group 1 (`n=16`), `13/16` (`81.25%`) is printed as `82%` alongside `1 (6%)` (`6.25%`) and `2 (12%)` (`12.50%`), consistent with adjusting the largest category by 1 percentage point so the three rounded shares sum to `100%` (`82 + 6 + 12 = 100`). Trial registration was also verified under UK MHRA approval (`EudraCT 2015-001553-32`) in addition to NCT02668185.

## Limitations & Scope of Verdict

This audit does not re-estimate the Poisson and gamma generalised linear mixed crossover models from patient-level diary or sweat-monitor data. Discrepancies seen but not counted: the single-digit prose typographical difference `58·56` versus Table 3 `58·86`, and the 1-percentage-point sum-to-100 rounding adjustment on Table 1 smoking (`13/16` printed as `82%`).

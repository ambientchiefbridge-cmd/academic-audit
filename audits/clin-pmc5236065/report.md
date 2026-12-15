# Audit Report: Counselling for Alcohol Problems (CAP), a lay counsellor-delivered brief psychological treatment for harmful drinking in men, in primary care in India

- Work ID: `clin-pmc5236065`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)31590-2`
- PMCID: `PMC5236065`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Counselling for Alcohol Problems (CAP) randomised controlled trial in Goa, India, published in The Lancet in 2017 (DOI `10.1016/s0140-6736(16)31590-2`, PMCID `PMC5236065`), registered as `ISRCTN76465238`. The canonical anchor is the JATS XML full text (`pmc_pmc5236065`), hashed in `source_snapshot.json`. In total, 377 eligible men were analysed at baseline (188 in enhanced usual care [EUC] plus CAP; 189 in EUC alone) and 336 completed the 3-month assessment (164 vs 172).

## Audited Claims & Verbatim Quotes

Five claims were anchored to exact JATS XML locations: (1) Table 2 suicide attempts (`Number of suicide attempts 0 3 (2%) aOR 0; aPR 1·8 (-2·4 to 6·0) 0·25`); (2) Table 2 intimate partner violence (`Perpetration of intimate partner violence 12/127 (9%) 16/140 (11%) aOR 0·81 (0·39-1·67); aPR 3·0 (-10·4 to 4·4) 0·57`); (3) Abstract 14-day abstinence (`68 [42%] vs 31 [18%]`); (4) Table 2 primary AUDIT remission (`59 (36%) 44 (26%) aPR 1·50 (1·09-2·07) 0·01`); and (5) Table 1 baseline variables (`Age`, `AUDIT score`, marital status, occupation, education).

## Deterministic Forensic Verification

Three checks returned confirmed findings and two returned `REPRODUCED_CLEAN`.

1. `chk-t2-suicide-apr-sign` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): Printed as `aPR 1.8 (-2.4 to 6.0)` in Table 2 and the Abstract, the lower bound `-2.4` is negative and therefore mathematically impossible for a prevalence ratio.
2. `chk-t2-ipv-apr-sign` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): Printed as `aPR 3.0 (-10.4 to 4.4)` in Table 2 and the Abstract, the lower bound `-10.4` is negative and the interval midpoint is `-3.0` rather than `+3.0`.
3. `chk-abs-nondrinkers-pct` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): The Abstract prints `68 [42%]` for 14-day abstinence among 164 assessed EUC plus CAP participants, whereas `68/164 = 41.46%` rounds to 41% (as printed in Table 2 and the Results text).
4. `chk-t2-remission-apr` (`REPRODUCED_CLEAN`): Primary AUDIT remission `aPR 1.50 (1.09 to 2.07)` yields a geometric midpoint of 1.5021, matching 1.50.
5. `chk-t1-carlisle` (`REPRODUCED_CLEAN`): Five Table 1 baseline variables yield a correlation-adjusted Carlisle-Stouffer p value of 0.9383, consistent with balanced randomization.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Methods state that binary outcomes were reported as both adjusted prevalence ratios and adjusted prevalence differences (in percentage points). Substituting adjusted prevalence differences explains both impossible `aPR` entries: for suicide attempts (0% vs 2%), the midpoint of `(-2.4, 6.0)` is `+1.8` percentage points; for intimate partner violence (`12/127 [9%]` vs `16/140 [11%]`, `aOR 0.81`), the midpoint of `(-10.4, 4.4)` is `-3.0` percentage points, indicating both a ratio-vs-difference label error and an omitted minus sign on `3.0`. In addition, Table 2 reports `Percentage of days of heavy drinking` as `9.5% (2.5)` vs `10.0% (2.4)` with an adjusted mean difference of `-0.4% (-5.7 to 4.9)`; SDs of 2.5% and 2.4% imply a standard error near 0.27%, roughly tenfold smaller than the printed CI width (10.6 percentage points), whereas SDs near 25% and 24% would yield a standard error near 2.7%.

## Falsification Checks & Alternative Explanations

No asymmetric CI method or subgroup-specific denominator explains negative bounds on a prevalence ratio. In `chk-abs-nondrinkers-pct`, Table 2 prints `68 (41%)` with `n=164`, confirming that `42%` in the Abstract is an internal rounding inconsistency rather than a different sample size.

## Limitations & Scope of Verdict

The findings apply only to the mislabeled `aPR` labels and sign in Table 2 and the Abstract, the Abstract abstinence percentage (42% vs 41%), and the noted heavy-drinking SD dispersion note. The primary clinical outcomes (AUDIT remission `aPR 1.50` and 14-day abstinence `aOR 3.00`), cost-effectiveness estimates, and baseline randomization remain intact.

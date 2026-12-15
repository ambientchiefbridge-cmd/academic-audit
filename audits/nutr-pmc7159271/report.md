# Audit Report: Nowcasting and forecasting the potential domestic and international spread of the 2019-nCoV outbreak originating in Wuhan, China: a modelling study

- Work ID: `nutr-pmc7159271`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30260-9`
- PMCID: `PMC7159271`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 2019-nCoV nowcasting and forecasting study by Wu, Leung, and Leung published in *The Lancet* (DOI `10.1016/s0140-6736(20)30260-9`), cataloged under `nutrition-epi`. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc7159271`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study combines international exported case counts (Dec 25, 2019 to Jan 19, 2020), Official Aviation Guide (OAG) flight bookings, and Tencent domestic mobility data inside an SEIR metapopulation model estimated with MCMC Gibbs sampling. Because reported posterior intervals (`95% CrI`) are Bayesian credible intervals rather than frequentist log-ratio confidence intervals, they are not tested via log-midpoint symmetry checks.

## Audited Claims & Verbatim Quotes

Two integer count-and-percentage claims in the Methods section were audited against verbatim locators stored in `proof.json`:

1. Lead-time confirmation justification: `the time between onset and case confirmation was ≤7 days in 46 [80%] of 55 cases exported to cities outside mainland China; see appendix pp 2–4`.
2. Zoonotic market exposure proportion: `only 43 (22%) of the 198 confirmed cases in its outbreak investigation had been exposed to the Huanan seafood wholesale market`.

## Deterministic Forensic Verification

Two deterministic contingency checks were executed by the repository verification kernel.

1. `chk-m-leadtime-46-of-55` (contingency): Dividing `46` by `55` yields `83.6364%`, which rounds to `84%` at 0 decimals rather than the printed `80%` (a `3.64` percentage-point discrepancy). Verdict: contingency margin impossibility.
2. `chk-m-zoonotic-43-of-198` (contingency): Dividing `43` by `198` yields `21.7172%`, which rounds cleanly to `22%` at 0 decimals. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

To yield `80%` at integer precision, a denominator of `55` requires `44` cases (`44 / 55 = 80.0%`), whereas a numerator of `46` requires a denominator between `57` (`46 / 57 = 80.7%`, rounding to `81%`) and `58` (`46 / 58 = 79.3%`, rounding to `79%`, neither of which equals `80%` cleanly; `46 / 57.5 = 80.0%`). Elsewhere in the same paper (`43 [22%] of 198`), percentages are rounded to the nearest integer (`21.72% -> 22%`), ruling out coarse rounding to multiples of 5% or 10% as the paper's convention. This descriptive statistic justifies the choice of the 7-day lead-time cutoff `D_e` (`Jan 19, 2020`, 7 days before `Jan 26, 2020`) and does not alter the likelihood formula or SEIR differential equations.

## Falsification Checks & Alternative Explanations

No footnote or alternative denominator adjustment accompanies the `46 [80%] of 55` clause in Methods; although the Introduction mentions `78 exported cases` as of `Jan 28, 2020`, the Methods sentence explicitly specifies `55` as the denominator for `46`. The XML also carries a correction notice (`The corrected version first appeared at thelancet.com on February 4, 2020`), so the `46 [80%] of 55` mismatch persisted in the corrected published text. Other algebraic checks in Results, including the herd-immunity control threshold `1 - 1/2.68 = 62.69%` (`63%`) and `50%` transmissibility reduction `0.5 * 2.68 = 1.34` (`about 1.3`), are consistent.

## Limitations & Scope of Verdict

The confirmed finding is restricted to the `46 [80%] of 55` percentage mismatch in Methods. The OAG flight data and Tencent mobility matrices are proprietary and were not re-executed, and the appendix line list (`pp 2–4`) was not included in the JATS XML.

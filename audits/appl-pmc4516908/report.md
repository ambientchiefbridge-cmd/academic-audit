# Forensic Audit Report: appl-pmc4516908

## Target Work & Canonical Source Anchors

This audit examines Burgess, Scott, Timpson, Davey Smith, and Thompson (2015), "Using published data in Mendelian randomization: a blueprint for efficient identification of causal risk factors," in European Journal of Epidemiology (DOI: 10.1007/s10654-015-0011-z; PMCID: PMC4516908; received 2014-10-08, accepted 2015-03-03, published 2015-03-15). All checks anchor to canonical PubMed Central JATS XML (`pmc_pmc4516908`, SHA-256 `86cd737c3c7a...`) and OpenAlex records. Metadata links overlap with prior audited works `appl-pmc6734942`, `appl-pmc8159796`, `appl-pmc8546498`, `ml-pmc8053968`, and `nutr-pmc2020496` via co-authors George Davey Smith and Nicholas John Timpson, institutions University of Bristol and University of Cambridge, and journal European Journal of Epidemiology; these links reflect bibliographic metadata overlap only.

## Audited Claims & Verbatim Quotes

In Methods (`sec[2]/sec[5]/p[4]`), the overidentification test is defined as twice the log-likelihood difference distributed as chi-squared on `K - 1` degrees of freedom under homogeneity. In the calcium-glucose example (`sec[3]/sec[2]/p[3]`), the text reports: "The heterogeneity test statistics are: all variants 21.5 [16 degrees of freedom (df), p=0.15]; variants associated with calcium 3.28 (5 df, p=0.66), indicating no more heterogeneity in the genetic associations with the risk factor and outcome than would be expected by chance." Table 1 row 1 reports: "All variants 17 3.4 0.022 0.009, 0.035". Control citations include Reference 1 (DOI 10.1093/ije/dyg070) and Reference 2 (DOI 10.1002/sim.3034).

## Deterministic Forensic Verification

Evaluating the upper-tail chi-squared survival function on 16 degrees of freedom for statistic 21.5 yields exact `p = 0.16008`. Accounting for one-decimal rounding across `[21.45, 21.55]` yields `p` from `0.15832` to `0.16185`, which always rounds to `0.16` and lies strictly outside `[0.145, 0.155]` for the reported `p = 0.15`. All controls reproduced cleanly: for 6 variants, `chi2(5) = 3.28` yields `p = 0.65691` (reported `0.66`); Table 1 row 1 shows exact symmetry around `0.022` (`0.009` to `0.035`); and all 31 DOI references matched OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Reproducing `p = 0.15` under `chi2(16)` requires a statistic near `21.8` (`p = 0.1497`), a 0.3 offset from printed `21.5`, or a 0.01 reporting drift from `0.160`. Neither mechanism changes the qualitative heterogeneity conclusion because both `0.15` and `0.160` lie well above `0.05`.

## Falsification Checks & Alternative Explanations

Three alternatives were tested and ruled out. First, `df = K - 1 = 16` matches both Methods and the printed label; `df = 15` gives `p = 0.122` and `df = 17` gives `p = 0.205`. Second, chi-squared tests are strictly upper-tail one-sided. Third, although Table 1 uses Bayesian estimation, averaging tail probabilities over posterior draws cannot lower `0.160` to `0.15` because the `chi2(16)` survival function is strictly convex above its mode at 14, so Jensen's inequality shifts any posterior expectation upward above `0.160`.

## Limitations & Scope of Verdict

This audit verifies published summary statistics and bibliographic metadata without individual-level EPIC-InterAct or MAGIC files. The 0.01 p-value drift does not alter any methodological or substantive conclusion and carries no attribution of intent.

Audit artifacts released under CC0-1.0 (data/reports) and Apache-2.0 (code) via antigravity-batch50.

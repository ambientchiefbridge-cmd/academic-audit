# Forensic Audit Report: appl-pmc5711033

## Target Work & Canonical Source Anchors

This audit examines Hemani, Tilling, and Davey Smith (2017), "Orienting the causal relationship between imprecisely measured traits using GWAS summary data," in PLoS Genetics (DOI 10.1371/journal.pgen.1007081, PMCID PMC5711033, OpenAlex W2770598799, Handling Editor Jun Li, 211-day turnaround). Claims were verified from cached PMC JATS XML (`pmc_pmc5711033`, SHA-256 `4b2bebca487573d65e94be772b0e2281e2777c86d6829a354a396699708e3497`). Cross-audit registry records link George Davey Smith to `appl-pmc6734942`, `appl-pmc8159796`, and `appl-pmc8546498`, University of Bristol to those three works plus `nutr-pmc2020496`, and PLoS Genetics to `ml-pmc13012505`. Those metadata links do not alter this paper's clean verdict.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The paper contains zero inline tables and plots most simulation outputs graphically, leaving one empirical confidence interval in prose alongside 49 DOI-bearing references:

1. Results (`/pmc-articleset/article/body/sec[2]/sec[4]/p[3]`): "sion caused methylation (OR = 0.61 (95% CI 0.36–1.03), Fig 6c ), suggesting that r"
2. Reference 1 (`/pmc-articleset/article/back/ref-list/ref[1]`): "1 Phillips AN , Davey Smith G . How independent are “independent” effects? relative risk estimation when correlated exposures are measured imprecisely . Journal of Clinical Epidemiology. Pergamon ; 1991 ; 44 : 1223 – 1231 . doi: 10.1016/0895-4356(91)90155-3 10.1016/0895-4356(91)90155-3 1941017"
3. Reference 2 (`/pmc-articleset/article/back/ref-list/ref[2]`): "2 Davey Smith G , Ebrahim S . Data dredging, bias, or confounding . BMJ . 2002 ; 325 : 1437 – 8 . doi: 10.1136/bmj.325.7378.1437 12493654 10.1136/bmj.325.7378.1437 PMC1124898"
4. Reference 3 (`/pmc-articleset/article/back/ref-list/ref[3]`): "3 Davey Smith G , Ebrahim S . Mendelian randomization: prospects, potentials, and limitations . International journal of epidemiology . 2004 ; 33 : 30 – 42 . doi: 10.1093/ije/dyh132 15075143 10.1093/ije/dyh132"
5. Reference 4 (`/pmc-articleset/article/back/ref-list/ref[4]`): "4 Millstein J , Zhang B , Zhu J , Schadt EE . Disentangling molecular relationships with a causal inference test . BMC genetics . 2009 ; 10 : 23 doi: 10.1186/1471-2156-10-23 19473544 10.1186/1471-2156-10-23 PMC3224661"

## Deterministic Forensic Verification

Deterministic verification confirms `OR = 0.61` lies inside its 95% CI `[0.36, 1.03]`. On the log scale, `ln(0.61) = -0.4943` sits within `0.002` of the midpoint `(ln(0.36) + ln(1.03)) / 2 = -0.4960` (`exp = 0.609`, log `SE = 0.268`). All 48 OpenAlex-checked DOI references passed cleanly, and the four bundled citation checks (`ref[1]` to `ref[4]`) achieved title Jaccard `1.0`.

## Counterfactual Mechanism & Sensitivity Analysis

No statistical or bibliographic contradiction appeared. Auxiliary prose counts also checked out: the Methods simulation grid (`4 x 6 x 6 x 3`) multiplies exactly to `432` combinations, and median Steiger reliability (`3.92`) falls inside its 5% to 95% quantile range (`1.08` to `37.11`).

## Falsification Checks & Alternative Explanations

We checked the full XML body, competing-interests footnote, funding block, and data availability note. No inline tables exist; authors declare no competing interests and report UK MRC grants `MC_UU_12013/1` and `MC_UU_12013/9`. Scripts and Shakhbazov et al. summary data links are documented.

## Limitations & Scope of Verdict

This clean verdict covers machine-readable claims and DOI references in PMC JATS XML. Because simulation outputs appear in Figures 2 through 6 rather than XML tables, re-executing external R code was outside scope.

Licensed under CC0-1.0 (report prose) and Apache-2.0 (verification scripts); generated in workflow antigravity-batch50.

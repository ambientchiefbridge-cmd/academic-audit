# Forensic Audit Report: appl-pmc3917707

## Target Work & Canonical Source Anchors

This audit examines Palmer, Lawlor, Harbord, Sheehan, Tobias, Timpson, Davey Smith, and Sterne (2012), "Using multiple genetic variants as instrumental variables for modifiable risk factors," in Statistical Methods in Medical Research (DOI 10.1177/0962280210394459, PMCID PMC3917707, OpenAlex W2151096860). Tables and citations were audited from cached PMC JATS XML (`pmc_pmc3917707`, SHA-256 `8d1a37516104ad8685a2730e553aeabc6d75acc83191fc768760facd513a9f2d`). Audit registry records link George Davey Smith to `appl-pmc6734942` and `appl-pmc8159796`, Nicholas John Timpson to `appl-pmc8546498`, and University of Bristol to those three works plus `nutr-pmc2020496`. Those links reflect shared metadata only.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Two independent tabular count-percentage and marginal-sum impossibilities appear in the ALSPAC example, alongside clean controls:

1. Table 2, GNPDA2 maternal education (`/pmc-articleset/article/body/sec[2]/sec[4]/p[2]/table-wrap`): "2532) 151/838 (18%) 203/1236 (16%) 69/458 (13%) 0.90 (0.77, 1.04), p = 0.159 HHSC"
2. Table 1, FTO genotype counts (`/pmc-articleset/article/body/sec[2]/sec[3]/p[1]/table-wrap`): "FTO (rs9939609): 5091 (92%) TT = 0: 868 (37%) 0.51 TA = 1: 2413 (47%) AA = 2: 810 (16%)"
3. Controls: Table 2 FTO maternal education ("139/857 (16%)"), Table 3 unweighted allele score ("0.06 (0.04, 0.08)"), and Reference 2 (`10.1093/ije/dyg070`).

## Deterministic Forensic Verification

The deterministic contingency kernel confirms two arithmetic impossibilities. In Table 2 (`GNPDA2`, `MEA`, `N = 2532`), denominators sum exactly to `838 + 1236 + 458 = 2532`, but the 2-allele cell prints `69/458 (13%)` where `69 / 458 = 15.07%` (`15%`, a `2.07` percentage-point error outside `[12.5%, 13.5%]`). In Table 1 (`FTO rs9939609`, `N = 5091`), genotype counts `868 + 2413 + 810` sum to `4091` (short by `1000`), and `868 / 5091 = 17.05%` rather than `37%`. Other Table 1 genotypes, Table 2 fractions, Table 3 regression intervals, and all 45 OpenAlex-checked DOI references pass cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

Counterfactual reconstruction pinpoints both typographical mechanisms without changing study conclusions. In Table 1, restoring the dropped digit in `868` to `1868` reconciles three quantities at once: sum `1868 + 2413 + 810 = 5091`, percentage `1868 / 5091 = 36.69%` (`37%`), and Hardy-Weinberg equilibrium `chi2 = 0.4370`, `p = 0.5086` (`0.51`, versus `p = 1.22e-30` for `868`). In Table 2, additive logistic regression on `(151/838, 203/1236, 69/458)` reproduces `OR = 0.898` (`0.90`), 95% CI `(0.772, 1.043)`, `p = 0.1587` (`0.159`), whereas counts matching `13%` (`59` to `61`) yield `OR = 0.84`, `p = 0.021` to `0.034`. Thus `69/458` is the true count and `13%` is a typo for `15%`.

## Falsification Checks & Alternative Explanations

Both table footnotes and Statistical Methods were inspected for survey weights, missing-data exclusions, or alternate denominators. Table 1 defines only `HWE: Hardy–Weinberg Equilibrium`, Table 2 defines unweighted binary `MEA`, categorical `HHSC`, and the additive model, and Section 2.4 confirms `5091 (92%)` children had valid FTO genotypes. No weighting or exclusion rule produces `13%` from `69/458` or `37%` from `868/5091`.

## Limitations & Scope of Verdict

This audit checks arithmetic, regression, and citation consistency within PMC JATS XML only. Individual-level ALSPAC data and Monte Carlo simulations in Tables 4 and 5 were not re-executed. Both confirmed defects are descriptive-table transcription errors leaving IV estimates unaffected.

Licensed under CC0-1.0 (report prose) and Apache-2.0 (verification scripts); generated in workflow antigravity-batch50.

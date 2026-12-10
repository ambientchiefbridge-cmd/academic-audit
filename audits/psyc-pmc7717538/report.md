# Forensic Audit Report: psyc-pmc7717538

## Target Work & Canonical Source Anchors

This audit examines Rosoff, Davey Smith, Mehta, Clarke, and Lohoff (2020), "Evaluating the relationship between alcohol consumption, tobacco use, and cardiovascular disease: A multivariable Mendelian randomization study," in PLoS medicine (DOI 10.1371/journal.pmed.1003410, PMCID PMC7717538, Academic Editor Dipender Gill, 371-day turnaround). Claims were parsed from cached PMC JATS XML (`pmc_pmc7717538`, SHA-256 `46decf8516c96006e423337d2f2d82af460812ce97bceae39522d52215c00ca6`). Audit registry links connect George Davey Smith to `appl-pmc6734942`, `appl-pmc8159796`, and `appl-pmc8546498`, and PLoS medicine to `nutr-pmc2020496` and `nutr-pmc2707010`. Those links reflect shared metadata only.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three inverse-variance weighted (IVW) single-variable Mendelian randomization (SVMR) regression intervals fail containment, alongside clean controls:

1. Abstract (`/pmc-articleset/article/front/article-meta/abstract[1]/sec[2]/p`): "ated with increased TRG (beta 0.097, 95% CI, 0.014–0.027, P value = 6.59 × 10 −12 ). A"
2. Results (`/pmc-articleset/article/body/sec[3]/sec[1]/p[1]`): "ecreased levels of ApoB (beta −0.09, 95% CI, −0.016, −0.017, P value = 0.016) and lipopro"
3. Results (`/pmc-articleset/article/body/sec[3]/sec[1]/p[2]`): "lue = 2.22 × 10 −4 ; UKB beta 0.10, 95% CI, 0.01, 0.03, P value = 6.59 × 10 −12 ), a"
4. Controls: Abstract alcohol-triglycerides ("beta −0.23, 95% CI, −0.30, −0.15"), alcohol-systolic BP ("beta 0.11, 95% CI, 0.03–0.18"), and Reference 1 (`10.1056/NEJMoa1406656`, Roth et al., 2015).

## Deterministic Forensic Verification

The deterministic regression consistency kernel confirms three mathematically impossible 95% confidence intervals. In the Abstract smoking-triglyceride claim, `0.097` exceeds its upper bound `0.027` by `0.070`. In Results, the same UK Biobank estimate (`0.10`) exceeds `0.03` by `0.07`. In the alcohol-ApoB claim, `-0.09` lies below both endpoints (`-0.016`, `-0.017`), and the lower bound exceeds the upper bound. Neighboring Abstract estimates (`beta = -0.23`, CI `[-0.30, -0.15]`; `beta = 0.11`, CI `[0.03, 0.18]`) and all 49 OpenAlex-checked DOI references pass cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

Reconstructing Wald intervals from `beta` and `P` isolates two transcription errors. For smoking on UKB triglycerides (`beta = 0.097`, `P = 6.59e-12`), `z = 6.866` implies `SE = 0.0141` and `1.96 * SE = 0.0277`, matching the Abstract pair `(0.014, 0.027)` and Results pair `(0.01, 0.03)`, whereas the Wald 95% CI is `[0.069, 0.125]`. For alcohol on ApoB (`beta = -0.09`, `P = 0.016`), `SE = 0.0374` gives `[-0.163, -0.017]`, showing an extra zero in `-0.016`. Neither fix alters sign or significance.

## Falsification Checks & Alternative Explanations

Methods specify linear IVW `beta` estimates with 95% CIs per SD exposure for continuous lipids, with no inline tables or rescaling footnotes. Rounding cannot explain `0.070` shifts or inverted bounds. Adjacent Results text also prints a three-value CI for GLGC triglycerides (`0.054, 0.18, 0.03`) where `0.03` matches the implied SE.

## Limitations & Scope of Verdict

This audit checks internal consistency within main-text PMC JATS XML only. Supporting tables S1 through S7 and GWAS summary files were not re-estimated. The verdict reflects verifiable reporting impossibilities without inferring intent.

Licensed under CC0-1.0 (report prose) and Apache-2.0 (verification scripts); generated in workflow antigravity-batch50.

# Computational audit of PMC9204207 (Frontiers in Psychology)

## Target Work & Canonical Source Anchors

This audit examines the organizational psychology survey article "Unlocking the Effect of Supervisor Incivility on Work Withdrawal Behavior: Conservation of Resource Perspective" published in Frontiers in Psychology (DOI `10.3389/fpsyg.2022.887352`, PMCID `PMC9204207`, received March 1, 2022 and accepted April 20, 2022 after a 50-day turnaround; Handling Editor `Majid Murad`). Every audited number and quote is anchored byte-for-byte to the canonical NCBI PubMed Central JATS full-text XML (`PMC9204207_fullText.xml`) recorded by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Two primary regression and moderated-mediation tables (`N = 350` bank employees) were tested against exact algebraic identities by the base-branch forensic kernel:

1. Table 8 (`(//table-wrap)[8]`, "Model for path A", Outcome Variable = Job Insecurity): reports `Supervisor incivility` with `B = 0.219`, `T = 16.4`, `P = 0.000`, `LLCI = 1.93`, and `ULCI = 2.36`. Across the preceding tables on the same `N = 350` sample, Table 5 reports the bivariate correlation between Supervisor incivility and Job insecurity as `r = 0.291**`, and Table 6 reports simple regression `SI->JI` with `R2 = 0.085`.
2. Table 9 (`(//table-wrap)[9]`, "Model for Path B"): reports the interaction term `Int-1` with `B = 0.144`, `T = 1.647`, `P = 0.100`, `LLCI = 0.000`, and `ULCI = 0.288`. Immediately afterward, Table 10 ("Index of moderated mediation analysis") reports `Index = 0.031`, `Boot SE = 0.024`, `Boot LLCI = -0.003`, and `Boot ULCI = 0.075`.

## Deterministic Forensic Verification

Executing `tools/forensics/regression_consistency.py::verify_regression_parameter` confirms `REGRESSION_CI_STAT_IMPOSSIBILITY` on both Table 8 and Table 9:

- Table 8 Path A fails three simultaneous algebraic identities. First, the point estimate `B = 0.219` lies completely outside its own printed 95% confidence interval `[1.93, 2.36]` (`point_estimate_outside_ci`). Second, `B = 0.219` with `T = 16.4` implies `SE = 0.219 / 16.4 = 0.01335` and a 95% confidence interval of `[0.1927, 0.2453]` (exactly a factor of ten smaller than `[1.93, 2.36]`). Third, in a single-predictor regression on `N = 350` (`df = 348`), `T = 16.4` requires `R2 = 16.4^2 / (16.4^2 + 348) = 0.4360` (`r = 0.660`), contradicting Table 5 (`r = 0.291`) and Table 6 (`R2 = 0.085`, which algebraically yields `t = 5.67`, nearly three times smaller than `16.4`).
- Table 9 interaction `Int-1` fails the `SE / t / CI` identity (`ci_se_algebraic_mismatch`). With `B = 0.144` and `T = 1.647` (`df = 346`, `P = 0.100`), the implied standard error is `0.144 / 1.647 = 0.08743`, yielding a true 95% confidence interval of `[-0.0280, +0.3160]` that crosses zero. Instead, Table 9 prints `LLCI = 0.000, ULCI = 0.288`, which corresponds to a 90% confidence interval (`z = 1.645`) rather than a 95% interval.

![Forest plot of reported vs algebraically feasible 95% confidence intervals in PMC9204207](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Three concrete anomalies explain how the published tables became mutually inconsistent. In Table 8, shifting the decimal point of `[0.193, 0.245]` one digit right produces `[1.93, 2.45]` (close to printed `[1.93, 2.36]`), yet even that shift cannot reconcile `T = 16.4` (`R2 = 0.436`) with Table 5 (`r = 0.291`) and Table 6 (`R2 = 0.085`). In Table 9, substituting a 90% confidence interval width (`+/- 1.645 * 0.0874 = +/- 0.144`) clips the lower bound right at `0.000` despite `P = 0.100`, while Table 10's bootstrap interval `[-0.003, 0.075]` crosses zero and fails to support statistically significant moderated mediation at `alpha = 0.05`.

Additional structural inconsistencies appear across the surrounding tables and prose: Table 1 lists `Job insecurity = 4` items and `Work withdrawal = 4` items, whereas Table 2 immediately changes them to `3` items and `5` items; Table 3 prints `Cumulative percent = 5.9` on a first row of `50.9%`; and the Introduction contains synonym-spinbot phrasing ("professional stability is perceived as a wellspring of inspiration and occupation fulfillment, work uncertainty turns into the premise of making harm to singular sentiments").

## Falsification Checks & Alternative Explanations

Two alternative explanations were checked against the canonical XML before confirming the verdict:

1. Covariate adjustment in Path A: Table 8 lists only a single predictor (`Supervisor incivility`) with no control covariates, so `t` and `R2` from Table 6 (`SI -> JI`) describe the same bivariate path and cannot diverge from `t = 5.67` to `T = 16.4`, nor can any covariate model place a point estimate `B = 0.219` outside its own confidence interval `[1.93, 2.36]`.
2. Confidence level specification: PROCESS Model 14 defaults to 95% confidence intervals (verified by the symmetric 95% width `1.96 * SE` on the other rows of Table 9 such as `Emotional intelligence: -1.06 +/- 0.385`), confirming `Int-1` (`+/- 0.144` = `1.647 * SE`) is inconsistent with a 95% CI.

## Limitations & Scope of Verdict

This audit checks internal algebraic consistency across Tables 1 through 10 of `PMC9204207` without access to the raw survey file from Lahore bank personnel, and it makes no assertion of personal intent. Authors may submit raw anonymized data or a published Frontiers correction via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors and regression identities were verified deterministically by `tools/verify_audit.py`.

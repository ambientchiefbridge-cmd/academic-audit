# Computational audit of PMC13422854 (PLOS ONE)

## Target Work & Canonical Source Anchors

This audit evaluates the moral psychology study "Third- and concerned-party positions in moral dilemmas: Effect of empathy on ethical judgment" published in PLOS ONE (DOI `10.1371/journal.pone.0354169`, PMCID `PMC13422854`, received June 28, 2025 and accepted July 3, 2026 after a 370-day editorial turnaround; Handling Editor `Gordon Sammut`). Every audited statistic and sentence is anchored byte-for-byte to the canonical NCBI PubMed Central JATS full-text XML (`PMC13422854_fullText.xml`) recorded by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

In the primary mixed-effects model results (`//body`), the article tests whether a four-group ethical-judgment classification has a significant fixed effect on empathetic concern across third-party and concerned-party moral dilemmas. The passage states verbatim: "The results demonstrated that the fixed effect of the four-group classification was significant for the third- (F(3, 1118) = 2.79, p = 0.04, SE = 0.05, 95% CI: 0.01 to 0.22, AIC = 2123.02, BIC = 2143.09) and concerned-party dilemmas (F(1, 1118) = 3.57, p = 0.01, SE = 0.05, 95% CI: 0.06 to 0.24, AIC = 2121.14, BIC = 2141.22)."

## Deterministic Forensic Verification

Executing `tools/forensics/stat_consistency.py::verify_nhst` and `tools/forensics/regression_consistency.py::verify_regression_parameter` confirms two mutually reinforcing discrepancies (`DECISION_P_MISMATCH` and `REGRESSION_CI_STAT_IMPOSSIBILITY`):

- Exact analytical $F$-test recomputation (`verify_nhst`): For `F(1, 1118) = 3.57`, the exact tail probability is `p = 0.05909087` (`0.059`), which fails to reach statistical significance at `alpha = 0.05` (critical value `F = 3.8498`) and diverges by nearly sixfold from the reported `p = 0.01` (critical value `F = 6.658`). This is a decision-flipping error across both `alpha = 0.05` and `alpha = 0.01`.
- Algebraic contradiction between `F`, `SE`, and `95% CI` (`verify_regression_parameter`): The sentence attaches a scalar standard error (`SE = 0.05`) and scalar 95% confidence interval (`0.06 to 0.24`, midpoint `0.15`, half-width `0.09`) directly alongside `F(1, 1118) = 3.57`. A 1-df Wald or $t$-contrast with estimate `0.15` and `SE = 0.05` has `t = 0.15 / 0.05 = 3.00`, corresponding to `F(1, 1118) = t^2 = 9.00` (`p = 0.0028`), which is algebraically incompatible with `F = 3.57` (`f_stat_ci_se_contradiction`). Conversely, any 1-df contrast with `F(1, 1118) = 3.57` has `|t| = 1.889 < 1.962` and must produce a 95% confidence interval that crosses zero rather than `[0.06, 0.24]`.

![F(1, 1118) critical threshold comparison and implied F counterfactual for PMC13422854](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two distinct mechanisms could generate the printed tuple, and neither leaves the published reporting intact:

1. Misprinted numerator degrees of freedom (`df1 = 1` instead of `df1 = 3`): Because a four-group categorical fixed factor has `k - 1 = 3` numerator degrees of freedom (matching the adjacent third-party clause `F(3, 1118) = 2.79, p = 0.04`), evaluating `F(3, 1118) = 3.57` yields `p = 0.0137`, which rounds to `0.01` at two decimals. However, an omnibus 3-df fixed-effect $F$-test does not possess a single scalar `SE = 0.05` and scalar 95% CI `[0.06, 0.24]`.
2. Conflated omnibus and contrast statistics: Merging an omnibus 3-df $F$-test (`F = 3.57, p = 0.014`) with a separate pairwise contrast's `SE` and `95% CI` (`[0.06, 0.24]`, implied `F = 9.00`) while printing `df1 = 1` produces a mathematically impossible statistical tuple.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the Methods text before confirming both verdicts:

1. One-tailed versus two-tailed testing: An $F$-test is inherently one-sided in the upper tail of the $F$ distribution; halving or doubling tails does not apply to `F(1, 1118) = 3.57`, whose exact $p$-value is `0.0591`.
2. Satterthwaite or Kenward-Roger denominator approximation: At `df2 = 1118`, the $F(1, \text{df}_2)$ distribution is within `0.0005` of its asymptotic $\chi^2_1$ limit (`p = 0.0588`), so denominator-df approximations cannot explain `p = 0.01`.
3. Multiple-comparison Holm adjustment: Holm adjustment increases raw $p$-values (making `0.0591` even larger), so post-hoc adjustment cannot reduce `0.0591` to `0.01`.

## Limitations & Scope of Verdict

This audit evaluates the internal mathematical consistency of the reported mixed-effects $F$-test, degrees of freedom, standard error, and 95% confidence interval in `PMC13422854` using canonical JATS XML. It makes no claim about author intent. Authors may submit the underlying R or SPSS model output or a published PLOS ONE correction via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and every quote anchor, exact $F$-distribution tail probability, and CI identity was verified deterministically by `tools/verify_audit.py`.

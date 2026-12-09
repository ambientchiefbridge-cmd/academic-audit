# Computational audit of PMC10343435 (Frontiers in Psychology)

## Target Work & Canonical Source Anchors

This audit examines the social psychology study "Ethnic identity and resilience: a moderated mediation analysis of protective factors for self-blame and racial microaggressions" published in Frontiers in Psychology (DOI `10.3389/fpsyg.2023.1198375`, PMCID `PMC10343435`, received April 1, 2023 and accepted June 14, 2023 after a 74-day turnaround; Handling Editor `Sonya Faber`). Both authors (`Aldo M. Barrita`, ORCID `0000-0002-6596-1078`, and `Gloria Wong-Padoongpatt`, ORCID `0000-0003-1588-3267`) are affiliated with the Department of Psychology at the University of Nevada, Las Vegas (`ROR 0406gha72`, United States). Every audited number and verbatim string is anchored byte-for-byte to the canonical NCBI PubMed Central JATS XML (`PMC10343435_fullText.xml`) pinned by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three quantitative claims in the moderated-mediation analysis (`N = 696` students of color, PROCESS Model 21) were extracted verbatim from canonical XML and verified by the base-branch forensic kernel:

1. Table 3 (`(//table-wrap)[3]`, outcome `Internalizing coping strategy`): reports `Affirmed ethnic ID (W)` with unstandardized regression coefficient `B = -0.224*`, `SE = 0.092`, and `95% CI = [-0.205, -0.056]`.
2. Table 3 (`(//table-wrap)[3]`, outcome `Psychological distress`): reports the moderation interaction term `M × V [H3]` (`Self-blaming × Resilience`) as `B = -0.113*`, `SE = 0.013`, and `95% CI = [-0.203, -0.037]`. In the same column, covariate `Sex` is reported as `B = -1.170`, `SE = 0.003`, and `95% CI = [-0.001, 0.645]`.
3. Body Results section (`//body`): reports the Path b interaction effect as "with the interaction accounting itself for 3.1% unique variance [F(1,691) = 2.01, p < 0.05]."

## Deterministic Forensic Verification

Running `tools/forensics/regression_consistency.py::verify_regression_parameter` and `tools/forensics/stat_consistency.py::verify_nhst` confirms `REGRESSION_CI_STAT_IMPOSSIBILITY` and `DECISION_P_MISMATCH`:

- Table 3 row `Affirmed ethnic ID (W)` fails both point-estimate containment and the `SE / CI` identity. The printed coefficient `B = -0.224` lies strictly outside its own reported 95% confidence interval `[-0.205, -0.056]` (`point_estimate_outside_ci`). Using the printed `B = -0.224` and `SE = 0.092` at `df = 691` (`t_crit = 1.9634`), the exact 95% confidence interval is `[-0.4046, -0.0434]`, differing from the printed lower bound by `0.1996` (`ci_se_algebraic_mismatch`).
- Table 3 row `M × V [H3]` fails the `SE / CI` identity (`ci_se_algebraic_mismatch`). With `B = -0.113` and `SE = 0.013`, the exact 95% confidence interval is `[-0.1385, -0.0875]` with `t = -8.69` (`p < 10^-16`, which would carry `***` rather than `* p < 0.05`). By contrast, the printed interval `[-0.203, -0.037]` has half-width `0.083`, corresponding to `SE = 0.0423` (more than three times larger than `0.013`) and centered at `-0.120` rather than `-0.113`. In the same column, `Sex` prints `B = -1.170` with `SE = 0.003` and 95% CI `[-0.001, 0.645]`, placing the point estimate `1.169` units outside its own interval while implying `t = -390.0` for a non-significant term.
- The Results prose variance-change test `F(1, 691) = 2.01, p < 0.05` fails exact `F`-distribution recomputation (`DECISION_P_MISMATCH`). The exact upper-tail probability for `F(1, 691) = 2.01` is `p = 0.15672`, which is non-significant at `alpha = 0.05` and exceeds the claimed threshold by more than a factor of three.

![Reported versus algebraically feasible 95% CIs and F-test p-value in PMC10343435](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Comparing the prose, Table 2, and Table 3 exposes multiple mutually incompatible statistical transcriptions across the moderated-mediation pipeline. In Table 3, the psychological distress column reports `Model R2 = 0.283, F(4,691) = 68.16, p < 0.0001` and `Interaction Δ2 = 0.031, F(2,691) = 12.44, p < 0.05`. In the Results text, the same Path b model is described as accounting for `29.3%` of variance (rather than `28.3%`), with the interaction accounting for `3.1%` unique variance at `F(1, 691) = 2.01, p < 0.05`. Neither `F`-statistic matches a `3.1%` unique variance increment in a model with `R2 = 0.283` and `df2 = 691`: the exact partial `F`-test for `ΔR2 = 0.031` is `F(1, 691) = (0.031 / (1 - 0.283)) * 691 = 29.88` (or `F(2, 691) = 14.94` for two degrees of freedom).

In Table 2 (`Bivariate correlations`, `N = 696`), significance asterisks are also inconsistent with the reported correlation magnitudes and sample size: `Affirmed racial identity` and `Racial Microaggressions` carries `r = 0.098**` (`p = 0.00968 < 0.01`), whereas larger correlations in the bottom two covariate rows (`Age` with `Racial Microaggressions` at `r = 0.193`, exact `p = 2.9e-7`; `Age` with `Resilience` at `r = 0.218`, exact `p = 6.1e-9`; and `SES` with `Age` at `r = 0.222`, exact `p = 3.2e-9`) carry zero significance markers.

## Falsification Checks & Alternative Explanations

Three benign alternative explanations were tested before confirming the verdict:

1. Bootstrap asymmetry in PROCESS confidence intervals: While percentile bootstrap intervals for indirect effects (Table 4) can be asymmetric around the point estimate, Table 3 reports OLS regression path coefficients (`B`, `SE`, `95% CI`) computed from symmetric `t`-intervals. Even a non-parametric bootstrap interval cannot exclude its own OLS point estimate (`B = -0.224` outside `[-0.205, -0.056]` and `B = -1.170` outside `[-0.001, 0.645]`).
2. Multiple-comparison `p`-value adjustment: Bonferroni, Holm, or Tukey corrections strictly increase `p`-values relative to unadjusted tests and can never make an unadjusted `F(1, 691) = 2.01` (`p = 0.15672`) significant at `p < 0.05`.
3. Rounding tolerance: Allowing worst-case half-ULP rounding on `B`, `SE`, and `F` (`F <= 2.015` gives `p >= 0.1562`) leaves every contradiction far outside rounding bounds.

## Limitations & Scope of Verdict

This audit evaluates internal mathematical consistency across the published JATS XML tables and Results text of `PMC10343435` without access to the underlying survey dataset or SPSS PROCESS output logs, and it makes no claim regarding author intent. Authors or replicators may submit the raw anonymized dataset, original PROCESS logs, or a published Frontiers corrigendum via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors, regression identities, and exact `F`-distribution probabilities were verified deterministically by `tools/verify_audit.py`.

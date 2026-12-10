# Audit Report: Implicit Theories of Intelligence and Academic Achievement: A Meta-Analytic Review

- Work ID: `educ-pmc5996155`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.00829`
- PMCID: `PMC5996155`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5996155` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5996155&retmode=xml` (SHA-256: `9e0138c076c5249340f7b885090119abb01a62959e6301c84854bdf049c5b72b`)

Costa and Faria (2018) conducted a random-effects meta-analysis of correlations between students' implicit theories of intelligence (ITI; incremental and entity beliefs) and academic achievement across middle school, high school, and college cohorts. The manuscript was received 2018-01-20, accepted 2018-05-08, and published 2018-06-05 in *Frontiers in Psychology* (`10.3389/fpsyg.2018.00829`). Results report 46 studies (`N = 412,022`) yielding 94 outcomes across four achievement domains (verbal, quantitative, general assessment, and self-reported grades), analyzed in Comprehensive Meta-Analysis v3 using Pearson's `r` under Hedges and Olkin random-effects procedures. All claims audited here are anchored directly to the canonical PMC JATS XML (`pmc_pmc5996155`).

## Audited Claims & Verbatim Quotes

Two primary numerical claims fail internal consistency checks, while four benchmark statistical assertions reproduce cleanly:

1. **Self-reported grades CI containment (Results, `.//sec[@id='s7']`, para 6 vs para 10):**
   > "assessment ( r = 0.06; 95% CI = 0.01, 0.10; p < 0.001), but showed no significant relation with self-reported grades ( r = -0.10; 95% CI = -0.03, 0.05; p = 0.190). Additionally, incremental and entity perspectives"
   Later in the same section (para 10), the identical `k = 5` self-reported grades subset reports:
   > "were not associated with students' self-reported achievement ( k = 5, r = -0.10, 95% CI = -0.25, 0.05; p = 0.190). For publication bias analysis, the inspection of the funnel plot (cf. Figure"

2. **Study count and publication-type breakdown (Results, `.//sec[@id='s7']`, para 4 vs Table 1 and `.//fn-group`):**
   > "study. Study characteristics Characteristics of included studies are summarized in Table 1 . The final sample consisted of 46 studies ( N = 412,022) reported in journal articles ( k = 39), dissertations ( k = 6), and proceedings"
   Table 1 (`Table 1 Studies included in the meta-analysis.`) enumerates 45 rows (`38` `Article`, `6` `Dissertation`, `1` `Proceedings`), matching the 45 starred references marked by:
   > "* denotes study included in this meta-analysis."

3. **Benchmark NHST statistics verified clean (Results, `.//sec[@id='s7']`):**
   > "sizes) was significantly positive, r = 0.07, 95% confidence interval (CI) [0.04, 0.11], z = 4.19, p < 0.001, Q W (93) = 6900.52, pQ W < 0.001, indicating that ITI are, in general, positively"
   > "general grade assessment [ k = 10, r = -0.10, 95% CI = -0.21, 0.02; p = 0.118; Q BET (1) = 9.55, p = 0.002]. Concerning possible publication bias in the results of the general assessment"
   > "reported the proportion of gender. The meta-regression analysis ( Q T [1, k = 91] = 0.30, p = 0.581) showed that gender did not moderate the link between ITI and academic achievement, and thus,"

## Deterministic Forensic Verification

- **`check_1_self_report_ci_impossibility` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`):** Inputs `beta = -0.10`, `ci_low = -0.03`, `ci_high = 0.05`, `reported_p = 0.190`. The kernel flags `point_estimate_outside_ci` because `-0.10 < -0.03`.
- **`check_2_table1_study_count_margin` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`):** Inputs `table = [[38, 6, 1]]` (`Article`, `Dissertation`, `Proceedings` counts extracted from Table 1) and `reported_row_totals = [46]`. The kernel computes row sum `45` against reported total `46` (`row_total_mismatch`, missing 1 journal article relative to claimed `k = 39`).
- **`check_3_self_report_para10_clean` (`regression_consistency` -> `REPRODUCED_CLEAN`):** Inputs `beta = -0.10`, `ci_low = -0.25`, `ci_high = 0.05`, `reported_p = 0.190`. Point estimate containment holds (`-0.25 <= -0.10 <= 0.05`).
- **`check_4_overall_z_test_clean` (`nhst` -> `REPRODUCED_CLEAN`):** `test_type = "z"`, `stat = 4.19`, `tails = 2`, `reported_p = 0.001` (`<`). Recomputed exact `p = 0.000028 < 0.001`.
- **`check_5_qbet_general_assessment_clean` (`nhst` -> `REPRODUCED_CLEAN`):** `test_type = "chi2"`, `stat = 9.55`, `df1 = 1`, `reported_p = 0.002` (`=`). Recomputed exact `p = 0.001999`.
- **`check_6_gender_metareg_clean` (`nhst` -> `REPRODUCED_CLEAN`):** `test_type = "chi2"`, `stat = 0.30`, `df1 = 1`, `reported_p = 0.581` (`=`). Recomputed exact `p = 0.58388` (within 0.003 of `p = 0.581`, which corresponds to unrounded `Q = 0.3046`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under Fisher's `z` transformation (`z = atanh(r)`), the random-effects weighted correlation and its 95% confidence interval are symmetric on the `z` scale. For self-reported grades (`k = 5`), paragraph 10 reports `r = -0.10` with `95% CI = [-0.25, 0.05]`: the Fisher-`z` midpoint is `(-0.2554 + 0.0500) / 2 = -0.1027` (`tanh(-0.1027) = -0.1023`), implied `SE_z = 0.0779`, and implied `z = -1.288` (`p = 0.1979`, consistent with `p = 0.190`). By contrast, paragraph 6 reports `95% CI = [-0.03, 0.05]`, whose Fisher-`z` midpoint is `+0.0100` (opposite sign) and which lies entirely above `r = -0.10` by `0.07` units. Restoring the lower bound `-0.25` resolves both CI containment and `p`-value compatibility. For study counts, either one journal article was omitted when assembling Table 1 and the starred bibliography (`38` vs `39`), or `46` (`39` articles) reflects an earlier extraction count before final screening reduced the set to `45` (`38` articles). Relatedly, summing the Table 1 `Sample (N)` column yields `372,533` (or `204,330` if Claro et al.'s `168,203` maths and `168,502` language samples overlap) rather than `412,022`, and Table 1 includes `Phillips-Martinez, 2018` despite the stated 2002–2017 window.

## Falsification Checks & Alternative Explanations

Adversarial alternatives were evaluated and ruled out for both confirmed defects:

1. **Asymmetric or non-parametric CIs:** Methods explicitly specify Pearson's `r` and Hedges-Olkin random-effects estimation in CMA v3, which produces Fisher-`z` intervals that must contain the point estimate; moreover, paragraph 10 prints the exact same `k = 5` analysis with `[-0.25, 0.05]`, ruling out a different estimator.
2. **Table 1 footnotes or multi-study rows:** `<table-wrap-foot>` is absent in the canonical XML, and `<fn-group>` marks included studies one-for-one with asterisks (`45` starred entries matching `45` Table 1 rows). No unstarred empirical meta-analysis reference appears in the 97-entry bibliography (`27` unstarred post-2001 entries are all theoretical, methodological, or scale citations).
3. **Additional non-defect-flagged discrepancies noted during full-text screening:** In Results para 13, high school general assessment reports `k = 16, r = 0.06, 95% CI = -0.07, 0.06; p = 0.016`, where `r = 0.06` sits on the upper endpoint (midpoint `-0.005`) and the CI includes zero while claiming `p = 0.016 < 0.05` (the adjacent clause reports `k = 3, high school r = 0.06, 95% CI = 0.01, 0.11; p = 0.016`). In Discussion para 7, the middle-school incremental verbal correlation (`r = +0.21, 95% CI = 0.07, 0.35; p = 0.004` in Results para 13) is restated with reversed sign as `"negative verbal grade association (r = -0.21, p = 0.004)"`. By contrast, the difference between `94` total outcomes and `14 + 26 + 45 + 5 = 90` domain-categorized outcomes has a plausible benign explanation: Discussion notes excluding other subjects (such as Biology in Dai and Cromley 2014 and Social Science in Tempelaar et al. 2015, totaling 4 outcomes) from domain-specific syntheses.

## Limitations & Scope of Verdict

This audit is limited to deterministic verification of published text, Table 1, and bibliography records in `pmc_pmc5996155`. No raw study-level correlation coding sheet, CMA v3 workspace file, or supplementary dataset was deposited with the article, so primary effect-size pooling (`r`, `Q_W`, `Q_BET`, and funnel-plot asymmetry) could not be re-executed from study-level `r` and `N` inputs. The confirmed discrepancies reflect verifiable numerical transcription and table-to-text accounting inconsistencies in the published manuscript without implying authorial intent.

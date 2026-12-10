# Audit Report: Individual differences in inhibitory control, not non-verbal number acuity, correlate with mathematics achievement

- Work ID: `educ-pmc3681957`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0067374`
- PMCID: `PMC3681957`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3681957` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3681957&retmode=xml` (SHA-256: `1d8e741432f57b1ab3974140b4581f9d4c6fd0c31785c3b8eb58ace67e3d94e1`)

Gilmore et al. (2013), published in *PloS one* (received December 15, 2012; accepted May 17, 2013; published June 13, 2013; handling editor Chris Chambers), reports two behavioral experiments on children's nonsymbolic dot comparison performance, inhibitory control, and standardized mathematics achievement. Experiment 1 tested `N = 80` children aged 4.7 to 11.9 years (`46` male, `M = 7.7`, `SD = 1.9` years) on a congruent/incongruent dot comparison task and the Woodcock-Johnson III (WJ-III) Calculation subtest, with Approximate Number System acuity parameters (`w`) estimated for the `n = 57` above-chance subset. Experiment 2 tested `N = 71` children aged 7.8 to 10.5 years (`36` male, `M = 9.4`, `SD = 0.6` years) on dot comparison, WIAT-II UK Numerical Operations, and the NEPSY-II Inhibition subtest (naming and inhibition combined scores), summarized in Table 1 and hierarchical regression Table 2.

## Audited Claims & Verbatim Quotes

All claims and summary tables were anchored directly to the canonical JATS XML (`pmc_pmc3681957`) via `tools/desk.py quote`:

1. Experiment 2 sample size (`.//sec[@id='s5.1']`): `"Method Participants. The participants were 71 children (36 male) aged between 7.8 and 10.5 years (M=9.4, SD=0.6 years). These children formed the"`
2. Table 1 Experiment 2 summary statistics (`.//table-wrap[@id='tab1']`): `"operations (raw score) 9 45 21.89 6.68 NEPSY-II naming (combined score a ) 3 17 9.70 3.46 NEPSY-II inhibition (combined score a ) 4 16 9.74 3.32 a The NEPSY-II combined scores combine accuracy and speed information."`
3. NEPSY-II Inhibition scoring description (`.//sec[@id='s5']`): `"square and “square” for circle), again completing as many as possible within a time limit. Accuracy and speed on this part of the task are then combined to produce the inhibition score, with higher scores indicating better inhibition. Each score integrates the total number of"`
4. Experiment 1 above-chance subset size (`.//sec[@id='s3']`): `"congruent and incongruent trials were used in analyses. For those participants who performed at above chance level on the dot comparison task (n = 57) ANS acuity estimates (w parameters) were also calculated following the method of Inglis and"`
5. Experiment 1 subset Williams-Steiger test (`.//sec[@id='s4']`): `"and for congruent trials with mathematics ( r = .03, p = .82) were significantly different ( t (56) = 2.845, p = .006). Table 1 Descriptive statistics for measures used in Experiments 1 and 2. Experiment Task"`
6. Experiment 1 full-sample Williams-Steiger test (`.//sec[@id='s4']`): `"congruent trials was not ( r = .03, p = .80). These correlations are significantly different (Williams-Steiger test, t (77) = 3.34, p = .001; see Figure 2) . This pattern of findings was replicated if only the subset of participants"`

## Deterministic Forensic Verification

Twelve deterministic kernel checks in `proof.json` evaluate the paper's summary distributions, NHST tests, and focal p-curve:

- **`c1_grim_nepsy_inhibition` (`grim` -> `ARITHMETIC_IMPOSSIBILITY`)**: Tests Table 1 Experiment 2 `NEPSY-II inhibition (combined score)` (`n = 71`, `reported_mean = "9.74"`, `decimals = 2`, `items_per_score = 1`, `scale_min = 4`, `scale_max = 16`). Because `691 / 71 = 9.7324` rounds to `9.73` and `692 / 71 = 9.7465` rounds to `9.75`, no integer sum divided by `71` yields `9.74` under standard rounding (`min_abs_delta = 0.006479`).
- **`c2_nhst_ws_subset_df` (`nhst` -> `DF_SAMPLE_SIZE_MISMATCH`)**: Tests the subset Williams-Steiger dependent-correlation comparison (`t(56) = 2.845`, `p = .006`) against `stated_total_n = 57` and `num_groups_or_params = 3` (`df = n - 3`). Expected `df = 54`, leaving an unexplained `2`-df discrepancy (`observed_df = 56`, `implied_undeclared_df_delta = -2.0`). The p-value (`0.006192` at `df = 56`; `0.006266` at `df = 54`) rounds to `.006` without changing statistical significance.
- **`c3` to `c8` (`nhst` -> `REPRODUCED_CLEAN`)**: Six additional Experiment 1 tests reproduce cleanly: `t(79) = 10.0, p < .001` (`recomputed_p < 1e-14`), `t(79) = 3.54, p = .001` (`recomputed_p = 0.000674`), `t(79) = 3.35, p = .001` (`recomputed_p = 0.001241`), `t(79) = -2.60, p = .011` (`recomputed_p = 0.011122`), `t(77) = 3.34, p = .001` (`recomputed_p = 0.001294`), and `r = -.27, p = .015` (`df = 78`, `recomputed_p = 0.015431`).
- **`c9` to `c11` (`grimmer` -> `REPRODUCED_CLEAN`)**: The other three integer-score Table 1 measures reproduce cleanly under GRIM and GRIMMER: Experiment 1 WJ-III calculation (`n = 80`, `M = 12.41`, `SD = 5.88`, integer sum `993`, `993/80 = 12.4125`), Experiment 2 WIAT-II numerical operations (`n = 71`, `M = 21.89`, `SD = 6.68`, sum `1554`, `1554/71 = 21.8873`), and Experiment 2 NEPSY-II naming (`n = 71`, `M = 9.70`, `SD = 3.46`, sum `689`, `689/71 = 9.7042`).
- **`c12_pcurve_focal_tests` (`evidential_fragility`, `p_curve` -> `REPRODUCED_CLEAN`)**: Across the six focal significant Experiment 1 t-tests, the Simonsohn p-curve shows right-skew and adequate 33%-power (`p_left_skew > 0.99`, `p_inadequate_33 > 0.99`), with zero tests in the `0.025` to `0.050` band.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `c1_grim_nepsy_inhibition`, integer-sum granularity with `n = 71` exceeds `0.01` (`1/71 = 0.01408`), creating isolated gaps in two-decimal means. Specifically, integer sums `691` and `692` map to `9.7324` (`9.73`) and `9.7465` (`9.75`), skipping `9.74`. Three neutral mechanisms could produce `9.74`: (1) truncating `692/71 = 9.7465` to two decimals rather than rounding (though WIAT-II `1554/71 = 21.8873` was rounded to `21.89`, not truncated to `21.88`); (2) a typographical error from `9.73` or `9.75`; or (3) an undeclared sample reduction such as `n = 70` (`682/70 = 9.7429`) or `n = 69` (`672/69 = 9.7391`). For `c2_nhst_ws_subset_df`, reporting `t(56)` instead of `t(54)` for `n = 57` matches either applying paired-t `df = n - 1 = 56` instead of Williams-Steiger `df = n - 3 = 54`, or an undeclared `n = 59` subset (`59 - 3 = 56`). Under `df = 54`, `t = 2.845` yields `p = 0.006266` (rounding to `.006`), leaving the paper's inference invariant.

## Falsification Checks & Alternative Explanations

Before confirming `c1_grim_nepsy_inhibition`, we tested three benign explanations: (a) non-integer scoring, ruled out because Korkman et al. (2007) NEPSY-II Combined Scaled Scores map time and error norms to integers `1` to `19` (`M = 10`, `SD = 3`), matching Table 1's integer min/max (`3`–`17` for naming, `4`–`16` for inhibition) and SDs (`3.46`, `3.32`); (b) sample weighting, ruled out because Experiment 2 analyzes unweighted scores of `71` children; and (c) declared exclusions or missingness, ruled out by searching all Experiment 2 text, Table 1 footnotes, and Table 2. For `c2_nhst_ws_subset_df`, we verified that the test is an unadjusted dependent-correlation comparison identical in model structure to `t(77) = 3.34` (`80 - 3 = 77`) two sentences earlier, and searched Experiment 1 Method and Results for any `n = 59` subset, finding only `n = 57`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic and statistical consistency within the published JATS XML (`pmc_pmc3681957`). The paper's Acknowledgments note that data are available from the authors, and no public raw participant dataset or supplementary spreadsheet was deposited with PMC, so raw score distributions, correlation matrices, and Table 2 regression standard errors could not be re-executed from microdata. The two confirmed discrepancies are localized and technical: neither reverses a statistical significance decision (`p = .006` holds at `df = 54` and `df = 56`, and Experiment 2's regression F-tests match Table 2 `ΔR2` values within two-decimal rounding), and the paper's broader empirical claims remain consistent with the remaining audited statistics.

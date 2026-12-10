# Audit Report: Motor Coordination Correlates with Academic Achievement and Cognitive Function in Children

- Work ID: `educ-pmc4792186`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2016.00318`
- PMCID: `PMC4792186`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4792186` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4792186&retmode=xml` (SHA-256: `5ed1baf35db440fbf37b65a8a7a9fbfe0a17558440cd0556d65b7db7d74c48ec`)

Fernandes et al. (2016) report a cross-sectional study of 45 Brazilian elementary school students aged 8 to 14 years (mean age 10.40 years, SD 1.38; 57.78% female) recruited from a single municipal school in Rio de Janeiro. Participants completed six WISC-IV subtests (Block Design, Similarities, Digit Forward, Digit Backward, Letter-Number Sequencing, and Cancelation), the Stroop test, the Academic Achievement Test (AAT), the Touch Test Disc (TTD) motor coordination task, and the Shuttle Run agility test, and were categorized into three BMI strata: Normal (`N = 25`, 55.56%), Overweight (`N = 13`, 28.89%), and Obese (`N = 7`, 15.56%). According to the PMC JATS XML editorial metadata, the manuscript was received on 2015-10-18, accepted on 2016-02-19, and published on 2016-03-15 under handling editor Ana Lucia Pereira Baccon. All checks in this audit anchor to the cached canonical JATS XML (`pmc_pmc4792186`).

## Audited Claims & Verbatim Quotes

Methods specifies integer-second timing for the Stroop test and complete-sample BMI subgrouping:

- Stroop measurement unit (`sec[@id='s2']`): `"in blue ink). (Stroop, 1935 ). The time performed in each condition was written down with a precision of seconds. Stroop delta score is equivalent to the time performed in color-incongruent condition, minus"`
- Sample size (`sec[@id='s2']`): `"Methods Participants The sample of this cross-sectional study consisted of 45 children from 8 to 14 years of age, literate, of both sexes, from the municipal school Compositor"`
- Table 1 subgroup headers (`table-wrap[@id='T1']`): `"values of the physical and cognitive tests categorized by BMI status . Total X ( SD ) Min-Max N = 45 Normal X ( SD ) Min-Max N = 25 Overweight X ( SD ) Min-Max N = 13 Obese X ( SD ) Min-Max N"`
- Table 1 Stroop delta row (`table-wrap[@id='T1']`): `"delta 17.60 (12.04) -4.00 - 54.00 16.08 (10.491) -4.00 - 37.00 21.15 (15.345) 5.00 - 54.00 16.49 (10.706) 4.00 - 29.00 1.236 (0.301)"`
- Table 1 Height and BMI rows (`table-wrap[@id='T1']`): `"143.96 (0.108) 122.00 - 164.00 144.35 (0.064) 133.00 - 156.00 144.29 (0.054) 138.00 - 154.00 0.009 (0.991) BMI 20.17 (3.92) 14.70 - 30.50 17.68 (1.848) 14.70 - 21.21 21.10 (1.742) 19.22 - 24.65"`
- Table 2 primary correlations (`table-wrap[@id='T2']`): `"Table 2 Correlations between physical and cognitive tests . TTD Agility AAT total a -0.536 * (<0.001) -0.154 (0.313)"` and `"(0.115) -0.201 (0.186) Cancelation -0.471 * (0.001) -0.301 (0.044) Block design -0.438 * (0.003) -0.282 (0.060) Letter-number sequencing 0.351 (0.018) -0.260 (0.085)"`
- Abstract and Figure 2 AAT correlation (`abstract`, `sec[@id='s3']`): `"AAT; Spearman's rho = 0.536; p ≤ 0.001"` and `"TTD, Touch Test Disc ( r s = 0.53; p ≤ 0.001)"`

## Deterministic Forensic Verification

Deterministic checks in `proof.json` confirm an arithmetic impossibility (`ARITHMETIC_IMPOSSIBILITY`) in Table 1 for the Obese subgroup (`N = 7`) on Stroop delta under both `grim` (`n = 7`, `reported_mean = "16.49"`, `decimals = 2`, `items_per_score = 1`) and `grimmer` (`reported_sd = "10.706"`). Because both Stroop conditions were recorded in whole seconds, every Stroop delta score is an integer, and any sample of `N = 7` integers can only yield fractional parts equal to multiples of `1/7`.

In contrast, clean deterministic checks reproduce elsewhere in the paper. Under `grimmer`, integer-scored subtest cells that match standard rounding pass cleanly, including Normal Digit Forward (`N = 25`, `M = 6.44`, `SD = 1.003`, sum `161`, sum of squares `1061`, exact SD `1.00333`) and Overweight Letter-Number Sequencing (`N = 13`, `M = 11.69`, `SD = 3.497`, sum `152`, sum of squares `1924`, exact SD `3.49725`). Under `nhst` (`df = 43` for `N = 45` correlations; `df1 = 2, df2 = 42` for one-way ANOVAs), the reported p-values in Table 2 match exact analytical values across all 16 pairs (`AAT total` vs TTD `r = -0.536`, `p_exact = 0.00015 < 0.001`; `Cancelation` vs TTD `r = -0.471`, `p_exact = 0.00109`; `Block design` vs TTD `r = -0.438`, `p_exact = 0.00263`), and Table 1 Age ANOVA `F(2, 42) = 2.002` yields exact `p = 0.1477` (`0.148`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `N = 7`, the nearest feasible integer-sum means around `16.49` are `115 / 7 = 16.42857...` (which rounds to `16.43` and truncates to `16.42`) and `116 / 7 = 16.57143...` (which rounds and truncates to `16.57`). The reported value `16.49` implies a sum of `115.43`, lying `0.0614` units (`0.43` seconds) away from `115 / 7` and `0.0814` units (`0.57` seconds) away from `116 / 7`. Exhaustive integer search shows that no sample size `N < 35` can yield a `.49` decimal part under either rounding or truncation (`17 / 35 = 0.4857...` is the smallest).

Cross-checking the rest of the Stroop delta row exposes a compound inconsistency. Normal (`25 * 16.08 = 402`), Overweight (`13 * 21.1538 = 275`), and Total (`45 * 17.60 = 792`) imply an Obese sum of `792 - 402 - 275 = 115`, which matches `SD = 10.706` (`sqrt((2577 - 115^2 / 7) / 6) = 10.70603`). However, reconstructing the one-way ANOVA from those subgroup summaries (`N = 25, 13, 7`; means `16.08, 21.1538, 16.4286`; SDs `10.491, 15.345, 10.706`) yields `F(2, 42) = 0.790` (`p = 0.460`), or `F = 0.785` (`p = 0.462`) using `16.49`, rather than the printed `F = 1.236` (`p = 0.301`). Across the other 13 Table 1 rows, ANOVA F values reconstructed from printed means and SDs agree within `±0.10` (and 12 of 13 within `±0.007`) once Height SDs (`0.108, 0.064, 0.054`) are scaled from meters to centimeters (`F = 0.009` vs literal `92.66`).

## Falsification Checks & Alternative Explanations

We tested four benign alternative explanations before confirming the finding:

1. **Truncation vs. rounding convention:** Across Table 1, ten other integer-valued means appear truncated rather than rounded (for example, Obese Age `69 / 7 = 9.8571` printed as `9.85`, Total AAT `3994 / 45 = 88.7556` printed as `88.75`, and Overweight Digit Forward `76 / 13 = 5.8462` printed as `5.84`). We excluded all ten from defect flags as truncation artifacts. By contrast, `16.49` cannot result from either rounding or truncation of `115 / 7` (`16.43` or `16.42`) or `116 / 7` (`16.57`).
2. **Non-integer scaling or weighting:** Methods explicitly states that Stroop times were recorded `"with a precision of seconds"` and that Stroop delta is the unweighted difference between two condition times, confirming `items_per_score = 1`.
3. **Subgroup missingness:** Table 1 lists `N = 45` total and `25 + 13 + 7 = 45` across BMI strata, with no missing-data footnote. Even if `N` differed in Stroop delta, no integer sample with `N < 35` can yield `.49`, and the Total mean `17.60` matches all 45 observations (`792 / 45`).
4. **Additional transcription anomalies:** Table 1 also prints a Total maximum BMI of `30.50` while all three exhaustive subgroups have lower maxima (`21.21`, `24.65`, `29.93`), and prints `High (cm)` Total SD as `0.89` beside meter-scale subgroup SDs (`0.108, 0.064, 0.054`). Table 2 prints a negative correlation for AAT total (`-0.536*`) whereas the Abstract (`rho = 0.536`) and Figure 2 (`rs = 0.53`) invert the sign, prints `+0.351 (p = 0.018)` for Letter-Number Sequencing despite claiming all cognitive variables pointed in the same direction, and reverses the Bonferroni inequality sign (`p >= 0.006`).

## Limitations & Scope of Verdict

This audit is limited to the canonical PMC JATS XML (`pmc_pmc4792186`); no raw participant-level spreadsheets, SPSS output files, or supplementary data tables were deposited or linked by the authors. Consequently, we cannot inspect individual Stroop delta observations to distinguish whether `16.49` and `F = 1.236` stem from typographical transcription errors, subset exclusions not noted in Table 1, or unrecorded adjustments. While the headline correlation `p`-values in Table 2 and the clean integer subtest means reproduce from their stated test statistics, the confirmed GRIM/GRIMMER impossibility on Stroop delta (`16.49` for `N = 7`), the discordant Stroop delta ANOVA `F` (`1.236` vs `0.790`), the impossible BMI maximum (`30.50 > 29.93`), the Height SD unit mismatch, and the Abstract/Figure 2 correlation sign inversion establish verifiable numerical inconsistencies within the published tables and text.

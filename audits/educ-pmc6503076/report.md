# Audit Report: The Utrecht Work Engagement Scale for Students (UWES-9S): Factorial Validity, Reliability, and Measurement Invariance in a Chilean Sample of Undergraduate University Students

- Work ID: `educ-pmc6503076`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.01017`
- PMCID: `PMC6503076`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6503076` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6503076&retmode=xml` (SHA-256: `1a3b69fb2c5256aaed3c67c309d7655705456830800a0f251342cd155734675a`)

Carmona-Halty, Schaufeli, and Salanova (2019) evaluate the psychometric properties of the nine-item Utrecht Work Engagement Scale for Students (UWES-9S) in a convenience sample of 1,502 Chilean undergraduate university students aged 18 to 25 years (`M = 20.55`, `SD = 1.91`; 48% male, 52% female). Participants completed an online questionnaire during class using a 0 to 6 frequency scale across three three-item subscales: Vigor (items 1, 2, 5), Dedication (items 3, 4, 7), and Absorption (items 6, 8, 9). Analyses were conducted in SPSS AMOS 23.0 and JASP 0.9. The manuscript was received on 2018-11-15, accepted on 2019-04-16, and published on 2019-04-30 (152-day editorial turnaround). No supplementary datasets or analysis scripts were deposited with the PMC record.

## Audited Claims & Verbatim Quotes

All quotes below were extracted from the canonical JATS XML (`pmc_pmc6503076`) using `python tools/desk.py quote`:

1. Sample size and gender split (`Materials and Methods -> Participants`, `.//body`):
   > "The sample consisted of 1502 Chilean undergraduate university students, aged between 18 and 25 years ( M = 20.55; SD = 1.91; 48% male and 52% female)."

2. Year-of-study percentages (`Materials and Methods -> Participants`, `.//body`):
   > "Of the 1502 participants, 23% were in the first year, 34% in the second year, 26% in the third year, 16% in the fourth year, and 7% in the fifth year of their studies."

3. Gender comparison (`Results -> Preliminary Analysis`, `.//body`):
   > "Independent-sample t -tests revealed that -in accordance with previous studies ( Schaufeli et al., 2017 )- female students ( M = 3.510, SD = 1.253) scored significantly higher than male ( M = 3.315, SD = 1.258) students, t (1499) = 3.007, p < 0.05, d = 0.155, 95% IC (0.054, 0.257)."

4. Overall UWES-9S descriptive row and correlations (`Table 1`, `.//table-wrap[@id='T1']`):
   > "Absorption (items 6, 8, and 9) 3.17 (1.48) -0.142 -0.679 0.65** 0.66** - 0.729 0.731 UWES-9S 3.40 (1.25) -0.239 -0.400 0.89** 0.89** 0.87** 0.900 0.902"

5. Kurtosis range (`Results -> Preliminary Analysis`, `.//body`):
   > "skewness of the score distribution of the UWES-9S items ranged between -0.027 and -0.507, and kurtosis values ranged between -0.298 and -0.117."

6. Single-group and multiple-group CFA models (`Table 2`, `.//table-wrap[@id='T2']`):
   > "M4 three-factors revised 159.679** 23 6.943 0.063 [0.054,0.072] 0.980 0.980 0.021 M2-M4 123.183 (1)** 0.018 0.013"
   > "M7 scalar invariance 202.574** 61 3.321 0.039 [0.033, 0.045] 0.979 0.979 0.022 M6-M7 16.052 (15)ns 00.001 0.000"

## Deterministic Forensic Verification

Six kernel checks in `proof.json` evaluate the paper's numeric consistency:

- **`chk_1` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`) -> `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`**: Combining female (`52%`, `n = 781`, `M = 3.510`, `SD = 1.253`) and male (`48%`, `n = 721`, `M = 3.315`, `SD = 1.258`) subgroup scores yields a weighted mean of `3.4164`, whereas Table 1 reports `UWES-9S Mean = 3.40` (`SD = 1.25`). The `0.01639` gap exceeds the maximum two-decimal rounding allowance (`0.010`). Pooled total SD falls inside the feasible interval `[1.2534, 1.2641]` within tolerance.
- **`chk_2` (`nhst`) -> `DF_SAMPLE_SIZE_MISMATCH`**: For `N = 1,502` across two groups, an independent-samples Student `t`-test requires `df = 1500`. The reported `t(1499) = 3.007` implies `n_female + n_male = 1,501`, leaving one observation unaccounted for without missing-data disclosure. Recomputing the two-tailed `p`-value gives `p = 0.0026823`, confirming `p < 0.05`.
- **`chk_3` (`clinical_psych_algebra`, `sem_cfa_fit_consistency`) -> `REPRODUCED_CLEAN`**: For revised baseline model M4 (`chi2 = 159.679`, `df = 23`, `N = 1,502`, `G = 1`), exact RMSEA is `0.06292`, matching the reported `0.063` (error `0.00008`). Single-group models M1 (`0.09722` vs `0.097`), M2 (`0.08477` vs `0.085`), and M3 (`0.07774` vs `0.078`) also match.
- **`chk_4` (`correlation_matrix_forensics`, `psd_feasibility`) -> `REPRODUCED_CLEAN`**: The `4x4` correlation matrix among Vigor, Dedication, Absorption, and UWES-9S (`0.73, 0.65, 0.66, 0.89, 0.89, 0.87`) is positive semi-definite (`min_eigenvalue_raw = 0.005608 > 0`). Subscale SDs (`1.41, 1.35, 1.48`) and correlations also imply total `SD = 1.2530` (reported `1.25`) and item-total correlations `0.8932, 0.8928, 0.8746` (reported `0.89, 0.89, 0.87`).
- **`chk_5` (`grimmer`) -> `REPRODUCED_CLEAN`**: Table 1 `UWES-9S` (`M = 3.40`, `SD = 1.25`) is internally integer-feasible for `N = 1,502` with `items_per_score = 9` (`sum_y = 45894`, exact `SD = 1.2450`).
- **`chk_6` (`nhst`) -> `REPRODUCED_CLEAN`**: Table 2 M4 (`chi2 = 159.679`, `df = 23`) yields `p < 0.001`, matching `**p < 0.001`.

Three additional accounting discrepancies appear outside the kernel schema: (1) year-of-study percentages (`23% + 34% + 26% + 16% + 7%`) sum to `106%`; (2) text states kurtosis ranged between `-0.298` and `-0.117`, whereas Table 1 lists kurtosis down to `-1.177` (item 9); (3) Table 2 labels the M7 comparison `M6-M7` (matching `Delta CFI = |0.979 - 0.980| = 0.001`) while printing `Delta chi2 (Delta df) = 16.052 (15)ns`, which equals `M5-M7` (`202.574 - 186.522 = 16.052`, `df = 61 - 46 = 15`, `p = 0.3786`) rather than `M6-M7` (`202.574 - 187.606 = 14.968`, `df = 61 - 52 = 9`, `p = 0.0918`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under any integer split `(n_female, n_male)` matching `52% / 48%` (`780/721` for `n = 1,501` or `781/721` for `n = 1,502`), the weighted average of `3.510` and `3.315` is `3.4163` to `3.4164`, which rounds to `3.42`. The average of Table 1's nine rounded item means (`30.69 / 9`) is `3.4100` (minimum possible under `+/- 0.005` rounding is `3.4050`). By contrast, the unweighted mean of the three rounded subscale means in Table 1 (`(3.27 + 3.77 + 3.17) / 3`) equals `3.4033`, which rounds to `3.40`. Recomputing Cohen's `d` and 95% confidence interval from the gender summary statistics yields `d = 0.1553` and 95% CI `[0.0539, 0.2567]`, matching `d = 0.155, 95% IC (0.054, 0.257)`.

For Table 2's M7 row, AMOS's default Nested Model Comparisons output compares each constrained model against the unconstrained baseline (`M5`) rather than the preceding step (`M6`), explaining why `16.052 (15)` (`M5-M7`) appears on the row labeled `M6-M7`. For the kurtosis text, dropping the leading `1` from `-1.177` produces `-0.117` (actually `-0.177` or a transposition to `-0.117`).

## Falsification Checks & Alternative Explanations

- **Missing gender observation (`chk_1`, `chk_2`)**: One missing gender response explains `df = 1499` (`n = 1,501`). However, even if that single omitted participant scored `0.000` (the 0-6 scale minimum), the full-sample mean would be `(1501 * 3.4163 + 0) / 1502 = 3.4140`, which cannot round to `3.40`. At least five zero-score omissions would be needed to pull `3.416` below `3.405`.
- **Welch's `t`-test (`chk_2`)**: With `n1 = 781`, `n2 = 721`, `SD1 = 1.253`, and `SD2 = 1.258`, Welch-Satterthwaite `df` is `1489.49`, not integer `1499`.
- **Multi-group RMSEA (`M5-M7`)**: Standard multi-group RMSEA multiplies by `sqrt(G)` (`G = 2`), giving `0.0638`, `0.0590`, and `0.0556` for M5, M6, and M7. However, SPSS AMOS 23.0 omits `sqrt(G)` in its multi-group RMSEA output, producing `0.0451 -> 0.045`, `0.0417 -> 0.042`, and `0.0393 -> 0.039`. Because AMOS 23.0 is cited in Statistical Analyses, these values reflect a known software formula difference rather than a data error.
- **Rounding of year-of-study percentages**: Five mutually exclusive integer percentages summing to 100% can have a rounded sum of at most `102.5%`, ruling out rounding as the cause of `106%`.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML text and summary tables in `PMC6503076`, because no raw survey microdata, SPSS/AMOS output files, or supplementary tables were deposited. Consequently, it cannot determine whether the `3.40` versus `3.416` discrepancy reflects computing the overall score from rounded subscale means, excluding additional cases in Table 1 versus the `t`-test, or a transcription typo. Likewise, the `M6-M7` `Delta chi2` mismatch (`16.052 (15)` vs `14.968 (9)`) does not alter the invariance conclusion because both tests remain non-significant at `alpha = 0.05` (`p = 0.3786` and `p = 0.0918`) alongside `Delta CFI = 0.001 < 0.01`. The findings document verifiable arithmetic and reporting inconsistencies in the published summary statistics without implying intent.

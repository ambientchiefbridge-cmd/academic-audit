# Audit Report: Problematic smartphone use and specific problematic Internet uses among university students and associated predictive factors: a systematic review

- Work ID: `educ-pmc9707285`
- Track: `education-policy`
- DOI: `10.1007/s10639-022-11437-2`
- PMCID: `PMC9707285`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc9707285` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9707285&retmode=xml` (SHA-256: `30ea4a430992eb6b0a211ee35f0ea9e3435185026945ae745f3096d148925f0a`)

Sánchez-Fernández and Borda-Mas (2023; online 29 November 2022) conducted a PRISMA systematic review of empirical studies published between 2013 and 2021 examining terminology, assessment tools, prevalence rates, and predictive factors for problematic smartphone use (PSU) and specific problematic Internet uses (PSMU, Internet gaming disorder [IGD], and problematic Internet pornography use [PIPU]) among university students. The review was received on 18 July 2022, accepted on 27 October 2022, and published online on 29 November 2022 (101-day turnaround). Table 2 catalogs 117 study entries across four behavioral groups: PSU (`n = 67`), PSMU (`n = 39`), IGD (`n = 9`), and PIPU (`n = 2`), with `Yuan et al., 2021` appearing in both PSU and IGD. All forensic checks in this bundle anchor directly to the canonical PMC JATS XML record `pmc_pmc9707285`.

## Audited Claims & Verbatim Quotes

Five numerical claims and table entries exhibited deterministic arithmetic or log-interval discrepancies against the paper's own tables and prose, while three comparison controls reproduced cleanly:

1. **IGD sample-size mean and standard deviation (`Sec13`, Results)**:
   > "The samples ranged from 179 (Kim & Kim, 2017 ) to 7022 students (Borges et al., 2019 ), with 88.9% below 1000 and a mean of 1131.9 (SD = 149.5)."
   In Table 2 (`Tab2`), the nine IGD sample sizes are 283 (Dang et al., 2019), 244 (Yang et al., 2021a, 2021b), 341 (Yuan et al., 2021), 469 (Zhang et al., 2019), 7022 (Borges et al., 2019), 179 (Kim & Kim, 2017), 654 (Li et al., 2016), 508 (Li et al., 2021), and 487 (Mills & Allen, 2020).
2. **Quality assessment breakdown (`Sec13`, Results)**:
   > "The database search identified 117 studies that examined risk and protective factors for problem behaviours online (see Table 2 ). In the quality assessment, 56 articles (47.9%) were of good quality, 30 (52.1%) were medium, and none displayed poor quality."
   Table 2's quality-assessment column (`QAd`) lists 56 `Good` entries and 61 `Fair` entries across all 117 rows (`33 Good, 34 Fair` in PSU; `17 Good, 22 Fair` in PSMU; `5 Good, 4 Fair` in IGD; `1 Good, 1 Fair` in PIPU).
3. **Alavi et al. (2020) odds ratios and 95% confidence intervals (`Tab2`, Row 7)**:
   > "(I) 1.2* 1.7-2.8 (II) 1.5* 1.9-2.5 (III) 4.2* 1.27-14.1 (IV) 4.2* 4.6-39.2 (V) 1.2* 3.8-6.4 (VI) 2.8* 6.8-11.9 (VII) 3.1* 1.38-6.92 (VIII) 3.2* 1.4-6.7"
4. **Khoury et al. (2019) odds ratio, 95% CI, and p-value (`Tab2`, Row 34)**:
   > "(VII) OR 1.03, 95% CI 1.01-1.99 0.016"
5. **Coban and Gundogmus (2019) odds ratio and 95% CI (`Tab2`, Row 14)**:
   > "(I) OR 2.884, 95% CI 2.085 3.099"
6. **Clean control comparisons (`Sec13`, `Tab2`, front matter)**:
   PSU sample sizes (`n = 67`) are reported as `"a mean of 617.3 (SD = 392.8)"`; Gündoğmuş et al. (2021) predictor (I) reports `"OR = 1.496, 95% CI 1.117-2.002, p = 0.007"`; and the JATS review dates are `18 7 2022`, `27 10 2022`, and `29 11 2022`.

## Deterministic Forensic Verification

Running the repository's deterministic kernels against `proof.json` confirms five numerical impossibilities (`chk_1` through `chk_5`) and three clean controls (`chk_6` through `chk_8`):

- **`chk_1_igd_sample_sd_conservation` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`)**: Partitioning the nine IGD studies into the eight non-outlier studies (`n = 8`, `mean = 395.625`, population `SD = 149.459`) and `Borges et al., 2019` (`n = 1`, `N = 7022`) yields a pooled mean of `1131.889` (matching `1131.9`) and a pooled population SD of `2087.23` (or `2213.84` using sample SD with Bessel's correction). The reported `SD = 149.5` violates exact ANOVA within-plus-between SD conservation (`feasible_total_sd_range = [2087.20, 2087.27]`).
- **`chk_2_qa_denominator_conservation` (`supplement_conservation`, `denominator_conservation`)**: Comparing `main_text_n = 117` against `[56, 30]` with `declared_missing_or_excluded = 0` gives `supplement_sum = 86`, leaving an unexplained deficit of 31 studies (`discrepancy_raw = -31`). Furthermore, `30 / 117 = 25.64%`, contradicting the printed `52.1%`, whereas `61 / 117 = 52.14%` matches Table 2's 61 `Fair` entries.
- **`chk_3_alavi_or_ci_outside_bounds` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`)**: For predictor `(V) Anxiety`, `OR = 1.2` falls strictly below the 95% CI `[3.8, 6.4]` (`point_outside_ci`; `implied_log_midpoint_ratio = 4.932`, `asymmetry_z = 10.6276`). Four additional entries in Row 7—`(I) 1.2 [1.7, 2.8]`, `(II) 1.5 [1.9, 2.5]`, `(IV) 4.2 [4.6, 39.2]`, and `(VI) 2.8 [6.8, 11.9]`—show the same point-below-lower-bound impossibility.
- **`chk_4_khoury_or_ci_asymmetry` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`)**: `OR = 1.03` with 95% CI `[1.01, 1.99]` and `p = 0.016` gives an implied log-midpoint of `1.418` (`asymmetry_z = 1.8466`) and implied Wald `p = 0.864`.
- **`chk_5_coban_or_ci_asymmetry` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`)**: `OR = 2.884` with 95% CI `[2.085, 3.099]` gives an implied log-midpoint of `2.5419` (`asymmetry_z = 1.2488`), outside 3-decimal rounding bounds.
- **Clean controls (`chk_6`, `chk_7`, `chk_8`)**: Pooling the 5 longitudinal (`mean = 500.2`, population `SD = 342.35`) and 62 cross-sectional (`mean = 626.74`, population `SD = 395.11`) PSU studies reproduces `N = 67`, `mean = 617.3`, and population `SD = 392.8`. Gündoğmuş et al. (2021) predictor (I) reproduces `log_midpoint = 1.4954` (`asymmetry_z = 0.0027`, Wald `p = 0.0068`). The peer-review timeline is strictly chronological across 101 days.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk_1`, the counterfactual calculation pinpoints the exact origin of `SD = 149.5`. Computing the population standard deviation (`N` in denominator, matching the convention used for PSU `392.8` and PSMU `240.8`) across only the eight smaller IGD studies (`179, 244, 283, 341, 469, 487, 508, 654`, whose mean is `395.625`) produces `149.4590`, which rounds to `149.5`. Thus, the mean (`1131.9`) included `Borges et al. (2019)` (`N = 7022`), whereas the SD (`149.5`) excluded it. Across all 9 studies, any valid sample SD (`2213.84`) or population SD (`2087.23`) is more than 13 times larger than `149.5`.

For `chk_2`, the percentage `52.1%` matches `61 / 117 = 52.137%` and `100% - 47.9% = 52.1%`, while Table 2 contains exactly 56 `Good` and 61 `Fair` ratings (`56 + 61 = 117`). Replacing `30` with `61` restores full arithmetic conservation. For `chk_4`, keeping `OR = 1.03` and `CI_low = 1.01` requires an upper CI bound near `1.05` (log-midpoint `1.0298`, Wald `p = 0.0029`) or `1.055` (Wald `p = 0.011`) rather than `1.99`. For `chk_5`, an upper bound near `3.99` (midpoint `2.884`) or a point estimate near `2.542` restores log-symmetry.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested before confirming each discrepancy:

1. **Sample SD vs. population SD (`chk_1`)**: Both `sample_sd = false` (`2087.23`) and `sample_sd = true` (`2213.84`) reject `149.5` by more than `1937` units; the choice of `N` versus `N - 1` cannot explain the error. No exclusion or outlier sensitivity rule for `Borges et al. (2019)` is stated, and `Borges et al. (2019)` is explicitly included in the reported range (`179` to `7022`), threshold percentage (`8/9 = 88.9%` below 1000), and mean (`1131.9`).
2. **Rounding tolerance and unstated quality exclusions (`chk_2`)**: No rounding of `30 / 117` (`25.64%`) can yield `52.1%`, and `56 + 30 = 86` leaves 31 studies missing from the quality breakdown without any exclusion note; the prose explicitly states `"none displayed poor quality"`.
3. **Asymmetric CI methods and upstream primary-study errors (`chk_3`, `chk_4`, `chk_5`)**: None of the cited logistic regression studies disclose profile-likelihood or bootstrap asymmetric CIs in Table 2, and `chk_3` fails basic point-in-interval containment (`1.2 < 3.8`). Cross-referencing the cited primary literature indicates that the impossible OR/CI tuples in `Alavi et al. (2020)` and `Khoury et al. (2019)` (`OR 1.03, 95% CI 1.01–1.99`) appeared in the underlying primary publications and were transcribed into Table 2 without flagging or correction, whereas `chk_1` and `chk_2` are computation and transcription errors originating within `educ-pmc9707285` itself.

## Limitations & Scope of Verdict

This audit evaluated internal arithmetic consistency, table-to-text conservation, odds-ratio CI log-symmetry, and editorial chronology using the canonical PMC JATS XML (`pmc_pmc9707285`) and deterministic kernel scripts. Secondary observations noted in Table 5 and Table 6—such as total participant sums (`Nº de sujetos`) differing from Table 2 row sums in several predictor columns (for example, Table 6 `Negative affect` reports `4,656` versus `5,204`, a `-548` difference consistent with substituting `N = 460` from `Kircaburun et al., 2020a, 2020b` for `N = 1008` in `Kircaburun et al., 2020b`), minor prose discrepancies between Discussion (`four associated with PSMU`) and Results/Table 6 (`five predictors`), and an omitted exclusion criterion number `(11)` in Methodology—were outside the automated kernel checks and are documented here strictly as descriptive context. No raw data from the 117 primary studies were re-analyzed, and all findings reflect observable arithmetic mismatches rather than any inference about author intent.

# Audit Report: Predicting Academic Achievement with Cognitive Abilities: Cross-Sectional Study across School Education

- Work ID: `educ-pmc7602962`
- Track: `education-policy`
- DOI: `10.3390/bs10100158`
- PMCID: `PMC7602962`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc7602962` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7602962&retmode=xml` (SHA-256: `699ad47927841d2f5ec770115ef709c965b21af46a7fe35b4ab1b1b98bd03ec1`)

This cross-sectional study by Tikhomirova, Malykh, and Malykh (2020), published in *Behavioral Sciences* (received 2020-09-07, accepted 2020-10-15, published 2020-10-17; 38-day editorial turnaround), examines relationships between four cognitive ability measures (information processing speed, visuospatial working memory, number sense, and fluid intelligence) and school grades across Russian primary (grades 1–4), secondary (grades 5–9), and high school (grades 10–11) levels. The authors report Spearman correlation analyses computed in IBM SPSS 20.0 and structural equation models estimated in OpenMx. All verified source quotes and numeric anchors in this audit derive directly from the canonical PubMed Central JATS XML snapshot (`pmc_pmc7602962`).

## Audited Claims & Verbatim Quotes

Two primary claims fail deterministic arithmetic or significance consistency, while four additional baseline checks reproduce cleanly:

1. **Sample size and sex composition conservation (Section 2.1, Participants)**:
   > "2.1. Participants This study involved 1560 pupils who were in grades 1-11 in general schools and were aged from 6.8 to 19.1 years (50.4% were boys). There were 876 students in the primary school age sample (grades 1-4, primary level of school education, aged from 6.8 to 11.7 years; 52.6% were boys), 544 students in the secondary general education sample (grades 5-9, secondary level of school education, aged 10.8 to 16.8 years; 54.8% were boys), and 203 students in the high general education sample (grades 10-11, high level of school education, range from 15.3 to 18.8 years; 37.4% were boys)."

2. **Table 2 correlation significance claim for high-school working memory and language (`chk-1-nhst-high-wm-lang`)**:
   > "Working memory 0.15 ** 0.11 ** 0.14 ** 0.22 ** 0.11 * 0.10 0.17 ** 0.01 0.10 ... * p < 0.05, ** p < 0.01; top line—primary school, middle—secondary school, bottom—high school."

3. **Comparison correlation claims and Table 1 integer-scored cognitive summaries (`chk-3` to `chk-6`)**:
   - Section 3.1 / Table 2 high-school fluid intelligence vs. language (`r = 0.18 **`, `p < 0.01`, `N = 203`) and secondary-school working memory vs. language (`r = 0.11 **`, `p < 0.01`, `N = 544`).
   - Table 1 descriptive statistics for high-school fluid intelligence (Standard Progressive Matrices, range `0–60`, `mean = 51.42`, `SD = 5.06`) and visuospatial working memory (Corsi/Sequences, range `0–12`, `mean = 4.99`, `SD = 1.80`) at `N = 203`.

## Deterministic Forensic Verification

Running the repository forensic kernel (`tools/verify_audit.py`) against the anchored JATS XML produces two confirmed discrepancies and four clean reproductions:

- **`chk-1-nhst-high-wm-lang` (`nhst`, `DECISION_P_MISMATCH`)**: In Table 2, the high-school (`N = 203`, `df = 201`) Spearman correlation between working memory and language is reported as `r = 0.14 **` (`p < 0.01`). Converting `r = 0.14` to a t-statistic gives `t = 2.00458`, corresponding to two-tailed `p = 0.046349` (and one-tailed `p = 0.023175`). Both values exceed the claimed `alpha = 0.01` threshold, flipping the statistical decision from `p < 0.01` to `0.01 <= p < 0.05`.
- **`chk-2-subgroup-sample-sex-conservation` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`)**: Summing the three mutually exclusive cross-sectional grade-level subsamples yields `876 + 544 + 203 = 1623` pupils, which exceeds the reported total sample of `1560` by `63` pupils (`+4.04%`). Using the reported subgroup boy percentages (`52.6%`, `54.8%`, `37.4%`), the sample-weighted pooled boy percentage is `51.436%` (or `835 / 1623 = 51.448%` from nearest integer counts `461 + 298 + 76`), diverging by `1.04` percentage points from the stated `50.4%` (`786 / 1560`), far outside the `0.10` percentage-point rounding tolerance. In addition, the stated overall maximum age (`19.1` years) exceeds the upper age bound of all three subsamples (`18.8` years in grades 10–11).
- **`chk-3-nhst-high-fi-lang` & `chk-4-nhst-sec-wm-lang` (`nhst`, `REPRODUCED_CLEAN`)**: High-school fluid intelligence vs. language (`r = 0.18`, `df = 201`) gives `p = 0.010176` (`r >= 0.18042` crosses `0.01`), and secondary-school working memory vs. language (`r = 0.11`, `df = 542`) gives `p = 0.010243` (`r >= 0.11042` crosses `0.01`); both are consistent with `p < 0.01` within two-decimal rounding bounds.
- **`chk-5-grimmer-high-fi` & `chk-6-sprite-high-wm` (`grimmer` & `sprite_milp`, `REPRODUCED_CLEAN`)**: All integer-scored cognitive summaries in Table 1 satisfy GRIM/GRIMMER parity and exact MILP bounded-distribution feasibility (`sum_y = 10438`, `sum_y2 = 541872` for high-school fluid intelligence; valid `[0, 12]` MILP histogram for working memory).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1-nhst-high-wm-lang`, rounding sensitivity cannot resolve the threshold crossing. Across the full two-decimal rounding interval `r in [0.135, 0.145]` at `df = 201`, `t` spans `[1.93164, 2.07769]`, yielding two-tailed `p` in `[0.039009, 0.054810]` and one-tailed `p` in `[0.019504, 0.027405]`. Every point in the rounding interval remains above `0.01`. Achieving `p < 0.01` at `N = 203` would require `|r| >= 0.18042` (two-tailed) or `|r| >= 0.16319` (one-tailed). Conversely, holding `r = 0.14` fixed, reaching two-tailed `p < 0.01` would require at least `N = 338` (`N = 315` at `r = 0.145`).

For `chk-2-subgroup-sample-sex-conservation`, even under worst-case one-decimal rounding (`+-0.05` percentage points per subgroup), the weighted subgroup boy percentage spans `[51.386%, 51.486%]`, which never overlaps the `[50.35%, 50.45%]` band around `50.4%`. Reconciling `1623` subgroup entries with `1560` pupils via undisclosed longitudinal overlap of `63` pupils across grade bands would require `49` of those `63` pupils (`77.8%`) to be boys and still leaves the `19.1` vs. `18.8` maximum age difference unexplained.

## Falsification Checks & Alternative Explanations

Benign explanations were tested before classifying either check as a confirmed finding:

1. **Test statistic family and tailedness (`chk-1`)**: Section 2.3 states that Spearman correlation coefficients were computed in IBM SPSS 20.0, which evaluates two-tailed significance via `t = r * sqrt((N - 2) / (1 - r^2))`. As shown above, even a one-tailed test (`p = 0.02317`) or an alternative normal approximation (`z = r * sqrt(N - 1) = 1.990`, `p = 0.0466`) stays above `0.01`.
2. **Sample-size reduction from missing grades (`chk-1`)**: If any of the `203` high-school pupils lacked school grades, the effective `N` would be smaller than `203`, which increases the p-value further above `0.01` rather than reducing it.
3. **Subgroup attrition or exclusions (`chk-2`)**: Post-enrollment exclusions reduce the analyzed subgroup sum below the enrolled total (`subgroup_sum < total_n`). Here, the subgroup sum (`1623`) exceeds the headline total (`1560`) by `63`, and Section 2.1 declares neither repeated-measurement overlap nor missing-sex exclusions.
4. **SEM fit indices (`Table 3`)**: High-school `CFI = 1.006` and `TLI = 1.013` with `RMSEA = 0.000` represent standard uncapped OpenMx output when `chi2 < df` and are not flagged as defects.

## Limitations & Scope of Verdict

This audit evaluates published aggregate statistics, sample counts, sex percentages, and correlation claims in the canonical PMC JATS XML and three embedded figures; participant-level microdata and OpenMx scripts are not deposited with the paper (`data_deposit_urls: []`, `supplement_files_found: 0`). These deterministic findings establish exact numerical discrepancies in the published text and tables (`r = 0.14 **` vs. `p = 0.0463` at `N = 203`; `876 + 544 + 203 = 1623` vs. `1560` and `51.44%` vs. `50.4%` boys) alongside minor unflagged typographical discrepancies observed during reading (such as prose `β = −0.78` for high-school biology vs. `+0.78` in Figure 3, prose `0.84 to 0.90` vs. `0.94` for math in Figure 2, and comma decimal `0,22` in Table 2). The findings do not determine whether the discrepancies arose from typographical, transcription, or data-management errors.

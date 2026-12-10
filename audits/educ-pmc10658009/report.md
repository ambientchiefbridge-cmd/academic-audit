# Audit Report: Artificial intelligence in language instruction: impact on English learning achievement, L2 motivation, and self-regulated learning

- Work ID: `educ-pmc10658009`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1261955`
- PMCID: `PMC10658009`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc10658009` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10658009&retmode=xml` (SHA-256: `2e485c501fb8dcfdd10485defb3bebcf3ed6720d38e6e7e08ac70e23e3541a82`)

Wei (2023), published in *Frontiers in Psychology* (received 2023-07-19, accepted 2023-10-11, published 2023-11-06; handling editor Mohammad Khalil), reports a 10-week mixed-methods quasi-experimental study at a university in mainland China. Two intact intermediate-level EFL classes totaling `n = 60` undergraduates were assigned equally to an experimental group using Duolingo (`n = 30`; 17 females, 13 males) or a traditional instruction control group (`n = 30`; 19 females, 11 males). Quantitative outcomes comprised an investigator-developed English achievement test (Cronbach's alpha = 0.87), the 16-item 5-point Likert L2 motivation scale of Mehdiyev et al. (2017), and the 63-item 5-point Likert Self-Regulation Questionnaire (SRQ) of Brown et al. (1999), each analyzed in SPSS 26 using 2 x 2 mixed-design ANOVA (Group x Time). The qualitative phase describes semi-structured interviews with 14 experimental-group students in the Abstract, Method, and Results, while Discussion refers to 11 students. No raw data files, analysis scripts, or trial registrations are deposited; the Data Availability Statement states that raw data are available on request from the corresponding author. All audited text and tables come strictly from the canonical PMC JATS XML (`pmc_pmc10658009`).

## Audited Claims & Verbatim Quotes

Sample size and design claims in Section 3 (`Method`):

> "Two intact classes ( n = 60) were included, and participants were randomly assigned to either the experimental or control group to ensure a fair distribution of learners’ characteristics. The Experimental Group consisted of 30 participants, comprising 17 females and 13 males"

> "A mixed-design analysis of variance (ANOVA) was conducted to determine the intervention effect, assessing main effects of group (experimental vs. control), time (pre-test vs. post-test), and the interaction between group and time on L2 achievement, L2 motivation, and self-regulation."

Flagged inferential claims in Section 4 (`Results`) and Table 2 (`tab2`):

> "Nonetheless, there was a significant interaction effect between Group and Time [ F (1, 58) = 7.43, p = 0.04, η 2 = 0.11], indicating that that the improvement in L2 motivation significantly"

> "Moreover, there was a significant main effect for Time [ F (1, 48) = 8.94, p < 0.001, η 2 = 0.24], suggesting that both groups experienced an overall improvement in"

> "Furthermore, the interaction effect between Group and Time was significant [ F (1, 58) = 7.68, p < 0.001, η 2 = 0.38], indicating that the enhancement in self-regulated learning substantially"

Table 1 (`tab1`) descriptive means and standard deviations (`n = 30` per arm) and Table 2 (`tab2`) ANOVA values:

| Outcome | Arm / Source | Reported Values |
| --- | --- | --- |
| L2 Achievement (Table 1) | Experimental (`n = 30`) / Control (`n = 30`) | Pre: `43.21 (12.69)` / `44.39 (13.21)`; Post: `73.86 (15.26)` / `61.11 (14.97)` |
| L2 Motivation (Table 1) | Experimental (`n = 30`) / Control (`n = 30`) | Pre: `3.12 (1.6)` / `3.04 (1.4)`; Post: `3.89 (1.8)` / `3.35 (1.5)` |
| Self-regulation (Table 1) | Experimental (`n = 30`) / Control (`n = 30`) | Pre: `2.89 (0.54)` / `3.01 (0.69)`; Post: `3.94 (0.73)` / `3.37 (0.76)` |
| L2 Motivation (Table 2) | Group / Time / Group x Time | `SS=16.56, F=9.76, Sig=0.00, eta=0.18` / `SS=53.12, F=34.10, Sig=0.00, eta=0.44` / `SS=10.91, F=7.43, Sig=0.04, eta=0.11` |
| Self-regulation (Table 2) | Group / Time / Group x Time | `SS=82.54, F=11.36, Sig=0.00, eta=0.64` / `SS=21.12, F=8.94, Sig=0.00, eta=0.24` / `SS=13.85, F=7.68, Sig=0.00, eta=0.38` |

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical XML record and verified by the forensic kernel:

1. **`l2_motivation_interaction_nhst` (`nhst` -> `MINOR_NHST_DRIFT`)**: For `F(1, 58) = 7.43`, the exact upper-tail F-distribution p-value is `0.008468` (`0.01` to two decimal places). Both the Results prose and Table 2 report `p = 0.04` (`abs_p_delta = 0.031532`, over six times the two-decimal rounding half-width of `0.005`). Both values remain statistically significant at `alpha = 0.05`.
2. **`self_regulation_time_df_nhst` (`nhst` -> `DF_SAMPLE_SIZE_MISMATCH`)**: In a 2-group x 2-time mixed ANOVA with `N = 60` (`30` per group) and zero declared exclusions or missing data, the denominator degrees of freedom equal `60 - 2 = 58`, matching seven of the eight text F-tests. The self-regulation Time test reports `F(1, 48) = 8.94, p < 0.001`, leaving `10` unexplained missing degrees of freedom (`implied_undeclared_df_delta = 10.0`). Even at `df = (1, 48)`, `F = 8.94` yields exact `p = 0.004391` (`0.004089` at `df2 = 58`), contradicting `p < 0.001`.
3. **`self_regulation_interaction_nhst` (`nhst` -> `MINOR_NHST_DRIFT`)**: For `F(1, 58) = 7.68`, exact `p = 0.007492` (`0.01` to two decimal places), exceeding the text threshold `p < 0.001` (`abs_p_delta = 0.006492`) and disagreeing with Table 2's two-decimal entry `Sig. = 0.00`.
4. **Clean Control Checks (`REPRODUCED_CLEAN`)**: Exact F-distribution checks for L2 achievement Group (`F(1, 58) = 94.35`, exact `p = 9.02e-14`) and L2 motivation Time (`F(1, 58) = 34.10`, exact `p = 2.50e-7`) reproduce cleanly. Exact MILP bounded-distribution checks (`sprite_milp`) confirm that Table 1's 16-item L2 motivation experimental post-test (`M = 3.89, SD = 1.8`, `sd_decimals = 1`) and 63-item SRQ experimental post-test (`M = 3.94, SD = 0.73`) are feasible on a `[1, 5]` Likert scale. An `evidential_fragility` p-curve check across all nine Table 2 F-tests (`REPRODUCED_CLEAN`) confirms right-skewed significance (`p_right_skew < 1e-6`) with zero p-values in the `[0.025, 0.05]` band.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `l2_motivation_interaction_nhst`, reproducing `p = 0.04` at `df = (1, 58)` would require `F = 4.4141` instead of `7.43` (a `2.98` reduction in F). Holding `F = 7.43` fixed, `p = 0.04` would only occur at `df2 = 5` (`p = 0.041487`; at `df2 = 6`, `p = 0.034377`), which is incompatible with `N = 60`. Notably, the reported partial eta squared (`0.11`) matches `F / (F + 58) = 7.43 / 65.43 = 0.1136`, confirming that `F = 7.43` and `df2 = 58` belong together while `p = 0.04` is the discordant entry.

For `self_regulation_time_df_nhst` and `self_regulation_interaction_nhst`, reaching `p < 0.001` requires `F > 12.2855` at `df = (1, 48)` or `F > 12.0154` at `df = (1, 58)`. Beyond the three kernel-verified NHST checks, structural cross-checks between Table 1 and Table 2 reveal secondary reporting discrepancies: in a 1-df mixed ANOVA with `df2 = 58`, partial eta squared must satisfy `F / (F + 58)`, yet Table 2 reports `0.81` vs `0.619` (L2 achievement Group), `0.64` vs `0.164` (Self-regulation Group), and `0.38` vs `0.117` (Self-regulation Group x Time), and Table 2's Type III sum-of-squares values do not match the marginal sums of squares implied by Table 1's cell means for `n = 30` per arm.

## Falsification Checks & Alternative Explanations

We tested benign explanations before classifying any discrepancy as a finding:

1. **Rounding tolerance**: For `F(1, 58) = 7.43`, exact `p = 0.008468` rounds to `0.01`, not `0.04` (`delta = 0.0315` vs `0.005` tolerance). For `F(1, 58) = 7.68`, exact `p = 0.007492` rounds to `0.01`, contradicting both `< 0.001` in text and `0.00` in Table 2.
2. **Tailedness and multiple-comparison adjustments**: F-tests are inherently upper-tailed, so two-tailed vs one-tailed ambiguity does not exist. Methods declare no Bonferroni or Holm adjustment; multiplying `0.008468` by 3 (`0.0254`) or 9 (`0.0762`) still fails to produce `0.04`, and all other Table 2 entries are unadjusted (`0.00`).
3. **Sphericity / Greenhouse-Geisser correction**: Results state that a Greenhouse-Geisser correction was applied for L2 achievement (`Time`), not L2 motivation or self-regulation. Moreover, with only two measurement occasions (`pre-test` and `post-test`), sphericity holds identically (`epsilon = 1.0`, `df1 = 1`), so Greenhouse-Geisser cannot alter `df1` or `df2`.
4. **Undeclared exclusions (`df2 = 48`)**: Searching Methods and Results confirms no attrition, missing responses, or participant exclusions are reported anywhere in the paper, and the adjacent Group and interaction F-tests for the exact same SRQ variable report `df2 = 58`.
5. **Bounded Likert SD sensitivity**: Under 1-decimal rounding (`1.8`) and 16-item averaging (`items_per_score = 16`), L2 motivation experimental post-test (`M = 3.89, SD = 1.8`) remains mathematically feasible near the Bhatia-Davis ceiling (`1.7888`), so no bounded-scale violation is claimed.

## Limitations & Scope of Verdict

This audit covers only the published statistical summaries, degrees of freedom, and descriptive tables inside the canonical JATS XML (`pmc_pmc10658009`). Because individual-level raw scores and SPSS syntax are not publicly deposited, we cannot recompute the underlying mixed ANOVAs from participant microdata to determine whether the Table 2 sum-of-squares and partial eta-squared anomalies reflect transcription errors, mislabeled covariates, or subsetting. Likewise, the English achievement test's item granularity is unspecified, precluding integer-only GRIM testing on Table 1's achievement means. Crucially, none of the confirmed NHST discrepancies reverse statistical significance at `alpha = 0.05` (all exact p-values lie below `0.01`), and this report restricts itself strictly to arithmetic and degrees-of-freedom verification without inferring personal intent.

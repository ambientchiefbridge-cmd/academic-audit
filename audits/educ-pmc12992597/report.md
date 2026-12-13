# Audit Report: Fragmented learning from short videos modulates neural activity and connectivity during memory retrieval.

- Work ID: `educ-pmc12992597`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00399-y`
- PMCID: `PMC12992597`
- Journal: npj Science of Learning (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc12992597` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12992597&retmode=xml` (SHA-256: `eb47f43d705799e03cc9559bf8975a38d38cb1c446054c1d784e48bb1a0cc9a6`)

Wei et al. (2026, *npj Science of Learning*, received 2025-08-17, accepted 2025-12-30, published 2026-01-10; 135-day turnaround) report a between-subjects task-fMRI study comparing memory retrieval after watching a continuous 10-minute travel video versus seven concatenated short video segments totaling 10 minutes. From 175 screened university students, 76 met eligibility criteria, 11 withdrew for scheduling reasons, and 8 were excluded after scanning for head motion or inattentive responding, leaving a final analyzed cohort of 57 participants (`Mage = 20.95`, `SD = 2.25`). All verbatim XML anchors in `proof.json` resolve against the canonical `pmc_pmc12992597` JATS XML snapshot.

## Audited Claims & Verbatim Quotes

Nine deterministic checks in `proof.json` evaluate the study's exclusion bounds, participant flow conservation, null-hypothesis tests, baseline table balance, and subgroup age pooling against the canonical JATS XML text and tables:

- **SVDS Exclusion Criterion (`Methods`, `.//sec[@id='Sec9']`):** "(SVAS 47 ), which is the cut-off suggested by the scale developers to indicate addiction; (ii) A score greater than 60 on the short video dependence scale (SVDS 48 ), as defined in the original scale validation study to signify dependence; (iii)"
- **SVDS Group Summaries (`Table 2`, `.//table-wrap[@id='Tab2']`):** "Short video ( n = 28) Long video ( n = 29) ... SVDS 52.64 ± 16.31 54.69 ± 13.61 -0.515 0.609 -0.136"
- **Group Assignment & Flow (`Methods`, `.//sec[@id='Sec9']`):** "After applying predefined inclusion and exclusion criteria, 76 participants qualified for the study. Of these, 11 could not participate due to scheduling conflicts, and 8 were excluded from final analyses because of excessive head motion or inattentive task responses (e.g., random button presses). The final sample comprised 57 participants ( M age = 20.95, SD = 2.25)." and "Eligible participants were randomly assigned to either the short video ( n = 28) or long video ( n = 29) group."
- **Primary Behavioral and Connectivity Tests (`Results`, `.//sec[@id='Sec2']`):** "independent-samples t-test revealed a significant difference in memory accuracy between the two groups ( t = -6.209, p < 0.001, Cohen's d = -1.645), with the short video group (0.433 ± 0.163) performing significantly" and "(Fig. 2a ) was significantly lower in the short video group than in the long video group ( t (55) = -2.998, p = 0.004, Cohen's d = -0.794; see Fig. 2b )."
- **Connectivity-Behavior Correlation (`Results`, `.//sec[@id='Sec2']`):** "Furthermore, FC between the caudate and claustrum was positively correlated with SVUSCF scores ( r = 0.379, p = 0.047, Fig. 3c )."

## Deterministic Forensic Verification

1. **Bounded-Distribution Infeasibility on SVDS (`chk_svds_short_sprite`, `chk_svds_long_sprite` -> `BOUNDED_DISTRIBUTION_INFEASIBLE`):** Reference 48 (Jiang et al., 2025, `PMC11920665`) defines the Short Video Dependence Scale (SVDS) as 20 items scored 1 to 5, yielding integer totals from 20 to 100. Because Methods exclusion criterion (ii) removes participants scoring greater than 60, all analyzed scores must lie in `[20, 60]`. Running exact Bhatia-Davis bounds and HiGHS integer histogram MILP (`sprite_milp`) shows both arms are infeasible under `[20, 60]`:
   - **Short video (`n = 28`, mean `52.64`, SD `16.31`):** The continuous Bhatia-Davis sample-SD ceiling is `15.787935`, below the reported `16.31` by `0.522065` (`BHATIA_DAVIS_VARIANCE_BOUND_VIOLATED`).
   - **Long video (`n = 29`, mean `54.69`, SD `13.61`):** Exact MILP across all GRIM-feasible integer sums gives an achievable SD interval of `[0.470824, 13.54649]`, below the reported `13.61` by `0.06351` (`EXACT_MILP_INFEASIBLE_ALL_SUMS`).
   - Visual inspection of the published figures confirms why both bounds fail: Figure 3d (Long video arm, `n = 29`) plots roughly 10 individual points above `SVDS = 60` up to approximately `75`, and Supplementary Figure S1 (`41539_2025_399_MOESM1_ESM.pdf`, page 4) plots total-sample SVDS scores extending past `80` on a `[20, 90]` axis.

2. **CONSORT Sample-Size Swap (`chk_consort_arm_swap` -> `META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY`):** Figure 4 (`41539_2025_399_Fig4_HTML.jpg`) depicts 76 qualified participants randomized evenly (`n = 38` Long video, `n = 38` Short video), followed by `5` withdrawals and `5` exclusions in the Long video arm (`38 - 10 = 28`) and `6` withdrawals and `3` exclusions in the Short video arm (`38 - 9 = 29`). However, Table 2, Methods text, and the correlation `p`-values (`r = -0.442, p = 0.018`, `r = 0.411, p = 0.030`, `r = 0.379, p = 0.047` match `n = 28, df = 26`; `r = -0.377, p = 0.044` matches `n = 29, df = 27`) assign `n = 28` to Short video and `n = 29` to Long video. Methods also describes the post-attrition counts (`28` and `29`) as the randomized assignment.

3. **Additional Cross-Source & Table 1 Discrepancies Observed Outside Kernel Checks:** In Supplementary Table S1 (`41539_2025_399_MOESM1_ESM.pdf`, page 3), Short-video `SVUSCF` correlates at `r = 0.35` (non-significant, `p = 0.068` at `n = 28`) with `FC: Claustrum–Caudate` and at `r = 0.38*` (`p < 0.05`) with `FC: Claustrum–MTG`, whereas the main Results text and Figure 3c attribute `r = 0.379, p = 0.047` to `FC between the caudate and claustrum`. In Table 1, the caption states "greater activation for short video > long video" while listing negative `t`-values (`-4.52`, `-3.80`, `-3.65`) described in text as reduced activation, and lists `BA 21` for left Caudate and `BA 11` for left Middle Temporal Gyrus (`-58, -28, -7`).

4. **Cleanly Reproduced Checks (`REPRODUCED_CLEAN`):** Six independent checks passed without discrepancy: memory accuracy `t = -6.209` (`df = 55`, exact `p = 7.0e-08`, reported `< 0.001`), caudate-claustrum FC `t(55) = -2.998` (exact `p = 0.004074`, reported `0.004`), correlation `r = 0.379` at `df = 26` (exact `p = 0.046706`, reported `0.047`), Table 2 sex chi-square `[[12, 16], [9, 20]]` (uncorrected `chi2 = 0.8557`, `p = 0.3549`, reported `0.856`, `p = 0.355`), weighted Age conservation (`20.9498 ± 2.2498`, reported `20.95 ± 2.25`), and the 9-variable Carlisle-Stouffer baseline uniformity test (correlation-adjusted `Z = -0.3708`, `p = 0.7108`; Fisher `p = 0.6613`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In both arms, the SVDS infeasibility arises directly from observations exceeding the stated exclusion ceiling of `60`. Under `[20, 60]` integer bounds, reducing the Short-video SD from `16.31` to the Bhatia-Davis maximum (`15.79`) requires shrinking sample dispersion by at least `0.522` SD units, while the Long-video SD (`13.61`) exceeds its exact MILP ceiling (`13.5465`) by `0.0635` SD units. Conversely, relaxing the upper scale bound from `60` to `82` (matching Figure S1) or `75` (matching Figure 3d) immediately admits feasible integer distributions for both reported `(mean, SD)` pairs. For the CONSORT flow, swapping the final `n = 28` and `n = 29` labels between the Long and Short arms in Figure 4 (or swapping the arm attrition totals `5+5` and `6+3`) restores arithmetic conservation with Table 2 and the `df = 26` / `df = 27` correlation tests.

## Falsification Checks & Alternative Explanations

Alternative explanations were evaluated before classifying any defect:
- **Alternative SVDS lower bound:** Lowering `scale_min` from `20` to `18` still yields Bhatia-Davis infeasibility for the Short-video arm (`16.255 < 16.31`), and `PMC11920665` specifies a 20-item 5-point scale (minimum `20`), corroborated by the `[20, 90]` axis in Figure S1 and minimum dot values near `24` in Figure 3d. Moreover, Figure 3d and Figure S1 directly plot points above `60`, refuting any lower-bound-only artifact.
- **Sample vs. population SD and rounding intervals:** Both `sprite_milp` runs used sample SD (`n - 1`) and full two-decimal rounding intervals (`mean ± 0.005`, `SD ± 0.005`), eliminating rounding as an explanation.
- **Unrounded correlation `r` and supplementary ANOVA `df`:** In Results, `r = -0.442` (`df = 26`) yields `p = 0.01852` versus reported `0.018`, which reconciles under unrounded `r = -0.4425` (`p = 0.01837`), so no NHST error was claimed there. Likewise, Supplementary Table S2 ANOVAs (`n = 17` vs `n = 17`) match `F(3, 68)` from the 72-participant pilot pool rather than 2-group `F(1, 32)` and were therefore treated as omitted pilot conditions rather than statistical errors.

## Limitations & Scope of Verdict

This audit verified published summary statistics, test statistics, CONSORT counts, and plotted values in the canonical JATS XML article, article figures, and Supplementary Information PDF (`41539_2025_399_MOESM1_ESM.pdf`). Individual-level behavioral tables, raw questionnaire item responses, and fMRI BOLD/PPI time-series matrices are not publicly deposited ("available from the corresponding author on reasonable request"), so this audit cannot recompute second-level SPM/NeuroElf t-maps, CONN PPI estimates, or the bootstrap moderation model (`beta = -0.023, p = 0.055`), nor can it determine whether Figure 3c or Table S1 holds the mislabeled connectivity pair. All findings strictly reflect deterministic mathematical bounds and observed inconsistencies across the published text, tables, and figures.

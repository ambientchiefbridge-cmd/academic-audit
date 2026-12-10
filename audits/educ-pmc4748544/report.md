# Audit Report: Digital Games, Design, and Learning: A Systematic Review and Meta-Analysis

- Work ID: `educ-pmc4748544`
- Track: `education-policy`
- DOI: `10.3102/0034654315582065`
- PMCID: `PMC4748544`
- Journal: Review of educational research

## Target Work & Canonical Source Anchors

- `pmc_pmc4748544` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4748544&retmode=xml` (SHA-256: `d53e8e84545d82e5927a5fcded71e5c46de113c077087ac5f2d11879f5dad89b`)

Clark, Tanner-Smith, and Killingsworth (2016) synthesized K-16 digital game learning interventions published between 2000 and 2012 in *Review of Educational Research*. Across 69 unique study samples (6,868 unique participants) drawn from 70 reports in 68 journal articles, the review separated media comparisons (digital game versus nongame conditions: `n = 209` pretest-adjusted posttest Hedges' `g` effect sizes across `k = 57` study samples, overall `g_bar = 0.33`, 95% CI `[0.19, 0.48]`) from value-added comparisons (enhanced versus standard digital game variants: `n = 40` effect sizes across `k = 20` study samples, overall `g_bar = 0.34`, 95% CI `[0.17, 0.51]`). All meta-regressions used robust variance estimation (RVE) in Stata Version 13.0 with random-effects inverse-variance weights and small-sample `t`-tests.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to the canonical JATS XML (`pmc_pmc4748544`) via `tools/desk.py quote`:

1. **Adjusted visual realism meta-regression (`chk-1`, Results, `.//sec[@id='section28-0034654315582065']`):**
   > "schematic than realistic games ( b = 0.45, p = .03, 95% CI [0.05, 0.84]), but this difference was attenuated to marginal significance ( b = 0.44, p = .09, 95% CI [-0.95, 0.06]) after controlling for anthropomorphism, variety"
2. **Table 3 moderator counts for variety of game actions (`chk-2`, `.//table-wrap[@id='table3-0034654315582065']`):**
   > "points/badges 0.53 [0.27, 0.79] 64 (17) 0.28 More than points/badges 0.25 [0.08, 0.42] 145 (40) 0.27 Variety of game actions Small 0.35 [0.08, 0.61] 67 (19) 0.28 Medium 0.43 [0.25, 0.62] 109 (27) 0.22 Large 0.40 [0.25,"
   > "of game actions Small 0.35 [0.08, 0.61] 67 (19) 0.28 Medium 0.43 [0.25, 0.62] 109 (27) 0.22 Large 0.40 [0.25, 0.55] 176 (46) 0.24"
   > "All learning outcomes 0.33 [0.19, 0.48] 209 (57) 0.28"
3. **Contextualization aggregate meta-regression control (`chk-3`, `.//sec[@id='section28-0034654315582065']`):**
   > "Results from a meta-regression model examining the magnitude of this relationship showed a significant negative relationship ( b = -0.07, p = .01, 95% CI [-0.12, -0.01]), indicating that increased contextualization was correlated"
4. **Table 2 study-location distribution control for value-added comparisons (`chk-4`, `.//table-wrap[@id='table2-0034654315582065']`):**
   > "Location of study (%) North America 51 57 30 20 0-100 Asia 23 57 25 20 0-100 Europe, Middle East 24 57 30 20 0-100 South America 0 57 10 20 0-100 Australia 2 57 5 20 0-100"
5. **Table 3 game-sessions subgroup conservation control (`chk-5`, `.//table-wrap[@id='table3-0034654315582065']`):**
   > "Number of game sessions * Single session 0.08 [-0.24, 0.39] 43 (17) 0.31 Multiple sessions 0.44 [0.29, 0.59] 166 (40) 0.22"

Two additional reporting anomalies observed in the XML prose are noted as secondary context outside the kernel checks: in the adjusted camera-perspective model, `b = 0.25` (`p = .36`) has a sign opposite to its 95% CI midpoint (`[-0.80, 0.30]`, midpoint `-0.25`), and in the quality-filter paragraph, a subset synthesis of six value-added studies (`g_bar = 0.21, 95% CI [0.02, 0.40]`) is described as "nonsignificant" despite excluding zero under the paper's stated CI criterion.

## Deterministic Forensic Verification

- **`chk-1` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`):** Testing `beta = 0.44` against `ci_low = -0.95`, `ci_high = 0.06`, and `reported_p = 0.09` triggers `point_estimate_outside_ci`. The reported slope `0.44` exceeds the upper confidence bound `0.06` by `0.38` units and sits `0.885` units above the interval midpoint (`-0.445`).
- **`chk-2` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`):** Testing the three `Variety of game actions` rows (`[[67], [109], [176]]`) against the stated media-comparison total (`reported_col_totals = [209]`) triggers `col_total_mismatch`: the reported subgroup counts sum to `352` effect sizes (`+143` above `209`), and study counts sum to `19 + 27 + 46 = 92` (`+35` above `57`).
- **`chk-3` (`regression_consistency` -> `REPRODUCED_CLEAN`):** The aggregate contextualization slope `b = -0.07` lies symmetrically inside its 95% CI `[-0.12, -0.01]` (midpoint `-0.065`).
- **`chk-4` (`contingency` -> `REPRODUCED_CLEAN`):** For Table 2 `Digital game vs. digital game conditions` (`N = 20`), the five region percentages (`30%`, `25%`, `30%`, `10%`, `5%`) correspond exactly to integer study counts `[6, 5, 6, 2, 1]` summing to `20`.
- **`chk-5` (`contingency` -> `REPRODUCED_CLEAN`):** Table 3 `Number of game sessions` counts (`43 + 166`) sum exactly to `209` effect sizes (`17 + 40 = 57` studies). All `(g_bar, 95% CI)` pairs printed inside Tables 3, 4, and 5 also satisfy symmetry and containment within rounding tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, an RVE meta-regression confidence interval `b +/- t * SE` is necessarily symmetric around `b`. Because `[-0.95, 0.06]` is centered at `-0.445` with half-width `0.505`, a true point estimate of `b = -0.44` (matching the reversed reference direction `realistic - schematic`) reproduces the printed interval within `0.005` rounding. Under `SE ≈ 0.25` and `t ≈ 1.76`, `p ≈ 0.09` also aligns with the reported `p = .09`. Conversely, preserving `b = +0.44` would require shifting the 95% CI to `[-0.06, 0.95]`. The neighboring camera-perspective adjusted model (`b = 0.25`, 95% CI `[-0.80, 0.30]`, midpoint `-0.25`) shows the exact same transcription pattern where the sign of `b` was inverted without reflecting the CI endpoints.

For `chk-2`, the third row labeled `Large` in Table 3 reports `n = 176 (k = 46)` and `g_bar = 0.40` (95% CI `[0.25, 0.55]`). Those counts equal the exact sum of the preceding two rows: `Small` (`67` effect sizes, `19` studies) plus `Medium` (`109` effect sizes, `27` studies) equals `176` effect sizes (`46` studies), and their effect-size-weighted mean `(67 * 0.35 + 109 * 0.43) / 176 = 0.3995` matches `0.40`. This pattern indicates the `Large` row in Table 3 likely contains a pooled `Small + Medium` summary while omitting the remaining `209 - 176 = 33` effect sizes (`57 - 46 = 11` studies).

## Falsification Checks & Alternative Explanations

1. **Non-symmetric intervals or non-linear link functions (`chk-1`):** RVE meta-regression in Stata estimates linear contrasts on Hedges' `g` with symmetric `t`-based confidence intervals. No Table footnote or Methods passage indicates asymmetric bootstrap bounds or transformed parameters that could place `b = 0.44` outside `[-0.95, 0.06]`.
2. **Overlapping coding or missingness (`chk-2`):** Methods and Results define `Small`, `Medium`, and `Large` as mutually exclusive levels of one moderator (`variety of game actions`). All other mutually exclusive moderators in Table 3 sum to `209` (e.g., `Game type`, `Intrinsic/extrinsic type`, `Story relevance`, `Story depth`) or fewer when values are missing (e.g., `Scaffolding = 173`, `Visual realism = 168`, `Anthropomorphism = 179`, `Camera view = 187`). Neither missing data nor rounding can raise a mutually exclusive partition sum from `<= 209` to `352`.
3. **Table 2 location percentages for media comparisons (`N = 57`):** In Table 2, `Europe, Middle East` is listed as `24%` (`14/57 = 24.56%`, `13/57 = 22.81%`), a 1-percentage-point adjustment consistent with Table 2's footnote on rounding to sum to 100%, and is not flagged as a defect.

## Limitations & Scope of Verdict

This audit is confined to deterministic verification of published prose statistics and summary tables (`Tables 1-5`) in the canonical PMC JATS XML (`pmc_pmc4748544`). Primary study coding sheets, effect-size extraction spreadsheets, Stata `.do` scripts, and online supplementary data files referenced in the article were not archived in this bundle and were not re-executed; high-resolution raster inspection of Figures 1-3 (including reconciliation of the Figure 1 flow-chart duplicate count) was also outside this bundle's scope. Both confirmed findings represent mathematical or tabular reporting inconsistencies (`REGRESSION_CI_STAT_IMPOSSIBILITY` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`) identifiable from the published article alone, without inferring intent or altering the overall meta-analytic direction of the main effect sizes.

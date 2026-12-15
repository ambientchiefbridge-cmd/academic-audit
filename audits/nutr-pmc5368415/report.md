# Audit Report: Socioeconomic status and the 25 x 25 risk factors as determinants of premature mortality: a multicohort study and meta-analysis of 1.7 million men and women

- Work ID: `nutr-pmc5368415`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)32380-7`
- PMCID: `PMC5368415`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Lifepath multicohort study and individual-participant meta-analysis by Stringhini and colleagues (The Lancet, 2017; DOI `10.1016/s0140-6736(16)32380-7`), comparing occupational socioeconomic status with six WHO 25 x 25 risk factors across 48 prospective cohort studies from seven high-income countries. The sole canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5368415`), verified by SHA-256 digest.

The JATS XML contains zero embedded tables and six figure entries, plus one supplementary appendix reference (`mmc1.pdf`) that was not bundled. All audited quantities are printed directly in the Summary (`ceab10`) and Results (`cesec70`) sections of the main XML text. No values were read from figure images. The Discussion includes a post-publication erratum note dated February 27, 2017.

## Audited Claims & Verbatim Quotes

Six quantitative claims were anchored to exact verbatim passages in `PMC5368415_fullText.xml`:

1. Cohort exclusions: `cesec70` states that after excluding `27 392 (1·5%) of 1 778 871 participants` with missing covariate or mortality data, `1 751 479` participants remained in the analytic sample.
2. Mortality and person-year totals: `cesec70` reports `161 524` male deaths across `12 025 208` person-years and `148 753` female deaths across `14 580 862` person-years, matching the Summary (`ceab10`) totals of `310 277` deaths and `26·6 million` person-years.
3. Minimally adjusted low-SES hazard ratio in men: `HR 1·42, 95% CI 1·38–1·45` (`cesec70` and `ceab10`).
4. Minimally adjusted low-SES hazard ratio in women: `1·34, 1·28–1·39` (`ceab10`).
5. Mutually adjusted low-SES hazard ratio across sexes: `HR 1·26, 1·21–1·32` (`ceab10`).
6. Minimally adjusted current-smoking hazard ratio in men: `2·17 (2·06–2·29)` (`ceab10`).

## Deterministic Forensic Verification

Six deterministic checks were executed against the canonical JATS XML:

1. `chk-cohort-exclusion-share` (`contingency`): Verifies `27,392 + 1,751,479 = 1,778,871` total enrolled participants and confirms `27,392 / 1,778,871 = 1.5399%`, rounding to `1.5%` at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-deaths-by-sex-conservation` (`supplement_conservation`): Verifies that male deaths (`161,524`) and female deaths (`148,753`) sum exactly to `310,277`. Verdict: REPRODUCED_CLEAN.
3. `chk-hr-ses-low-men` (`table_ratio_and_subgroup`): Recomputes the log-scale midpoint of `[1.38, 1.45]` as `1.4146` (`[1.4095, 1.4196]` under bound rounding), overlapping `[1.415, 1.425]` for printed `1.42`. Verdict: REPRODUCED_CLEAN.
4. `chk-hr-ses-low-women` (`table_ratio_and_subgroup`): Recomputes the geometric midpoint of `[1.28, 1.39]` as `1.3339` (`[1.3289, 1.3389]` under bound rounding), overlapping `[1.335, 1.345]` for `1.34`. Verdict: REPRODUCED_CLEAN.
5. `chk-hr-ses-mutually-adjusted` (`table_ratio_and_subgroup`): Recomputes the geometric midpoint of `[1.21, 1.32]` as `1.2638`, matching `1.26`. Verdict: REPRODUCED_CLEAN.
6. `chk-hr-smoking-men` (`table_ratio_and_subgroup`): Recomputes the geometric midpoint of `[2.06, 2.29]` as `2.1719`, matching `2.17`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified ratios and counts are sensitive only to standard half-unit-in-last-place rounding. For `1.42 (1.38–1.45)` and `1.34 (1.28–1.39)`, the unrounded geometric midpoints (`1.4146` and `1.3339`) sit within `0.006` of the printed point estimates and overlap the printed two-decimal intervals once `[lo - 0.005, hi + 0.005]` bound rounding is propagated. All remaining reported HRs in Results (intermediate SES `1.21 [1.18–1.24]` and `1.17 [1.12–1.22]`, trend per SES unit `1.19 [1.17–1.20]` and `1.15 [1.13–1.18]`, obesity `1.04 [0.98–1.11]`, 10-year obesity sensitivity `1.12 [1.05–1.21]` and `1.24 [1.18–1.31]`, and no-risk-factor subset `1.26 [1.12–1.42]`) were also checked in screening and satisfy log-CI symmetry.

## Falsification Checks & Alternative Explanations

Before finalizing the `table_ratio_and_subgroup` checks, we verified that The Lancet middle-dot decimal notation (`1·42`) and space thousands separators (`1 778 871`, `27 392`) were parsed exactly as intended rather than truncated. We confirmed that the Methods specify Hartung-Knapp random-effects meta-analysis of flexible parametric survival models on the log-cumulative-hazard scale, which yields symmetric confidence intervals on the log-HR scale. Subgroup death shares printed with cohort-specific denominators not stated in prose (such as `43 765 (15.2% of total)` low-SES male deaths) were not tested because their group-specific denominators are not printed in the main XML.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict is restricted to the six verified main-text conservation and log-ratio checks in `PMC5368415_fullText.xml`. Cohort-level estimates inside the external supplementary appendix (`mmc1.pdf`), population attributable fraction bootstrap intervals, years-of-life-lost numerical integrations, and figure-only hazard ratios (`Figures 1–6`) were not evaluated.

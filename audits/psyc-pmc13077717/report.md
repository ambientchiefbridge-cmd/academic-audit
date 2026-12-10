# Audit Report: psyc-pmc13077717

## Target Work & Canonical Source Anchors

This audit examines Janna W. Wennberg and John T. Serences, "Similarity-driven compression during encoding supports biased but more precise working memory," Journal of Vision 2026;26(4):8 (`DOI: 10.1167/jov.26.4.8`, `PMCID: PMC13077717`, `PMID: 41954324`, `OpenAlex: W7152364658`, received `2025-08-15`, accepted `2026-02-08`, published `2026-04-09`, editorial turnaround `177 days`).

One canonical NCBI PMC JATS XML file is pinned by SHA-256 in `source_snapshot.json`:

- Target article (`pmc_pmc13077717`, `PMC13077717`): SHA-256 `4ffd6d8d5e8cfe7b88783cc01ce57fb55321e398110d86d0d2076cfa48efff2c`.

All JATS `<contrib>` elements carry `contrib-type="author"` (`Janna W. Wennberg` and `John T. Serences`, both at University of California San Diego, ROR `0168r3w48`, verified via OpenAlex ORCIDs `0000-0002-3750-7812` and `0000-0002-8551-5147`), with zero editor entries in JATS front matter (`editors: []`). Funding (`NIH R01-EY025872`) and commercial disclosures (`Commercial relationships: none`) match OpenAlex metadata (`National Institutes of Health`, `National Eye Institute`, zero undisclosed corporate funders).

In `priority_profile.json` (priority score `13.5`), `psyc-pmc13077717` carries an institutional-author cluster tag (`cluster:author(3)`) linking to prior catalog entries `ml-pmc6857532`, `ml-pmc9447932`, and `psyc-pmc13457412`, with zero `confirmed_links` and zero `clean_links`. Supplementary inspection also examined the authors' public Open Science Framework repository (`https://osf.io/mv5jt/`), downloading R Quarto scripts (`03_exp1_analysis.qmd`, `03_exp3_analysis.qmd`), dataset documentation, supplementary PDF, August 2025 manuscript PDF, and trial-level CSVs (`exp1_final_data.csv`, `exp2_final_data.csv`, `exp3_final_data.csv`) into local cache without committing third-party files (`node_license = null`).

## Audited Claims & Verbatim Quotes

Five statistical reporting claims across Experiments 1, 2, and 3 were anchored verbatim to `PMC13077717_fullText.xml`:

- Check 1 (`c1_exp3_bias_cue_onset_nhst`, `/pmc-articleset/article/body/sec[4]/sec[2]/sec[2]/p`): Experiment 3 bias analysis states: "There were no significant effects of retro-cue condition [ F (1, 117) = 1.16, p = 0.28] or cue onset time [ F (1, 117) = 1.77, p = 0.17], nor was there a significant interaction [ F (1, 117) = 0.02, p = 0.88]."
- Check 2 (`c2_exp1_precision_anova_clean`, `/pmc-articleset/article/body/sec[2]/sec[2]/sec[1]/p`): Experiment 1 mnemonic precision reports: "main effect of retro-cue condition ( F (2, 78) = 30.07, p = 2.09 × 10 −10 )".
- Check 3 (`c3_exp2_precision_additive_clean`, `/pmc-articleset/article/body/sec[3]/sec[2]/sec[2]/sec[1]/p[2]`): Experiment 2 additive precision model reports: "robust main effect of probe similarity [ F (1, 118) = 33.99, p = 4.92 × 10 −8 ]".
- Check 4 (`c4_exp1_bias_one_tailed_clean`, `/pmc-articleset/article/body/sec[2]/sec[2]/sec[2]/p`): Experiment 1 attractive bias vs 0.5 reports: "Cue Similar & Dissimilar: t (72.4) = 3.74, p = 0.0002".
- Check 5 (`c5_exp3_bias_condition_clean`, `/pmc-articleset/article/body/sec[4]/sec[2]/sec[2]/p`): Experiment 3 bias retro-cue factor reports: "effects of retro-cue condition [ F (1, 117) = 1.16, p = 0.28]".

## Deterministic Forensic Verification

Running `tools/verify_audit.py` (`tools/forensics/stat_consistency.py`, `verify_nhst`) against `PMC13077717_fullText.xml` confirms one non-rounding NHST discrepancy paired with four clean controls:

- Check 1 (`c1_exp3_bias_cue_onset_nhst`): For `F(1, 117) = 1.77`, exact two-sided analytical recomputation gives `p = 0.185969` (rounding to `0.19`) compared to printed `p = 0.17`. Absolute discrepancy is `0.015969` (`> 0.01` two-decimal tolerance), `decision_flip = false` (both non-significant at `alpha = 0.05`), yielding verdict `MINOR_NHST_DRIFT`.
- Check 2 (`c2_exp1_precision_anova_clean`): `F(2, 78) = 30.07` gives `p = 2.0856e-10`, matching `2.09e-10` (`REPRODUCED_CLEAN`).
- Check 3 (`c3_exp2_precision_additive_clean`): `F(1, 118) = 33.99` gives `p = 4.9259e-8`, matching `4.92e-8` (`REPRODUCED_CLEAN`).
- Check 4 (`c4_exp1_bias_one_tailed_clean`): Under the documented one-tailed directional comparison above `0.50` (`tails = 1`), `t(72.4) = 3.74` gives `p = 0.0001826`, rounding to `0.0002` (`REPRODUCED_CLEAN`).
- Check 5 (`c5_exp3_bias_condition_clean`): `F(1, 117) = 1.16` gives `p = 0.28368`, rounding to `0.28` (`REPRODUCED_CLEAN`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To isolate the origin of `F(1, 117) = 1.77, p = 0.17` and test all `24` NHST tests across Experiments 1 to 3, we re-executed the linear mixed-effects models and `emmeans` contrasts from the OSF scripts (`03_exp1_analysis.qmd`, `03_exp3_analysis.qmd`) directly against the three raw OSF trial-level CSVs (`exp1_final_data.csv`, `12,000` rows, `40` participants, SHA-256 `2bc9c9e1ef3f399dbaf857e7a6fc74f176315488acd2f40bf76cb7d2418ce92e`; `exp2_final_data.csv`, `12,480` rows, `40` participants, SHA-256 `40b1ca0a66e2627f917404e37ae13a52f7d87fd3efe2f3ec410c8440d6c5fe6a`; `exp3_final_data.csv`, `12,480` rows, `40` participants, SHA-256 `33fc2976fcd38561169cd41a2aee7bc57280931ebe241ac2ec2d627e1001ccb3`):

- Re-executing Experiment 3 bias (`mod2 <- lmer(bias_toward_dist ~ cond_final * pre_retrocue_delay + (1 | id))`) yields `F(1, 117) = 1.15877 -> 1.16` (`p = 0.2839 -> 0.28`) for retro-cue condition, `F(1, 117) = 0.02183 -> 0.02` (`p = 0.8828 -> 0.88`) for the interaction, and `F(1, 117) = 1.768225 -> 1.77` with exact `p = 0.186189` (`0.19`) for cue onset time. In the next sentence, the early-cue pairwise contrast recomputes as `t(117) = 0.65670 -> 0.66, p = 0.51266 -> 0.51`, whereas the article prints `p = 0.52` (a smaller `0.0073` discrepancy below the two-decimal NHST drift cutoff). The August 2025 OSF preprint (`manuscript_Aug2025.pdf`) prints identical values (`p = 0.17` and `p = 0.52`).
- Across the entire rounding interval `1.765 <= F < 1.775` at `df = (1, 117)`, exact `p` spans `[0.18535, 0.18659]`; even in the `df2 -> infinity` chi-squared limit, `F = 1.77` gives `p = 0.18338 > 0.175`. Obtaining `p = 0.17` at `df = (1, 117)` requires `F` near `1.91`. The preceding subsection (Experiment 2 bias) reports `F(1, 39) = 1.91, p = 0.17` (`0.17466`).
- OSF re-execution also explains an unusual Experiment 2 result where the full interaction model printed `F(1, 117) = 2.28, p = 0.133` for probe similarity before jumping to `F(1, 118) = 33.99, p = 4.92e-8` in an additive model: coding `retrocue_set_size` numerically (`2, 4`) rather than as a factor causes a Type III test to evaluate the probe-similarity slope at unmeasured set size `0` (`F(1, 117) = 2.2779, p = 0.1339`), whereas centered or additive coding gives `F = 33.74` to `33.99`. All printed `(F, df1, df2, p)` numbers in Experiment 2 match the model outputs cleanly.

## Falsification Checks & Alternative Explanations

Mandatory falsification excluded six additional NHST precheck candidates so they were not misattributed as errors:

1. Tukey HSD multiplicity in `emmeans`: `t(78) = -0.12, p = 0.99` (Experiment 1) and `t(78) = -2.86, p = 0.015` (Experiment 2) triggered two-sided unadjusted precheck alerts (`0.9048` and `0.0054`), yet re-execution confirms `pairs(emmeans(..., "cond_final"))` computes exact three-group Tukey adjustments (`p = 0.99265 -> 0.99` and `p = 0.01481 -> 0.015`).
2. Rounding propagation of F-statistics: `F(1, 39) = 0.05, p = 0.83` (unrounded `0.04645`, `p = 0.8305`), `F(2, 195) = 0.41, p = 0.67` (unrounded `0.40696`, `p = 0.6662`), and `F(1, 117) = 0.02, p = 0.88` (unrounded `0.02183`, `p = 0.8828`) all resolve cleanly when evaluated before rounding `F` to two decimals.
3. One-tailed directional hypothesis tests: Experiment 1 (`t(72.4) = 4.00, p = 0.0001` and `3.74, p = 0.0002`) and Experiment 2 (`t(76.7) = 3.65, p = 0.0002`) bias tests match `test(null = 0.5, side = ">")` in `03_exp1_analysis.qmd` (`p = 7.50e-5`, `0.000181`, and `0.000237`), directly verifying attractive bias (`> 0.50`).
4. Experiment 2/3 trial counts and software-bug disclosure: OSF CSVs contain `312` trials per participant across 40 participants (`12,480` rows, `52` trials per cell across 6 factorial cells vs `300` trials / `100` per condition in Experiment 1), matching the text description of roughly half as many trials per condition.

## Limitations & Scope of Verdict

This audit confirms one non-flipping NHST discrepancy (`F(1, 117) = 1.77, p = 0.17` vs `0.18597` analytical and `0.18619` in `exp3_final_data.csv`) under `MINOR_NHST_DRIFT`, paired with four clean reproducing controls (`REPRODUCED_CLEAN`) and full resolution of six precheck multiplicity and rounding candidates. Because the OSF node (`mv5jt`) specifies no open redistribution license (`node_license = null`), raw OSF CSVs are not copied into this public `CC0-1.0` bundle, and all qualitative conclusions of the study (all `alpha = 0.05` decisions across precision and attractive bias) remain unchanged.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.

# Audit Report: Effect of statin therapy on muscle symptoms: an individual participant data meta-analysis of large-scale, randomised, double-blind trials

- Work ID: `clin-pmc7613583`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)01545-8`
- PMCID: `PMC7613583`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Cholesterol Treatment Trialists' (CTT) Collaboration individual participant data meta-analysis on statin therapy and muscle symptoms published in *The Lancet* (2022; corrected online Oct 6, 2022). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7613583`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov record is linked to this meta-analysis.

The study pools individual participant data from 19 double-blind trials of statin versus placebo (`123 940` patients) and four double-blind trials of more intensive versus less intensive statin regimens (`30 724` patients, total `154 664`). Table 1 lists trial-level characteristics and subtotals, and Table 2 summarizes direct, indirect, and combined rate ratios for any muscle pain or weakness by follow-up period. No values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Five claims across the Abstract, Table 1, and Table 2 were extracted and verified using `desk.py quote`:

1. Table 1 (`tbl1`) subtotal of baseline age across the four more-intensive versus less-intensive trials (`N=30 724`): `"Subtotal of the four more intensive versus less intensive trials NA 30 724 NA 4·9 2·5 (0·6) 62 (9)"`.
2. Table 1 (`tbl1`) subtotal of baseline BMI across the same four trials: `"28·4 (5·1) 72·2 (15·6) Total of all trials NA 154 664"`.
3. Table 2 (`tbl2`) combined direct and indirect high-intensity statin versus placebo rate ratio in year 0-1: `"Overall (direct and indirect) assessments, 0-1 year High-intensity statin vs placebo NA NA 1·11 (1·05-1·17)"`.
4. Table 2 (`tbl2`) combined direct and indirect high-intensity statin versus placebo rate ratio across all years: `"Overall (direct and indirect) assessments, all years High-intensity statin vs placebo NA NA 1·08 (1·04-1·13)"`.
5. Abstract overall statin versus placebo rate ratio: `"16 446 (26·6%) allocated placebo reported muscle pain or weakness (rate ratio [RR] 1·03; 95% CI 1·01-1·06)"`.

## Deterministic Forensic Verification

1. `chk-t1-more-vs-less-age` (`table_ratio_and_subgroup`): Across PROVE-IT (`4162`, mean `58`, SD `11`), A to Z (`4497`, `60`, `11`), TNT (`10 001`, `61`, `9`), and SEARCH (`12 064`, `64`, `9`), trial sample sizes sum to `30 724`, the derived weighted mean age is `61.625` (rounds to `62`), and the feasible ANOVA pooled SD range (`9.24` to `10.43`) overlaps `[8.5, 9.5]` for the printed `9`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-more-vs-less-bmi` (`table_ratio_and_subgroup`): For baseline BMI across the same four trials (`29.5 [5.7]`, `27.6 [4.8]`, `28.8 [6.1]`, `28.1 [4.1]`), the derived weighted mean is `28.444` (rounds to `28.4`) and the feasible ANOVA pooled SD range (`5.125` to `5.234`) lies within tolerance of the printed `5.1`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-meta-high-intensity-0-1y` (`clinical_psych_algebra`): Fixed-effect inverse-variance pooling of direct RR `1.11 (1.03-1.20)` and indirect RR `1.10 (1.01-1.20)` on the log scale gives RR `1.106` (`95% CI 1.044-1.171`), matching the printed `1.11 (1.05-1.17)`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-meta-high-intensity-all-years` (`clinical_psych_algebra`): Fixed-effect inverse-variance pooling of direct RR `1.09 (1.03-1.16)` and indirect RR `1.07 (1.01-1.14)` gives RR `1.080` (`95% CI 1.035-1.127`), matching the printed `1.08 (1.04-1.13)`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-overall-statin-vs-placebo` (`table_ratio_and_subgroup`): The derived geometric midpoint of `1.01` and `1.06` is `1.0347`, whose bound-rounding interval overlaps `1.025` to `1.035` for the printed `1.03`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We additionally verified all additive count columns in Table 1 across the 19 placebo-controlled trials: participant counts sum exactly to `123 940`, women sum to `34 533` (`27.86% -> 28%`), White participants across the 12 trials reporting ethnicity (`N=73 832`) sum to `60 152` (`81.47% -> 81%`), participants with previous vascular disease sum to `59 610` (`48.10% -> 48%`), and participants with diabetes sum to `22 925` (`18.50% -> 18%`). In Table 2, inverse-variance pooling of the after-1-year direct (`1.06 [0.97-1.16]`) and indirect (`1.04 [0.95-1.13]`) estimates gives `1.050 (0.986-1.117)`, matching the printed `1.05 (0.99-1.12)`.

## Falsification Checks & Alternative Explanations

We checked all 12 non-missing rate ratios in Table 2 with the log-midpoint symmetry check; all 12 pass without anomaly. For the absolute excess of `0.08 (0.01-0.18)` per 1000 person-years for myopathy in the Results text, that figure is an absolute rate difference rather than a multiplicative ratio, so log-scale symmetry does not apply.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers Table 1 trial count and continuous subgroup conservation, Table 2 inverse-variance pooling of direct and indirect estimates, and the primary rate ratio midpoint check. Individual participant event logs, trial-level forest plots in Figures 1-4, and online supplementary tables were not independently re-estimated from raw trial records.

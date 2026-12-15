# Audit Report: Mitochondrial DNA copy number and incident atrial fibrillation.

- Work ID: `nutr-pmc7493408`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-020-01715-6`
- PMCID: `PMC7493408`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The article reports a prospective cohort analysis of 19,709 participants from three US studies: the Atherosclerosis Risk in Communities study (ARIC, N = 10,149), the Multi-Ethnic Study of Atherosclerosis (MESA, N = 5,781), and the Cardiovascular Health Study (CHS, N = 3,779). The exposure is peripheral blood mitochondrial DNA copy number (mtDNA-CN), and the outcome is incident atrial fibrillation (AF), with 4,021 events reported across the three cohorts (1,761 in ARIC, 790 in MESA, 1,470 in CHS). The article contains three printed tables and three figures.

The canonical source is the PMC JATS XML record for PMC7493408, retrieved from the NCBI efetch endpoint and recorded in the source snapshot:

- `pmc_pmc7493408` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7493408&retmode=xml` (SHA-256: `e873f2380129a995387d0855516bdcdff517a2e08f1d1c99a25b5237855461bb`)

The article lists six supplementary tables (S1 to S6) as additional files. The supplement was not part of the cached canonical source, so no supplementary value is used in this audit. Figure values were not read from the figure images.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three printed values were selected for recomputation. Each quote below was extracted from the canonical JATS XML with `desk.py quote`.

1. The fully adjusted (Model 4) meta-analytic hazard ratio for the first versus fifth quintile, as stated in the Results text: "mitochondria DNA-CN had a 13% increased risk of incident AF compared to those in the 5th quintile (overall hazard ratio 1.13 [1.01, 1.27])".
2. The fully adjusted meta-analytic hazard ratio for the 10th versus 90th percentile of mtDNA-CN, as stated in the Results text: "mtDNA-CN had a 13% increased risk of incident AF compared to those at the 90th percentile (overall hazard ratio 1.13 [1.04, 1.24])".
3. The smoking distribution in Table 1, which lists count and column percentage for each cohort: "Smoking Never 4020 (39.6) 2925 (50.6) 1766 (46.7) Former 3814 (37.6) 2117 (36.6) 1535 (40.6) Current 2315 (22.8) 739 (12.8) 478 (12.6)".

The Methods text supplies the model description used for all hazard ratios: "We used a Cox proportional hazards model to estimate hazard ratios (HR) and 95% confidence intervals (CI) for the association".

## Deterministic Forensic Verification

Three substantive checks were sealed in `proof.json`.

- `chk-1` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`): printed HR 1.13 with 95% CI 1.04 to 1.24, two decimals. The printed values are used as given. The derived log-scale midpoint is exp((ln 1.04 + ln 1.24) / 2) = 1.1356 (derived). Its difference from the printed 1.13 is 0.0056, which is under the kernel tolerance of 2 x half-unit (0.01 at two decimals). Verdict: REPRODUCED_CLEAN.
- `chk-2` (`clinical_psych_algebra`, mode `meta_analysis_recalculation`, fixed effect): the three cohort rows for Model 4, first quintile (ARIC 1.17 (0.99, 1.38); MESA 1.14 (0.90, 1.45); CHS 1.08 (0.89, 1.32)) were converted to the log scale. Each standard error was derived from the printed CI as (ln upper minus ln lower) / 3.92. Inverse-variance fixed-effect pooling gives HR 1.1336 (95% CI 1.0134 to 1.2680) (derived), which rounds to the printed 1.13 (1.01, 1.27). Cochran Q is 0.373 on 2 df and I-squared is 0.0%, so the random-effects estimate coincides with the fixed-effect estimate. Verdict: REPRODUCED_CLEAN.
- `chk-3` (`contingency`): the 3 x 3 smoking-by-cohort count table has column totals of 10,149, 5,781 and 3,779. These equal the printed N row exactly. All nine printed column percentages reproduce at one decimal when computed as count divided by column total. Verdict: REPRODUCED_CLEAN.

Derived consistency results that were not sealed as checks:

- All 33 printed Table 1 percentages reproduce from their counts at one decimal.
- The pooled text figures reproduce: 8,575 men out of 19,709 is 43.51% (text: 43.5%), and 13,681 White participants out of 19,709 is 69.41% (text: 69.4%).
- The event counts reproduce: 1,761 + 790 + 1,470 = 4,021, matching the text. In Table 3, each meta-analysis quintile row's event count and N equal the sum of the three cohort rows.
- The Table 2 rows with the same values are "Reference (1)" rows for categorical reference levels, not cloned estimates. No Table 3 row duplicates another.

Printed-value sweep: I computed the log-scale midpoint of all 129 printed hazard-ratio cells in Tables 2 and 3 (49 in Table 2, excluding NA cells; 80 in Table 3). Under the 2 x half-unit tolerance, 128 cells agree. The single exception is the meta-analysis cell for the third quintile, Model 2, which is discussed under Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism in the diagram is the fixed-effect inverse-variance combination of the three cohort rows. Under this pooling, the derived cohort weights are ARIC 45.6%, MESA 22.1% and CHS 32.3% (derived from the printed CIs). The ARIC row carries the largest weight, and the pooled estimate is close to the ARIC row's own point estimate of 1.17.

To test rounding sensitivity, I ran a Monte Carlo simulation with 200,000 draws. In each draw, every printed cohort value (the ratio and both bounds for three cohorts, nine values in total) was perturbed by an independent uniform amount within plus or minus 0.005, which is the half-unit at two decimals. Across draws, the pooled HR's 2.5th to 97.5th percentile range is 1.1301 to 1.1370. The pooled lower bound's range is 1.0099 to 1.0169, and the upper bound's range is 1.2639 to 1.2721. Of the draws, 66.1% reproduce the printed triple 1.13 (1.01, 1.27) at two decimals. The printed triple therefore falls inside the rounding-consistent region, but not in every rounding draw.

Under the kernel tolerance rule, a printed row flags only when the derived and printed values differ by more than 0.01 on the ratio scale. Applying this rule to the 20 meta-analysis cells (four quintiles and the 10th-to-90th row, each across four models), 14 cells reproduce exactly at two decimals and 5 further cells differ by less than 0.01 on at least one value. One cell, the third-quintile Model 2 row, differs by 0.094 on its upper bound and therefore flags. That cell is treated as a discrepancy (see below), not as a finding.

No counterfactual value is asserted here. The checked values reproduce, so no alternative value is needed to explain them.

## Falsification Checks & Alternative Explanations

Several alternative explanations were considered for the three reproduced values.

First, the meta-analysis pooling method is not stated in the quoted Methods text. Fixed-effect and random-effects pooling were both computed. Because the heterogeneity estimate is zero and I-squared is 0.0%, both give the same result, so the reproduction does not depend on that choice for this row. A different weighting scheme, such as weights based on event counts or sample sizes, was not tested.

Second, the Table 1 percentages could in principle use a different denominator, such as a non-missing subset. The smoking column totals equal the printed N row exactly in all three cohorts, so no exclusion from the denominator is needed to explain the printed percentages.

Third, the 10th-to-90th percentile midpoint derived in chk-1 is 1.1356, which would round to 1.14 rather than the printed 1.13. The difference is within the kernel tolerance, and the fixed-effect recomputation of that row (1.1333, 95% CI 1.0400 to 1.2351) rounds to the printed 1.13 (1.04, 1.24). The printed value is therefore consistent with the cohort rows.

Fourth, the Results text's phrase "13% increased risk (95% CI 1 to 27%)" is consistent with the printed interval 1.01 to 1.27 for the Model 4 first-quintile row.

Discrepancy not counted. In Table 3, the meta-analysis row for the third quintile, Model 2, is printed as 1.01 (0.92, 1.21). The point estimate and lower bound agree with the cohort rows: the derived fixed-effect values are 1.0100 (0.9139, 1.1162). The printed upper bound of 1.21 is therefore 0.094 away from the derived value, and the log-scale midpoint implied by the printed triple is 1.0551 rather than 1.01. This is a single-cell transcription discrepancy, the likeliest reading being an upper bound near 1.11 or 1.12. Under the single-cell rule it is not counted as a finding, and the cell is listed here so that it can be checked against the published table.

Other discrepancies not counted: the derived values in the meta rows differ from the printed two-decimal values by less than 0.01 in five cells (second quintile Model 1, second quintile Model 2, third quintile Model 3, fourth quintile Model 3, and 10th-to-90th Model 3), which is within the kernel tolerance.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the three checks sealed above, at the printed two-decimal precision. It is a statement about arithmetic consistency between printed values, not about whether the cohort analysis, exposure measurement, or outcome ascertainment is valid.

The following were not recomputed. The person-years and incidence-rate columns are not printed, so the rates cannot be reproduced. The p-trend values and the spline non-linearity p-values depend on test details that are not printed. The supplementary tables S1 to S6 were not available in the cached canonical source. The multiple-imputation and inverse-probability-weighting analyses are described only in the text and were not reproduced. Reference-level citation checks did not run because the reference lookup returned HTTP 429 at precheck, and no references were checked.

Figure values were not read from the figure images. The meta-analysis pooling method is inferred from the printed values, since the quoted Methods text does not state it.

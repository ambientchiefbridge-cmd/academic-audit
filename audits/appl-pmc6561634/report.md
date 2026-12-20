# Audit Report: The child survival impact of the Ghana Essential Health Interventions Program

- Work ID: `appl-pmc6561634`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0218025`
- PMCID: `PMC6561634`
- Journal: PloS one (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6561634` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6561634&retmode=xml` (SHA-256: `6d74e295ecbf623980575b9dc9bfae37fe2358718a45a05fd1b1ddde6120a418`)

The paper reports a quasi-experimental plausibility evaluation of the Ghana Essential Health Interventions Program (GEHIP) in four treatment districts and seven comparison districts of Ghana's Upper East Region. Two household survey waves (baseline 2010, endline 2015) supply birth histories for children under five. The mortality analysis is a Cox-type hazard model with a difference-in-differences (DiD) term. The printed sample is 14,454 children, 445 deaths and 66 clusters (Table 2, summary statistics). The audit used the JATS full text in the local cache and the printed tables as the canonical source. No figure images were read; all values below are printed in the tables, derived from printed values, or taken from the JATS text.

## Audited Claims & Verbatim Quotes

Claim 1 (neonatal DiD). The text states: "indicates that the GEHIP package of interventions reduced neonatal mortality by almost one half (DiD HR = 0.52, 95% CI = 0.28,0.98; p = 0.045) relative to the comparison area (see Final Model in column 3 of Table 2 )." The same values appear in Table 2 (final model, column 3) and in Table 3 (neonates, adjusted).

Claim 2 (post-infant DiD). The text states: "Declines were unrelated to the trial (DiD HR = 1.02; CI = 0.55,1.90; p = 0.940)." Table 3 prints the same values.

Claim 3 (parity block of Table 1). Table 1 prints "Nulliparous 653 (17.6%) 596 (16.1%) 767 (22.5%) 745 (20.5%) Primipara 645 (17.4%) 604 (16.3%)" for the baseline control and intervention arms, with a printed n of 3,705 per arm.

Claim 4 (methods). "Multiple imputation by chained equations was employed to account for missing values." The DiD method is described as: "In our mortality analysis, the DiD is a ratio of ratios comparing the ratio measuring mortality change in the treatment area over time with the corresponding ratio measuring mortality change in the comparison area over the same time period."

## Deterministic Forensic Verification

Rows run: 2 kernel checks, both sealed (chk-1 and chk-2). Rows computed but not sealed as checks: the Table 1 count blocks (24 blocks), the Table 2 and Table 3 p-value rows, and the Table 3 linear-combination rows. Each is described below and is not counted.

Check chk-1 (table_ratio_and_subgroup, log_ratio_ci_midpoint): ratio 0.52, CI 0.28 to 0.98, reported p 0.045. The CI midpoint on the log scale is sqrt(0.28 x 0.98) = 0.5238, which rounds to 0.52. The Wald p implied by the CI is 0.0407 at the printed values. Across the half-unit rounding bounds of the three printed numbers, the implied p ranges from 0.034 to 0.048, which contains the printed 0.045. The significance decision (p < 0.05) is the same across that range.

Check chk-2 (table_ratio_and_subgroup, log_ratio_ci_midpoint): ratio 1.02, CI 0.55 to 1.90, reported p 0.940. The CI midpoint is 1.0223, which rounds to 1.02. The implied p is 0.9501 at the printed values, and the rounding-bound range is 0.937 to 0.963, which contains the printed 0.940.

Table 1 count and percentage blocks (computed, not sealed). For all 24 blocks checked, every printed percentage reproduces at one decimal place when the category sum of that block is the denominator. For example, the parity block gives 653/3,705 = 17.6% in the baseline control arm (3,705 is the printed n), and gender baseline control gives 1,854/3,666 = 50.6%. These blocks are counted in the discrepancy list below, not as checks.

Derived cross-table consistency (computed, not sealed as separate checks). Table 3 neonatal treatment HR equals Period HR 1.22 times DiD 0.52 from Table 2 final model, giving 0.626 to 0.643 across rounding bounds, which contains the printed 0.64. Table 3 neonatal DiD equals 0.64 divided by 1.22, giving 0.525 (bounds 0.518 to 0.531), which contains the printed 0.52. Table 3 post-infant comparison HR equals 1.22 times 0.37, giving 0.451 (bounds 0.443 to 0.459), which contains the printed 0.45. Table 3 post-infant DiD equals 0.52 times 1.96, giving 1.019 (bounds 1.007 to 1.032), which contains the printed 1.02. Table 3 post-infant treatment HR equals 1.22 x 0.37 x 0.52 x 1.96 = 0.460, which contains the printed 0.46. Table 3 post-neonatal DiD equals 0.63 divided by 0.88, giving 0.716 (bounds 0.706 to 0.726), which contains the printed 0.72.

Discrepancies seen but not counted. These are recorded here as required by the runbook.

(a) Table 3 p-values recomputed from the printed CIs (log-scale Wald) differ from printed p by at most 0.004 for the neonatal treatment (0.077 vs 0.075), neonatal comparison (0.325 vs 0.327), post-neonatal DiD (0.479 vs 0.480), post-neonatal treatment (0.243 vs 0.247), post-neonatal comparison (0.607 vs 0.611), and post-infant comparison (0.0005 vs 0.001). The test used in the paper is not named, and none of these changes a significance decision, so none is counted.

(b) Table 1 count gaps to printed n. Category sums fall short of the printed sample size in these baseline and endline blocks: gender control 3,666 vs 3,705 (gap 39); gender intervention 3,661 vs 3,705 (gap 44); maternal age control 3,626 vs 3,705 (gap 79); maternal age intervention 3,647 vs 3,705 (gap 58); marital status control 3,634 vs 3,705 (gap 71); marital status intervention 3,676 vs 3,705 (gap 29); education control 3,703 (gap 2); education intervention 3,704 (gap 1); wealth control 3,701 (gap 4); endline gender control 3,398 vs 3,409 (gap 11); endline gender intervention 3,632 vs 3,635 (gap 3). In every one of these blocks the printed percentages reproduce when the category sum is the denominator. The paper says missing values were handled by multiple imputation, but it does not state how Table 1 treats them. Because the printed percentages match the category sums, these gaps pass under that alternative denominator and are not counted. No declared-missing count is printed, so no conservation check was built on them. Table 1 blocks checked in total: 24 (all 10 baseline categorical variables in both arms, plus endline gender and birth type in both arms). Blocks with no gap: baseline birth type, gestation, birth spacing, parity and literacy (both arms), baseline wealth (intervention arm), and endline birth type (both arms).

(c) Text typo. The results text reads "HR = 1.22, 96% CI = 0.82.1.81", which conflicts with the 95% CI used everywhere else. The printed bounds match Table 3.

(d) Wording. The text says female sex has "one quarter lower mortality" at HR 0.78. The printed HR corresponds to about 22 percent lower hazard. This is a description, not a number in a table, so it is noted only.

Rows near a threshold: the neonatal DiD p of 0.045 (near 0.05; its rounding range reaches 0.048) and the neonatal treatment p of 0.075 (near 0.10).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The neonatal DiD of 0.52 is the ratio of the treatment-area neonatal hazard ratio (0.64) to the comparison-area neonatal hazard ratio (1.22). The diagram shows this derivation. The treatment-area value, the comparison-area value and the DiD are printed in the paper; the 0.525 ratio and its bounds are derived. The DiD p-value and its rounding range are derived from the printed CI. No figure image was read, so no value was read off a figure.

The decision threshold is a CI that includes 1.0. The printed upper bound is 0.98, and the top of its half-unit rounding range is 0.985, so the printed significance decision does not change under half-unit rounding of the CI bounds. For the post-infant DiD, the CI includes 1.0 across the whole rounding range (lower bound at most 0.555, upper bound at least 1.895), so the non-significant decision is also stable under rounding. No alternative denominator was needed for the two checks.

## Falsification Checks & Alternative Explanations

Each of the two sealed checks was tested against its own printed values and the rounding bounds described above. chk-1 and chk-2 test the CI-to-p relation on the same type of statistic (ratio and CI). They are counted as two checks because they use different printed estimates (the neonatal DiD and the post-infant DiD).

Alternative explanations considered. For the Table 1 gaps in (b), the benign explanation the paper does not rule out is that counts exclude missing values and percentages use the non-missing total. The check passes under that denominator, which is why no finding is counted. For the p-value differences in (a), the benign explanation is a different variance estimator or test (robust sandwich SE, mentioned in the methods) that the paper does not name. The differences are under 0.004 and change no decision.

Checks not sealed: the Table 2 unadjusted and full-model DiD p-values were not sealed, because they repeat the CI-to-p relation already covered by chk-1 and chk-2 for other estimates.

## Limitations & Scope of Verdict

This audit checks printed numbers only. The underlying survey data, the model code, and the supplementary file were not available in the cache or in a form that could be recomputed, so the hazard models were not refitted. The verdict REPRODUCED_CLEAN therefore covers internal consistency of the printed tables and text for the checks listed above. It does not assess whether the design, the parallel-trends assumption, or the causal interpretation of the DiD is valid. Table 1 count gaps and the unnamed test in Table 3 remain open for the authors to clarify. No verdict is expressed on any part of the paper not covered by chk-1 and chk-2.

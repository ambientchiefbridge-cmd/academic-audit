# Audit Report: Association between triglyceride-glucose (TyG) index and diabetic foot ulcers in adult inpatients with type 2 diabetes at hospital admission.

- Work ID: `nutr-pmc13050659`
- Track: `nutrition-epi`
- DOI: `10.3389/fcdhc.2026.1733439`
- PMCID: `PMC13050659`
- Journal: Frontiers in clinical diabetes and healthcare

## Target Work & Canonical Source Anchors

- `pmc_pmc13050659` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13050659&retmode=xml` (SHA-256: `5996c0a0908cecacd8ce0a09ea9ef017140a34be326be563eb538e56f6e929eb`)

The target is a dual-center retrospective case-control study of adult inpatients with type 2 diabetes. The cohort has 497 patients, of whom 106 had a diabetic foot ulcer (cases) and 391 did not (controls). Admissions at one Albanian hospital ran from June 2014 to January 2018, and admissions at one Italian unit ran from January 2021 to December 2023. The exposure is the TyG index, calculated from fasting triglycerides and glucose at admission. The primary result is an adjusted odds ratio of 2.18 per unit of TyG index in model 2.

The audit used the cached PMC JATS XML only. The text and tables were read from that file. The supplementary figures cited in the text (Supplementary Figures 1 and 2) were not in the cache and were not examined. The figure images were not inspected, so no value in this report was read off a figure. Patient-level data are not public, so every recomputation below works from printed summary statistics, printed counts, and printed confidence intervals.

## Audited Claims & Verbatim Quotes

The first claim is that the TyG index is higher in cases than controls, with a printed p<0.001 (abstract). The second is the Table 1 TyG index row (4.99 ± 0.11 overall, 5.02 ± 0.15 in cases, 4.98 ± 0.09 in controls). The third is the Table 1 smoking row (93 of 106 cases, 210 of 391 controls, p<0.001). The fourth and fifth are the abstract odds ratios for model 2 (OR 2.18, 95% CI 1.68 to 2.83, p<0.0001) and model 3 (OR 1.86, 95% CI 1.27 to 2.71, p=0.001). Each claim is tied to a `source_locator` in `proof.json`, and each locator was produced by `desk.py quote`.

## Deterministic Forensic Verification

Five checks were run. Four reproduce at the printed precision.

1. `nhst` on the TyG index comparison. The statistic t = 3.459 (df 495) is derived from the printed means, SDs and group sizes with a pooled-variance t-test. Its two-sided p is 0.00059, which is consistent with the printed p<0.001.
2. `table_ratio_and_subgroup` (subgroup conservation) on the overall TyG index. The n-weighted mean is 4.988, which rounds to the printed 4.99. The pooled SD is 0.1068, which rounds to the printed 0.11.
3. `contingency` on smoking. The 2x2 table is 93 and 13 in cases, 210 and 181 in controls. The uncorrected chi-square is 40.57 (p 1.9e-10). The Fisher exact p is 2.5e-11. Both agree with the printed p<0.001.
4. `table_ratio_and_subgroup` (log-scale CI midpoint) on the model 2 odds ratio. The midpoint of 1.68 to 2.83 is 2.1805, which matches the printed 2.18. The implied p is about 4.7e-9.
5. The same check on the model 3 odds ratio. The midpoint of 1.27 to 2.71 is 1.8552, which rounds to the printed 1.86. The implied p is 0.0013, which rounds to the printed 0.001.

All derived values above are marked as derived, and none were taken from the figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path and the items that were not reproduced. The sensitivity of the TyG comparison to rounding is the main concern. The printed means and SDs are rounded to one or two decimals, so the pooled-variance p-value can move across a wide range. Over the rounding bounds the p-value runs from about 0.00001 to 0.013. The printed p<0.001 is therefore consistent with the central values but is not fixed by rounding alone. Welch's unequal-variance test gives t 2.62 and p 0.0099, which is not below 0.001. The printed value is consistent only with the pooled-variance variant, and the Methods name only "an unpaired t-test".

For the odds ratios, propagating the half-unit rounding of each printed endpoint gives a midpoint range of 2.175 to 2.186 for model 2 and 1.850 to 1.860 for model 3. Both ranges contain the printed point estimates (2.18 and 1.86), so those two checks hold across the rounding bounds.

## Falsification Checks & Alternative Explanations

The precheck produced a `BASELINE_DISTRIBUTION_ANOMALY` lead from a Carlisle-Stouffer test on five baseline variables. That lead was set aside. The test assumes random allocation to groups, and this study compares cases with controls defined by outcome. A baseline imbalance between cases and controls is expected, so the lead is not an anomaly under this design, and it is not counted.

The TyG-BMI comparison (printed mean 133.7 ± 23.5 vs 126.0 ± 20.0, printed p=0.004) was tested with the same summary statistics. The pooled-variance t-test gives p=0.00078 and the Welch test gives p=0.0024. Neither reproduces the printed 0.004. The Methods allow a Mann-Whitney test for non-Gaussian variables, which cannot be recomputed from summary statistics, so this is not counted as a defect. It is listed as an unexplained difference.

Several Table 1 percentages do not match their counts to one decimal place. Printed 87.8% for 93 of 106 gives 87.74% by calculation, and printed 60.3% for 64 of 106 gives 60.38%. Printed 32.8% for 128 of 391 gives 32.74%, and printed 21.3% for 83 of 391 gives 21.23%. The printed 87.8% and 60.3% cannot arise from any integer denominator at or below the group size. These are differences of 0.06 to 0.08 points, which fall within the scale of transcription error, so they are recorded and not counted.

The discrimination statistic is reported as AUC 0.61 with 95% CI 0.54 to 0.68. A Hanley-McNeil interval with the same group sizes gives 0.547 to 0.673. The printed interval is wider. The method is not stated, so the difference is recorded and not counted.

The model 2 and model 3 tables report some odds ratios as 0.00 with confidence intervals of 0.00 to 0.00 for the triglyceride-to-HDL ratio and for GLP-1 receptor agonist or SGLT2 inhibitor use. These values point to near-separation or to a scaling choice that the text does not state. They cannot be recomputed from summary data and are not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five checks listed above, and only for those checks. It is not a verdict on the causal claim, the choice of cut-off, or the choice of covariates. The study design is observational and the authors say so. Patient-level data are not available, so the checks use only printed summaries. The supplementary material was not in the cache, so Supplementary Figures 1 and 2 (the correlation matrix and the model 2 discrimination curve) were not checked. The figure images were not inspected. The unresolved items (the TyG-BMI p-value, the rounding of several percentages, and the model 2 and 3 odds ratios of 0.00) are listed in the falsification section and are not part of the verdict. The verdict does not depend on whether they are later explained.

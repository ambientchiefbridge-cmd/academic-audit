# Audit Report: Long COVID longitudinal symptoms burden clusters within a national community-based cohort.

- Work ID: `nutr-pmc13483701`
- Track: `nutrition-epi`
- DOI: `10.1186/s12879-026-13590-2`
- PMCID: `PMC13483701`
- Journal: BMC infectious diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc13483701` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13483701&retmode=xml` (SHA-256: `4eea703d52f0a2f22596f3e332428c1641edf395e17055e1cf5dbb6b2ce76cff`)

The target is a 2026 cohort study of long COVID symptom clusters in the CHASING COVID community cohort. The text reports 1,787 infected participants, of whom 511 met the long COVID case definition and were grouped into three symptom-burden clusters: lowest (n = 199), moderate (n = 174) and highest (n = 138). The printed evidence is Table 1 (cluster medians with 95% confidence intervals by time point) and Table 2 (counts, column percentages and adjusted odds ratios by cluster). The JATS metadata gives received 2025-11-24, accepted 2026-05-11 and published 2026-05-21. Precheck reported two supplementary files and two figures. Neither the supplements nor the figures were opened, so nothing in this audit depends on them.

## Audited Claims & Verbatim Quotes

Verbatim passages, each taken from the verified JATS extraction:

- Table 2 title: "Table 2 Characteristics and Adjusted Odds of Classification into Long COVID Symptom Burden Clusters Identified by K-Means Clustering, the CHASING COVID Cohort Study, December 2020 - December"
- Methods: "with each model adjusted only for age and gender"
- Abstract: "Older age (aOR 2.68, 95% CI 1.59-4.53), female sex (2.36, 1.48-3.76), mental health disorder (2.65, 1.65-4.25), and immunodeficiency"

Text-to-table comparisons. The Results give 511 long COVID cases, 22% aged 50 or older, 55% female, 60% White non-Hispanic, 54% with a mental health disorder, 7.2% with immunodeficiency and 21% with two or more comorbidities. Recomputed from Table 2 with the 511 denominator: 113/511 = 22.1%, 282/511 = 55.2%, 307/511 = 60.1%, 274/511 = 53.6%, 37/511 = 7.2% and 105/511 = 20.5%. Each printed value is the recomputed value at the printed precision. The abstract's highest-versus-lowest aORs (2.68, 2.36, 2.65, 4.23) match the Table 2 column as printed. These comparisons were recomputed by hand and were not sealed as separate claim_consistency checks.

One comparison did not match. The abstract says the highest cluster had a "median 6 symptoms at 6-9 months". Table 1 prints 6 at 6 months and 5 at 9 months. The claim spans two time points, so it cannot be matched to a single printed cell without changing its meaning. It is reported here and not sealed.

## Deterministic Forensic Verification

Printed values used: Table 2 counts, column percentages, column N, aORs and their 95% CIs; Table 1 medians and 95% CIs. Derived values: column sums, recomputed percentages and the geometric midpoint of each aOR interval.

Table 2 counts and percentages. Table 2 has 48 count rows across 20 variable blocks. Each block's counts sum exactly to the printed column N (511, 199, 174 and 138). All 192 printed percentage cells reproduce at their printed decimals with half-up rounding. Rows run: 48. Rows sealed: 48, in three contingency checks: chk-1 (15 demographic and socioeconomic rows), chk-2 (10 infection and vaccination rows) and chk-3 (23 smoking and comorbidity rows). All 48 rows pass. No row misses.

Rows that sit within 0.05 units of a rounding tie (they pass, but are close to the boundary): Other non-Hispanic highest cluster 10 (7.2%; exact 7.246); household income 35-100k overall 217 (42%; exact 42.466); vaccinated in past 6 months "No" moderate 74 (43%; exact 42.529); vaccinated in past 6 months "Yes" moderate 100 (57%; exact 57.471); completed primary series highest cluster 31 (22%; exact 22.464); smoking "No" moderate 114 (66%; exact 65.517) and "Yes" 60 (34%; exact 34.483); obesity "No" moderate 107 (61%; exact 61.494) and "Yes" 67 (39%; exact 38.506); kidney disease "No" lowest 198 (99%; exact 99.497); type-2 diabetes "No" lowest 184 (92%; exact 92.462); heart disease "No" highest 129 (93%; exact 93.478); HIV "No" lowest 188 (94%; exact 94.472) and "Yes" moderate 10 (5.7%; exact 5.747); immunodeficiency "No" lowest 192 (96%; exact 96.482); no comorbidities highest 31 (22%; exact 22.464); two or more comorbidities overall 105 (21%; exact 20.548) and moderate 27 (16%; exact 15.517).

Table 1 medians and CIs. The 15 printed medians each sit at the exact midpoint of their printed 95% CI (for example 6.25 with 5.73 to 6.77, and 4 with 3.59 to 4.41). Printed CI widths range from 0.32 to 1.04. The standard errors are not printed, so the CI half-widths cannot be recomputed. This is containment-only and is not counted as a substantive check.

Table 2 aORs. The paper prints 56 aOR and CI pairs. Under a log-symmetric interval (the usual Wald form), 53 agree with their printed point estimate within rounding. The kernel's interval test (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`) was run on all 56 pairs and returns REPRODUCED_CLEAN for every one. Three pairs are off-center by less than the kernel's threshold of 0.35 standard errors, and they are unsealed (see Falsification Checks): highest versus lowest smoking, 1.66 (0.93 to 2.66), with a geometric midpoint of 1.57 (1.57 to 1.58 under rounding); moderate versus lowest non-binary, 4.14 (0.86 to 13.55), midpoint 3.41; highest versus lowest other non-Hispanic, 3.83 (0.93 to 13), midpoint 3.48 (3.40 to 3.55 under rounding).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No Table 2 percentage would fail under a different count or denominator, because every printed count and percentage was reproduced. For the three unsealed aORs, a log-symmetric interval would need a different bound to reproduce the printed estimate. For smoking, keeping the printed lower bound 0.93 would need an upper bound of 2.96 (printed 2.66); keeping the printed upper bound 2.66 would need a lower bound of 1.04 (printed 0.93). For moderate non-binary, keeping the lower bound 0.86 would need an upper bound of 19.9 (printed 13.55). For highest other non-Hispanic, keeping the lower bound 0.93 would need an upper bound of 15.8 (printed 13). These values are derived, not printed. They show what a symmetric interval would require. They do not show that the paper used one. Rounding sensitivity is small: the half-unit tolerance on the bounds moves the smoking midpoint at most to 1.58, and the other non-Hispanic midpoint at most to 3.55. Both remain below the printed estimates.

## Falsification Checks & Alternative Explanations

Table 2 percentages were tested against the printed group N as denominators, which reproduces every printed value. No alternative denominator is stated for these rows, and none was needed. The methods quote for each sealed check is the sentence "We presented the prevalence of demographic, socioeconomic and comorbidities characteristics" from the Methods.

The paper applies multiple imputation (30 datasets) and does not state which dataset or pooling rule produced the Table 2 counts. The counts are integers and sum to the printed N in every block, so this unstated detail did not affect any sealed check.

For the three off-center aORs, the offsets are 0.20 standard errors (smoking), 0.27 (non-binary) and 0.14 (other non-Hispanic). All are below the kernel's threshold, so no check fails and none is sealed. One possible explanation is an interval method that is not symmetric on the log scale, such as profile likelihood, because the paper does not state its method. The rest of the table does not support that well: the other 53 intervals are symmetric, including the very sparse kidney disease row, 5.6 (0.65 to 47.92), with 1 and 8 cases. A misprinted digit is another possibility. For smoking, a lower bound of 1.04 instead of 0.93 would exclude 1, so the point matters for reading that row. The printed numbers alone cannot settle it.

The abstract's "median 6 symptoms at 6-9 months" is discussed above. The Table 1 CI widths are containment-only because the standard errors are not printed.

## Limitations & Scope of Verdict

The verdict covers the 48 printed count and percentage rows of Table 2, sealed as three contingency checks with 0 findings. It does not cover the two figures, the two supplementary files, the eTables, the appendices, the per-imputation data, or any raw survey data. The Table 1 CI widths and the 56 aOR intervals are not counted as substantive checks, because the first are containment-only and the second were run but not sealed. The three aOR items and the abstract's time-range claim are reported, not sealed. The clean verdict describes the sealed checks only and does not extend to the unsealed items. This report's findings are limited to what the printed tables and text show.

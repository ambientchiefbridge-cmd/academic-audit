# Audit Report: General and Exertional Fatigue, Quality of Life, and Risk of Incident Clinical Heart Failure in Those With Pre-heart Failure in the ARIC Study.

- Work ID: `nutr-pmc13695721`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.046789`
- PMCID: `PMC13695721`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13695721` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13695721&retmode=xml` (SHA-256: `4c490e3d16984a5fb3a88cc92aa83b43b9a08a89a084916418ff0412dde7ec1f`)

The target is a prospective cohort analysis of 2,972 adults at visit 5 (2011-2013) of the Atherosclerosis Risk in Communities study who had stage B heart failure without clinical heart failure at baseline. Participants were grouped into four categories of general and exertional fatigue: low or no fatigue (n = 2,097), high general fatigue only (n = 306), high exertional fatigue only (n = 370), and both high general and high exertional fatigue (n = 199). The paper reports quality-of-life coefficients from linear regression and incident clinical heart failure hazard ratios from Cox regression, with follow-up to 2020 and a median of 8.4 years.

The only canonical source in the cache is the main-text PMC JATS XML record listed above, and its hash matches the snapshot. The main text contains two tables and four figures. No figure image was read. Hazard ratios and quality-of-life coefficients are taken from the Results text, where they are printed. The supplementary tables (S5 to S11) were not retrieved, so no supplement value is used anywhere in this audit.

## Audited Claims & Verbatim Quotes

The sample size and the category partition are stated in the Methods: "analysis, we included 2972 participants at visit 5 (2011-2013) of the ARIC study with stage B HF, complete data on general and exertional fatigue survey items as well as key covariates, and who reported Black or White race (Figure S1 )."

Table 1 prints the category counts and the sex and race percentages. The row reads: "Female sex 1778 (60%) 1166 (56%) 232 (76%) 227 (61%) 153 (77%) <0.001". The alcohol row reads: "Alcohol intake (g/wk) 31 ± 67 34 ± 70 25 ± 59 26 ± 56 19 ± 56 0.002".

The Results text states the hazard ratio for the co-occurrence category: "high general and high exertional fatigue (HR, 2.16 [95% CI, 1.46-3.20])". The same paragraph gives the high exertional category as HR 1.86 [95% CI, 1.39-2.49] and the high general category as HR 1.42 [95% CI, 0.99-2.04].

## Deterministic Forensic Verification

Four substantive checks were run. Each uses printed values from Table 1 or from the Results text.

Check chk-1 (supplement_conservation, denominator_conservation) tests whether the four printed category counts partition the printed overall N. The counts 2097, 306, 370 and 199 sum to 2972, which matches the printed total with no declared exclusions. This is a derived sum, and it reproduces exactly.

Check chk-2 (contingency) tests the printed female percentages in each category. Female counts were taken as printed (1166, 232, 227, 153), and male counts were derived as category total minus female count (931, 74, 143, 46). Derived percentages are 55.60%, 75.82%, 61.35% and 76.88%. Each rounds to the printed whole-number percentage (56, 76, 61, 77). The overall female count of 1778 is the sum of the four printed category counts, and 1778 / 2972 = 59.83%, which rounds to the printed 60%. Printed Black race counts (313, 68, 96, 58; total 535) reproduce the printed percentages 15, 22, 26 and 29 by the same arithmetic, and 535 / 2972 = 18.00%.

Check chk-3 (table_ratio_and_subgroup, subgroup_weighted_mean_conservation) tests the alcohol row. The derived weighted mean of the four printed category means is (2097 x 34 + 306 x 25 + 370 x 26 + 199 x 19) / 2972 = 31.07, which rounds to the printed 31. Using the printed category SDs and the within-plus-between formula, the derived pooled SD is 66.6. Over the full rounding box (each category mean and SD within half a unit of its printed value) the pooled SD ranges from 66.11 to 67.10, which overlaps the printed 67 bin of 66.5 to 67.5. Over the same box the weighted mean ranges from 30.57 to 31.57, which overlaps the printed 31 bin of 30.5 to 31.5.

Check chk-4 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tests the symmetry of the printed hazard ratio interval on the log scale. For HR 2.16 with interval 1.46 to 3.20, the geometric midpoint is sqrt(1.46 x 3.20) = 2.161, which rounds to the printed 2.16. The same midpoint test is consistent for the other printed ratios: 1.86 (geometric midpoint 1.860) and 1.42 (1.421).

Derived person-years were also computed from Table 2 as events divided by the printed crude rate. For the all-HF outcome, the low or no fatigue category implies about 16,150 person-years, and the printed HFpEF and HFrEF rows for the same category imply overlapping ranges, so the three outcome rows share a consistent denominator within rounding. These person-year values are derived and were not counted as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four fatigue categories, the printed incident heart failure hazard ratios, and the split of the outcome into preserved and reduced ejection fraction. It is a schematic of the printed results and does not model a counterfactual.

No defect check was confirmed, so no counterfactual summary is written. The sensitivity statements in this report are the rounding bounds described above. A printed value is treated as reproduced when the recomputed value falls inside the interval set by its printed decimal places. The derived female percentage for the high exertional category, 61.35%, sits 0.85 point from the rounding boundary at 60.5 and 0.15 point from the boundary at 61.5, so it is reproduced with margin on both sides.

## Falsification Checks & Alternative Explanations

Table 2 prints the HFpEF event count in the high general fatigue category as 21 with a rate of 6.96%. The derived proportion is 21 / 306 = 6.86%. The difference is 0.10 percentage point. This is below the 0.2 point threshold, so it is recorded here as a discrepancy that was not counted, and it is not used as a check.

The Wald-on-log reproduction of the crude incidence rate interval for the high general fatigue all-HF row gives an upper limit of 22.5, against the printed 22.6. The paper does not state the interval method, and an exact Poisson interval was not computed, so this difference is not counted either.

Whole-row duplication was checked for Table 1 and Table 2. No row repeats another row's value tuple, so no cloned-tuple concern arose.

Alternative explanations for the reproduced values are limited to the arithmetic. The Table 1 counts and percentages are internally consistent, so they cannot indicate a partition error in the printed table. Whether the hazard ratio differences reflect confounding, reverse causation, or measurement of fatigue is outside what a recomputation can test.

## Limitations & Scope of Verdict

The verdict covers four checks: the category partition of the printed N, the printed female and Black percentages in Table 1, the alcohol subgroup weighted mean and pooled SD, and the log-scale symmetry of one printed hazard ratio interval. The cohort data, the Cox models, and the linear regressions were not available, so the regression coefficients and hazard ratios were not recomputed from individual data. Their intervals were tested only for symmetry, which is a weaker test than a full refit. Figures 2 to 4 were not read as images. The supplementary tables were not retrieved. The checks use only the printed values and the stated rounding, and the verdict is limited to those checks.

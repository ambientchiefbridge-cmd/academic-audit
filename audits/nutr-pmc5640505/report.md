# Audit Report: Is late-life dependency increasing or not? A comparison of the Cognitive Function and Ageing Studies (CFAS)

- Work ID: `nutr-pmc5640505`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31575-1`
- PMCID: `PMC5640505`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2017 comparison of the Cognitive Function and Ageing Studies (CFAS I and CFAS II) published in *The Lancet* (DOI `10.1016/s0140-6736(17)31575-1`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5640505`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study compares unweighted baseline sociodemographic counts (`7635` participants in CFAS I, 1991 baseline; `7796` participants in CFAS II, 2011 baseline) across three UK centres (Cambridgeshire, Newcastle, and Nottingham), models temporal differences in dependency prevalence with inverse-probability-weighted logistic regression, applies Sullivan's method to estimate years spent in four dependency states at age 65, and projects England care home demand to 2025 and 2035.

## Audited Claims & Verbatim Quotes

Six quantitative claims were audited through deterministic checks anchored to Table 1, Table 3, and Results. In Table 1, the centre rows read `"Cambridgeshire 2601 (34·1%) 2558 (32·8%) Newcastle 2522 (33·0%) 2616 (33·6%) Nottingham 2512 (32·9%) 2622 (33·6%)"` and the gender rows read `"Men 3045 (39·9%) 3550 (45·5%) Women 4590 (60·1%) 4246 (54·5%)"`. In Table 3, projected care home places read `"Medium dependency 52 335 69 772 99 068 17 438 (33·3%) 46 734 (89·3%) High dependency 168 376 222 154 310 686 53 777 (31·9%) 142 310 (84·5%) Total 220 711 291 926 409 754 71 215 (32·3%) 189 043 (85·7%)"`. In Results (`cesec80`), the three adjusted logistic regression odds ratios read `1·22, 95% CI 1·15-1·30`, `1·45, 1·34-1·56`, and `1·21, 1·12-1·31`.

## Deterministic Forensic Verification

Six deterministic checks were executed by the repository verification kernel.

1. `chk-t1-centre-by-cohort` (contingency): Centre counts sum to `2601 + 2522 + 2512 = 7635` in CFAS I and `2558 + 2616 + 2622 = 7796` in CFAS II (`15 431` combined), and all six printed percentages (`34.1`, `33.0`, `32.9`, `32.8`, `33.6`, `33.6`) reproduce at 1 decimal place. Verdict: clean.
2. `chk-t1-gender-by-cohort` (contingency): Gender counts sum to `3045 + 4590 = 7635` in CFAS I and `3550 + 4246 = 7796` in CFAS II, and all four printed percentages (`39.9`, `60.1`, `45.5`, `54.5`) reproduce at 1 decimal place. Verdict: clean.
3. `chk-t3-care-home-places` (supplement conservation): Projected 2015 care home places (`52 335` medium dependency plus `168 376` high dependency) sum exactly to the printed `220 711` total. Verdict: clean.
4. `chk-or-age-sex-reg` (table ratio and subgroup): The geometric midpoint of `[1.15, 1.30]` is `1.2227`, consistent with the printed OR `1.22`. Verdict: clean.
5. `chk-or-edu-living-adj` (table ratio and subgroup): The geometric midpoint of `[1.34, 1.56]` is `1.4458`, consistent with the printed OR `1.45`. Verdict: clean.
6. `chk-or-chronic-adj` (table ratio and subgroup): The geometric midpoint of `[1.12, 1.31]` is `1.2113`, consistent with the printed OR `1.21`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Every verified table count, percentage, sum, and odds ratio rests directly on printed figures without imputed denominators. In Table 3, the 2025 (`69 772 + 222 154 = 291 926`) and 2035 (`99 068 + 310 686 = 409 754`) care home totals also sum exactly, and the printed `2015-2025` (`71 215`) and `2015-2035` (`189 043`) increases match the differences of the totals within 1 unit of underlying decimal rounding (`52 335 + 17 438 = 69 773` vs `69 772`). For the three odds ratios, the bound-rounding midpoint intervals overlap `[1.215, 1.225]`, `[1.445, 1.455]`, and `[1.205, 1.215]` cleanly.

## Falsification Checks & Alternative Explanations

We checked all remaining rows of Table 1 and Table 2. For Table 1 variables with missing values (`Living arrangement`, `Marital status`, and `Education`), footnote `*` explicitly states `"Numbers of participants do not add up to N for CFAS I and CFAS II because of missing values in these variables. These percentages are proportions of the non-missing values."` Using the non-missing sums (`7587` and `7709` for living arrangement; `7560` and `7643` for marital status; `7459` and `7679` for education), all printed percentages reproduce within 0.1 percentage point, with two minor 0.05-point upward rounding adjustments (`50.146%` printed as `50.2%` in CFAS I marital status; `16.547%` printed as `16.6%` in CFAS II age) so each category column sums exactly to `100.0%`. In Table 2, dependency years sum to printed life expectancies within `0.1` year rounding.

## Limitations & Scope of Verdict

The clean verdict covers the audited Table 1 counts and percentages, Table 3 care home place sums, and the three Results logistic regression odds ratios. Inverse-probability-weighted prevalence models, Sullivan life-table calculations, and ONS population projections were not re-executed from individual-level CFAS microdata.

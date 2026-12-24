# Audit Report: Risk and severity of SARS-CoV-2 reinfections during 2020-2022 in Vojvodina, Serbia: A population-level observational study.

- Work ID: `nutr-pmc9246704`
- Track: `nutrition-epi`
- DOI: `10.1016/j.lanepe.2022.100453`
- PMCID: `PMC9246704`
- Journal: The Lancet regional health. Europe

## Target Work & Canonical Source Anchors

- `pmc_pmc9246704` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9246704&retmode=xml` (SHA-256: `0a75467e5fb0ba7e91a0535a01d7ff8dbeb6d0fd5c220ba1a5ffb7add14f7d0a`)

The target is a population-level observational study of laboratory-confirmed SARS-CoV-2 cases registered in Vojvodina, Serbia, between March 2020 and January 2022. It reports 13,792 reinfections among 251,104 primary infections (5.49%), with a monthly case table covering 362,650 registered cases, a hospitalisation table, a demographic table and a logistic-model table. The only canonical source is the JATS XML full text. The SHA-256 value above was taken from the snapshot file and was not recomputed. The supplementary files were not available in this bundle.

## Audited Claims & Verbatim Quotes

The audit covers the four printed tables and the running text that restates their counts. Every audited value has a verified source locator in `proof.json`:

1. Table 1, monthly case and reinfection shares, including the 2021 total reinfection rate printed as 0.63.
2. Table 2, hospitalisation shares for primary infections and reinfections, and the primary infections that were reinfected.
3. Table 3, vaccination shares among reinfection cases and among cases without reinfection, and the two-dose-or-more percentages restated in the Results text (2.51% and 10.26%).
4. Table 4, odds ratios, confidence intervals and p-values, audited for internal consistency only.

The figures are cited here by their printed values. Quotes are stored verbatim in `proof.json`.

## Deterministic Forensic Verification

Printed values are table cells and running text. Derived values are exact fractions computed from printed counts. No value was read off a figure image.

Kernel rows run: 193 printed percentage cells were passed through the percentage-to-count test, which uses the kernel's nearest-rounding rule at each printed precision. Ten cells failed. All ten failed cells are sealed. The March and April 2021 cells of Table 2 have the same count, base and printed value and share one check. Two Results-text values rest on a count the paper does not print, so they are reported below as unsealed. The sealed total is 9 checks covering ten cells, all FINDING_CONFIRMED. No check was sealed as REPRODUCED_CLEAN.

Failures, all sealed:

- Table 1, 2021 total reinfection rate printed 0.63. The row gives 1,800 reinfections among 205,670 cases, which is 0.8752%, printed 0.88 at nearest rounding. The printed value reproduces as 1,800 divided by 284,515 (0.6327%), the 2020 and 2021 case totals combined. Sealed as tier 2.
- Table 1, cases share for March 2021 printed 8.27. Exact 8.2757%. Sealed as tier 3.
- Table 1, cases share for November 2021 printed 7.78. Exact 7.7744%. Sealed as tier 3.
- Table 2, hospitalised share of primary infections for March-June 2020 printed 98.02. Exact 98.0255%. Sealed as tier 3.
- Table 2, hospitalised share of primary infections for August 2021 printed 6.28. Exact 6.2882%. Sealed as tier 3.
- Table 2, hospitalised share of reinfections for March 2021, printed 4.25. It is 2 of 47, exact 4.2553%. Sealed as tier 3.
- Table 2, hospitalised share of reinfections for April 2021, printed 4.25. This separate row is also 2 of 47, exact 4.2553%. Sealed as tier 3.
- Table 3, fully vaccinated share among reinfection cases printed 2.35. Exact 325 of 13,792 is 2.3564%. Sealed as tier 3.
- Table 3, fully vaccinated share among cases without reinfection printed 9.10. Exact 21,521 of 237,312 is 9.0687%. Sealed as tier 3.
- Table 3, boosted share among cases without reinfection printed 1.16. Exact 2,814 of 237,312 is 1.1858%. Sealed as tier 3.

Count rows, added by hand, all reconcile to their printed totals: monthly cases sum to 362,650 (2020: 78,845; 2021: 205,670; January 2022: 78,135); reinfections sum to 13,792 (25, 1,800 and 11,967); Table 2 hospitalisation counts sum to 19,965 (8,257 and 11,708 by year); Table 2 hospitalised reinfections sum to 149; Table 3 age, occupation, comorbidity, vaccination and sex rows each sum to 251,104 overall, 13,792 among reinfections and 237,312 among cases without reinfection. These sums were not sealed as kernel checks. The pre-Omicron hospitalised-reinfection share of 3.67% (67 of 1,825) also reproduces by hand.

Discrepancies seen and not sealed, with reasons:

- Results text: 2.51% of reinfected cases had two or more doses, and 10.26% of cases without reinfection had two or more doses. Both are sums of printed Table 3 cells (2.35 + 0.16 and 9.10 + 1.16). Adding the fully vaccinated and boosted counts gives 347 of 13,792 (2.5160%, rounds to 2.52) and 24,335 of 237,312 (10.2544%, rounds to 10.25). The Methods, however, place some two-dose recipients in the partially vaccinated group (final dose 14 days or less, or more than 6 months, before the reference date). The number of patients with two or more doses is therefore not fixed by the printed rows, and the comparison is not deterministic.
- Abstract: hospitalisation risk "four times lower" for reinfection. The printed rates are 1.08% and 3.66%, a ratio of 3.39. The text's McNemar odds ratio of 4.21 reproduces as 467 divided by 111 from the discordant pairs implied by 505, 149 and 38. No kernel mode tests a verbal ratio.
- Table 4: odds ratios and intervals are consistent with symmetric log intervals to rounding, for example the Retired univariate estimate (square root of 4.92 times 10.76 is 7.28 against printed 7.27). Printed p-values were not sealed because no standard error or test statistic is printed. A rough derivation from the univariate health-care-worker interval gives about 0.60 against printed 0.608; the bounds are rounded to two decimals, so this is not sealed.
- Incidence rate 5.99 per 1000 person-months, Kaplan-Meier risks at each time point, and the McNemar interval 3.41 to 5.22: person-time and risk-set denominators are not printed, so no kernel check can bind them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Derived bounds, from printed values only:

- The 2021 total reinfection rate: the printed row denominator 205,670 gives 0.8752%. Printed 0.63 is reproduced only by a denominator near 284,515. No nearest-rounding reading of the row's own counts produces 0.63.
- Table 1, March 2021 cases share: the exact value 8.2757% rounds to 8.28. Printed 8.27 would require an exact value below 8.275%, which it is not.
- Table 1, November 2021 cases share: printed 7.78 requires an exact value of at least 7.775%. The exact 7.7744% does not reach it.
- Table 2, March-June 2020 hospitalised share: 98.0255% rounds to 98.03. The printed 98.02 is a truncated value.
- Table 3, boosted share among cases without reinfection: 1.1858% rounds to 1.19. The printed 9.10 and 1.16 sum to 10.26, which is the sum of the nearest-rounded values 9.07 and 1.19, so the column total is consistent while the two cells are not.

Truncation would reproduce six of the ten printed cells (8.27, 98.02, 6.28, both 4.25 cells and 2.35). Nearest rounding is used for the other printed cells in the same tables (for example 45.73 for 2,102 of 4,597), so truncation is recorded as a benign alternative that does not clear any check.

## Falsification Checks & Alternative Explanations

- Denominators: each sealed percentage was rerun with the printed denominator from the same row or column. For the 2021 total reinfection rate, the combined 2020 and 2021 case total reproduces the printed value. That alternative is recorded and is not a listed non-finding, so the check remains sealed.
- Rounding: truncation reproduces the 8.27, 98.02, 6.28, 2.35 and two 4.25 cells. It does not reproduce 0.63, 7.78, 9.10 or 1.16, and other cells in the same tables are rounded to nearest, so it does not clear these checks.
- Vaccination text: the two Results percentages equal sums of printed Table 3 cells (2.35 + 0.16 and 9.10 + 1.16). The summed fully vaccinated and boosted counts give 2.52% and 10.25%. The text therefore appears to inherit the Table 3 percentages, and it is reported as unsealed because the vaccination definitions leave the two-dose count open.
- Population and sums: the 2021 cases total of 205,670 equals the sum of its twelve monthly rows, and the 1,800 reinfections equal the sum of the monthly reinfections, so the mismatch sits inside the row rather than in a sum.
- Model-based values in Table 4 and the abstract odds ratios depend on matching and model choices that the paper does not print in full. They are not tested as deterministic checks.

## Limitations & Scope of Verdict

The scope is the four printed tables, the Results and abstract values that restate them, and the nine sealed percentage checks, which cover ten cells. Not audited: supplementary files (SI File 1, SI Figures 1 and 2, SI Table 1), figure images (no values read from them), Kaplan-Meier risks, person-time incidence, and the matched-control odds ratios, because no denominators or standard errors are printed for them.

The verdict FINDING_CONFIRMED is provisional. All nine sealed checks are percentage-to-count arithmetic. They are classified as not affecting the headline result, because the headline reinfection count, the 5.49% proportion, the mild-severity share and the hospitalisation comparison reconcile. Nine of the ten cells differ from their counts by about 0.03 points or less. The sealed counts are 193 cells screened, ten table cells sealed as failures in nine checks, and no clean checks. The unsealed items above are reported with their reasons and are not used in the verdict.

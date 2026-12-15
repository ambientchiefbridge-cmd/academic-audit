# Audit Report: Interim findings from first-dose mass COVID-19 vaccination roll-out and COVID-19 hospital admissions in Scotland: a national prospective cohort study

- Work ID: `nutr-pmc8064669`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00677-2`
- PMCID: `PMC8064669`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the national prospective EAVE II cohort study evaluating first-dose BNT162b2 and ChAdOx1 COVID-19 vaccination and COVID-19 hospital admissions in Scotland (The Lancet, 2021, DOI `10.1016/s0140-6736(21)00677-2`, PMCID `PMC8064669`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc8064669`), verified by SHA-256 hash in `source_snapshot.json`.

All numerical figures analyzed here are taken directly from the JATS XML tables and Results text. No figures or supplementary appendix PDFs were digitized. The Methods describe an observational cohort of 4 409 588 adults aged 18 years or older in Scotland between Dec 8, 2020, and Feb 15, 2021, comprising 1 331 993 vaccinated individuals (711 839 BNT162b2 and 620 154 ChAdOx1) and 3 077 595 unvaccinated individuals.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact table rows in Tables 1, 2, and 3:

1. Table 1 socioeconomic status level 4 uptake: `"283 288 (21·3%) 151 265 (21·2%) 132 023 (21·3%) 592 476 (19·3%) 283 288/875 764 (32·0%)"`. The Results prose similarly states `(level 1, 26·1% vs levels 3–5, 31·2–32·0%)`.
2. Table 1 residential settlement level 1 (large urban area) uptake: `"1 398 251 (29·9%) 217 396 (30·5%) 180 855 (29·2%) 1 192 363 (38·7%) 398 251/1 590 644 (25"`.
3. Table 1 sex distribution across vaccinated and unvaccinated groups: `"Female 799 765 (60·0%) ... 1 481 142 (48·1%) 799 765/2 280 907 (35·1%) Male 532 228 (40·0%) ... 1 596 453 (51·9%) 532 228/2 128 681 (25·0%)"`.
4. Table 2 BNT162b2 28–34 days post-vaccination IPW-adjusted rate ratio: `"0·09 (0·06 to 0·15)"`.
5. Table 2 ChAdOx1 28–34 days post-vaccination IPW-adjusted rate ratio: `"0·12 (0·06 to 0·25)"`.
6. Table 3 age 80 years and older BNT162b2 28–34 days post-vaccination IPW-adjusted rate ratio: `"0·12 (0·06 to 0·24)"`.

## Deterministic Forensic Verification

1. `chk-t1-ses-uptake-pct` (`contingency`): In socioeconomic status level 4, the printed vaccinated count (283 288) and unvaccinated count (592 476) sum exactly to the printed denominator 875 764, and all six socioeconomic categories sum to 1 331 993 vaccinated and 3 077 595 unvaccinated. However, 283 288 / 875 764 equals 32.3475% (32.3% rounded to one decimal), whereas Table 1 prints 32.0%. Verdict: contingency margin/percentage mismatch confirmed.
2. `chk-t1-settlement-denom` (`contingency`): In residential settlement level 1 (large urban area), the printed vaccinated count (398 251) plus unvaccinated count (1 192 363) equals 1 590 614, whereas the printed uptake fraction denominator is 1 590 644, a 30-person arithmetic discrepancy. Verdict: contingency margin mismatch confirmed.
3. `chk-t1-sex-clean` (`contingency`): Both sex rows conserve the exact vaccinated (1 331 993), unvaccinated (3 077 595), and combined (4 409 588) totals, and all six printed percentages reproduce cleanly. Verdict: clean.
4. `chk-t2-bnt-28-34-rr`, `chk-t2-chadox1-28-34-rr`, and `chk-t3-80plus-bnt-rr` (`table_ratio_and_subgroup`): All three primary vaccine-effectiveness rate ratios yield log-scale geometric midpoints (0.0949, 0.1225, and 0.1200) within two-decimal rounding tolerance of the printed estimates (0.09, 0.12, and 0.12). Additional screening across all 229 printed rate ratios and 95% CIs in Tables 2 and 3 yielded zero midpoint violations. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two additional minor discrepancies were observed in the descriptive Table 1 and Results text without altering the study's statistical modelling: first, in the Results prose, vaccinated individuals aged 65–79 years are printed as `651 942 of 758 946`, whereas Table 1 prints `651 924/758 946` (and `315 620 + 336 304 = 651 924`, confirming a two-digit transposition in the prose); second, in the unvaccinated column (`n=3 077 595`), the subgroup counts for number of comorbidities, smoking status, and blood pressure each sum to `3 077 596` (+1 person above the header total). For the socioeconomic level 4 percentage, `283 288 / 875 764 = 32.35%` matches the level 3 printed percentage (`32.0%` from `279 616 / 873 103 = 32.03%`) right above it, consistent with a copy-paste or transcription error. For residential settlement level 1, changing the digit `1` to `4` in `1 590 614` produces `1 590 644` while leaving the rounded percentage (`25.0%`) unchanged (`398 251 / 1 590 614 = 25.04%`).

## Falsification Checks & Alternative Explanations

All Table 1 footnotes were checked (`Data are n (%) or n/N (%)`, defining deprivation quintiles, urban/rural settlement categories, and chronic kidney disease stage 3). None of the footnotes indicate exclusions, weighting, or missing-category omissions that could explain a 30-person difference in a single settlement row or a 0.3 percentage-point discrepancy in socioeconomic status level 4 uptake. Moreover, `283 288 + 592 476 = 875 764` already equals the exact printed denominator, ruling out an unprinted missing-data subgroup.

## Limitations & Scope of Verdict

This audit evaluates the published JATS XML tables and Results text only; individual-level linked Scottish EHR data and the external EAVE II GitHub repository were not executed. The confirmed findings are strictly localized to descriptive Table 1 uptake cells and do not affect the headline vaccine effectiveness findings in Tables 2 and 3, where all 229 adjusted rate ratios and 95% confidence intervals passed log-scale midpoint verification cleanly.

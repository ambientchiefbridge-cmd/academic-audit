# Audit Report: Duration of effectiveness of vaccines against SARS-CoV-2 infection and COVID-19 disease: results of a systematic review and meta-regression

- Work ID: `nutr-pmc8863502`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00152-0`
- PMCID: `PMC8863502`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the systematic review and meta-regression by Feikin and colleagues evaluating the duration of COVID-19 vaccine effectiveness over 1–6 months after full vaccination, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00152-0`, PMCID `PMC8863502`). The canonical source anchor is the JATS XML full text (`pmc_pmc8863502`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registry identifier applies because this is a systematic review and meta-regression of 18 published and preprint studies.

The JATS file includes four tables: Table 1 (characteristics and time-stratified effectiveness estimates of 18 included studies), Table 2 (meta-regression summary estimates), Table 3 (delta-predominant breakthrough infection cohorts), and Table 4 (methodological biases).

## Audited Claims & Verbatim Quotes

The audited claims are the breakthrough infection counts, denominators, crude risk per 1,000 persons, and crude risk ratios in Table 3, along with the total vaccine-specific evaluation counts in the Results. In Table 3, under Rosenberg et al. (USA) for Moderna (mRNA-1273) among adults aged 65 years and older for any infection, the three intervals print `1–149` days (`1189` cases / `437 431` persons, risk `2·72` per 1,000, RR `1·00 [ref]`), `31–180` days (`1439` cases / `426 802` persons, risk `3·37` per 1,000, RR `1·24 [1·15–1·34]`), and `62–239` days (`644` cases / `141 769` persons, risk `4·45` per 1,000, RR `1·67 [1·52–1·84]`). The Table 3 footnote states that, apart from crossover randomised trials, "all other risks are crude ratios calculated from the raw data for the purpose of this analysis".

## Deterministic Forensic Verification

Four deterministic checks were run on the JATS text and Table 3:

1. `chk-t3-rosenberg-moderna-rate` (`contingency`). For `1–149` days (`1,189 / 437,431 = 2.7181` per 1,000, or `0.272%`) and `31–180` days (`1,439 / 426,802 = 3.3716` per 1,000, or `0.337%`), the printed risks match exact calculation. For `62–239` days (`644 / 141,769`), exact risk is `4.5426` per 1,000 (`0.4543%`), which rounds to `4.54` per 1,000 (`0.454%`) rather than the printed `4.45` per 1,000 (`0.445%`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-rosenberg-moderna-rr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The printed RR `1.67 (1.52–1.84)` has geometric midpoint `1.6723` and equals `(644/141,769) / (1,189/437,431) = 1.6712`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-goldberg-rr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The Goldberg et al. RR `2.61 (1.98–3.45)` at `161–196` days has geometric midpoint `2.6136` and matches `(2,348/706,990) / (51/40,111) = 2.6126`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-results-vaccine-evals` (`supplement_conservation`, mode `denominator_conservation`). The 78 vaccine-specific evaluations equal `38 + 23 + 9 + 8` exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Dividing `644` by `141,769` gives `0.0045426`, or `4.54` per 1,000, whereas `4.45` per 1,000 would imply `630.9` cases (`631 / 141,769 = 4.4509`). Dividing the printed `4.45` by the reference rate `2.72` yields `1.636`, which disagrees with the printed RR `1.67`. By contrast, dividing the exact uncorrupted rate `4.5426` by `2.7181` yields `1.6712`, matching the printed `1.67` and its Taylor-series 95% CI `(1.52–1.84)` exactly. This confirms that the risk ratio was computed from the uncorrupted raw counts and that `4·45` is an isolated digit transposition of `4·54` in the display column.

## Falsification Checks & Alternative Explanations

We checked the Table 3 footnote and Methods to test whether `4·45` could be an adjusted or person-time rate imported from Rosenberg et al. The Table 3 footnote explicitly restricts imported rates to crossover randomised trials ("Rates from crossover studies of randomised controlled trials are those presented in publications; all other risks are crude ratios calculated from the raw data"), and every other Rosenberg et al. row in Table 3 reproduces `cases / persons * 1000` to two decimal places (`6.21`, `6.96`, `2.16`, `1.77`, `2.72`, `3.37`, `0.54`, `0.51`, `0.63`, `4.43`, `5.71`, `7.17`, `0.91`, `0.95`, `1.26`).

Discrepancies seen but not counted: (a) in Table 1, the two `91–180` day rows from Poukka et al. print `62 (177 to 95)` and `69 (124 to 96)` with omitted minus signs on the negative lower CI bounds (`-177` and `-124`), and Skowronski et al. `>195` prints `80 (76 to 84` missing a closing parenthesis while Poukka `91–180` prints `98 (91 to 99))` with an extra parenthesis; (b) in Table 2, `2 (66%)` for `2/3` (`66.67%`) reflects truncation rather than rounding.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies specifically to the `4·45` per 1,000 display error in Table 3. As recorded in `what_still_stands`, the risk ratios in Table 3, the 18-study meta-regression estimates in Table 2, and the review's main findings on waning vaccine effectiveness remain unaffected because the downstream RR `1.67` used the exact `644 / 141,769` proportion. We did not re-execute the SAS PROC MIXED linear mixed-effects meta-regression or inspect appendix PDFs.

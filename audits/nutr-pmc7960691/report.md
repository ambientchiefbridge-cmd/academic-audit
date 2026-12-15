# Audit Report: Hearing loss prevalence and years lived with disability, 1990–2019: findings from the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc7960691`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00516-x`
- PMCID: `PMC7960691`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2019 Hearing Loss Collaborators analysis published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00516-x`, PMCID `PMC7960691`). The canonical source anchor is the JATS XML full text (`pmc_pmc7960691`), whose SHA-256 hash is recorded in `source_snapshot.json`. Because this is a global disease burden synthesis using DisMod-MR 2.1 meta-regression rather than a clinical trial, no trial registry identifier applies.

Table 1 defines the seven mutually exclusive hearing loss severity categories by pure-tone audiometry threshold in the better ear and lists GBD disability weights. Table 2 reports global and WHO regional prevalent cases in millions and age-standardised prevalence rates by severity category in 2019.

## Audited Claims & Verbatim Quotes

The audited claims are the additive severity decompositions in Table 2 at the global and WHO regional levels. Globally, Table 2 prints `403·3` million people with moderate-to-complete hearing loss (`>=35 dB`), decomposed into moderate (`268·8` million), moderately severe (`85·0` million), severe (`19·6` million), profound (`17·3` million), and complete (`12·6` million) hearing loss. For the African, European, Americas, and South-East Asia WHO regions, Table 2 reports all hearing loss (`>=20 dB`) as `136·7`, `194·5`, `215·5`, and `400·0` million, mild hearing loss (`20–34 dB`) as `98·0`, `141·7`, `156·7`, and `296·6` million, and moderate-to-complete hearing loss (`>=35 dB`) as `38·7`, `52·8`, `58·8`, and `103·4` million, alongside the five constituent severity counts for each region.

The Methods note that prevalence models were rescaled so that severity-specific prevalence rates summed to one for each age, year, sex, and location, and explicitly state that regional results are restricted to WHO member states.

## Deterministic Forensic Verification

Three deterministic checks were executed on the Table 2 prevalent case counts (scaled by 10 to integer tenths of a million to preserve the printed 1-decimal precision):

1. `chk-t2-global-modplus-conservation` (`supplement_conservation`, mode `denominator_conservation`). Global moderate (`2,688`), moderately severe (`850`), severe (`196`), profound (`173`), and complete (`126`) cases sum to `4,033` tenths of a million (`403.3` million), matching the printed Global moderate-to-complete total exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-regional-mild-vs-modplus` (`contingency`). Across the African, European, Americas, and South-East Asia regions, Mild (`980, 1,417, 1,567, 2,966`) plus Moderate-to-complete (`387, 528, 588, 1,034`) sum to `1,367`, `1,945`, `2,155`, and `4,000` tenths of a million, matching the printed `>=20 dB` totals exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-regional-five-severities` (`contingency`). Across those same four WHO regions, the five >=35 dB severity categories sum to `38.7`, `52.8`, `58.8`, and `103.4` million, matching each printed Moderate-to-complete regional total exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Small 0.1-million differences appear in three other Table 2 comparisons where 1-decimal rounding of individual components accumulates: Global Mild (`1,167.9`) plus Moderate-to-complete (`403.3`) equals `1,571.2` versus printed `1,571.3` million (`0.006%` difference), Eastern Mediterranean `21.3 + 57.6 = 78.9` versus `78.8` million, and Western Pacific `127.1 + 413.2 = 540.3` versus `540.2` million. All three differences are within the maximum 0.1-million rounding margin of two rounded addends. In addition, the sum of the six WHO regions (`1,565.7` million) is `5.6` million below the Global total (`1,571.3` million), which matches the Methods statement that regional figures exclude non-WHO member territories.

## Falsification Checks & Alternative Explanations

All intervals in Tables 1 and 2 are 95% uncertainty intervals (`95% UI`) constructed from the 25th and 975th ordered draws of 1,000 posterior DisMod-MR 2.1 model runs. Because these are Bayesian posterior draw intervals rather than symmetric Wald intervals, no log-ratio symmetry test applies. The text also states that `74.3%` of all hearing loss cases were mild (`1,167.9 / 1,571.3 = 74.33%`) and that `66.6%` of moderate-to-complete cases were moderate (`268.8 / 403.3 = 66.65%`, consistent with unrounded draw means prior to 1-decimal display rounding).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers internal arithmetic conservation of global and WHO regional prevalent case counts across severity categories in Table 2. It does not re-run DisMod-MR 2.1, MR-BRT sex-splitting, NHANES threshold crosswalks, or 2050 regression forecasts, and does not audit appendix tables. Reference-level DOI checks were not completed due to HTTP 429 during precheck.

# Audit Report: Impact and effectiveness of mRNA BNT162b2 vaccine against SARS-CoV-2 infections and COVID-19 cases, hospitalisations, and deaths following a nationwide vaccination campaign in Israel: an observational study using national surveillance data

- Work ID: `nutr-pmc8099315`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00947-8`
- PMCID: `PMC8099315`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Haas et al. (2021), an observational national surveillance study published in The Lancet evaluating the effectiveness and population-level impact of two doses of the Pfizer-BioNTech BNT162b2 vaccine in Israel from Jan 24 to April 3, 2021. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8099315`, PMCID PMC8099315), recorded with its SHA-256 digest in `source_snapshot.json`. Note that the archived PMC XML already includes a post-publication notice stating that an online correction appeared on July 15, 2021.

The study reports 6,538,911 residents aged 16 years or older, of whom 4,714,932 (72.1%) were fully vaccinated (>=7 days after the second dose) by April 3, 2021. During the study period, the text reports 232,268 total SARS-CoV-2 infections across all ages, 154,648 infections among residents aged 16 years or older, 7,694 COVID-19-related hospitalisations, 4,481 severe or critical hospitalisations, and 1,113 COVID-19-related deaths. Vaccine effectiveness estimates at >=7 days (Table 2, Table 3) and >=14 days (Table 4) are derived from negative binomial regression adjusted for age group, sex, and calendar week.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks were anchored to exact verbatim passages in `PMC8099315_fullText.xml`. First, Table 2 reports unvaccinated COVID-19-related hospitalisations by age group as `2043` (16-44 years), `1687` (45-64 years), and `1826` (>=65 years), followed by an `All ages` total of `5526`; the Results prose repeats `5526 (71·8%)` out of `7694` hospitalised patients, whereas Table 4 reports `5556` for the same unvaccinated `All ages` row. Second, Results paragraph 2 states that among `154 648` infections aged 16 years or older, `31 548 (20·4%)` were in the Arab sector, `24 280 (15·7%)` in the ultra-Orthodox sector, and `98 220 (63·9%)` in the general Jewish sector. Third, Table 1 reports age-stratified census counts (`3 646 848`, `1 764 098`, `1 127 965`) and fully vaccinated counts (`2 290 820 [62·8%]`, `1 408 492 [79·8%]`, `1 015 620 [90·0%]`) summing to `6 538 911` and `4 714 932 (72·1%)`. Fourth, Table 4 reports the same three unvaccinated age-group hospitalisation counts (`2043`, `1687`, `1826`) alongside `All ages` `5556`, and fully vaccinated >=14-day counts (`26`, `74`, `259`) alongside `359`.

## Deterministic Forensic Verification

1. `chk-t2-unv-hosp-margin` (`contingency`): **CONTINGENCY_MARGIN_IMPOSSIBILITY**. Summing the three mutually exclusive, exhaustive >=16 age rows for unvaccinated COVID-19-related hospitalisations in Table 2 gives `2,043 + 1,687 + 1,826 = 5,556`, contradicting the printed Table 2 `All ages` total of `5,526` by 30 cases. The vaccinated row (`33 + 112 + 451 = 596`) reconciles cleanly.
2. `chk-results-sector-sum` (`contingency`): **CONTINGENCY_MARGIN_IMPOSSIBILITY**. Summing the three printed sector infection counts in Results paragraph 2 yields `31,548 + 24,280 + 98,220 = 154,048`, which falls 600 short of the stated `154,648` total. Furthermore, `98,220 / 154,648 = 63.51%` (`63.5%`) and `98,220 / 154,048 = 63.76%` (`63.8%`), neither of which rounds to the printed `63.9%`.
3. `chk-t1-age-coverage` (`contingency`): **REPRODUCED_CLEAN**. Both Table 1 population counts (`6,538,911`) and fully vaccinated counts (`4,714,932`) sum without discrepancy across the three age strata, and all four printed percentages (`62.8%`, `79.8%`, `90.0%`, `72.1%`) reproduce to one decimal place.
4. `chk-t4-unv-hosp-margin` (`contingency`): **REPRODUCED_CLEAN**. Table 4 sums `2,043 + 1,687 + 1,826 = 5,556` for unvaccinated hospitalisations and `26 + 74 + 259 = 359` for vaccinated hospitalisations (>=14 days) with zero discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies behave like isolated numeric transcription errors rather than model-wide calculation issues. In Table 2, `5,526` versus `5,556` is a 30-case difference (0.54% of `5,556`). Using the printed unvaccinated person-day denominator (`120,076,136`), the unadjusted incidence rate is `5,526 / 120,076,136 * 100,000 = 4.602` versus `5,556 / 120,076,136 * 100,000 = 4.627` per 100,000 person-days; both round to `4.6`. Out of `7,694` total hospitalisations, `5,526 / 7,694 = 71.82%` (`71.8%` as printed), whereas `5,556 / 7,694 = 72.21%` (`72.2%`). In Table 4, the authors print the correct sum `5,556` for the exact same unvaccinated cohort. For the sector counts in Results paragraph 2, `31,548 / 154,648 = 20.40%` and `24,280 / 154,648 = 15.70%` match the printed `20.4%` and `15.7%`, and `154,648 - 31,548 - 24,280 = 98,820` (`98,820 / 154,648 = 63.90%`), indicating that `98,220` is a single-digit transposition (`2` for `8`, a 600-case offset) of `98,820`.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`, alternative explanations were checked against Table 2 footnotes and Methods. First, Table 2 defines identical person-day totals for all six outcomes (`88,938,310 + 22,734,104 + 8,403,722 = 120,076,136`) and contains no missing-age footnote for hospitalisations. Second, every other outcome in Table 2 sums exactly across the three age strata (`109,876`, `49,138`, `39,065`, `3,201`, and `715` unvaccinated; `6,266`, `3,632`, `1,692`, `596`, `364`, and `138` vaccinated), and Table 4 prints `5,556` for the identical unvaccinated hospitalisation series. For the sector breakdown, if 600 cases had missing sector data, `31,548 / 154,048 = 20.48%` (`20.5%`), `24,280 / 154,048 = 15.76%` (`15.8%`), and `98,220 / 154,048 = 63.76%` (`63.8%`), none of which matches the printed `20.4%`, `15.7%`, and `63.9%`. Note also one minor rounding discrepancy not separately counted as a check: in Results paragraph 2, `186,109 / 213,919 = 87.00%`, printed as `87.1%`.

## Limitations & Scope of Verdict

This audit is limited to deterministic arithmetic checks on the JATS full-text XML (`PMC8099315_fullText.xml`). Individual-level surveillance data from the Israel Ministry of Health are restricted and were not accessed, so the negative binomial regression coefficients (`adjusted` and `unadjusted` vaccine effectiveness in Tables 2-4) were not re-estimated from microdata. The supplementary appendix was not part of the verified snapshot. Within these boundaries, the two arithmetic discrepancies are confirmed internal contradictions in the archived PMC full text, while the primary age-stratified vaccination and effectiveness findings remain intact.

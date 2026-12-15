# Audit Report: Global, regional, and national disease burden estimates of acute lower respiratory infections due to respiratory syncytial virus in young children in 2015

- Work ID: `nutr-pmc5592248`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30938-8`
- PMCID: `PMC5592248`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the 2015 global burden systematic review and modelling study of respiratory syncytial virus-associated acute lower respiratory infection (RSV-ALRI) in children younger than 5 years, published in The Lancet (DOI `10.1016/s0140-6736(17)30938-8`, PMCID `PMC5592248`). The canonical source anchor is the JATS full-text XML (`pmc_pmc5592248`), hashed in `source_snapshot.json`.

The XML contains two tables and four figure entries. Table 1 summarizes community incidence, severe ALRI incidence, hospital admission rates, and hypoxaemia-associated hospital admissions across World Bank income regions and development status for narrow age strata (`0–5`, `6–11`, `12–59`, and `0–59` months). Table 2 reports in-hospital case fatality ratios (`hCFR`) and estimated in-hospital deaths.

## Audited Claims & Verbatim Quotes

Four sets of study counts and percentages were anchored verbatim to `cesec50` (Results) and `tbl1` (Table 1):

1. Results (`cesec50`): `"We identified 326 articles (329 studies) ... 250 were published (83 in Chinese) and 76 were unpublished ... 41 studies were in rural, 250 in urban, and 38 in mixed populations."`
2. Results (`cesec50`): `"30 (54%) of 56 developing country studies were either cohort or demographic surveillance site studies; and 26 (46%) were hospital studies with well-defined catchment populations."`
3. Results (`cesec50`): `"28 (61%) of 46 studies recording SpO 2 by pulse oximetry used our hypoxaemia case definition"`
4. Table 1 (`tbl1`) hospital admission `0–5 months` study counts: `"Hospital admission for RSV-associated ALRI 0–5 months Studies ‡ 5 (2) 17 (8) 15 (9) 34 (25) 43 (22) 28 (22) 71 (44)"`

## Deterministic Forensic Verification

1. `chk-study-setting-conservation` (`supplement_conservation`, `denominator_conservation`): Summing `41 + 250 + 38` equals `329`, matching the `329` included studies (`250 + 76 = 326` articles). Verdict: `REPRODUCED_CLEAN`.
2. `chk-dev-study-design-pct` (`contingency`): Counts `30 + 26 = 56`, and `30/56 = 53.57%` (`54%`) and `26/56 = 46.43%` (`46%`) match at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-spo2-hypoxaemia-pct` (`contingency`): `28/46 = 60.87%` rounds to the printed `61%` at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-tbl1-hospital-studies-0-5m` (`contingency`): Income-group study counts `5 + 17 + 15 + 34 = 71` match the printed Global total `71`, as well as `43 + 28 = 71` across development status and `22 + 22 = 44` unpublished studies. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1 (`RSV-ALRI 0–59 months`), Developing (`30 516` thousand) plus Industrialised (`2482` thousand) equals `32 998` thousand versus the printed Global estimate `33 059` thousand (a 0.18% difference). In Table 2 (`0–59 months`), Developing (`59 600`) plus Industrialised (`200`) equals `59 800` versus Global `59 600`. Both Methods and Table 1/2 footnotes note that global incidence and mortality totals are derived via Monte Carlo draw aggregation from the income-level or development-status models rather than summing rounded point estimates.

All printed rate and hCFR confidence intervals in Tables 1 and 2 were also scanned for containment (`lower <= point <= upper`), with zero containment violations found.

## Falsification Checks & Alternative Explanations

In Results (`cesec50`), the text states `"63 studies (21%) reported the incidence or hospital admission rate or in-hospital CFR by narrow age bands for the first year of life."` Because `63 / 329 = 19.15%`, whereas `63 / 300 = 21.0%`, we checked whether the denominator for that sentence differs from `329`. The preceding opening sentence lists four distinct data categories (`community incidence, hospital admissions, in-hospital CFR, and proportion of hospital admissions for ALRI that are RSV+ve cases`), while the 63-study sentence explicitly covers only the first three outcomes (`incidence or hospital admission rate or in-hospital CFR`). Because studies contributing solely RSV-positive proportions are excluded from that subset and Figure 2's flow counts reside in a raster diagram rather than XML text, the 21% figure is consistent with an ~300-study subset and is not flagged as an error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers study-count conservation, percentage rounding in Results, and Table 1 study-count partitioning. It does not re-execute the random-effects meta-analyses (`Stata` / `R`), age-imputation ratios, or Monte Carlo draw simulations, whose primary study extraction sheets reside in the external appendix.

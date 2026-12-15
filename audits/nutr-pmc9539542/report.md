# Audit Report: The Lancet Commission on lessons for the future from the COVID-19 pandemic

- Work ID: `nutr-pmc9539542`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01585-9`
- PMCID: `PMC9539542`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines The Lancet Commission report on lessons for the future from the COVID-19 pandemic, published in September 2022 (DOI `10.1016/S0140-6736(22)01585-9`, PMCID `PMC9539542`). The canonical source anchors are the NCBI PMC JATS XML full text (`pmc_pmc9539542`) and two immutable OpenAlex canonical snapshots (`oa_10_1016_s0140_6736_20_31494_x` and `oa_10_1016_j_cub_2016_07_025`), recorded with SHA-256 digests in `source_snapshot.json`.

The Commission report synthesizes epidemiological estimates from the Institute for Health Metrics and Evaluation (IHME), economic growth data from the International Monetary Fund (IMF World Economic Outlook, printed in the report's Table across 21 regions and countries), and 499 references. Because the report is a policy synthesis rather than a clinical trial or regression study, it prints no p values or odds/hazard ratios, so verification focuses on printed numeric ratios, percentages, Table growth differences, and DOI citation provenance.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact XML XPaths in `proof.json`. In Section 2 (`cesec80`), the Zambia serosurvey statement reads `that the case ascertainment rate was only one reported case per 92 actual infections, or 1·1%`; the US mortality statement reads `approximately 3900 deaths attributed to COVID-19 per million people in the United States, or 0·39% of the population`; and the US employment statement reads `Of the 22·1 million job losses in the United States between January and April, 2020, 8·3 million (38%) occurred in the leisure`. Two citation checks anchor References 1 and 5 in `ref-list`.

## Deterministic Forensic Verification

1. `chk-zambia-ascertainment-pct` (`contingency`): `1 / 92 = 1.087%`, rounding cleanly to the printed `1.1%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-us-mortality-pct` (`contingency`): `3900 / 1 000 000 = 0.390%`, matching the printed `0.39%` at two decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-us-leisure-jobs-pct` (`contingency`): `8.3 / 22.1 = 37.56%`, rounding cleanly to the printed `38%`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-ref-sachs-2020` (`citation_forensics`): Reference 1 DOI `10.1016/S0140-6736(20)31494-X` matches OpenAlex metadata for Sachs, Horton, and Bagenal (2020), title Jaccard `1.0`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-ref-jensen-2016` (`citation_forensics`): Reference 5 DOI `10.1016/j.cub.2016.07.025` matches OpenAlex metadata for Jensen (2016), title Jaccard `1.0`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five counted checks reproduce within exact rounding bounds. In addition, an auxiliary check of the Commission's Table (`Actual minus expected growth rate 2019–22` across all 21 WHO regions and countries) confirms that every printed difference matches `actual - projected` within `0.1` percentage point rounding (for example, World `2.0% - 3.5% = -1.5%`; South-East Asia `2.6% - 6.3% = -3.7%`; United States `1.9% - 1.8% = +0.1%`). Similarly, the US public health outlay share (`$104.5 billion / $3.759 trillion = 2.780%`) rounds to the printed `2.8%`, and the Value of a Statistical Life calculation (`70 * 0.39% = 27.3%`) rounds to `27%`.

## Falsification Checks & Alternative Explanations

In Table 1, minor `0.1` percentage-point differences in three rows (African region `1.9 - 3.5 = -1.6` vs printed `-1.5`; Germany `0.1 - 1.3 = -1.2` vs `-1.3`; Italy `-0.3 - 0.7 = -1.0` vs `-0.9`; Taiwan `4.3 - 2.0 = 2.3` vs `2.2`) are consistent with subtracting unrounded IMF growth figures prior to one-decimal display rounding and are not flagged as errors.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the five checked quantitative ratios and cited DOIs in `PMC9539542` alongside manual verification of the 21-row IMF growth table. It does not audit the external IHME infection/mortality models, YouGov survey figures, or the remaining 497 references.

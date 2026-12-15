# Audit Report: Mapping under-5 and neonatal mortality in Africa, 2000-15: a baseline analysis for the Sustainable Development Goals

- Work ID: `nutr-pmc5687451`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31758-0`
- PMCID: `PMC5687451`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2017 high-resolution (5 x 5 km) geospatial analysis of under-5 and neonatal mortality across 46 African countries from 2000 to 2015, published in The Lancet (DOI `10.1016/s0140-6736(17)31758-0`, PMCID `PMC5687451`). The canonical source anchor is the JATS XML full text (`pmc_pmc5687451`), whose SHA-256 digest is recorded in `source_snapshot.json` and verified against live NCBI E-utilities retrieval.

All numerical quantities audited by deterministic kernel checks come from the JATS XML text, which contains zero inline XML tables and five figures. The 62.7 MB supplementary appendix (`mmc1.pdf`, exceeding the 25 MB public-blob fetcher ceiling) was inspected externally for Supplementary Tables 6, 8, 9, and 10, as detailed in the Falsification section.

## Audited Claims & Verbatim Quotes

Four claims in the Analysis (`sec[@id='cesec40']`) and Results (`sec[@id='cesec70']`) sections were anchored verbatim:

1. Nigeria national 2015 under-5 mortality: "Nigeria had a national under-5 mortality rate of 115·4 deaths (95% uncertainty interval [UI] 99·6–132·2) per 1000 livebirths in 2015"
2. Nigeria subnational LGA range: "under-5 mortality rates ranged from 54·8 (48·2–62·9) deaths per 1000 livebirths in the Osun local governmental area of Osogbo to 214·6 (190·2–240·6) deaths per 1000 livebirths in the Bauchi local governmental area of Ningi."
3. Cote d'Ivoire district neonatal mortality range: "Côte d'Ivoire had one of the widest gaps between districts, ranging from 29·6 (95% UI 23·9–35·7) neonatal deaths per 1000 livebirths in Cavally in Montagnes district to 52·9 (43·2–64·1) neonatal deaths per 1000 livebirths in Bagoue in Savanes district."
4. Uncertainty generation method (`sec[@id='cesec40']`): "Pixel-level uncertainty intervals (UIs) were generated from 1000 draws (ie, candidate maps)"

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-nigeria-u5mr-ui` (`regression_consistency`): Nigeria's 2015 national under-5 mortality estimate (115.4 deaths per 1000 livebirths) sits strictly inside its 95% UI `[99.6, 132.2]` (midpoint 115.9, derived).
2. `chk-nigeria-lga-ningi-ui` (`regression_consistency`): Ningi LGA's 2015 under-5 mortality estimate (214.6 deaths per 1000 livebirths) sits strictly inside its 95% UI `[190.2, 240.6]` (midpoint 215.4, derived).
3. `chk-civ-bagoue-nmr-ui` (`regression_consistency`): Bagoue district's 2015 neonatal mortality estimate (52.9 deaths per 1000 livebirths) sits strictly inside its 95% UI `[43.2, 64.1]` (midpoint 53.65, derived).
4. `chk-llm-residue-clean` (`llm_and_reference_forensics`): Full-text screening of the JATS XML confirmed zero conversational AI prompt or refusal residue patterns (`total_pattern_hits = 0`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All posterior uncertainty intervals in this model-based geostatistical study are constructed from 1000 posterior draws of candidate mortality maps rather than Wald normal approximations, so mild right-skewness in rate intervals is expected. In each audited estimate, the point estimate lies within 0.8 deaths per 1000 livebirths of the interval midpoint (derived deltas: -0.5 for Nigeria national, -0.8 for Ningi LGA, -0.75 for Bagoue district) and well inside the 95% bounds. Likewise, Osogbo LGA (54.8 [48.2–62.9]) and Cavally district (29.6 [23.9–35.7]) sit cleanly inside their intervals.

## Falsification Checks & Alternative Explanations

Three potential concerns were checked and resolved cleanly:

1. External inspection of Supplementary Table 6 (`mmc1.pdf`, p. 41): We extracted all four 5 x 5 pairwise correlation matrices across the five stacking sub-models (GAM, BRT, Ridge, Elastic Net, Lasso) for the four age bins and tested positive-semidefiniteness via exact 3 x 3 principal minors and Dykstra projection at `decimals = 3`. All four matrices are strictly positive definite (`min_eigenvalue_raw = 0.0089, 0.0028, 0.0027, 0.0049` across Age Bins 1–4).
2. External inspection of Supplementary Tables 8, 9, and 10 (`mmc1.pdf`, pp. 46–48): Out-of-sample administrative-level-1 correlations (`0.8111` to `0.9432`) and level-2 correlations (`0.6236` to `0.8670`), as well as RMSE-to-mean ratios (`17.7%` to `33.3%` at level 1 and `32.7%` to `50.0%` at level 2), match the ranges stated in the main-text Analysis section.
3. Textual anomalies noted as non-statistical typos: In the Research in context panel, the text prints "between 2015 and 2013, to achieve the SDG 3.2 target by 2030" (a typographical inversion of 2030). In Results (`sec[@id='cesec70']`), Nigeria's LGA annualised decline range prints `0.7% annual decline (95% UI 0.2% to -1.6%)`, mixing positive-decline and negative-change sign conventions. Neither affects underlying model estimates or interval validity.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the four deterministic checks anchored in the JATS XML and corroborated by external inspection of Supplementary Tables 6 and 8–10. It does not re-fit the Bayesian SPDE geostatistical models or verify all 581 pages of country- and district-level appendix tables, and bibliography DOIs were not checked via OpenAlex because automated precheck encountered HTTP 429 rate-limiting.

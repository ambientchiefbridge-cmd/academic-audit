# Audit Report: Global, regional, and national age-sex specific mortality for 264 causes of death, 1980-2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc5605883`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32152-9`
- PMCID: `PMC5605883`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2016 (GBD 2016) cause-of-death systematic analysis published in *The Lancet* (DOI `10.1016/s0140-6736(17)32152-9`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5605883`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study estimates cause-specific mortality and years of life lost (YLLs) for 264 causes across 195 countries and territories from 1980 to 2016 using CODEm, negative binomial models, and the CoDCorrect envelope-reconciliation algorithm. Because tabular intervals represent Bayesian `95% UI` bounds across posterior draws, no uncertainty interval was subjected to frequentist log-ratio symmetry tests.

## Audited Claims & Verbatim Quotes

Five quantitative and textual checks were anchored to Methods (`cesec20`) and Table 2 (`tbl2`). In Methods, the Socio-demographic Index (SDI) revision check reads `"For GBD 2016, the SDI was slightly revised; the correlation of the GBD 2015 and GBD 2016 versions of SDI is 0·977 (p<0·0001)"` across `195` countries and territories. In Table 2, global 2016 all-cause deaths read `54 698·6 (54 028·7 to 55 514·9)` thousand and age-standardised YLL rate reads `22 562·3 (22 192·0 to 22 966·1)` per `100 000`, while the three top-level GBD Level 1 categories report `10 558·0` thousand deaths (`8021·0` YLL rate) for communicable, maternal, neonatal, and nutritional disorders, `39 529·6` thousand deaths (`11 850·1` YLL rate) for non-communicable diseases, and `4611·0` thousand deaths (`2691·2` YLL rate) for injuries.

## Deterministic Forensic Verification

Five deterministic checks were executed by the repository verification kernel.

1. `chk-r-sdi-correlation-nhst` (NHST): Recomputing the two-sided p-value from Pearson `r = 0.977` with `N = 195` (`df = 193`) gives `t = 63.65` and `p < 0.0001`, matching the reported `p<0.0001`. Verdict: clean.
2. `chk-t2-deaths-2016-conservation` (supplement conservation): In tenths of thousands, the three Level 1 2016 death counts (`105 580 + 395 296 + 46 110`) sum to `546 986`, matching `54 698.6` thousand exactly. Verdict: clean.
3. `chk-t2-yll-asr-2016-conservation` (supplement conservation): In tenths per `100 000`, the three Level 1 2016 age-standardised YLL rates (`80 210 + 118 501 + 26 912`) sum to `225 623`, matching `22 562.3` exactly. Verdict: clean.
4. `chk-t2-all-causes-ui` (regression consistency): Global 2016 all-cause deaths (`54 698.6`) lie inside `[54 028.7, 55 514.9]`. Verdict: clean.
5. `chk-llm-residue` (LLM and reference forensics): Full-text XML scanning found zero unedited LLM prompt or refusal artifacts. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Table 2 demonstrates exact CoDCorrect reconciliation across Level 1 aggregates: both all-age deaths (`54 698.6` thousand) and age-standardised YLL rates (`22 562.3` per `100 000`) conserve the sum of their three mutually exclusive components to the tenth decimal, and all-age YLLs (`566 351.5 + 819 437.1 + 200 076.3 = 1 585 864.9` thousand vs printed `1 585 865.0`) and age-standardised death rates (`154.1 + 614.1 + 64.4 = 832.6` vs printed `832.7`) agree within `0.1` rounding. Across all `265` rows of Table 2, zero uncertainty-interval containment violations were observed.

## Falsification Checks & Alternative Explanations

We cross-checked Table 1 (`199` rows of country and UK constituent-nation data-quality star ratings) against the Methods statement `"For locations with a 3-star rating or lower (122 of 195 locations), we used the Uppsala Conflict Data Program"`. Counting Table 1 rows with 0 to 3 stars gives `27 + 44 + 21 + 30 = 122` locations, matching the `122` figure in Methods exactly (while the `4` extra rows beyond `195` correspond to the UK constituent nations England, Northern Ireland, Scotland, and Wales). In Table 3, under-5 cause rows (`Neonates + Post-neonates + 1-4 years`) also sum to the printed `Under-5 totals` within `0.3` thousand rounding.

## Limitations & Scope of Verdict

The clean verdict covers the audited Table 1 star-rating reconciliation, Table 2 Level 1 cause conservation and uncertainty-interval containment, Table 3 under-5 row sums, the SDI correlation NHST check, and full-text residue screening. Individual Level 3 and Level 4 sub-cause models, CODEm covariate inputs, and appendix country tables were not re-estimated.

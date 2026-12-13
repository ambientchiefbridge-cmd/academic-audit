# Audit Report: Impacts of climate change on global agriculture accounting for adaptation.

- Work ID: `appl-pmc12176627`
- Track: `applied-econ`
- DOI: `10.1038/s41586-025-09085-w`
- PMCID: `PMC12176627`
- Journal: Nature (published June 18, 2025; received February 17, 2023; accepted April 29, 2025; 802-day review window)

## Target Work & Canonical Source Anchors

- `pmc_pmc12176627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12176627&retmode=xml` (SHA-256: `3325a351ace5b076ee11dd0012876f0fb8ae1b4fec2e587fa32dd5cbc062bc79`)
- Zenodo data and code landing archive: `https://zenodo.org/records/14511340` (linked to GitLab repository `https://gitlab.com/ClimateImpactLab/cil-ag-replication-package`, CC-BY-4.0 code and projection files; accompanying archived deposit `https://zenodo.org/records/14511339`)

Hultgren et al. (2025) estimate subnational yield response functions for six staple crops (maize, soybean, rice, wheat, cassava, sorghum) using records from 54 countries and 12,658 administrative units (41,186 location-crop pairs; N = 1,245,279 observations in Supplementary Table 1). They project end-of-century crop yield impacts across 24,378 regions using 33 CMIP5 climate models and surrogate models weighted by Surrogate Model Mixed Ensemble (SMME) probabilities and 1,920 econometric Monte Carlo draws per crop, then value calorie losses under a partial social cost of carbon (SCC) framework.

## Audited Claims & Verbatim Quotes

This audit checks three quantitative headline statements against canonical JATS XML text, Supplementary Information files, AgMIP reference literature (Franke et al. 2020), and the public replication repository:

1. End-of-century linear calorie damage slope (`Sec13/p[1]`): "We estimate that the magnitude of impacts to present croplands increases nearly linearly at a rate of -5.54 x 10^14 kcal (P < 0.001, 95% credible interval -5.63 to -5.44 x 10^14 kcal) of calorie production per +1 C in GMST in 2100".
2. Regional process-model benchmark win rate (`Sec2/p[3]`): "Our model outperforms process-based model benchmarks globally across crops and regionally over 81% of crop-country pairs (Supplementary Information, section F and Extended Data Tables 1 and 2)."
3. Yield projection, CO2 fertilization, and partial SCC aggregation (`Sec36/p[1]`): "Crop impacts are aggregated over space using cropped area weights (Supplementary Information, section A), over climate models using surrogate model mixed ensemble61 weights (Supplementary Table 9) and over crops using calorie weights90."

Our comparison also checked Supplementary Tables 1, 9, 10, and 11, Extended Data Tables 1 through 3, and Table 1 against the R and Stata scripts in the public replication archive.

## Deterministic Forensic Verification

Every executable kernel check in `proof.json` reproduces cleanly with zero confirmed anomalies:

1. `fig3d-reexecution-calorie-damage-slope` (`reexecution_sandbox`): `repro.py` executes in an offline sandbox over `data/2095_calorie_loss_flipped-True.csv` (normalized from upstream CRLF to LF for repository line-ending consistency; SHA-256 `218c004f20c0d5042930ab1ccf8155ef834e25db5b988fa3859d762187926c9b`, 9,900 data rows). Applying the declared Supplementary Information section G.1 filter drops 150 rows for `ACCESS1-0` under RCP 8.5 and 150 empty rows for `surrogate_GFDL-ESM2G_06` under RCP 4.5 (zero SMME weight in Table S9), leaving n = 9,600 complete model-draw years. No-intercept OLS of calorie losses on global mean surface temperature anomaly (`anomaly`) yields a slope of `-5.536930 x 10^14 kcal` per +1 C (`SE = 0.048304 x 10^14`, `t = -114.6276`, `df = 9,599`, 95% interval `[-5.6316, -5.4422] x 10^14 kcal/C`). The absolute deviation from the published `-5.54` figure is `0.00307 x 10^14`, within the `0.02` tolerance (`REPRODUCED_CLEAN`). Using the paper's 2015 baseline calorie denominator (`9.444864 x 10^15 kcal`), the slope corresponds to `-5.8624%` of baseline production per C, and the stated daily per-capita conversion checks out (`121 / 0.044 = 2750.00 kcal/day`).
2. `fig3d-regression-parameter-consistency` (`regression_consistency`): Validates the regression tuple `(beta = -5.53693, se = 0.048304, t_stat = -114.6276, df_resid = 9599, ci_low = -5.63, ci_high = -5.44, reported_p = 0.0005)` with tolerance `0.03`, confirming zero internal inconsistencies (`REPRODUCED_CLEAN`).
3. `ed-table2-country-outperformance-ratio` (`contingency`): Verifies `25` outperforming pairs out of `31` overlapping crop-country pairs (`25/31 = 80.65%`, rounding to the reported `81%`) across the national AgMIP comparisons in Extended Data Table 2 (`REPRODUCED_CLEAN`). Comparing against Franke et al. (2020), the national mean R^2 across the 31 pairs is `0.7361` (reported `0.74`) versus `0.3105` (reported `0.31`) for GGCMI, while global correlations (`r = 0.74, 0.59, 0.64`) square to `0.55, 0.35, 0.41` in Extended Data Table 1.
4. Full-table and reference checks: Table S1 counts sum cleanly to 54 countries and 12,658 units (`N = 1,245,279`), Table S9 SMME weights across 33 models sum to `1.000200` (RCP 4.5) and `1.000300` (RCP 8.5), Table 1 adaptation shifts reproduce from R scripts, and all 10 scenarios in Extended Data Table 3 satisfy quantile nesting and consistent `0.45` (`1 - 0.55`) flexible production/trade scaling. Crossref checks over 89 DOIs and PubMed `esummary` checks over 60 PMIDs find 0 retractions (4 non-retracted publisher corrections on `CR7`, `CR28`, `CR38`, `CR45`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two structural choices govern the end-of-century calorie damage estimates. First, removing the incomplete `ACCESS1-0` RCP 8.5 trajectory per Supplementary Information section G.1 changes the sample size from `n = 9,750` to `n = 9,600` and steepens the damage slope from `-5.4104 x 10^14 kcal/C` to `-5.5369 x 10^14 kcal/C` (`-0.1265 x 10^14` shift). Without that documented omission, the regression misses the published `-5.54` value by `0.13 x 10^14 kcal/C`. Second, the post-estimation CO2 fertilization routine `CO2_fertilization()` in `miscutils.R` computes yield adjustments from the `360 ppm` reference concentration relative to `2015` as percentage-point gains: under RCP 8.5 `+6.014` (`C3`) and `+3.558` (`C4`) in 2050, `+9.528` (`C3`) and `+5.014` (`C4`) in 2098; under RCP 4.5 `+4.696` (`C3`) and `+2.949` (`C4`) in 2050, `+6.088` (`C3`) and `+3.634` (`C4`) in 2098. Applying global calorie-area weights (`C3 = 69.27%`, `C4 = 30.73%`) reproduces `All crops` shifts (`+5.259, +8.141, +4.159, +5.334 pp`) and matches 47 of 48 Table S11 crop entries.

Inspection of the Supplementary Information text and tables identified four secondary documentation discrepancies, none of which alters headline conclusions:
- Table S11 prints `-47.1%` for the Rice 2098 `2c` 5th percentile, a single-cell typographical outlier among 48 entries reproduced by `CO2_fertilization()`.
- Supplementary Information section J prose labels the CO2 fertilization adjustments (`9.8%`, `5.2%`, `5.8%`, `3.5%`) as log points, whereas `miscutils.R` computes and adds percentage-point shifts to projected yields.
- Equation D.4 written Wheat temperature cutoffs do not match the cutoffs coded in `set_crop_variables.do` and tabulated in Table S2.
- Appendix K.4.1 text cites `55%` where the corresponding scenario mean equals `57.25%`.

## Falsification Checks & Alternative Explanations

We tested three benign or methodological alternatives against the reproduction findings:
- Model inclusion sensitivity on Fig. 3d: Retaining `ACCESS1-0` RCP 8.5 yields `-5.4104 x 10^14 kcal/C` on `n = 9,750`, falsifying the hypothesis that `ACCESS1-0` inclusion could produce `-5.54 x 10^14`. The documented section G.1 exclusion reproduces `-5.5369 x 10^14`.
- Alternative win-count denominators for Extended Data Table 2: Evaluating nearby numerators out of `31` overlapping pairs yields `77.4%` (`24/31`) and `83.9%` (`26/31`); only `25/31 = 80.65%` rounds cleanly to `81%`.
- Line-ending normalization sensitivity: Running `repro.py` on both the original upstream CRLF CSV and the LF-normalized bundled copy produces identical floating-point regression outputs to all printed digits.

## Limitations & Scope of Verdict

This audit verified canonical JATS XML metadata, Table 1, Extended Data Tables 1 through 3, Fig. 3d CSV microdata, CO2 fertilization R scripts (`R_Figures_Mac.R`, `miscutils.R`, `figures_mac.R`), Stata variable setup scripts (`set_crop_variables.do`), and 89 cited reference DOIs across Crossref and PubMed. Raw subnational yield microdata from the 54 national statistical offices sit outside the public replication archive, so this audit did not re-estimate econometric regressions from raw farm records. The `consigliere` MCP governance server was inactive during this session, so `get_life_context`, `check_authority`, and `log_evidence` could not run. Verification code (`repro.py`) and the bundled CSV projection extract (derived from the CC-BY-4.0 replication package) follow `Apache-2.0`, while this audit report, structured proof metadata, and SVG diagram carry a `CC0-1.0` public domain dedication.

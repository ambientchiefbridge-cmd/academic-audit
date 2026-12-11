# Audit Report: Crowdsourcing to expand HIV testing among men who have sex with men in China: A closed cohort stepped wedge cluster randomized controlled trial.

- Work ID: `clin-pmc6112627`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002645`
- PMCID: `PMC6112627`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6112627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6112627&retmode=xml` (SHA-256: `adbfcdc8f4d1f7a28e79f760730774b5576e8c64c66ee62575af4d2bc18f1e6d`)
- `ctgov_nct02796963` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02796963` (SHA-256: `d344701bebf5d71a059fa3a779ef194e9719fd189c5a9496213991aefe7b65b0`)
- `pmc_s007_data` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6112627.1/pmed.1002645.s007.xlsx` (SHA-256: `0e5a09a4ea72f45440e89d97995c4adbd439f913da572e3cfbb1e7175a62c724`)

Tang et al. (2018) evaluated a crowdsourced HIV testing intervention in a closed-cohort stepped-wedge cluster randomized controlled trial across eight Chinese cities (four from Guangdong province and four from Shandong province) paired into four intervention sequences (`Group 1`: Guangzhou and Yantai, `n = 383`; `Group 2`: Jiangmen and Jinan, `n = 328`; `Group 3`: Zhuhai and Qingdao, `n = 316`; `Group 4`: Shenzhen and Jining, `n = 354`; total enrolled `N = 1,381`). Participants were recruited via Blued from July 29 to August 21, 2016, and surveyed at baseline and four 3-month follow-ups over 12 months. A total of `1,219` participants completed at least one follow-up survey and formed the longitudinal analytic cohort, using log Poisson generalized linear mixed models (GLMMs) with fixed secular time effects and random effects for city and participant. The manuscript was received March 16, 2018, accepted July 26, 2018 (132-day turnaround), and published August 28, 2018, alongside deposited deidentified participant microdata (`S1 Data`, `pmed.1002645.s007.xlsx`).

## Audited Claims & Verbatim Quotes

In Table 1 (`pmed.1002645.t001`), baseline sample sizes are stated as:

> "Characteristics Group 1 ( n = 383) Group 2 ( n = 328) Group 3 ( n = 316) Group 4 ( n = 354) Total ( n = 1,381) Gender Male 364 (95%) 314 (96%) 301 (95%) 334 (94%) 1,313 (95%) Transgender † 19 (5%) 14 (4%)"

For baseline HIV testing history in Table 1 (`pmed.1002645.t001`), the article reports:

> "(57%) 181 (55%) 173 (55%) 217 (61%) 790 (57%) Yes 164 (43%) 147 (45%) 143 (45%) 137 (39%) 592 (43%) Data are n (%). *Group 1: Guangzhou, Yantai; Group 2: Jiangmen, Jinan; Group 3: Zhuhai, Qingdao;"

For primary and secondary follow-up analyses (`pmed.1002645.t002`, `pmed.1002645.t003`, `pmed.1002645.t004`, and `sec009`), the manuscript states:

> "participants) * 1st follow-up 2nd follow-up 3rd follow-up 4th follow-up Group 1 383 19.1 (56/293) 35.4 (99/280) 25.4 (70/276) 32.0 (88/275) Group 2 328 19.7 (55/279) 32.7 (85/260) 29.1 (69/237)"

> "Intervention effect assuming fixed secular trend 1.43 (1.19, 1.73) <0.001 0.016"

> "HIV self-testing 1.89 (1.50, 2.38) <0.001 0.028 HIV facility-based testing 1.00 (0.79, 1.26) 0.99 0.002"

> "Anticipated HIV stigma -0.027 (-0.064, 0.010) 0.15 0.006"

## Deterministic Forensic Verification

Nine deterministic kernel checks were executed against the canonical JATS XML, ClinicalTrials.gov API v2 JSON (`NCT02796963`), and deposited `S1 Data` microdata (`pmed.1002645.s007.xlsx`):

1. **Table 1 contingency conservation (`chk_table1_ever_hiv_contingency`)**: For `Ever tested for HIV`, the `No` row counts across Groups 1–4 (`219 + 181 + 173 + 217`) equal `790`, matching the reported total. However, the `Yes` row counts (`164 + 147 + 143 + 137`) sum to `591`, whereas the published Total column reports `592`. Summing the reported row totals yields `790 + 592 = 1,382`, violating conservation against `N = 1,381` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Cross-checking `Q74` ("Have you ever been tested for HIV") in `S1 Data` (`RAW_DATA`, `1,381` participant rows) yields `164 + 147 + 143 + 137 = 591` (`Yes`) and `790` (`No`), totaling `1,381`.
2. **Table 2 and follow-up proportions (`chk_table2_fu1_contingency`, `chk_reexecution_s1_data`)**: All 16 proportions in Table 2 match their printed fractions to within 0.05 percentage points, and `repro.py` executed in the network-isolated sandbox on `S1 Data` independently recovers `N = 1,381` enrolled participants, `1,219` participants with at least one follow-up survey, `755` unique testers, and exact Group 1–4 counts at follow-ups 1–3 (`56/293` at follow-up 1, etc.).
3. **Tables 3 and 4 ratio CIs and continuous estimates (`chk_table3_primary_rr`, `chk_table4_selftest_rr`, `chk_table4_stigma_md`)**: All nine risk ratios in Table 3 and all nine risk ratios in Table 4 satisfy log-scale CI midpoint symmetry (`asymmetry_z <= 0.1792`) and CI-vs-p decision consistency; the continuous mean differences in Table 4 (including anticipated HIV stigma `-0.027`, 95% CI `-0.064` to `0.010`, `p = 0.15`) are algebraically consistent (`REPRODUCED_CLEAN`).
4. **Trial registry, spreadsheet integrity, and editorial chronology (`chk_registry_nct02796963`, `chk_spreadsheet_s1_data`, `chk_editorial_timeline`)**: `NCT02796963` was prospectively submitted on May 23, 2016 (`-39` days relative to the July 2016 start), lists `1,381` enrolled participants (`1,219` analyzed, ratio `0.8827`), and matches the primary outcome and active-step cell counts in Table 2. `S1 Data` shows zero XML formula overrides, precision anomalies, cloned rows, or terminal-digit heaping divergences (`REPRODUCED_CLEAN`), and the 132-day editorial timeline is valid (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under exact integer conservation for `N = 1,381` (`383 + 328 + 316 + 354`), two mutually exclusive categories (`No` and `Yes`) must satisfy `No + Yes = 1,381`. Since each group's `No` and `Yes` counts sum exactly to that group's column denominator (`219 + 164 = 383`, `181 + 147 = 328`, `173 + 143 = 316`, `217 + 137 = 354`), the unique arithmetic total for `Yes` is `591` (`42.80%`, rounded to `43%`). A reported total of `592` would require either `No = 789` or one group's `Yes` cell to be 1 higher (`165`, `148`, `144`, or `138`), making total enrollment `1,382`. Sensitivity bounds on the primary and secondary outcomes are unaffected by this 1-count baseline total discrepancy: the primary intention-to-treat RR (`1.43`, 95% CI `1.19–1.73`, implied Wald `p = 0.00018`) and secondary HIV self-testing RR (`1.89`, 95% CI `1.50–2.38`) lie far from the null boundary (`1.0`).

Secondary descriptive observations outside the confirmed Table 1 margin error are also documented for completeness. Five integer percentages in Table 1 differ by 0.54 to 0.88 percentage points from standard half-up rounding (such as `38/328 = 11.59%` printed as `11%` and `227/354 = 64.12%` printed as `65%`). In Table 4, three null secondary outcomes with small cluster ICCs (`<0.001`) report Wald-inconsistent non-significant p-values (`Using WeChat`: RR `1.18 [0.51, 2.75]`, reported `p = 0.24` vs. log-CI Wald `p = 0.70`; `Using gay mobile phone apps`: RR `0.95 [0.35, 2.56]`, reported `p = 0.62` vs. Wald `p = 0.92`; `Increased community engagement`: RR `0.97 [0.44, 2.12]`, reported `p = 0.70` vs. Wald `p = 0.94`), none of which alter statistical significance decisions (`p > 0.05`).

## Falsification Checks & Alternative Explanations

Before confirming the Table 1 margin discrepancy, two benign explanations were tested and ruled out. First, missing baseline data or item non-response was ruled out by inspecting Table 1 footnotes (`Data are n (%).*Group 1: Guangzhou, Yantai; Group 2: Jiangmen, Jinan; Group 3: Zhuhai, Qingdao; Group 4: Shenzhen, Jining.`), which report zero exclusions, and by verifying that all other nine baseline variables in Table 1 sum to `1,381`. Second, an alternative subgroup coding or post-enrollment reclassification was ruled out by querying `Q74` directly in the deposited `S1 Data` workbook (`pmed.1002645.s007.xlsx`), which reproduces the exact four group cells (`164, 147, 143, 137`) and exact row total `591` (`591 + 790 = 1,381`), confirming that the published `592` is a `1`-participant arithmetic transcription discrepancy in the Total column rather than a property of the underlying trial cohort.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text, ClinicalTrials.gov `NCT02796963` registry record, supplementary tables (`S1`–`S6 Tables`), statistical supplement (`S4 Text`), and deposited deidentified survey microdata (`S1 Data`, `pmed.1002645.s007.xlsx`). Exact multi-level SAS `PROC GLIMMIX` mixed-effects parameter estimates in Tables 3 and 4 depend on participant-level missingness imputation and cluster random-effects specifications that were evaluated here via log-scale CI consistency and cohort count re-execution rather than SAS software re-estimation; notably, `24` participants appearing in `S1 Data` follow-up 4 (`1,031` total, matching `S6 Table`) were excluded from Table 2 follow-up 4 (`1,007` total, matching `NCT02796963`), consistent with the protocol's exclusion of post-seroconversion respondents from subsequent primary-outcome follow-ups. The confirmed finding is strictly limited to the Table 1 baseline `Ever tested for HIV` Total column conservation error (`592` reported vs. `591` actual, `790 + 592 = 1,382 != 1,381`) and implies no inference of personal intent and no change to the trial's primary efficacy findings.

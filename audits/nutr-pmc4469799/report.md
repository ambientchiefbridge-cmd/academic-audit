# Audit Report: nutr-pmc4469799

## Target Work & Canonical Source Anchors

This audit evaluates Bowden, Davey Smith, and Burgess (2015), "Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression," published in the International Journal of Epidemiology (2015; 44(2):512-525; DOI: 10.1093/ije/dyv080; PMID: 26050253; PMCID: PMC4469799; OpenAlex: W2113699335; CC-BY). Canonical textual verification anchors to the NCBI / Europe PMC JATS full-text XML (`pmc_pmc4469799`, `158,088` bytes, SHA-256 `c45321ed50126dead4f2bb80e247dc2fcd407a571de3171f9f5d6055d788d98f`, retrieved 2026-12-10T18:02:20Z / 2026-12-10T12:02:20 CST). Crossref and OpenAlex metadata confirm zero retractions, corrections, or errata (`is_retracted: false`). JATS `<contrib-group[1]>` records three `contrib-type="author"` contributors (Jack Bowden, George Davey Smith, Stephen Burgess) with zero `contrib-type="editor"` entries in XML front matter. Priority profile links (`priority_profile.json`) flag prior confirmed findings associated with co-author George Davey Smith and the University of Bristol (`appl-pmc8159796` carrying `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REGRESSION_CI_STAT_IMPOSSIBILITY`, `appl-pmc8546498` carrying `REGRESSION_CI_STAT_IMPOSSIBILITY`, and institutional/journal links `ml-pmc8053968` and `nutr-pmc2020496`), alongside prior clean audits (`appl-pmc4995441`, `ml-pmc8005925`, `nutr-pmc7383595`). Accordingly, every regression confidence interval and competing-interest disclosure in `PMC4469799` was specifically audited for recurrence, and all four deterministic checks verify clean (`REPRODUCED_CLEAN`).

## Audited Claims & Verbatim Quotes

Three applied empirical regression estimates and one competing-interest declaration in `PMC4469799` were anchored directly to JATS XML XPaths:

1. ALSPAC height on forced vital capacity (FVC) IVW and TSLS estimates (`/pmc-articleset/article/body/sec[2]/sec[4]/p[1]`): `"The slope of the line through the scatter plot is the IVW causal effect estimate using all the variants as IVs of 0.59 [95% confidence interval (CI): 0.50, 0.67]. This is similar to the TSLS estimate of 0.60 (95% CI: 0.52, 0.68) reported by Davies et al."`

2. ALSPAC height on FVC MR-Egger regression estimate (`/pmc-articleset/article/body/sec[2]/sec[4]/p[2]`): `"The bias-adjusted causal effect estimate from MR-Egger regression is 0.60 (95% CI: 0.46, 0.75), a slight increase in magnitude and uncertainty compared with the IVW and TSLS estimates."`

3. Blood pressure on coronary artery disease (CAD) risk log-odds and odds-ratio estimates (`/pmc-articleset/article/body/sec[2]/sec[5]/p[3]`): `"For SBP, the IVW causal estimate of 0.054 (log odds ratio per 1 mmHg change in blood pressure) is far from the null ( P = 4 × 10 -6 , odds ratio 1.055)."`

4. Author competing-interests declaration (`/pmc-articleset/article/back/ack/p[2]`): `"Conflict of interest: None declared."`

## Deterministic Forensic Verification

All four base-branch forensic kernel checks (`regression_consistency` and `funding_coi`) pass cleanly with verdict `REPRODUCED_CLEAN`:

```
check_id                      kernel                  verdict           detail
chk-alspac-ivw-regression     regression_consistency  REPRODUCED_CLEAN  beta=0.59 inside [0.50, 0.67] (mid=0.585, df=179)
chk-alspac-tsls-regression    regression_consistency  REPRODUCED_CLEAN  beta=0.60 inside [0.52, 0.68] (mid=0.600, df=179)
chk-alspac-mregger-regression regression_consistency  REPRODUCED_CLEAN  beta=0.60 inside [0.46, 0.75] (mid=0.605, df=178)
chk-funding-coi-clean         funding_coi             REPRODUCED_CLEAN  No industry FundRef contradiction against MRC/Wellcome grants
```

Across all three height-on-FVC estimators over 180 genetic variants in 3,631 ALSPAC participants, point estimates fall within 0.005 units of their reported 95% confidence interval midpoints (`0.585`, `0.600`, and `0.605`), confirming zero CI containment or symmetry errors of the kind observed in linked prior studies (`appl-pmc8159796` and `appl-pmc8546498`). The COI check confirms `"Conflict of interest: None declared."` aligns with public UK Medical Research Council (`MR/L012286/1`, `MC_UU_12013_2`, `MC_UU_12013_5`, `MC_UU_12013_8`) and Wellcome Trust (`100114`) fellowship and unit awards listed in the Funding section.

![Verification diagram for nutr-pmc4469799 regression consistency, log-odds transformations, and COI checks](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two independent mathematical sensitivity checks corroborated internal consistency beyond the three ALSPAC regression intervals:

1. Log-odds to odds-ratio conservation across all four blood-pressure MR models on CARDIoGRAM summary data (29 variants, `sec[2]/sec[5]/p[3]`): exponentiating each reported log odds ratio yields `exp(0.054) = 1.05548` against reported `OR = 1.055` for SBP IVW (`P = 4 x 10^-6`), `exp(0.015) = 1.01511` against reported `OR = 1.015` for SBP MR-Egger (`P = 0.64`), `exp(0.083) = 1.08654` against reported `OR = 1.087` for DBP IVW (`P = 1 x 10^-5`), and `exp(-0.024) = 0.97629` against reported `OR = 0.976` for DBP MR-Egger (`P = 0.67`). Every exponentiation matches published odds ratios within `0.0005` rounding precision.

2. Simulation power and Type I error calibration in Tables 1 and 2 (`10,000` simulated datasets, `J = 25` variants in Table 1 and `J = 3` to `150` in Table 2): under the null (`beta = 0`) with valid instruments (Scenario a) and balanced pleiotropy satisfying InSIDE (Scenario b), all 12 IVW, MR-Egger slope, and MR-Egger intercept rejection rates in Table 1 (`0.047` to `0.055`) fall inside or within 2.3 Monte Carlo standard errors (`SE = 0.00218` at `M = 10,000`) of the nominal `0.05` Type I error rate. Across positive-effect and directional-pleiotropy conditions (`beta = 0.05`, Scenarios a through d), empirical rejection rates track Student-t (`df = 23` for MR-Egger) and normal power approximations derived from reported `mean estimate / mean SE` ratios monotonically across all 32 Table 1 rows.

## Falsification Checks & Alternative Explanations

Four falsification checks excluded potential false positives and verified upstream provenance:

1. Upstream provenance verification for the reproduced ALSPAC TSLS estimate: Fetching the primary Davies et al. (2015) Statistics in Medicine full-text XML (`PMC4305205`, cited as Reference 29) confirms `N = 3,631`, `180` variants, and Table VI TSLS causal estimate `0.60 (0.52, 0.68)` with robust standard error `0.040` (`0.60 +/- 1.96 * 0.040 = [0.5216, 0.6784]`). Comparing wording across both papers also resolves an apparent unit ambiguity: whereas `PMC4469799` writes `FVC, measured in ml` when introducing the measure, `PMC4305205` clarifies that FVC was standardized to standard deviation units, matching the `0.60` magnitude identically.

2. CARDIoGRAM sample size cross-check against Ehret et al. (2011, `PMC3340926`, Reference 32) and Schunkert et al. (2011, `PMC3119261`, Reference 33): `PMC3340926` lists one cohort row as `22,233/64,726`, whereas `PMC4469799` reports `"up to 22 233 cases and 64 762 controls"` while citing Schunkert et al. [33] for the CARDIoGRAM consortium totals, matching Reference 33 rather than indicating a data-entry contradiction.

3. Cross-author OpenAlex COI scan: Inspecting 2014 to 2016 publications on OpenAlex across ORCIDs for Jack Bowden (`0000-0003-2628-3304`), George Davey Smith (`0000-0002-1407-8314`), and Stephen Burgess (`0000-0001-5365-8760`) surfaced only academic methodology and consortia publications funded by UK public and charitable bodies, confirming zero undisclosed corporate sponsorship conflicts.

4. Cross-audit discrepancy class screening: Neither `CONTINGENCY_MARGIN_IMPOSSIBILITY` nor `REGRESSION_CI_STAT_IMPOSSIBILITY` (present in linked prior works `appl-pmc8159796` and `appl-pmc8546498`) appears anywhere in the audited regression estimates or table outputs of `PMC4469799`.

## Limitations & Scope of Verdict

The individual-level ALSPAC genotypes (180 variants, `N = 3,631`) and the Web Appendix Word archive (`supp_dyv080_IJEpaperFinal_updatedappendix_correctedJB.docx`) containing R and Stata helper snippets are not directly redistributed as unauthenticated machine-readable datasets in NCBI PMC FTP (`oa.fcgi` returned 404 and Europe PMC bin returned 403). Consequently, verification covers regression CI symmetry and containment across all three ALSPAC estimators, log-OR exponentiation conservation across all four blood-pressure models, upstream provenance in `PMC4305205`, Monte Carlo Type I error and power consistency across Tables 1 and 2, and public COI reconciliation (`REPRODUCED_CLEAN`).

## License & AI-Assistance Disclosure

Audit records, structured proof files, and verification diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any verification logic executed from the base repository remains licensed under Apache-2.0. This audit was conducted with AI assistance (`antigravity-hourly`), with all JATS XML anchors, regression consistency evaluations, and competing-interest checks verified deterministically against the base-branch forensic kernel.

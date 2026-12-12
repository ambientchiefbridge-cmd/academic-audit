# Forensic Statistical and Re-Execution Audit: PMC9812321

## Target Work & Canonical Source Anchors

Target work appl-pmc9812321 is "Did Massachusetts COVID-19 vaccine lottery increase vaccine uptake?" by Yeunkyung Kim, Jihye Kim, and senior author Yue Li, published in PLOS ONE on 2023-01-04 (DOI 10.1371/journal.pone.0279283; PMCID PMC9812321; OpenAlex W4313543627; received 2022-04-04, accepted 2022-12-02, turnaround 242 days; CC-BY-4.0 license). The JATS XML lists three `contrib-type="author"` contributors and one `contrib-type="editor"` handling editor, Jennifer Annette Campbell (Medical College of Wisconsin). Crossref lists no post-publication correction or update notices (`update-to: None`, `updated-by: None`).

Canonical source anchors verified via SHA-256 (audit completed 2026-12-11T23:12:00-06:00 CST):
1. Primary full-text JATS XML (`PMC9812321`), SHA-256 `bf260e192560b3db3803c0025ad40b4815db1ca9d5ced9585a1961adb6dcb2ab`.
2. Open-access CC-BY-4.0 Supporting Information workbook `pone.0279283.s001.xls` (`958,976` bytes, SHA-256 `6f05fe2696570fb1d2499c415f7b132a64a84e5976e574bcb487ea0302c51405`), parsed across all 740 state-day rows and 84 columns into pure-LF UTF-8 extract `data/ma_lottery_state_day_did.csv` (SHA-256 `564e08951b7954fa406413f6c93cca927f00d5e126ce40dabbdf1ca811fd5d43`).

Priority profiling flagged four same-journal confirmed findings in PLOS ONE (`clin-pmc5884496`, `nutr-pmc6730869`, `psyc-pmc13422854`, and `psyc-pmc7790395`) involving regression CI-versus-estimate mismatches, p-value threshold flips, and contingency margin impossibilities. We specifically tested those failure classes here using `regression_consistency`, `contingency`, and full dataset re-execution.

## Audited Claims & Verbatim Quotes

Sample balance and exposure structure (`/pmc-articleset/article/body/sec[2]/sec[1]/p[2]`):

> Each of the five states contributed 148 days (March 6 to July 31) of a daily report on cumulative number of people who received vaccine, thus comprising 740 state-days as the total sample size.

Primary statistical model (`/pmc-articleset/article/body/sec[2]/sec[3]/p[1]` and `p[3]`):

> The effect of Massachusetts lottery program on the daily cumulative number of vaccinations was estimated using a negative binomial regression model with exposure of the number of state population and a log link function.

> All results are reported as incidence rate ratios (IRRs). Data were analyzed using Stata version 16 (StataCorp) [ 14 ]. A two-sided p < 0.05 was considered statistically significant.

Headline Table 3 findings (`/pmc-articleset/article/body/sec[3]/p[3]`):

> Table 3 shows the results of multivariable state-day level DID estimates of Massachusetts COVID-19 vaccine lottery on the number of vaccinations. After controlling for state-level covariates and day effects, Massachusetts COVID-19 vaccine lottery was not associated with a significant increase in the number of adults aged 18 to 64 who were fully vaccinated or received at least one dose of the vaccine, compared with other adjacent states [Full dose, IRR: 1.04, 95% confidence interval (CI): 0.97 to 1.11, P > 0.05; At least one dose, IRR: 0.99, 95% CI: 0.93 to 1.06, P > 0.05].

![DID Reproduction and Sensitivity](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All four verification checks in `proof.json` return `REPRODUCED_CLEAN`, supporting an overall verdict of `REPRODUCED_CLEAN`.

1. Sandboxed NB2 Re-execution (`reexecution_sandbox`): Running `repro.py` on `data/ma_lottery_state_day_did.csv` (`n = 740` rows, zero excluded observations) using exact Equation (1) (`Log(Y_sd) = b0 + b1*MA + b2*Post + b3*(MA*Post) + no_english + non_hispanic_white + median_hh_income + Day`, `log(population)` offset, OIM Hessian standard errors) reproduces every published IRR and 95% CI in Table 3 to two decimal places across both outcomes. For `complete_18_64` (Full dose), `MA x Post` yields IRR `1.0360` (`95% CI: 0.9682 to 1.1085`, `p = 0.3055`), `MA` yields `1.0092` (`0.8288 to 1.2289`), `Post` yields `0.5635` (`0.5376 to 0.5907`, `p < 0.001`), and `Day` yields `1.0196` (`1.0191 to 1.0202`, `p < 0.001`). For `administered_dose1_recip_18_64` (At least one dose), `MA x Post` yields IRR `0.9945` (`95% CI: 0.9291 to 1.0646`, `p = 0.8749`), `MA` yields `1.0364` (`0.8501 to 1.2636`), `Post` yields `0.5904` (`0.5624 to 0.6197`, `p < 0.001`), and `Day` yields `1.0143` (`1.0137 to 1.0148`, `p < 0.001`).
2. Regression CI and Estimate Consistency (`regression_consistency`): All 14 parameter rows across both columns of Table 3 satisfy log-scale symmetry and containment under `verify_regression_parameter` with zero anomalies (`Full dose MA x Post`: lower implied SE `0.0356`, upper `0.0332`; `One dose MA x Post`: lower `0.0319`, upper `0.0349`).
3. State-Day Allocation Conservation (`contingency`): Table 2 period counts (`101` pre-announcement days from March 6 to June 14, 2021 plus `47` post-announcement days from June 15 to July 31, 2021) sum cleanly across MA, CT, RI, NJ, and VT (`148` per state; `505` pre and `235` post; `740` total), and all 20 state-level Census demographic cells and population denominators in Table 2 match `pone.0279283.s001.xls` identically.

## Counterfactual Mechanism & Sensitivity Analysis

To test whether the null finding in Table 3 depends on unclustered standard errors, cumulative-count autocorrelation, or scalar time-trend specification, `repro.py` and companion checks evaluated four sensitivity models on the same 740 rows:
1. State-clustered standard errors (`5` state clusters) under Equation (1): `MA x Post` remains non-significant for both Full dose (`IRR = 1.0360`, `95% CI: 0.9653 to 1.1118`, `p = 0.3266`) and At least one dose (`IRR = 0.9945`, `95% CI: 0.9252 to 1.0691`, `p = 0.8822`).
2. Replacing scalar `Day` and `Post` with `147` daily fixed-effect indicators (`i.day`): unclustered OIM SEs shrink for Full dose (`IRR = 1.0357`, `95% CI: 1.0147 to 1.0571`, `p = 0.0008`), reflecting severe within-state serial correlation across cumulative totals, whereas clustering standard errors by state yields `95% CI: 0.9671 to 1.1090` (`p = 0.3157`, null). For At least one dose with day fixed effects, `MA x Post` is `0.9944` (`p = 0.6201` OIM; `p = 0.8835` state-clustered).
3. Modeling incident daily vaccinations (`daily_complete_18_64` and `daily_administered_dose1_18_64`) instead of cumulative totals produces non-significant interaction IRRs below 1.0 (`0.8456`, `p = 0.3065` OIM, `p = 0.0707` state-clustered; one dose `0.8111`, `p = 0.1578` OIM, `p = 0.2535` state-clustered).
4. Re-estimating Equation (1) on total 18+ vaccinations (`series_complete_18plus`) also yields a null interaction (`IRR = 1.0317`, `95% CI: 0.9695 to 1.0979`, `p = 0.3245`).

## Falsification Checks & Alternative Explanations

We checked three reporting ambiguities in the manuscript against the underlying `pone.0279283.s001.xls` dataset:
1. Abstract and Methods Covariates prose write "day fixed-effects," whereas Equation (1) specifies linear `+ b5 * Day_d` and Table 3 displays a scalar `Day` row (`1.02` and `1.01`, labeled `p < 0.001`) alongside `Post` (`0.56` and `0.59`, labeled `p < 0.001`, which would be collinear with full day dummies). The regression tables match Equation (1) verbatim.
2. Table 3 caption reads "among adults 18 years or older," whereas Abstract, Methods, Results prose, and Equation (1) estimation (`1.0360` vs. `1.0317` for `series_complete_18plus`) prove Table 3 analyzed the `18-64` columns (`complete_18_64` and `administered_dose1_recip_18_64`).
3. Table 3 footnote misprints "March 6 to July 31, 2020" for `2021`. In `pone.0279283.s001.xls` and Table 1, all dates fall in 2021, and all five lottery schedule rows in Table 1 match actual 2021 Thursdays and Mondays.

## Limitations & Scope of Verdict

Because `complete_18_64` and `administered_dose1_recip_18_64` are monotonically increasing cumulative counts across five states (`N = 5` clusters, fully saturated by the intercept, `MA` indicator, and three time-invariant Census covariates), conventional OIM standard errors overstate precision, and extrapolating an exponential linear `Day` trend produces the artificial `Post < 1` step (`0.56` and `0.59`). Nonetheless, the published numbers reproduce Equation (1) cleanly on the public dataset, and valid cluster-adjusted and daily-dose specifications agree with the paper's null conclusion.

## License & AI-Assistance Disclosure

Audit records, source snapshots, extracted CSV datasets, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Reproduction and verification scripts (`repro.py`) are licensed under Apache-2.0. Verification checks, re-execution modeling, and bundle preparation were assisted by the `antigravity-hourly` automated audit workflow.

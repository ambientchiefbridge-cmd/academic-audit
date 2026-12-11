# Audit Report: appl-pmc6364292

## Target Work & Canonical Source Anchors

This audit examines Millett, Peters, and Woodward (2018), "Sex differences in risk factors for myocardial infarction: cohort study of UK Biobank participants," published in The BMJ (`DOI: 10.1136/bmj.k4247`, `PMCID: PMC6364292`, `PMID: 30404896`, OpenAlex `https://openalex.org/W2900295033`, `CC BY 4.0`). All checks anchor to the live NCBI Entrez PMC JATS XML (`PMC6364292_fullText.xml`, `97,435` bytes, SHA-256 `c66343e9d43c0903cdc29da41c1ea7e20e729965e5bfc5c9417f3c9fd031d2c5`, retrieved `2026-12-11T07:00:39Z` / `2026-12-11 01:00:39 CST`). JATS front matter records acceptance on `2018-09-25` and electronic publication on `2018-11-07`, with three `contrib-type="author"` entries (`Elizabeth R. C. Millett`, corresponding author `Sanne A. E. Peters`, and `Mark Woodward`) and zero handling editors (`editors: []`).

Live OpenAlex (`is_retracted: false`, `430` citations), Crossref (`update-to: null`, `updated-by: null`), and PubMed efetch for `PMID 30404896` (`0` `CommentsCorrections` entries; grants `MC_PC_17228`, `MC_QA137853`, and `MR/P014550/1`) confirm no retractions, expressions of concern, or published corrections. Priority profiling reports `priority_score: 25.35` (`cited_by_count: 256` in catalog) with `confirmed_links: []` and one prior clean link (`clean_links`) via co-author Mark Woodward to `appl-pmc4995441` (`REPRODUCED_CLEAN`, Lancet 2016 individual-participant-data BMI meta-analysis). Four other catalog links (`nutr-pmc5922487`, `clin-pmc13735262`, `ml-pmc7615769`, `nutr-pmc7351876`) have no prior audits under `audits/`.

## Audited Claims & Verbatim Quotes

Six deterministic checks anchor directly to verbatim strings in `PMC6364292_fullText.xml`:

1. Cohort size and incident MI sex breakdown (`//table-wrap[@id='tbl1']`): `"Women (n=263 323) Men (n=208 675) Incident myocardial infarction during follow-up, No (% of total MIs) 1 463 (28.8) 3 618 (71.2)"`, excluding `64` withdrawals and `30,566` prior-CVD participants from `502,628` enrolled UK Biobank individuals.
2. Baseline American Heart Association hypertension categories (`//table-wrap[@id='tbl1']`): `"Normal 53 770 (20.5) 17 316 (8.3) Elevated 34 192 (13.0) 23 256 (11.2) Stage 1 hypertension 115 930 (44.1) 103 317 (49.6) Stage 2 hypertension 58 707 (22.4) 64 278 (30.9)"`.
3. Baseline smoking status (`//table-wrap[@id='tbl1']`): `"Never smoker 157 200 (60.0) 104 720 (50.5) Former smoker 81 611 (31.2) 76 922 (37.1) Current smoker 23 083 (8.8) 25 776 (12.4)"`.
4. Adjusted Poisson incidence rates and difference of rate differences (`//table-wrap[@id='tbl2']`): `"Never smoker 6.09 (5.62 to 6.55) 19.84 (18.79 to 20.90) ... Current smoker 21.01 (18.61 to 23.41) 44.06 (40.83 to 47.29) −9.29 (−13.49 to −5.10)"` per `10,000` person-years.
5. Cox women-to-men ratio of hazard ratios for type 1 diabetes (`//p[contains(.,'women with type 1 diabetes had more than eight times')]`): `"women with type 1 diabetes had more than eight times the risk of MI (hazard ratio 8.18, 95% confidence interval 5.20 to 12.86; fig 1), almost three times the hazard ratio in men (2.81, 1.82 to 4.33; fig 1; ratio of hazard ratios 2.91, 1.56 to 5.45; fig 2)."`
6. ICMJE disclosure and grant support (`//fn-group`): `"MW does consultancy for Amgen outside the submitted work"` paired with `"SAEP is supported by a UK Medical Research Council skills development fellowship (MR/P014550/1). MW is supported by a National Health and Medical Research Council fellowship (APP108026)."`

## Deterministic Forensic Verification

All six base-branch checks verify cleanly with overall verdict `REPRODUCED_CLEAN`:

```
check_id                               kernel                 verdict           summary
chk-tbl1-mi-sex-contingency            contingency            REPRODUCED_CLEAN  N=471998, 5081 MIs (28.8% W, 71.2% M), chi2=1517.5826
chk-tbl1-aha-htn-contingency           contingency            REPRODUCED_CLEAN  complete-case N=470766 (8 cell % exact), chi2=15669.7817
chk-tbl1-smoking-contingency           contingency            REPRODUCED_CLEAN  complete-case N=469312 (6 cell % exact), chi2=4540.1563
chk-tbl2-current-smoking-drd-regression regression_consistency REPRODUCED_CLEAN DRD=-9.29, SE=2.1403, CI [-13.4849, -5.0951]
chk-t1dm-log-rhr-regression            regression_consistency REPRODUCED_CLEAN  log(RHR)=1.0682, SE=0.3198, CI [0.4414, 1.6950]
chk-coi-and-funding-clean              funding_coi            REPRODUCED_CLEAN  ICMJE Amgen consultancy, MRC & NHMRC grants verified
```

Every baseline exclusion (`502,628 - 64 - 30,566 = 471,998`) equals `263,323` women (`55.789%`, reported `56%`) plus `208,675` men (`44.211%`). Incident MIs sum identically (`1,463 + 3,618 = 5,081`), with exact single-decimal shares (`28.794% -> 28.8%` women; `71.206% -> 71.2%` men). Across all three `contingency` checks, every percentage matches integer numerator-to-denominator arithmetic to 1 decimal place with `anomalies: []` and `chi2_uncorrected = 0.0` (`p = 0.0`). In [proof.json](proof.json), `verify_regression_parameter` confirms exact CI symmetry on both the additive Table 2 Poisson difference-of-rate-differences scale and the log-hazard Cox interaction scale, while `verify_undisclosed_coi` finds zero funding or competing-interest omissions.

![Verification Summary Diagram for appl-pmc6364292](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Secondary checks across every full table and printed ratio confirm uniform internal consistency across `PMC6364292`:

1. Table 2 exhaustive DRD conservation: Across all `15` non-reference rows of Table 2 (`AHA` stages `3` rows, smoking status `2`, smoking intensity `3`, diabetes `2`, body mass index `2`, atrial fibrillation `1`, Townsend thirds `2`), subtracting the men's adjusted rate difference from the women's adjusted rate difference equals the printed `Difference of rate differences` within `+/- 0.01` per `10,000` person-years (for example, elevated blood pressure `(7.07 - 4.32) - (15.04 - 16.88) = +4.59` vs `+4.59`; `10-19` cigarettes daily `(21.33 - 5.70) - (49.95 - 18.99) = -15.33` vs `-15.34`; type 1 diabetes `(64.92 - 7.95) - (61.92 - 22.06) = +17.11` vs `+17.11`). Combining the four printed 95% confidence interval widths in quadrature reproduces every DRD confidence interval width within `0.02` (quadrature SE within `0.02` of printed CI-implied SE on every row).
2. Cox RHR ratio and variance reconstruction: Across all six body comparisons reporting `HR_women`, `HR_men`, and `RHR` (elevated hypertension on drugs `3.65 / 1.75 = 2.086` vs `2.08`; current smoking `3.46 / 2.23 = 1.552` vs `1.55`; type 1 diabetes `8.18 / 2.81 = 2.911` vs `2.91`; type 2 diabetes `1.96 / 1.33 = 1.474` vs `1.47`; atrial fibrillation `1.54 / 1.35 = 1.141` vs `1.14`), combined log-SEs `sqrt(SE_w^2 + SE_m^2)` match the printed RHR 95% CI log-SEs to `<= 0.0013` (`0.2651` vs `0.2647`, `0.0846` vs `0.0833`, `0.3198` vs `0.3191`, `0.1220` vs `0.1218`, `0.3105` vs `0.3100`).
3. Subgroup additivity in Table 1: Current-smoker daily intensity strata sum to exact current-smoker totals (`4,241 + 7,953 + 5,200 + 5,689 = 23,083` women; `2,571 + 6,262 + 6,961 + 9,982 = 25,776` men), and type 2 diabetes treatment rows sum to exact type 2 diabetes totals (`3,497 + 4,000 + 492 + 642 = 8,631` women; `4,275 + 6,018 + 670 + 889 = 11,852` men).

## Falsification Checks & Alternative Explanations

Adversarial falsification tested two potential surface anomalies and verified benign origins for both:

1. Two apparent log-CI asymmetries among `34` printed HRs, RHRs, and incidence rates: Every single one of the `34` estimates lies inside its 95% CI bounds, with `32` intervals showing `<= 11.1%` left-vs-right log-SE difference. Only overall women-to-men MI HR (`0.37`, 95% CI `0.35 to 0.40`, implied `se_lo = 0.0284`, `se_hi = 0.0398`, `33.5%` asymmetry) and per-unit Townsend score HR in women (`1.03`, 95% CI `1.02 to 1.05`, `se_lo = 0.0050`, `se_hi = 0.0098`, `65.4%` asymmetry) appear skewed at 2-decimal precision. Grid search over unrounded 2-decimal rounding pre-images yields `167` exact witnesses for the overall HR (for example `0.373`, `SE = 0.035` -> `[0.3483, 0.3995]`, rounding to `0.37 [0.35 to 0.40]`) and `118` exact witnesses for Townsend HR in women (for example `1.0335`, `SE = 0.0064` -> `[1.0206, 1.0465]`, rounding to `1.03 [1.02 to 1.05]`), confirming normal two-decimal truncation rather than model miscalculation.
2. Mixed missing-data denominators in Table 1: For ethnicity (`248,045 + 14,050 = 262,095` women; `195,990 + 11,302 = 207,292` men), printed percentages divide by total enrolled sex cohorts (`94.2% + 5.3% = 99.5%` in women; `93.9% + 5.4% = 99.3%` in men, omitting missing responses), whereas hypertension (`262,599` W / `208,167` M), smoking status (`261,894` W / `207,418` M), Townsend thirds (`263,006` W / `208,402` M), and BMI overweight/obesity (complete-case denominator windows `[261,792, 262,308]` W and `[206,919, 207,335]` M) divide by non-missing variable totals (`<1%` missingness, matching `[P017]`). Every cell count and percentage is internally consistent under the corresponding denominator convention.

## Limitations & Scope of Verdict

UK Biobank participant-level records (Application `2495`) are restricted under UK Biobank Data Sharing governance (`No additional data are available`), and supplementary tables 1-9 (`mile045856.ww1.pdf`) were not fetched as raw binaries outside the canonical JATS XML. Accordingly, this audit does not re-execute individual-level Cox or Poisson regressions or multiple imputation (`20` chained-equation iterations for cigarette count). Within the verified surface of canonical JATS XML (`PMC6364292_fullText.xml`), Table 1 and Table 2 conservation, Cox and Poisson CI algebra, and ICMJE/grant disclosures, all deterministic checks pass cleanly with verdict `REPRODUCED_CLEAN`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), canonical snapshot (`source_snapshot.json`), structured witness (`proof.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification kernel scripts under `tools/` remain licensed under `Apache-2.0`. Automated extraction, statistical checks, and draft composition were assisted by `antigravity-hourly`, with every quote anchor and kernel output verified deterministically.

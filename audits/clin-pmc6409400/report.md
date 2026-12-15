# Audit Report: Physiological, hyaluronan-selected intracytoplasmic sperm injection for infertility treatment (HABSelect): a parallel, two-group, randomised trial

- Work ID: `clin-pmc6409400`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32989-1`
- PMCID: `PMC6409400`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the HABSelect parallel-group randomised trial comparing physiological hyaluronan-selected ICSI (PICSI) against standard ICSI across 16 UK assisted-conception units, published in The Lancet in February 2019 (DOI `10.1016/s0140-6736(18)32989-1`, PMCID `PMC6409400`). The canonical source anchored in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc6409400`). Between Feb 1, 2014, and Aug 31, 2016, 2772 couples were randomised (1387 PICSI, 1385 standard ICSI); after excluding six ineligible couples post-randomisation and 14 lost to follow-up, 2752 couples (1381 PICSI, 1371 ICSI) entered the primary analysis. The trial was prospectively registered with ISRCTN (`ISRCTN99214271`, registered Aug 8, 2013, prior to February 2014 enrollment).

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact spans in the JATS XML:

1. Table 1 baseline continuous covariates across male and female partners (`.//table-wrap[@id='tbl1']`): age, BMI, cigarettes per day, and weekly alcohol units.
2. Table 3 primary outcome contingency row (`.//table-wrap[@id='tbl3']`): `"Term livebirth Primary analysis * 27·4% (379/1381) 25·2% (346/1371) 2·2% (-1·1 to 5·5) 1·12 (0·95 to 1·34) 0·18"`.
3. Table 3 primary outcome adjusted odds ratio (`1.12 [95% CI 0.95 to 1.34]`, `p = 0.18`).
4. Table 3 secondary miscarriage contingency row (`.//table-wrap[@id='tbl3']`): `"Miscarriage 4·3% (60/1381) 7·0% (96/1371) -2·7% (-4·4 to -0·9) 0·61 (0·43 to 0·84) 0·003"`.
5. Table 3 miscarriage adjusted odds ratio (`0.61 [95% CI 0.43 to 0.84]`, `p = 0.003`).

## Deterministic Forensic Verification

All five deterministic checks reproduced cleanly:

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across eight baseline continuous variables, the correlation-adjusted Carlisle-Stouffer statistic is `z = -1.7931` (`p = 0.0730`; Fisher combined `p = 0.5500`), consistent with randomisation. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-livebirth-primary` (`contingency`): Primary term livebirth counts (`379/1381 = 27.44%` rounded to `27.4%`; `346/1371 = 25.24%` rounded to `25.2%`) sum to `2752` and match `p = 0.18` (unadjusted `p = 0.189`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-livebirth-or` (`table_ratio_and_subgroup`): The adjusted odds ratio `1.12 (95% CI 0.95–1.34)` matches its log-scale geometric midpoint (`1.128`, asymmetry `z = 0.0836`) and is consistent with `p = 0.18`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-miscarriage` (`contingency`): Miscarriage counts (`60/1381 = 4.34%` rounded to `4.3%`; `96/1371 = 7.00%` rounded to `7.0%`) sum to `2752` and match the two-sided chi-squared test (`p = 0.00257`, printed `0.003`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-miscarriage-or` (`table_ratio_and_subgroup`): The adjusted odds ratio `0.61 (95% CI 0.43–0.84)` matches its log-scale geometric midpoint (`0.601`, asymmetry `z = 0.0872`) and is consistent with `p = 0.003`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1 and Table 2, eligible baseline denominators (`1386` PICSI and `1380` ICSI, totaling `2766` after excluding six ineligible randomised couples) reconcile with the primary analysis cohort (`2752 = 2766 - 14` lost to follow-up), and hyaluronan-sperm binding categories in Table 2 sum exactly (`86 + 188 + 689 = 963` in PICSI; `74 + 181 + 692 = 947` in ICSI). In Table 3, clinical pregnancy (`487/1382 = 35.2%` vs `491/1375 = 35.7%`, OR `0.98 [0.84–1.15]`), premature birth (`46/1381 = 3.3%` vs `45/1371 = 3.3%`, OR `1.02 [0.67–1.55]`), and biochemical pregnancy (`546/1383 = 39.5%` vs `544/1377 = 39.5%`, OR `1.00 [0.86–1.17]`) likewise satisfy exact percentages and log-scale symmetry.

## Falsification Checks & Alternative Explanations

We checked all rows of Table 3 for sign and reference-group consistency. In the exploratory endpoints section of Table 3, `Fertilisation rate (%)` reports `66% (SD 24.0)` for PICSI and `69% (SD 24.0)` for ICSI, yet prints an absolute difference of `+3.0% (-0.47 to 6.5)` and odds ratio of `1.15 (0.98 to 1.34)` (`p = 0.09`). Because `(0.69/0.31) / (0.66/0.34) = 1.147` (`1.15`) and `69% - 66% = +3.0%`, that exploratory row reports `ICSI minus PICSI` rather than `PICSI minus ICSI` used in the primary and secondary rows; the odds-ratio interval itself remains log-symmetric (`1.146`) and is recorded as a directional labeling note in an exploratory row.

## Limitations & Scope of Verdict

This audit verifies published baseline distributions, primary and secondary outcome contingency counts, and logistic regression odds-ratio intervals in the JATS XML; individual-level mixed-effects spline models, cycle embryology logs, and HFEA site-level comparisons were not re-executed from raw files. Within this scope, all checked values reproduce cleanly.

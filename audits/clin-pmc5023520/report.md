# Audit Report: Neurodevelopmental outcome at two years of age after general and awake-regional anaesthesia in infancy: a randomised controlled trial

- Work ID: `clin-pmc5023520`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)00608-x`
- PMCID: `PMC5023520`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2016 *Lancet* report of the 2-year secondary neurodevelopmental outcomes from the international, multicentre, assessor-masked GAS randomised equivalence trial comparing awake-regional anaesthesia (RA) versus sevoflurane-based general anaesthesia (GA) in infants undergoing inguinal herniorrhaphy (DOI `10.1016/s0140-6736(15)00608-x`, PMCID `PMC5023520`). The canonical source anchors recorded in `source_snapshot.json` with verified SHA-256 digests are the PMC JATS XML full text (`pmc_pmc5023520`) and the ClinicalTrials.gov API v2 record `NCT00756600` (`ctgov_nct00756600`).

Between Feb 9, 2007, and Jan 31, 2013, 722 infants were recruited across 28 hospitals; after two mis-randomisations and one consent withdrawal, 361 RA and 358 GA participants entered the intention-to-treat (ITT) cohort (N=719), and 287 RA and 356 GA participants entered the as-per-protocol (APP) cohort (N=643). The Methods state that equivalence was defined a priori as the 95% confidence interval (CI) for the adjusted mean difference lying within -5 to +5 Bayley-III points, and that multiple imputation using chained equations was used to impute missing outcome data.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 4 regression consistency for the Motor composite score (ITT multiple imputation), Table 4 regression consistency for the Cognitive composite score (APP and ITT multiple imputation), trial registration alignment (`NCT00756600` alongside prospective `ACTRN12606000441516`), Table 1 baseline sex counts in APP arms, and Table 1 baseline continuous covariates in ITT arms.

Verbatim quotes verified in `pmc_pmc5023520` include the Table 4 Motor ITT multiple imputation row (`ITT multiple imputation 0·143 1·13 -1·08 3·37`), the Table 4 Cognitive rows (`Cognitive Composite score APP multiple imputation 0·169 1·26 -2·30 2·64` and `ITT multiple imputation 0·256 1·18 -2·06 2·58`), the Table 1 sex row (`Gender, Male 232 (81%) 304 (85%) 294 (82%) 306 (86%)`), and the Methods registration sentence (`The GAS trial is registered in Australia and New Zealand at ANZCTR: ID# ACTRN12606000441516 first registered on 16th October 2006; in the United States (US) at ClinicalTrials.gov : ID#: NCT00756600 first registered on 18th September 2008`).

## Deterministic Forensic Verification

One check confirmed a deterministic algebraic inconsistency, while five checks reproduced cleanly:

1. `chk-t4-motor-itt-mi` (`regression_consistency`): Table 4 prints for `Motor composite score, ITT multiple imputation`: mean difference `beta = 0.143`, `SE = 1.13`, and `95% CI = [-1.08, 3.37]`. Given `beta = 0.143` and `SE = 1.13` (with `df_resid = 715`), a symmetric t-interval gives `[-2.0755, 2.3615]`, differing from the printed `[-1.08, 3.37]` by approximately `1.00` point on both bounds. Conversely, the midpoint of `[-1.08, 3.37]` is `+1.145`, and `1.143 ± 1.97 * 1.13` reproduces `[-1.08, 3.37]` closely, indicating a 1-unit leading-digit discrepancy (`0.143` printed instead of `~1.143`). Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY` (`FINDING_CONFIRMED`).
2. `chk-t4-cognitive-app-mi` (`regression_consistency`): Table 4 Cognitive Composite score APP multiple imputation (`beta = 0.169`, `SE = 1.26`, `95% CI = [-2.30, 2.64]`, `df_resid = 639`) yields expected CI `[-2.3052, 2.6432]`, matching printed bounds within `0.005`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t4-cognitive-itt-mi` (`regression_consistency`): Table 4 Cognitive Composite score ITT multiple imputation (`beta = 0.256`, `SE = 1.18`, `95% CI = [-2.06, 2.58]`, `df_resid = 715`) yields expected CI `[-2.0607, 2.5727]`, matching printed bounds within `0.008`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct00756600` (`registry_diff`): `NCT00756600` lists the primary outcome `"Full Scale IQ Score"` (WPPSI-III at 5 years) and actual enrollment `643`. The paper explicitly discloses that the primary 5-year outcome is ongoing and that this article reports the pre-specified 2-year secondary Bayley-III outcomes; `643` equals the exact APP sample (`287 + 356 = 643`) and sits within `11.8%` of the ITT sample (`719`). Although `NCT00756600` was submitted 696 days after the `2006-10-23` start date, the trial was prospectively registered at ANZCTR (`ACTRN12606000441516`) on Oct 16, 2006, prior to enrollment start. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-gender-app` (`contingency`): Table 1 APP male counts (`232` of `287` RA; `304` of `356` GA) give exact percentages `80.8%` (printed `81%`) and `85.4%` (printed `85%`), summing to `643`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across seven continuous ITT baseline covariates (`Chronological age at surgery`, `Post menstrual age at surgery`, `Weight at surgery`, `PMA at birth`, `Birth weight`, `Z score for birth weight`, `Haemoglobin`; `n1=361, n2=358`), the correlation-adjusted Stouffer Z (`max_corr=0.5`) is `-0.1702` (`p_two_sided_corr_adjusted = 0.8649`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 24 rows of Table 4 were tested off-bundle with `verify_regression_parameter`. Twenty-two rows pass within `0.03` tolerance. One borderline row (`MacArthur Bates Percentile Score APP multiple imputation`, `beta = -1.811`, `SE = 3.06`, `95% CI = [-7.85, 4.23]`) has exact midpoint `(-7.85 + 4.23)/2 = -1.810`, and its `0.030` bound offset from a large-sample `z`-interval (`[-7.8199, 4.1979]`) is fully explained by Rubin's multiple-imputation `t` degrees of freedom (`df ≈ 150`, `t_crit ≈ 1.976`), so it is clean. By contrast, no positive degrees of freedom can reconcile `Motor ITT MI` (`beta = 0.143`, `SE = 1.13`, `95% CI = [-1.08, 3.37]`): any symmetric interval around `0.143` is centered at `0.143`, whereas `[-1.08, 3.37]` is centered at `+1.145`, leaving a `1.002`-point gap regardless of `df_resid`. The neighbouring `Motor ITT complete case` estimate is `+1.031`, supporting a missing leading `1` in the `0.143` cell.

## Falsification Checks & Alternative Explanations

Before confirming the Table 4 Motor ITT MI finding, we checked Table 4 footnotes and Methods for asymmetric CIs, non-parametric intervals, or transformation scales. Table 4 reports linear adjusted mean differences with standard errors and symmetric normal/t CIs from linear regression after multiple imputation. Because `(-1.08 + 3.37)/2 = +1.145` and `(-1.08 - 3.37)/2 / (-1.13) = 1.969`, the printed SE and CI bounds follow the standard symmetric `beta ± t * SE` formula for `beta ≈ 1.145`, ruling out an asymmetric interval method.

Two other transcription discrepancies in `PMC5023520_fullText.xml` were observed but not entered as standalone kernel findings: (a) in Table 1, GA APP `Z score for birth weight` prints `0.69 (1·3)` without a minus sign, whereas RA APP (`-0.68`), RA ITT (`-0.66`), and GA ITT (`-0.69`) are all negative; (b) in Table 2, `Child had any prescribed medication for two months or longer` prints `43 (17%)` for RA APP, `50 (16%)` for GA APP, and `93 (17%)` for RA ITT (`N = 361`). A count of `93` in a group of at most `361` yields at least `25.8%`, and `43 + 50 = 93` equals the sum of the two APP arms. Note also that `PMC5023520` is an author accepted manuscript deposited in PMC and carries a `<related-article>` link to a *Lancet* Department of Error (`10.1016/S0140-6736(16)00054-4`).

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies specifically to the `1.002`-point algebraic inconsistency in the printed Table 4 `Motor composite score, ITT multiple imputation` point estimate (`0·143` vs `95% CI −1·08 to 3·37`). What still stands: the trial's primary 2-year Bayley-III Cognitive equivalence conclusion (`+0·169, 95% CI −2·30 to +2·64` APP; `+0·256, 95% CI −2·06 to +2·58` ITT), the other 23 rows of Table 4, baseline covariate balance, and the overall clinical equivalence conclusion within the predefined `[-5, +5]` margin remain intact, since both `0.143` and the implied midpoint `+1.145` with `95% CI [-1.08, 3.37]` lie well inside `[-5, +5]`.

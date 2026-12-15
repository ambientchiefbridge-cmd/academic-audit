# Audit Report: Re-emergence of yaws after single mass azithromycin treatment followed by targeted treatment: a longitudinal study

- Work ID: `nutr-pmc5920722`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30204-6`
- PMCID: `PMC5920722`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2018 *Lancet* report of a 42-month longitudinal follow-up study on Lihir Island, Papua New Guinea, evaluating the WHO Morges strategy of one round of mass azithromycin administration (MDA, 83.8% baseline coverage of 16,092 residents) followed by 6-monthly total targeted treatment surveys (DOI `10.1016/s0140-6736(18)30204-6`, PMCID `PMC5920722`). The canonical source anchor recorded in `source_snapshot.json` with a verified SHA-256 digest is the PMC JATS XML full text (`pmc_pmc5920722`). The linked ClinicalTrials.gov identifier `NCT01955252` was also inspected in the local cache during falsification screening.

Following an initial 12-month report published in 2015, this extended longitudinal study tracks clinical, serological, and PCR surveys from month 12 to month 42 (May 2013 to October 2016) to assess long-term yaws elimination and macrolide resistance. No figure images were read in the deterministic checks below.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 active yaws prevalence at 18 months versus 42 months, Table 1 prevalence ratios and 95% confidence intervals (CIs) at 18 months and 42 months, Table 2 genotype distribution by travel history (`n = 208`), Table 3 latent yaws prevalence in children aged 6–15 years, and Extended Data Table 1 ulcer PCR aetiology at baseline versus 42 months.

Verbatim quotes verified against `pmc_pmc5920722` include Table 1 (`Baseline 16,092 13,490 (84%) 690 (5·1) 1 238 (1·8)`, `18 mo. 17,339 15,977 (92%) 88 (0·6) 0·11 ( 0·09; 0·13) 17 (0·1) ∥ 0·06 (0·04; 0·10)`, and `42 mo. 18,836 13,601 (72%) 107 (0·8) 0·15 ( 0·13; 0.19) 51 (0·4) ∥ 0·21 (0·16; 0·29)`), Table 2 (`Non-travelling resident * 125 (83·9%) ... 168 (80·8%)` and `40 (19.2%)`), Table 3 (`Baseline 117 26 (22·2) 1 16 (13·7) 1 874 299 (34·2)`), and Extended Data Table 1 (`Baseline 90 * 19 (21·1) 12 (13·3) 42 (46·7) 17 (18·9)` and `42mo. 107 37 (34·6) 14 (13·1) 30 (28·0) 26 (24·3)`).

## Deterministic Forensic Verification

All six forensic kernel checks reproduced cleanly:

1. `chk-t1-active-yaws-18m-42m` (`contingency`): Table 1 compares PCR-confirmed active yaws at its 18-month nadir (`17` cases among `15,977` examined, `0.11%`, printed `0.1%`) against 42 months (`51` cases among `13,601` examined, `0.37%`, printed `0.4%`). Derived two-sided chi-square and Fisher exact p-values are `< 1e-5`, matching the Abstract/Results claim of a significant increase (`+0.3%`, `P < 0.0001`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-pr-18m` (`table_ratio_and_subgroup`): For active yaws at 18 months (`PR = 0.06, 95% CI 0.04–0.10`), the log-scale geometric midpoint is `0.063` (asymmetry z `0.233`), consistent with `0.06` at 2 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-pr-42m` (`table_ratio_and_subgroup`): For active yaws at 42 months (`PR = 0.21, 95% CI 0.16–0.29`), the log-scale geometric midpoint is `0.215` (asymmetry z `0.169`), consistent with `0.21` at 2 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-genotype-travel` (`contingency`): Table 2 cross-tabulates the `208` post-MDA PCR-positive yaws cases across eight columns (`149 + 11 + 1 + 11 + 3 + 1 + 1 + 31 = 208`). Row sums equal `168` (`80.8%`) non-travelling residents and `40` (`19.2%`) travelling/in-migrated participants (`168/208 = 80.77%`, `40/208 = 19.23%`), and column sums across all eight genotype strata match `208`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-latent-yaws-6-15` (`contingency`): Table 3 latent yaws in children aged 6–15 years at baseline (`299` of `874`, `34.2%`) versus 42 months (`84` of `422`, `19.9%`) reproduces both percentages (`34.21%`, `19.91%`) exactly. Verdict: `REPRODUCED_CLEAN`.
6. `chk-ext-t1-ulcer-aetiology` (`contingency`): Extended Data Table 1 ulcer PCR counts at baseline (`19 + 12 + 42 + 17 = 90`) and 42 months (`37 + 14 + 30 + 26 = 107`) sum exactly to the tested totals, and all eight printed 1-decimal percentages (`21.1%`, `13.3%`, `46.7%`, `18.9%`, `34.6%`, `13.1%`, `28.0%`, `24.3%`) reproduce exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Off-bundle verification across every remaining row of Table 1 (all 8 timepoints, 24 percentages, and all 21 prevalence ratios), Table 2 (all 8 genotype columns), Table 3 (all 16 age-by-time rows), and Extended Data Table 1 (all 8 timepoints and 32 percentages) confirmed 100% arithmetic consistency across all four tables.

## Falsification Checks & Alternative Explanations

Precheck flagged `NCT01955252` with a 207-day interval between `startDate` (`2013-03`, with field MDA beginning May 2013) and `studyFirstSubmitDate` (`2013-09-24`). Inspection of the paper and registry shows why `REGISTERED_ENDPOINT_DIVERGENCE` is not warranted here: (a) `nutr-pmc5920722` is a 42-month observational longitudinal follow-up (`"a longitudinal study"`) of a single-group public-health MDA campaign (`NCT01955252` has `allocation: NA`, `interventionModel: SINGLE_GROUP`), not a randomised controlled trial; (b) `NCT01955252` lists latent yaws prevalence in children as primary and active yaws prevalence as secondary at 42 months, whereas `nutr-pmc5920722` designates PCR-confirmed active yaws as its primary indicator and high-titre latent yaws in children aged 1–5 years as secondary—yet both outcomes are reported completely in Tables 1 and 3, and the active yaws focus documents re-emergence (`0.1%` to `0.4%`) and azithromycin resistance rather than selective positive reporting; and (c) the Methods explicitly disclose revising the latent-yaws serosurvey sample size from `1000` to `500` children to reduce venipuncture and survey fatigue.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers all counts, percentages, and prevalence-ratio confidence-interval symmetry checks across Tables 1, 2, 3, and Extended Data Table 1. It does not re-estimate the cluster-adjusted log-binomial regression models or the MEGA 7 Kimura 2-parameter genetic diversity ANOVA, because raw individual-level survey and sequence datasets are not part of the canonical JATS XML snapshot. Precheck reference retraction lookup returned HTTP 429, so bibliography-wide DOI checks were not completed.

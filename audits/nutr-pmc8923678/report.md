# Audit Report: Effectiveness of rAd26-rAd5, ChAdOx1 nCoV-19, and BBIBP-CorV vaccines for risk of infection with SARS-CoV-2 and death due to COVID-19 in people older than 60 years in Argentina

- Work ID: `nutr-pmc8923678`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00011-3`
- PMCID: `PMC8923678`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a test-negative case-control and retrospective longitudinal evaluation of three COVID-19 vaccines (rAd26-rAd5, ChAdOx1 nCoV-19, and BBIBP-CorV) among adults aged 60 years or older in Argentina using National Surveillance System (SNVS 2.0) records from January 31 to September 14, 2021. The canonical anchor is the JATS full-text XML (`pmc_pmc8923678`), hashed in `source_snapshot.json`. No ClinicalTrials.gov NCT identifier is linked; the Methods note an observational registration identifier (`IS003333`) in Argentina's National Registry of Health Research. The XML contains one table (`tbl1`) and five figure captions. No figure images were digitized, and precheck reference lookups returned HTTP 429, so reference-level citation checks were not executed.

## Audited Claims & Verbatim Quotes

Five claims were verified directly against `pmc_pmc8923678`. First, the Results cohort breakdown states that 1 282 928 individuals were included, "of whom 687 167 (53·6%) were included in the rAd26-rAd5 analysis, 358 431 (27·6%) in the ChAdOx1 nCoV-19 analysis, and 237 330 (18·5%) for BBIBP-CorV" (repeated verbatim in the Abstract). Second, the one-dose BBIBP-CorV rows in `tbl1` report 1474/17 298 (8·5%) for cases aged 80 years or older and 1669/19 010 (8·5%) for controls aged 80 years or older. Third, the `tbl1` study population header reports age-stratum counts across the six case and control columns (`218 417`, `468 750`, `126 531`, `231 900`, `95 519`, `141 811`). Fourth and fifth, the Results report two-dose rAd26-rAd5 adjusted odds ratio `0·36 (0·35-0·37)` for infection and adjusted hazard ratio `0·19 (95% CI 0·18-0·21)` for death.

## Deterministic Forensic Verification

1. `chk-cohort-share-chadox1` (`contingency`): The three vaccine cohort counts sum exactly to 1 282 928 (`687 167 + 358 431 + 237 330`). While `687 167 / 1 282 928 = 53.562%` rounds to 53.6% and `237 330 / 1 282 928 = 18.499%` rounds to 18.5%, `358 431 / 1 282 928 = 27.9385%`, which rounds to 27.9%, not 27.6%. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-bbibp-1dose-ctrl-80plus` (`contingency`): The three age-stratum counts for one-dose BBIBP-CorV sum to 17 298 cases and 19 010 controls. For cases aged 80 years or older, `1474 / 17 298 = 8.5212%` rounds to 8.5%. For controls aged 80 years or older, `1669 / 19 010 = 8.7796%`, which rounds to 8.8%, not 8.5%. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-study-pop-margins` (`contingency`): All six vaccine-by-status columns sum across the three age strata to their printed totals and to 1 282 928 overall, and the 60-69 year percentages match one-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-aor-2dose-rad26` (`table_ratio_and_subgroup`): The geometric midpoint of 0.35 and 0.37 is 0.3599, matching 0.36. Verdict: `REPRODUCED_CLEAN`.
5. `chk-ahr-2dose-rad26` (`table_ratio_and_subgroup`): The geometric midpoint of 0.18 and 0.21 is 0.1944, overlapping the rounding interval 0.185 to 0.195 under bound rounding. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the cohort-share discrepancy, preserving the denominator of 1 282 928 would require 353 447 to 354 729 ChAdOx1 nCoV-19 participants (a gap of about 4343 individuals) to produce 27.6% at one decimal; conversely, keeping the printed count of 358 431 yields 27.9% and restores the sum of the three cohort percentages from 99.7% to 100.0%. In the Table 1 one-dose BBIBP-CorV control row, preserving 19 010 controls would require 1607 to 1625 individuals aged 80 years or older to yield 8.5%; keeping the printed numerator 1669 yields 8.8% and restores the three age-stratum control percentages (`60.6% + 30.6% + 8.8%`) from 99.7% to 100.0%. Because the adjacent one-dose BBIBP-CorV cases cell prints `(8·5%)`, the printed control percentage matches an unedited duplicate of the neighboring case percentage rather than a denominator change.

## Falsification Checks & Alternative Explanations

All remaining percentage cells in `tbl1` were checked against both overall column denominators and age-stratum denominators (for sex within age strata). One additional minor boundary difference appears in the pre-study RT-PCR positive 60-69 year ChAdOx1 nCoV-19 case row (`382/805 = 47.4534%`, printed as `47.4%` rather than `47.5%`, consistent with truncation at the 0.05 boundary). In the two-dose ChAdOx1 nCoV-19 control row for age 80 years or older, the XML text prints `13 496/62 427 5 (21·6%)` with a stray space-separated `5` after `62 427`, whereas `13 496 / 62 427 = 21.6188%` rounds to 21.6% and `31 998 + 16 933 + 13 496 = 62 427`. Neither of the two confirmed 0.3-percentage-point discrepancies can be explained by truncation, alternative rounding rules, or missing denominators because exact counts and denominators are printed alongside both percentages.

## Limitations & Scope of Verdict

This audit evaluates only printed summary counts, percentages, and regression ratios in the main JATS XML. Individual-level SNVS 2.0 surveillance data, Cox and logistic regression covariate adjustments, sensitivity analyses in the online appendix, and figure-only curves were not independently re-estimated. The verdict `FINDING_CONFIRMED` reflects two arithmetic percentage-reporting discrepancies that leave the raw counts, regression estimates, and vaccine effectiveness conclusions intact.

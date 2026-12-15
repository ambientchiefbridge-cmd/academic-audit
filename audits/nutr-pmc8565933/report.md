# Audit Report: Estimating the early impact of the US COVID-19 vaccination programme on COVID-19 cases, emergency department visits, hospital admissions, and deaths among adults aged 65 years and older: an ecological analysis of national surveillance data

- Work ID: `nutr-pmc8565933`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02226-1`
- PMCID: `PMC8565933`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2021 CDC ecological analysis in The Lancet evaluating early US COVID-19 vaccination impact among adults aged 65 years and older across Nov 1, 2020, to April 10, 2021 (`10.1016/s0140-6736(21)02226-1`, `PMC8565933`). The canonical anchor is the archived PubMed Central JATS XML (`pmc_pmc8565933`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier appears in the paper, which is an observational surveillance study rather than a clinical trial.

The Methods define four national surveillance streams: individual-level case data from 31 states with at least 60% reporting completeness (covering 1762 counties), emergency department visits from 17 states and the District of Columbia (18 jurisdictions, 883 counties), hospital admissions from 50 states and the District of Columbia (2451 counties, at least 5146 of 5251 hospitals daily), and provisional mortality data from all 51 jurisdictions. The Results and Table present difference-in-differences percentage reductions comparing older eligible cohorts against reference groups aged 50–64 years (or 50–59 years for hospital admissions).

## Audited Claims & Verbatim Quotes

Three quantitative claims were anchored to exact verbatim passages in `PMC8565933_fullText.xml`:

1. Hospital reporting completeness (`cesec20`): "at least 5146 [98%] of 5251 hospitals reporting COVID-19 admissions data on any given day between Nov 1,"
2. Jurisdiction-level impact proportions (`cesec70`): "vaccine impact observed in 25 (81%) of 31 states for both the 65-74 years and the 75 years and older age groups", "meaningful vaccine impact in 10 (56%) of 18 jurisdictions for the 65-74 years age group, and in 17 (94%) of 18 jurisdictions for those aged 75 years and older", and "state-level patterns were similar to national patterns in four (80%) of five of the most populous states".
3. Cross-section state conservation (`cesec20`, `cesec70`): 31 states meeting completeness criteria in Methods compared with 31 states analyzed in Results.

## Deterministic Forensic Verification

All three kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-hospital-reporting-completeness` (`contingency`): 5146 reporting hospitals out of 5251 total hospitals yields 98.00%, matching the printed 98% at zero decimal places.
2. `chk-jurisdiction-impact-proportions` (`contingency`): The four jurisdiction-level fractions yield 25/31 = 80.65% (printed 81%), 10/18 = 55.56% (printed 56%), 17/18 = 94.44% (printed 94%), and 4/5 = 80.00% (printed 80%). Every printed percentage rounds cleanly from its numerator and denominator.
3. `chk-state-case-count-conservation` (`economics_forensics`, `cross_table_sample_conservation`): The 31 eligible states defined in Methods equal the 31-state denominator in Results and the 31 jurisdictions enumerated in the Figure 1 and Table footnotes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To check internal consistency beyond the three formal kernel checks, each of the nine non-reference rows in the printed Table was tested against the difference-in-differences identity stated in Methods (`1 - R_post / R_pre`, where `R = 1 - pct_reduction / 100`). For cases aged 65–74 years, pre-vaccine reduction is -16% (`R_pre = 1.16`) and post-vaccine reduction is 45% (`R_post = 0.55`), giving `1 - 0.55 / 1.16 = 52.59%`, which rounds to the printed 53%. The remaining eight rows follow the same relationship within integer rounding of the inputs: 61.54% vs 62% (cases >=75 years), 61.06% vs 61% (ED 65–74 years), 77.19% vs 77% (ED >=75 years), 39.42% vs 39% (admissions 60–69 years), 60.00% vs 60% (admissions 70–79 years), 67.71% vs 68% (admissions >=80 years), 40.22% vs 41% (deaths 65–74 years, consistent with unrounded intermediate rates), and 29.82% vs 30% (deaths >=75 years). Log-scale midpoints of `1 - pct_reduction/100` also match all printed 95% confidence bounds.

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, alternative denominators and potential prose anomalies were checked. For the hospital denominator, 5251 matches the CMS-registered plus non-CMS reporting universe defined in Methods, and 5146/5251 = 98.00% cannot arise from a smaller denominator at 98.0% precision without changing the numerator. For the 18 emergency department jurisdictions, Methods explicitly specify "17 states and the District of Columbia", explaining why 18 rather than 17 is the denominator in Results. One minor prose label slip was noted in the final paragraph of Results: it refers to "60–74 years" for mortality when the mortality analysis and Table use the 65–74 years age stratum (`60–69 years` is used only for hospital admissions). Because the Table labels, cutpoints, and estimates for deaths correctly use `65–74 years`, this prose label does not affect any numerical estimate or calculation.

## Limitations & Scope of Verdict

This audit verifies the arithmetic consistency of the printed hospital, jurisdiction, and Table 1 difference-in-differences figures in the JATS full text. Individual-level CDC surveillance microdata, state-specific appendix models (pp 15–42), and the R `nlme` regression inputs were not part of the public JATS bundle and were not re-estimated. The reference-level DOI lookup in precheck returned HTTP 429, so external citation checks were not performed.

# Audit Report: First-wave COVID-19 transmissibility and severity in China outside Hubei after control measures, and second-wave scenario planning: a modelling impact assessment

- Work ID: `nutr-pmc7195331`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30746-7`
- PMCID: `PMC7195331`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a 2020 epidemiological modelling study published in The Lancet estimating the instantaneous reproduction number (Rt) and confirmed case-fatality risk (cCFR) for COVID-19 across Chinese cities and provinces outside Hubei province (DOI 10.1016/s0140-6736(20)30746-7, PMCID PMC7195331). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc7195331`), whose SHA-256 digest is stored in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because the work is an observational modelling assessment rather than an interventional trial.

The JATS file contains one descriptive table summarizing National Health Commission COVID-19 case definitions across versions 1 through 7 and five figures. Because the single table is non-numeric and no figure image was read, deterministic verification focuses on the explicitly printed case-count denominators, symptom-onset completeness percentages, and serial-interval pair counts reported in the Methods section.

## Audited Claims & Verbatim Quotes

Three quantitative claims in the Methods section (`sec[@id='cesec20']`) provide complete, self-contained counts and percentages. First, the Methods report 411 laboratory-confirmed cases in Beijing as of Feb 29, 2020, stating that "Dates of symptom onset were also available for 186 (88%) of 212 cases who were reported by Beijing before Feb 3, 2020." Second, the text states that "The onset date was not available for 225 (55%) of 411 cases in Beijing and any case in Shanghai" and compares those cases to "186 (45%) of 411 cases in Beijing whose onset dates were known." Third, the serial-interval dataset is specified as "56 infector-infectee pairs, among which six pairs were from Hubei published by Li and colleagues; 14 pairs from secondary infections linked to exported cases outside mainland China; two and 23 pairs from the Zhuhai and Shenzhen line lists, respectively; and 11 from a family cluster in Jiangsu."

## Deterministic Forensic Verification

Three deterministic checks were run on the printed counts and percentages.

1. `chk-beijing-onset-411` (supplement_conservation). Beijing cases missing symptom-onset dates (225) and Beijing cases with known symptom-onset dates (186) sum to 411, conserving the reported Beijing total of 411 confirmed cases with zero unaccounted cases. Verdict: REPRODUCED_CLEAN.
2. `chk-beijing-onset-pcts` (contingency). Cross-tabulating Beijing cases by reporting cutoff (before Feb 3 vs on or after Feb 3) and onset-date availability yields row totals of 212 and 199 and column totals of 186 and 225 within the 411-case sample. All three printed percentages reproduce at zero decimals: 186/212 equals 87.74% (printed 88%), 186/411 equals 45.26% (printed 45%), and 225/411 equals 54.74% (printed 55%). Verdict: REPRODUCED_CLEAN.
3. `chk-serial-interval-56` (supplement_conservation). Summing the five source counts of infector-infectee pairs (6 + 14 + 2 + 23 + 11) equals 56, matching the printed total of 56 serial-interval pairs. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three conservation and rounding paths verified in `nutr-pmc7195331`. All three printed Beijing proportions sit more than 0.23 percentage points away from half-integer rounding boundaries (87.74% vs 87.5%/88.5%, 45.26% vs 44.5%/45.5%, and 54.74% vs 54.5%/55.5%), so zero-decimal rounding is unambiguous.

Other printed text proportions outside the three counted checks also reconcile cleanly. In the Discussion, at least 235 (56%) of 417 cases reported in Shenzhen were from clusters; 235/417 equals 56.35%, which rounds to 56% at zero decimals. In the Abstract, 120 deaths out of 13 415 confirmed cases outside Hubei correspond to a crude ratio of 0.89%, whereas the time-delay-adjusted cCFR is 0.98% (95% CI 0.82-1.16) because right-censored unresolved cases are inflated by the onset-to-death distribution.

## Falsification Checks & Alternative Explanations

We checked whether the reported 95% intervals for Rt and cCFR exhibited unexpected asymmetry relative to standard log-ratio formulas. The Methods state that Rt was estimated via the Wallinga-Teunis Bayesian framework in EpiEstim (yielding posterior means and 95% credible intervals) and that cCFR confidence intervals were obtained with `boot.ci` in R across 1000 samples of the onset-to-death distribution. Neither method uses symmetric log-scale Wald intervals, so their interval shapes do not trigger ratio-CI asymmetry flags.

We also checked whether any Beijing onset counts could belong to overlapping subgroups: 225 missing plus 186 known equals 411 exactly, and 186 falls below the 212 cases reported before Feb 3, leaving 26 pre-Feb 3 cases and 199 post-Feb 3 cases without onset dates.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies only to the three verified count and percentage checks from the Methods text. Provincial epidemic curves, daily case line lists, SIR simulation outputs, and the online appendix were not included in the JATS XML and were not re-executed.

# Audit Report: Final efficacy analysis, interim safety analysis, and immunogenicity of a single dose of recombinant novel coronavirus vaccine (adenovirus type 5 vector) in adults 18 years and older

- Work ID: `clin-pmc8700283`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02753-7`
- PMCID: `PMC8700283`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited work is the phase 3, randomised, double-blind, placebo-controlled trial of the single-dose Ad5-nCoV vaccine reported by Halperin and colleagues in The Lancet (DOI `10.1016/s0140-6736(21)02753-7`, 2021). Canonical verification relies on two cryptographically pinned public sources in `source_snapshot.json`: the PMC JATS full-text XML (`pmc_pmc8700283`) and the ClinicalTrials.gov APIv2 study record `NCT04526990` (`ctgov_nct04526990`). Note that The Lancet formats decimal points as middle dots and thousands with spaces; all numeric inputs passed to deterministic verifiers preserve the exact printed values. The paper notes an online correction dated Jan 13, 2022, and the audited JATS XML reflects that published version.

The trial enrolled participants across 66 sites in five countries. By the primary efficacy cutoff on Jan 15, 2021, 36 982 participants had been randomised, 36 727 received an injection, 36 717 entered the primary safety analysis, and 21 250 participants who were at least 28 days postvaccination formed the primary efficacy cohort (10 660 Ad5-nCoV, 10 590 placebo). By the extended safety and immunogenicity cutoff on March 15, 2021, 44 450 participants had been randomised overall, including 538 in the immunogenicity subcohort (271 Ad5-nCoV, 267 placebo).

## Audited Claims & Verbatim Quotes

Five quantitative and registration claims were anchored with verbatim quotes from the JATS XML:

1. Anti-spike ELISA seroconversion in the immunogenicity subcohort (`cesec110`): "Seroconversion was shown in 236 (91·5%) of 258 Ad5-nCoV recipients compared with 6 (4·7%) of 247 placebo recipients (p<0·0001)."
2. Neutralising antibody seroconversion in the same subcohort (`cesec110`): "Seroconversion of neutralising antibodies was shown in 195 (75·9%) of 257 Ad5-nCoV recipients and 8 (3·3%) of 246 placebo recipients."
3. Total serious adverse events in Table 3 (`tbl3`): "Total serious adverse events 14 (0·1%; 0·0–0·1) 10 (0·1%; 0·0–0·1) 0·54".
4. Primary vaccine efficacy beginning 28 days postvaccination in Table 2 (`tbl2`): "Beginning 28 days postvaccination 45/10 660 (0·4%) 105/10 590 (1·0%) 57·5% (39·7 to 70·0)".
5. Prospective trial registration in the Abstract (`ceab10`): "This trial is closed for enrolment and is registered with ClinicalTrials.gov ( NCT04526990 )."

## Deterministic Forensic Verification

Five deterministic checks were executed against the anchored XML and registry JSON:

1. `chk-elisa-seroconversion` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. While `236 / 258 = 91.473%` rounds cleanly to the printed `91.5%`, the placebo proportion `6 / 247` equals `2.429%` (`2.4%` at one decimal place), not the printed `4.7%`. Both Fisher's exact two-sided test (`p < 0.0001`) and the chi-square test (`chi2 = 400.91`, `p < 0.0001`) confirm the printed `p<0.0001`.
2. `chk-nab-seroconversion` (`contingency`) returned `REPRODUCED_CLEAN`. `195 / 257 = 75.875%` rounds to `75.9%` and `8 / 246 = 3.252%` rounds to `3.3%`, within the 538-participant immunogenicity subcohort.
3. `chk-tbl3-sae-total` (`contingency`) returned `REPRODUCED_CLEAN`. Counts `14 / 18 363` (`0.076%`, printed `0.1%`) and `10 / 18 354` (`0.054%`, printed `0.1%`) yield a two-sided Fisher's exact `p = 0.5411`, matching the printed `0.54`.
4. `chk-ve-28d-primary` (`table_ratio_and_subgroup`) returned `REPRODUCED_CLEAN`. Converting `VE = 57.5% (39.7% to 70.0%)` to hazard ratios via `HR = 1 - VE` yields `HR = 0.425` with 95% CI `[0.300, 0.603]`, whose log-scale geometric midpoint is `0.4253` (difference `0.0003`).
5. `chk-registry-nct04526990` (`registry_diff`) returned `REPRODUCED_CLEAN`. `NCT04526990` was submitted on Aug 22, 2020, 24 days prior to the Sept 15, 2020 start date. Registered primary outcomes (COVID-19 case incidence and SAE incidence) match the paper's dual primary efficacy and safety objectives, and the smaller `21 250` primary efficacy cohort relative to `44 247` total enrollment is explicitly explained by the Jan 15, 2021 event-driven cutoff.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

At a denominator of `N = 247` placebo participants with ELISA seroconversion data, `4.7%` requires `0.047 * 247 = 11.61` seroconverted participants. Neither `11 / 247 = 4.453%` (`4.5%`) nor `12 / 247 = 4.858%` (`4.9%`) rounds to `4.7%` at one decimal place. Conversely, a numerator of `6` yields `4.7%` only when divided by `127` (`4.724%`) or `128` (`4.688%`). Across the remaining reported percentages in the paper, including Table 1, Table 2, Table 3, Table 4, and the neutralising antibody seroconversion rates (`195/257 = 75.9%` and `8/246 = 3.3%`), consistent one-decimal rounding is applied and no other percentage discrepancy was observed. Correcting `4.7%` to `2.4%` makes the contrast between Ad5-nCoV (`91.5%`) and placebo (`2.4%`) slightly larger without changing Fisher's exact `p < 0.0001`.

## Falsification Checks & Alternative Explanations

Before classifying `6 (4.7%) of 247` as `CONTINGENCY_MARGIN_IMPOSSIBILITY`, alternative explanations were evaluated. First, the Methods and Results were inspected for any subset denominator (`n = 127` or `128`) or missing-data rule that could apply to the placebo ELISA assay; none exists, as the text explicitly writes `6 (4·7%) of 247 placebo recipients` immediately following `236 (91·5%) of 258 Ad5-nCoV recipients` (`258 + 247 = 505` of `538` subcohort participants, paralleling `257 + 246 = 503` for neutralising antibodies). Second, truncation versus half-up/half-even rounding cannot explain a `2.27`-percentage-point gap (`2.429%` vs `4.7%`). Third, all remaining Table 3 and Table 4 Fisher exact p-values and Table 2 vaccine efficacy CIs were independently checked and matched printed figures.

## Limitations & Scope of Verdict

This audit verifies printed text, summary tables, and ClinicalTrials.gov metadata in the canonical JATS XML and registry JSON; individual-level participant data and supplementary appendix pages (pp 1–167) were not inspected. What still stands: the primary 28-day efficacy finding (`57.5%`, 95% CI `39.7 to 70.0`), secondary 14-day efficacy (`63.7%`), severe-disease efficacy (`91.7%` and `96.0%`), neutralising antibody seroconversion (`75.9%` vs `3.3%`), safety comparisons in Tables 3 and 4, and prospective trial registration (`NCT04526990`) all stand unaffected by the single typographical percentage discrepancy in placebo ELISA seroconversion.

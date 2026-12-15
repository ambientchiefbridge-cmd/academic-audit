# Audit Report: SARS-CoV-2 infection rates of antibody-positive compared with antibody-negative health-care workers in England: a large, multicentre, prospective cohort study (SIREN)

- Work ID: `nutr-pmc8040523`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00675-9`
- PMCID: `PMC8040523`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc8040523` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8040523&retmode=xml` (SHA-256: `c665ee3f6ff810870084fe9cd7b17545cdfa265ed67a1dceb9d5c1ca4679bb28`)

The target study is an interim analysis of the prospective multicentre SIREN cohort of 25,661 National Health Service health-care workers in England followed through January 11, 2021 (`ISRCTN11041050`). Participants were assigned at baseline to a previously infected positive cohort (`n=8,278`, contributing `2,047,113` person-days) or a negative cohort (`n=17,383`, contributing `2,971,436` person-days). The audit used the canonical JATS full-text XML (`pmc_pmc8040523`), which includes Tables 1 to 4 and Figures 1 to 2. Because SIREN is an observational prospective cohort registered under ISRCTN (`ISRCTN11041050`) rather than a ClinicalTrials.gov trial, no ClinicalTrials.gov `registry_diff` check applies, and supplementary appendices (`appendices 1-2`) were not read.

## Audited Claims & Verbatim Quotes

Five claims across Tables 1, 2, and 4 were selected for deterministic verification: (1) Table 1 gender distribution (`6,840`, `1,425`, `13` in the positive cohort; `14,777`, `2,585`, `21` in the negative cohort); (2) Table 1 patient-facing role distribution (`7,280` and `998` vs `14,832` and `2,551`); (3) Table 2 symptom-status breakdown across `155` reinfections and `1,704` primary PCR-positive infections (`1,859` total events); (4) Table 4 multivariable adjusted incidence rate ratio (`aIRR`) for COVID-19 symptomatic infections (`0.074`, 95% CI `0.06-0.10`); and (5) Table 4 `aIRR` for all events (`0.159`, 95% CI `0.13-0.19`). All verbatim quotes match the JATS XML exactly, preserving The Lancet's middle-dot decimal notation (`0·159`).

## Deterministic Forensic Verification

1. `chk-t1-gender-by-cohort` (`contingency`): Gender rows sum to `8,278` (positive cohort) and `17,383` (negative cohort), and column totals sum to `21,617` female, `4,010` male, and `34` other (`N=25,661`). All nine printed one-decimal percentages (`82.6%`, `17.2%`, `0.2%`, `85.0%`, `14.9%`, `0.1%`, `84.2%`, `15.6%`, `0.1%`) match exact rounding. Result: `REPRODUCED_CLEAN`.
2. `chk-t1-patient-facing-by-cohort` (`contingency`): Patient-facing role counts sum to `8,278` and `17,383` by cohort and `22,112` (yes) and `3,549` (no) overall (`N=25,661`), with all six percentages matching at one decimal. Result: `REPRODUCED_CLEAN`.
3. `chk-t2-symptoms-by-cohort` (`contingency`): Symptom-category counts sum to `50 + 28 + 76 + 1 = 155` reinfections and `1,126 + 243 + 293 + 42 = 1,704` primary infections (`1,859` total). All eight printed percentages reproduce at one decimal. Result: `REPRODUCED_CLEAN`.
4. `chk-t4-airr-covid-symptoms` (`table_ratio_and_subgroup`): For `aIRR 0.074 (0.06-0.10)`, the point geometric midpoint is `0.0775`, and 2-decimal bound rounding (`[0.055, 0.065]` by `[0.095, 0.105]`) permits midpoints from `0.0723` to `0.0826`, overlapping `[0.0735, 0.0745]`. Result: `REPRODUCED_CLEAN`.
5. `chk-t4-airr-all-events` (`table_ratio_and_subgroup`): For `aIRR 0.159 (0.13-0.19)`, the geometric midpoint is `0.1572`, and bound rounding yields `[0.1521, 0.1622]`, overlapping `[0.1585, 0.1595]`. Result: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five formal kernel checks, all Table 3 cumulative incidence rates (`n / N * 1,000`) and incidence densities (`n / person-days * 100,000`) were recomputed from printed counts and denominators (`8,278`, `17,383`, `2,047,113`, and `2,971,436`). For all events, `155 / 8,278 * 1,000 = 18.72` (printed `18.7`), `155 / 2,047,113 * 100,000 = 7.57` (printed `7.6`), `1,704 / 17,383 * 1,000 = 98.03` (printed `98.0`), and `1,704 / 2,971,436 * 100,000 = 57.35` (printed `57.3`, 0.004 below 57.35 rounding boundary, consistent with unrounded person-time). The remaining Table 4 unadjusted and adjusted IRRs (`0.079`, `0.219`, `0.215`, `0.503`, `0.484`, `0.169`) all lie within bound-rounding geometric midpoint intervals of their printed 95% CIs. Note that the `Probable` row (`n=2`, `0.002 [0.00-0.01]`) has a rounded zero lower bound (`<0.005`) and was not tested with a positive-bound log-midpoint rule.

## Falsification Checks & Alternative Explanations

Potential explanations for minor differences in Table 2 and Table 3 counts were checked against table footnotes. In Table 2, the `Probable (n=2)` and `Symptomatic (n=78)` columns are nested subsets of `All reinfections (n=155)`, not disjoint arms (`50 + 28 = 78`, and both probable cases had typical COVID-19 symptoms, as disclosed in Table 4's footnote). In Table 2, three participants who were antibody-negative at baseline moved from the negative cohort to the positive cohort after primary infection and experienced a reinfection during follow-up (`3/155 = 1.9%`), which the Table 2 footnote explicitly documents. In Table 1, every demographic category (`Gender`, `Ethnicity`, `Medical conditions`, `Staff group`, `Patient-facing role`, `Index of multiple deprivation`, `Region`) sums cleanly to `8,278`, `17,383`, and `25,661`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation of baseline and event tables, incidence-rate conversions, and log-scale symmetry of the printed Poisson frailty IRRs and CIs. It does not re-fit the Poisson piecewise-constant hazard models with random hospital-site effects or time-varying vaccination and B.1.1.7 covariates, nor does it examine individual-level linked NHS laboratory records or the sensitivity mixed-effects logistic regression reported in Appendix 2.

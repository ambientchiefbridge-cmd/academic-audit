# Audit Report: Short-course primaquine for the radical cure of Plasmodium vivax malaria: a multicentre, randomised, placebo-controlled non-inferiority trial

- Work ID: `clin-pmc6753019`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31285-1`
- PMCID: `PMC6753019`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the IMPROV multicentre randomised, double-blind, placebo-controlled non-inferiority trial published in The Lancet in 2019 (DOI 10.1016/s0140-6736(19)31285-1), comparing 7-day high-dose primaquine (n=935), 14-day primaquine (n=937), and placebo (n=464) across eight clinics in Afghanistan, Ethiopia, Indonesia, and Vietnam. Canonical anchors are the NCBI PMC JATS full text (`pmc_pmc6753019`) and the ClinicalTrials.gov record NCT01814683 (`ctgov_nct01814683`), each verified by SHA-256 checksum in `source_snapshot.json`.

All values cited below are printed directly in the JATS XML tables and text unless labelled as derived. The JATS record contains four tables (Tables 1 to 4) and three figure entries. No figure images were read or digitized for numeric extraction.

## Audited Claims & Verbatim Quotes

We audited Table 4 safety counts and percentages, Table 2 primary incidence rate ratios, and trial registration alignment against NCT01814683. In Table 4 (`Safety endpoints`), under the 42-day window, the row for non-serious grade 3 and 4 adverse events reads "AE (grades 3 and 4) § 0 7 (1·4%) 1 (0·1%)", governed by footnote "Within 42 days of enrolment; excludes SAEs; all events were grade 3." Immediately above it, the serious adverse event row reads "SAE (primaquine-related; all severities) ‡ 0 9 (1·0%) 1 (0·1%)". In Results text, the paper states "Adverse events within 42 days with a severity grade of 3 or 4 were reported in eight patients, mostly in the 7-day primaquine group".

In Table 2 (`Incidence rate of parasitaemia`), the primary comparison between 7-day and 14-day primaquine for symptomatic *Plasmodium vivax* parasitaemia reads "1·19 (0·92–1·53) 0·18". In Table 3 (`Incidence risk of parasitaemia`), the 1-year row for "Parasitaemia of any species" prints "1·42% (1·25–1·59)", "0·38% (0·32–0·44)", and "0·30% (0·24–0·35)" directly below "Any Plasmodium vivax parasitaemia" risks of "58·40% (53·28–63·61)", "15·99% (13·35–19·08)", and "14·75% (12·08–17·93)".

## Deterministic Forensic Verification

Four deterministic checks were executed using the repository forensic kernel:

1. `chk-t4-ae-grades34` (`contingency`): Testing Table 4 `AE (grades 3 and 4)` counts `[0, 7, 1]` against printed arm sizes `[464, 935, 937]` (total 2336) yields exact proportions `0.0%` (placebo), `0.749%` (7-day primaquine), and `0.107%` (14-day primaquine). The printed `1·4%` in the 7-day column (`7/935`) is incompatible with `n=935` (`0.7%` at one decimal place). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t4-sae-related` (`contingency`): Testing the adjacent Table 4 row `SAE (primaquine-related; all severities)` (`[0, 9, 1]`) against `[464, 935, 937]` yields `0.0%`, `0.963%` (rounds to `1.0%`), and `0.107%` (rounds to `0.1%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-irr-primary-symptomatic` (`table_ratio_and_subgroup`): For Table 2 primary IRR `1.19 (0.92–1.53), p=0.18`, the derived geometric midpoint is `1.1864` (rounds to `1.19`) and the implied Wald p-value is `0.186`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct01814683` (`registry_diff`): NCT01814683 was submitted on 2013-03-18 prior to the 2014-07 study start (prospective by ~16 months), with matching primary outcome (`Symptomatic recurrent P. vivax` incidence rate over 12 months, token overlap `0.40`). Actual registry enrollment (`2388`) reconciles exactly with `2338` main-study enrollees (`2336` randomized plus `2` pre-randomization withdrawals) plus `50` G6PD-deficient participants enrolled into the parallel observational arm. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `7` grade 3 or 4 adverse event participants in the 7-day primaquine arm to yield a rounded percentage of `1.4%` (`1.35%` to `1.45%`), the denominator would have to lie strictly between `483` and `518` (for instance `7/500 = 1.40%`). Alternatively, `1.4%` corresponds to `13/935` (`1.39%`, e.g., if `13` events occurred across `7` patients) or twice the true rate `0.749%` (`0.7%`), whereas Table 4's header defines every cell as the proportion of patients reporting each symptom at least once (`n [%]`). In the same row, `1 (0·1%)` for 14-day primaquine uses `n=937` (`1/937 = 0.107%`), and all adjacent rows in the 42-day block use `n=464`, `n=935`, and `n=937`.

Separately, in Table 3, the printed 1-year incidence risks for `Parasitaemia of any species` (`1·42%`, `0·38%`, `0·30%`) match the Table 2 incidence rates per person-year (`1·42`, `0·38`, `0·30`, with identical bounds) rather than cumulative incidence risk percentages, which cannot be lower than the `Any Plasmodium vivax` component (`58·40%`, `15·99%`, `14·75%`).

## Falsification Checks & Alternative Explanations

We checked all Table 4 footnotes (`*`, `†`, `‡`, `§`) and Results text for any reduced evaluable denominator for grade 3 or 4 adverse events. Footnote `§` states only: "Within 42 days of enrolment; excludes SAEs; all events were grade 3." No reduced denominator near `500` is disclosed anywhere in the text or tables. In Table 1, baseline `Fever†` percentages (`267 [57·9%]`, `537 [57·9%]`, `538 [57·5%]`, `1342 [57·8%]`) also deviate slightly from `464`, `935`, `937`, and `2336` (`57.5%`, `57.4%`, `57.4%`, `57.4%`), consistent with ~14 missing baseline temperature measurements (compare `n=2309` with fever clearance data in Results); because missingness in a clinical vital sign is routine, `Fever†` was not flagged as a defect.

## Limitations & Scope of Verdict

This audit inspected the JATS XML full text and NCT01814683 JSON record; the online appendix (pp 1–55) was not retrieved or verified. All 30 IRR and HR confidence intervals across Tables 2 and 3 passed log-midpoint consistency checks (`check_all_ratios`). The `FINDING_CONFIRMED` verdict applies specifically to the Table 4 percentage discrepancy (`7 [1·4%]` vs `0.7%` for `n=935`) alongside the documented Table 3 incidence-rate/risk copy error in the `Parasitaemia of any species` row. The trial's primary efficacy non-inferiority comparison and safety counts remain intact.

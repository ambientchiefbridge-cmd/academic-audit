# Audit Report: Safety and efficacy of the monoclonal antibody L9LS for malaria prevention in children exposed to perennial malaria transmission in Kenya: a randomised, double-blind, placebo-controlled, phase 2 trial.

- Work ID: `clin-pmc13266303`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(26)00258-8`
- PMCID: `PMC13266303`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a double-blind, two-part, randomised, placebo-controlled, phase 2 trial evaluating subcutaneous L9LS in children aged 5 months to 10 years in Siaya county, western Kenya (DOI 10.1016/s0140-6736(26)00258-8). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc13266303`) and ClinicalTrials.gov record NCT05400655 (`ctgov_nct05400655`). Parts 1a and 1b enrolled 96 children (72 L9LS, 24 placebo), and Part 2 enrolled 324 children aged 5-59 months (108 one-dose L9LS, 106 two-dose L9LS, 110 placebo), for 420 randomized participants total.

## Audited Claims & Verbatim Quotes

Four claims were extracted for deterministic verification: (1) Table 1 sex distribution in the 5-17-month efficacy stratum (`28 (52%) 34 (63%) 27 (50%)` female and `26 (48%) 20 (37%) 27 (50%)` male across `n=54` per arm); (2) Table 2 post-dose-1 serious adverse events (`3 (3%)`, `3 (3%)`, and `6 (5%)` across 108, 106, and 110 participants); (3) the post-hoc chi-square comparison of serious adverse events (`χ 2 7·4, p=0·0067`); and (4) trial registration `NCT05400655`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t1-sex-5-17m` (`contingency`): REPRODUCED_CLEAN. Sex counts sum to 54 in each arm (162 total in the 5-17-month stratum), and all printed percentages (52%, 48%, 63%, 37%, 50%) reproduce at 0 decimals.
2. `chk-t2-sae-by-dose` (`contingency`): REPRODUCED_CLEAN. Serious adverse event counts after dose 1 (`3/108 = 2.78%`, `3/106 = 2.83%`, `6/110 = 5.45%`) sum to the 324 randomized Part 2 participants and match 3%, 3%, and 5%.
3. `chk-nhst-posthoc-sae-chi2` (`nhst`): REPRODUCED_CLEAN. Recomputing `chi2 = 7.4` with `df = 1` gives exact `p = 0.00652` (and `chi2 = 7.35` gives `p = 0.00671`), consistent with printed `p = 0.0067`.
4. `chk-registry-nct05400655` (`registry_diff`): REPRODUCED_CLEAN. NCT05400655 was submitted on 2022-05-12, 125 days before the 2022-09-14 start date. Registered enrollment (`912`) represents total consented children (`ParticipantFlow` states 912 consented; the Results text reports `156 + 79 + 679 = 914` consented and `96 + 324 = 420` randomized).

## Counterfactual Mechanism & Sensitivity Analysis

Because the October 2025 results submission on ClinicalTrials.gov retained only the four 7-day local and systemic adverse event primary outcomes in `outcomesModule`, a Wayback Machine pre-enrollment archive of NCT05400655 from June 18, 2022 was inspected as a falsification check. That 2022 snapshot confirms that both the 7-day adverse event outcomes and the 52-week blood-smear *P falciparum* infection efficacy endpoint for two doses of L9LS versus placebo were prospectively registered as Primary Outcome Measures, alongside six Secondary Outcome Measures.

## Falsification Checks & Alternative Explanations

In Table 1 (`Positive blood smear at baseline`), the 5-17-month one-dose L9LS arm (`n=54`) prints `5 (10%)`, whereas `5/54 = 9.26%` (9%). Footnote `‡` states that `Other variables have no missing data`, indicating a 1-percentage-point rounding discrepancy (0.74 percentage points above `9.26%`) in a single baseline cell; the text total `53 (16%) of 324` (`11+14+12+5+9+2 = 53`) is exact. In Table 1 qRT-PCR rows, the nine missing samples specified in footnote `‡` (four, three, and two across arms) reconcile the printed percentages (`26/53 = 49%`, `31/51 = 61%`, `32/55 = 58%`, `23/51 = 45%`, `19/51 = 37%`).

## Limitations & Scope of Verdict

This audit is limited to the four deterministic checks above and does not re-estimate interval-censored Cox proportional hazards models, Anderson-Gill recurrent-event models, or pharmacokinetic curves from raw participant data. Discrepancies noted but not counted as confirmed findings: (a) the single-cell 1-percentage-point rounding discrepancy `5 (10%)` for `5/54` in Table 1; and (b) the omission of efficacy outcomes from `outcomesModule` in the October 2025 ClinicalTrials.gov update despite their presence in the June 2022 pre-registration and `detailedDescription`.

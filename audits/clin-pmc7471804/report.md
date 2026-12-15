# Audit Report: Safety and immunogenicity of an rAd26 and rAd5 vector-based heterologous prime-boost COVID-19 vaccine in two formulations

- Work ID: `clin-pmc7471804`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31866-3`
- PMCID: `PMC7471804`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the two open-label, non-randomised phase 1/2 trials reported by Logunov et al. in *The Lancet* (2020; DOI `10.1016/s0140-6736(20)31866-3`), evaluating frozen (`Gam-COVID-Vac`) and lyophilised (`Gam-COVID-Vac-Lyo`) formulations of a heterologous rAd26-S and rAd5-S COVID-19 vaccine in `76` healthy adults (`38` per study). Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML full text (`pmc_pmc7471804`, which incorporates the online correction published Jan 7, 2021) and both ClinicalTrials.gov records: `NCT04436471` (`ctgov_nct04436471`) and `NCT04437875` (`ctgov_nct04437875`).

In each study, `9` volunteers received `rAd26-S` alone (phase 1), `9` received `rAd5-S` alone (phase 1), and `20` received `rAd26-S` on day 0 plus `rAd5-S` on day 21 (phase 2). Results explicitly note that five backup volunteers per study were not needed and all main-group volunteers were analysed (`18` total in phase 1 `rAd26-S`, `18` total in phase 1 `rAd5-S`, `40` total in phase 2).

## Audited Claims & Verbatim Quotes

Eight deterministic checks cover phase 1 day 14 and neutralising antibody percentages, Table 1 demographics and age dispersion, Table 2 safety margins, and both ClinicalTrials.gov registry records:

1. Phase 1 day 14 IgG rates (`cesec80`): `"IgGs were detected on day 14 in 88·9% of participants after administration of rAd26-S and in 84·2% of participants after administration of rAd5-S (combined data for both the lyophilised and frozen vaccine formulations)"`.
2. Phase 1 neutralising antibody seroconversion (`cesec80`): `"administration of only rAd26-S led to a seroconversion rate of 61·1%"`.
3. Table 1 (`tbl1`) age and sex across the six cohorts (`9, 9, 20, 9, 9, 20`): `"Sex Male 9 (100%) 9 (100%) 14 (70%) 5 (56%) 2 (22%) 14 (70%)"` and `"Age, years 27·8 (5·1) 25·3 (6·1) 26·4 (4·4)"`.
4. Table 2 (`tbl2`) mild hyperthermia: `"Mild (37·0-38·4°C; grade 1) 8 (89%) 2 (22%) 19 (95%) 1 (11%) 1 (11%) 6 (30%)"`.
5. Registry links (`cesec60`): `"These trials are registered with ClinicalTrials.gov , NCT04436471 and NCT04437875 ."`.

## Deterministic Forensic Verification

One GRIM check confirmed an `ARITHMETIC_IMPOSSIBILITY`, while seven checks reproduced cleanly:

1. `chk-grim-phase1-rad5-igg` (`grim` -> `ARITHMETIC_IMPOSSIBILITY`): For combined phase 1 `rAd5-S` (`n = 9 + 9 = 18`), `84.2%` (`0.842` at 3 decimals) cannot be formed by any integer numerator divided by `18`. Specifically, `15/18 = 83.33%` (`83.3%`) and `16/18 = 88.89%` (`88.9%`), yielding a minimum absolute delta of `0.008667` (`0.87` percentage points).
2. `chk-grim-phase1-rad26-igg` (`grim` -> `REPRODUCED_CLEAN`): With `n = 18`, `16/18 = 0.88889` reproduces `88.9%`.
3. `chk-grim-phase1-rad26-nab` (`grim` -> `REPRODUCED_CLEAN`): With `n = 18`, `11/18 = 0.61111` reproduces `61.1%`.
4. `chk-grimmer-t1-age-vac-pb` (`grimmer` -> `REPRODUCED_CLEAN`): Age `26.4 (4.4)` for `n = 20` is integer-feasible (`sum_y = 527`, `sum_y2 = 14247`, exact SD `4.3562`).
5. `chk-t1-sex-6arms` and `chk-t2-hyperthermia-mild` (`contingency` -> `REPRODUCED_CLEAN`): Every count and percentage across all six cohorts (`n = 9, 9, 20, 9, 9, 20`; `N = 76`) reproduces at zero decimals.
6. `chk-registry-nct04436471` and `chk-registry-nct04437875` (`registry_diff` -> `REPRODUCED_CLEAN`): Both records were first submitted on `2020-06-16`, `1` day before the `2020-06-17` start date, list actual enrollment `38` each, and align on day-42 ELISA antibody and adverse-event primary endpoints.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive search over all integer fractions `k / d` shows that no denominator `1 <= d <= 18` produces `84.2%`. The smallest integer fraction rounding to `84.2%` is `16/19 = 84.2105%`, and the next is `32/38 = 84.2105%`. Thus, `84.2%` cannot arise from missing day-14 samples within the `18`-participant cohort (`14/17 = 82.4%`, `15/17 = 88.2%`, `13/16 = 81.3%`, `14/16 = 87.5%`). Instead, it requires an effective denominator of `19` (one participant more than the `18` allocated to phase 1 `rAd5-S`) or `38` (the full single-study sample size).

## Falsification Checks & Alternative Explanations

Checked the Results text for backup-volunteer substitution or missing-sample disclosures: the text explicitly states `"All volunteers in the main group were analysed and additional volunteers from the backup groups were not needed. Thus, in each study, 38 volunteers were vaccinated."` Checked the published erratum (`10.1016/s0140-6736(20)32721-5`, `PMC7831759`), which corrected geometric mean titres (`1345`, `5382`), appendix baseline titres, and an author spelling, leaving `84.2%` unchanged in the corrected JATS text. All integer-count percentages in Tables 1 and 2 (`N = 76`) and phase 2 day 14 IgG (`85.0%` = `34/40`) were checked and matched exactly.

## Limitations & Scope of Verdict

This audit evaluates the corrected published JATS XML and the two ClinicalTrials.gov records without individual participant-level datasets or supplementary appendix tables (`pp 1–22`). The `FINDING_CONFIRMED` verdict applies strictly to the impossible `84.2%` (`n = 18`) day-14 phase 1 `rAd5-S` proportion; as noted in `what_still_stands`, all Table 1 and Table 2 counts, day 21–42 `100%` seroconversion rates, and both trial registry records reproduce cleanly.

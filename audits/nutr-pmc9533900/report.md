# Audit Report: Clinical presentation and virological assessment of confirmed human monkeypox virus cases in Spain: a prospective observational cohort study

- Work ID: `nutr-pmc9533900`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01436-2`
- PMCID: `PMC9533900`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a multicentre prospective observational cohort study of 181 patients with laboratory-confirmed monkeypox across three clinics in Spain, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)01436-2`, PMCID `PMC9533900`, OpenAlex `W4289710891`, cited 759 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc9533900`, SHA-256 `ca5ae3b850b8414fb0865674b10661604ca0afd389a5955e476cd2b1e897abd5`). The Discussion mentions `NCT05476744` once as a separate currently enrolling viral-kinetics study, and because this paper is an observational cohort study rather than a clinical trial, `NCT05476744` is not treated as a registration target for this study.

## Audited Claims & Verbatim Quotes

Four contingency claims from Table 3 (`Association between the presumed route of transmission and epidemiological, clinical, and virological factors`) and the Results section were anchored verbatim: (1) the `Throat PCR` distribution across the three transmission groups (`Not done 48 (44%)`, `Negative 11 (11%)`, `Positive 49 (45%)` in `n=108`; `16 (28%), 18 (31%), 24 (41%)` in `n=58`; `0, 6 (40%), 9 (60%)` in `n=15`); (2) `Systemic symptoms before the rash` (`67 (62%)`, `16 (28%)`, `4 (27%)`); (3) `Presence of proctitis` (`41 (38%)`, `4 (7%)`, `0`); and (4) the Results comparison of throat PCR positivity among tested MSM participants (`"49 [82%] of 60 vs 24 [57%] of 42; p=0·013"`).

## Deterministic Forensic Verification

1. `chk-t3-throat-pcr` (`contingency`): In the `MSM with receptive anal contact (n=108)` column of Table 3, the counts `48` (Not done), `11` (Negative), and `49` (Positive) sum exactly to `108`. However, `11 / 108 = 10.185%`, which rounds to `10%` at zero decimal places rather than the printed `11%`. The kernel flags `CONTINGENCY_MARGIN_IMPOSSIBILITY` for this cell.
2. `chk-t3-systemic-symptoms` (`contingency`): Counts (`67`, `16`, `4`) and complements (`41`, `42`, `11`) sum to `108`, `58`, and `15` (`181` total), and all printed percentages (`62%`, `28%`, `27%`) match exact rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-proctitis` (`contingency`): Counts (`41`, `4`, `0`) sum to `45` (`25%` of `181`), and subgroup percentages (`38%`, `7%`, `0%`) match exact rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-results-throat-pcr-positivity` (`contingency`): Restricting to tested MSM (`60` vs `42`, `102` total), `49/60 = 81.67%` (`82%`) and `24/42 = 57.14%` (`57%`), and the Yates continuity-corrected chi-square p value is `0.0132`, matching the printed `p=0·013`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To test whether `11 (11%)` in Table 3 could arise from a missing-value denominator or forced column summing to 100%, we checked both hypotheses against Table 3 itself. First, `48 + 11 + 49 = 108`, so zero participants in that column are missing from the partition (`48/108 = 44.44%`, `11/108 = 10.19%`, `49/108 = 45.37%`). Reproducing `11%` (`>= 10.5%`) for a numerator of `11` would require a denominator of `<= 104`, which contradicts `48 + 11 + 49 = 108`. Second, in the `Total (n=181)` column immediately to the right (`64 [35%], 35 [19%], 82 [45%]`), the rounded percentages sum to `99%` rather than being forced to `100%`, and every other percentage across Tables 1, 2, and 3 uses standard nearest-integer rounding (`19/181 = 10.50%` printed `10%`, `16/58 = 27.59%` printed `28%`).

## Falsification Checks & Alternative Explanations

We inspected the Table 3 footnote (`"Data are median (IQR) or n (%). MSM=men who have sex with men."`) and the Table 2 footnote (`* n=144; † Denominators are smaller...`) to ensure no reduced-denominator disclosure applied to Table 3. None does. A likely typographical mechanism is repeating the count `11` inside the parentheses as `(11%)` rather than `(10%)`. Separately, in the Results prose, the sentence comparing systemic symptoms before rash (`67 [62%] vs 16 [28%], absolute difference 34% [28 to 62]; p<0·0001`) prints an asymmetric confidence interval `[28 to 62]` around `34%` whereas the normal-approximation 95% CI for `67/108 - 16/58` (`34.45%`) is `[19.8% to 49.2%]`; this prose CI is recorded as a secondary discrepancy.

## Limitations & Scope of Verdict

The confirmed finding is a single-cell percentage arithmetic error (`11/108 = 10.19%` printed as `11%`) in Table 3 plus the secondary prose CI discrepancy noted above. As stated in `what_still_stands`, the underlying participant counts (`48, 11, 49`), clinical findings, and primary group comparisons all remain arithmetically intact.

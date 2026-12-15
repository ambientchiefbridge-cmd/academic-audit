# Audit Report: Azithromycin for community treatment of suspected COVID-19 in people at increased risk of an adverse clinical course in the UK (PRINCIPLE): a randomised, controlled, open-label, adaptive platform trial

- Work ID: `clin-pmc7972318`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00461-x`
- PMCID: `PMC7972318`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the PRINCIPLE adaptive platform trial report on azithromycin in community COVID-19 published in *The Lancet* (2021). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7972318`), recorded with its SHA-256 hash in `source_snapshot.json`. The trial reports registration in ISRCTN (`ISRCTN86534580`), and no ClinicalTrials.gov record is linked.

Of 2265 randomly assigned participants, 1388 eligible participants contributed to the baseline characteristics in Table 1 (526 azithromycin plus usual care, 862 usual care alone). Table 2 presents Bayesian primary outcomes for the primary analysis population (`500` vs `823`), and Table 3 presents secondary outcomes for the concurrent randomisation population (`500` vs `629`). No values were read from figure images.

## Audited Claims & Verbatim Quotes

Six claims across Tables 1, 2, and 3 were extracted and verified against the JATS XML using `desk.py quote`:

1. Table 1 (`tbl1`) ethnicity block: `"Ethnicity † White 434 (83%) 700 (82%) 1134 (82%) Mixed background 10 (2%) 22 (3%) 32 (2%) South Asian 21 (4%) 34 (4%) 55 (4%) Black 2 (<1%) 5 (1%) 7 (1%) Other 12 (2%)"` and `"Missing data 47 (9%) 92 (11%) 139 (10%)"`.
2. Table 1 (`tbl1`) baseline age: `"Azithromycin plus usual care (n=526) Usual care alone * (n=862) Total (n=1388) Age (years) 60·9 (7·9) 60·5 (7·8) 60·7 (7·8)"`.
3. Table 1 (`tbl1`) baseline WHO-5 Well-Being Index: `"WHO-5 Well-Being Index score 49·9 (25·4) 49·5 (24·2) 49·7 (24·7) Missing data 0 24 (3%) 24 (2%)"`.
4. Table 2 (`tbl2`) coprimary first reported recovery: `"First reported recovery 402/500 (80%) 631/823 (77%)"`.
5. Table 3 (`tbl3`) secondary sustained recovery hazard ratio: `"Time to sustained recovery (days) 19 (7 to not reached) 20 (7 to not reached) 0·94 (0·81 to 1·09) * 0·39"`.
6. Table 1 (`tbl1`) baseline sex distribution: `"Sex Female 301 (57%) 486 (56%) 787 (57%) Male 224 (43%) 375 (44%) 599 (43%) Missing data 1 (<1%) 1 (<1%) 2 (<1%)"`.

## Deterministic Forensic Verification

1. `chk-t1-ethnicity-usual-care-pct` (`contingency`): In Table 1, the six ethnicity counts for the Usual care alone column (`700`, `22`, `34`, `5`, `9`, `92`) sum to `862`, matching the header `n=862`. Dividing `700` by `862` gives `81.2065%`, which rounds to `81%` at zero decimal places rather than the printed `82%` (a `0.79`-percentage-point discrepancy). Meanwhile, `434/526 = 82.51%` (`83%`), `1134/1388 = 81.70%` (`82%`), and `92/862 = 10.67%` (`11%`) match the printed values. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-age-weighted-conservation` (`table_ratio_and_subgroup`): Combining `60.9` (`SD 7.9`, `n=526`) and `60.5` (`SD 7.8`, `n=862`) yields a derived weighted mean of `60.652` (`60.7` rounded) and a feasible ANOVA pooled SD range of `7.786` to `7.889`, matching the printed `60.7 (7.8)`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-who5-weighted-conservation` (`table_ratio_and_subgroup`): Using non-missing denominators (`526` and `862 - 24 = 838`, total `1364`), the derived weighted mean is `49.654` (`49.7` rounded) and the feasible ANOVA pooled SD range is `24.611` to `24.712`, matching the printed `49.7 (24.7)`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-primary-recovery-counts` (`contingency`): Primary recovery proportions `402/500 = 80.40%` (`80%`) and `631/823 = 76.67%` (`77%`) match Table 2. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-secondary-sustained-recovery-hr` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.81` and `1.09` is `0.9396` (matching `0.94`), and the derived Wald p value is `0.415` (consistent with printed `0.39`). Verdict: `REPRODUCED_CLEAN`.
6. `chk-t1-sex-by-arm` (`contingency`): Sex counts (`301` female, `224` male, `1` missing vs `486` female, `375` male, `1` missing) sum exactly to `526`, `862`, and `1388`, and all four non-missing percentages (`57%`, `43%`, `56%`, `44%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We checked whether excluding missing ethnicity observations (`92`) could explain `82%`; however, `700 / (862 - 92) = 700/770 = 90.91%`, which is 9 points above `82%`, and the `Missing data` row itself reports `92 (11%)` using `862` (`92/862 = 10.67%`). Summing the printed percentages in the Usual care ethnicity column gives `82 + 3 + 4 + 1 + 1 + 11 = 102%` (compared with `101%` if White were `81%`). Because `1134/1388 = 81.70%` in the adjacent Total column rounds to `82%`, the Usual care cell likely reflects either a rounding slip or copying `82%` from the Total column.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes (`*` through `¶`); footnote `†` notes only that ethnicity data were collected retrospectively via medical notes review, with no exclusion of participants from the denominator. All other `n (%)` cells in Table 1 across all three columns (`n=526`, `n=862`, `n=1388`) were tested and match their respective column totals within standard half-up rounding. Bayesian credible intervals in Table 2 were intentionally excluded from log-midpoint symmetry checks per audit standards.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies solely to the single `White` ethnicity percentage (`82%` vs `81%`) in the Usual care alone column of Table 1. Both Bayesian coprimary endpoints in Table 2, all secondary outcomes in Table 3, all other Table 1 counts and continuous summaries, and the study's clinical conclusion remain unaffected.

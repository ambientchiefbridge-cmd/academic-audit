# Audit Report: Symptom prevalence, duration, and risk of hospital admission in individuals infected with SARS-CoV-2 during periods of omicron and delta variant dominance: a prospective observational study from the ZOE COVID Study

- Work ID: `nutr-pmc8989396`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00327-0`
- PMCID: `PMC8989396`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a prospective longitudinal observational study from the ZOE COVID Study app comparing 29 217 omicron-period cases and 33 785 delta-period cases (1:1 matched sample: 4990 per group), published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00327-0`, PMCID `PMC8989396`, OpenAlex `W4223603433`, cited 951 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc8989396`, SHA-256 `e74a8afb4d1d14d0d46dad117acd8001eb2e8e57b5db2c6ab73fe22552d67e42`). Because this is an observational app cohort study, clinical trial registration rules do not apply.

## Audited Claims & Verbatim Quotes

Six quantitative claims across Table 1 (`tbl1`) and the Results section (`cesec80`) were anchored verbatim: (1) Table 1 matched ethnicity (`"Ethnicity White 27 930 (96%) 32 540 (96%) 4699 (95%) 4771 (96%) Other 1287 (4%) 1245 (4%) 291 (5%) 219 (4%)"`); (2) Results hoarse voice prevalence (`"persistent cough (2486 [49·8%]), and hoarse voice (2145 [42·6%], figure 1A )"`); (3) Table 1 matched vaccine-dose counts (`"Two vaccine doses 3929 (13%) 32 724 (97%) 3929 (79%) 3929 (79%) Three vaccine doses 25 288 (87%) 1061 (3%) 1061 (21%) 1061 (21%)"`); (4) hospital admission (`"omicron 94 [1·9%] of 4990 individuals, delta 130 [2·6%] of 4990; OR 0·75, 95% CI 0·57-0·98; p=0·03"`); (5) loss of smell (`"loss of smell OR 0·17, 95% CI 0·16-0·19 [p<0·001]"`); and (6) sore throat (`"sore throat OR 1·55, 95% CI 1·43-1·69 [p<0·001]"`).

## Deterministic Forensic Verification

1. `chk-t1-matched-ethnicity` (`contingency`): In the matched omicron arm (`n=4990`), `4699 + 291 = 4990` exact. However, `4699 / 4990 = 94.168%` (`94%` rounded, printed `95%`) and `291 / 4990 = 5.832%` (`6%` rounded, printed `5%`). Both cells fail exact rounding (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). In the matched delta arm, `4771 / 4990 = 95.61%` (`96%`) and `219 / 4990 = 4.39%` (`4%`) match.
2. `chk-results-hoarse-voice` (`contingency`): `2145 / 4990 = 42.986%`, which rounds to `43.0%` at one decimal place rather than the printed `42.6%`. The kernel flags `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-matched-doses` (`contingency`): `3929/4990 = 78.74%` (`79%`) and `1061/4990 = 21.26%` (`21%`) match in both matched groups (`REPRODUCED_CLEAN`).
4. `chk-hosp-admission-or` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.57, 0.98]` is `0.7474` (`0.75` rounded) and implied Wald p is `0.035` (`p=0.03`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-or-loss-of-smell` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.16, 0.19]` is `0.1744`, overlapping `[0.165, 0.175]` for `0.17` (`REPRODUCED_CLEAN`).
6. `chk-or-sore-throat` (`table_ratio_and_subgroup`): Geometric midpoint of `[1.43, 1.69]` is `1.5546`, rounding to `1.55` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For matched omicron ethnicity, `4699 + 291 = 4990`, so no missingness or excluded subgroup can reconcile `95%` and `5%`. Reaching `95%` (`>= 94.5%`) for `4699` requires a denominator of at most `4972`, whereas reaching `5%` (`< 5.5%`) for `291` requires a denominator of at least `5291`; no single denominator satisfies both simultaneously. For hoarse voice, `42.6%` of `4990` corresponds to `2126` participants (`2126 / 4990 = 42.61%`), 19 participants below the printed `2145`. Every other symptom count reported in the same Results paragraph (`4073, 3888, 3529, 3033, 2631, 3818, 3729, 3517, 3143, 2486`) divides by `4990` to match its printed one-decimal percentage.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes and Results prose for any denominator adjustments. None is disclosed for matched ethnicity or hoarse voice. Two secondary observations outside the six counted checks were also noted: (a) in Table 1 overall omicron sex (`18 709` female + `10 506` male = `29 215` vs total `29 217`), two participants are unattributed in the binary sex rows; and (b) in Results, the matched subset recovering within 21 days is stated as `"(1530 in each group)"` whereas Table 1 reports `1257 (25%)` in each matched group, and the printed 95% confidence intervals around the mean durations (`8.89 [8.61-9.17]` with SD `5.04`, and `6.87 [6.58-7.16]` with SD `5.21`) match `1.96 * SD / sqrt(1257)` (`+/- 0.28` and `+/- 0.29`) rather than `n = 1530` (`+/- 0.25` and `+/- 0.26`).

## Limitations & Scope of Verdict

This audit evaluated Table 1 demographics, printed symptom and hospitalisation counts/percentages, and primary adjusted odds ratios in the JATS XML full text. Supplementary files (`appendix`) and individual-level ZOE app records were not accessed. As summarized in `what_still_stands`, the primary clinical findings and logistic regression estimates remain intact.

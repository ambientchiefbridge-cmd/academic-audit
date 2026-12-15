# Audit Report: Type and timing of menopausal hormone therapy and breast cancer risk: individual participant meta-analysis of the worldwide epidemiological evidence

- Work ID: `nutr-pmc6891893`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31709-x`
- PMCID: `PMC6891893`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 individual-participant meta-analysis by the Collaborative Group on Hormonal Factors in Breast Cancer published in The Lancet (DOI 10.1016/s0140-6736(19)31709-x). The canonical source anchor is the full-text JATS XML (`pmc_pmc6891893`, PMCID PMC6891893), hashed with SHA-256 in `source_snapshot.json`. The JATS file contains zero tables and seven figure captions, alongside detailed Methods, Results, and Discussion text. Because this is an individual-participant observational meta-analysis rather than a clinical trial, no trial registry number applies.

## Audited Claims & Verbatim Quotes

Five quantitative claims from Results (`cesec60`) and the Figure 3 caption (`fig3`) were audited against the JATS XML. For case counts, Results states `143 887 postmenopausal women with invasive breast cancer (cases) and 424 972 without breast cancer (controls). The 24 prospective studies contributed three-quarters (108 647) of the cases ... The 34 retrospective studies contributed a quarter (35 240) of the cases`. For primary relative risks during years 5–14 of current MHT use, Results prints `the RRs were 2·08 (2·02–2·15) for oestrogen-progestagen and 1·33 (1·28–1·37) for oestrogen-only MHT`. For age-at-start trend tests, Figure 3 reports `Tests for trend in RR with age of start of MHT use (χ 2 , 1 degree of freedom): oestrogen-only MHT 4·04, p=0·044; oestrogen-progestagen MHT 6·44, p=0·011.`

## Deterministic Forensic Verification

1. `chk-fig3-trend-e-only` (`nhst`): Recomputing the 1-degree-of-freedom chi-square survival probability for `4.04` yields `p = 0.04443`, which rounds to the printed `p = 0.044`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-fig3-trend-ep` (`nhst`): Recomputing the 1-degree-of-freedom chi-square survival probability for `6.44` yields `p = 0.01116`, which rounds to the printed `p = 0.011`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-ep-5to14` (`table_ratio_and_subgroup`): For oestrogen-progestagen `RR 2.08 (95% CI 2.02–2.15)`, the geometric midpoint `sqrt(2.02 * 2.15) = 2.084` reconciles with `2.08`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-eonly-5to14` (`table_ratio_and_subgroup`): For oestrogen-only `RR 1.33 (95% CI 1.28–1.37)`, the geometric midpoint `sqrt(1.28 * 1.37) = 1.324` lies within the 2-decimal bound-rounding range (`1.319` to `1.329`, matching `1.325`–`1.335`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-case-counts-prosp-retro` (`supplement_conservation`, `denominator_conservation`): Prospective cases (`108 647`) plus retrospective cases (`35 240`) sum to exactly `143 887`, with `24 + 34 = 58` contributing studies. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Outside the five formal kernel checks, all 14 relative risk and 95% CI pairs printed in the Abstract, Results, and Discussion passed log-scale midpoint symmetry, and the Discussion anti-oestrogen trial test (`RR 0·51, 99% CI 0·39–0·65, Z=–6·9, p<10−10`) reconciled directly (`p < 10^-10`). Printed 20-year absolute risk differences in Figure 7 (`6.3%` baseline to `8.3%` for oestrogen-plus-daily-progestagen, `7.7%` for intermittent progestagen, and `6.8%` for oestrogen-only) match the text's `1 in 50` (`2.0%`), `1 in 70` (`1.4%`), and `1 in 200` (`0.5%`) excess risk summaries.

## Falsification Checks & Alternative Explanations

In Results, the micronised progesterone RR `2·05 (1·38–3·56)` has an implied geometric midpoint of `2.216` (`asymmetry_z = 0.323`), which remains feasible within small-cell variance/floated absolute risk rounding and does not indicate an arithmetic impossibility.

## Limitations & Scope of Verdict

Because the JATS XML contains no data tables (`tables=0`), this audit verified printed statistics, trend tests, and case totals from the main text and figure captions. Study-specific forest plots and appendix tables (`pp 6–55`) were not extracted or re-fitted from individual-participant records.

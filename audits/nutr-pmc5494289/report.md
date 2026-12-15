# Audit Report: Mortality risks associated with emergency admissions during weekends and public holidays: an analysis of electronic health records

- Work ID: `nutr-pmc5494289`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30782-1`
- PMCID: `PMC5494289`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the electronic health record cohort study by Walker and colleagues published in The Lancet (2017; 390: 62-72, DOI `10.1016/s0140-6736(17)30782-1`), analyzing `503 938` emergency admissions across `257 596` individuals at four Oxford University Hospitals NHS Foundation Trust hospitals from 2006 to 2014. Because this is an observational EHR analysis rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5494289`), recorded with its SHA-256 hash in `source_snapshot.json`.

All values checked here are taken from the Abstract, Methods, Results, and Table 1 of the cached JATS XML. Figures 1-4 and the supplementary appendix were not retrieved or digitized.

## Audited Claims & Verbatim Quotes

Five primary quantitative claims from Results and Table 1 were verified:

1. Crude 30-day mortality by weekday versus weekend admission: "18 313 (4·7%) of 385 647 patients admitted on a weekday died within 30 days of admission, compared with 6070 (5·1%) of 118 291 patients admitted on a weekend (p<0·0001" (`.//sec[@id='cesec70']`).
2. Table 1 sex counts by admission day: weekday Female `196 295 (50·9%)` and Male `189 352 (49·1%)` (`n = 385 647`), weekend Female `59 035 (49·9%)` and Male `59 256 (50·1%)` (`n = 118 291`), total Female `255 330 (50·7%)` and Male `248 608 (49·3%)` (`n = 503 938`) (`.//table-wrap[@id='tbl1']`).
3. Model A Saturday versus Wednesday adjusted relative risk: `1·08 [95% CI 1·03-1·14]` (`.//sec[@id='cesec70']`).
4. Model A Sunday versus Wednesday adjusted relative risk: `1·09 [1·03-1·14]` (`.//sec[@id='cesec70']`).
5. Model B weekend 1100-1500 h relative mortality risk: `1·18-times increase (95% CI 1·10-1·27)` (`.//sec[@id='cesec70']`).

## Deterministic Forensic Verification

All five checks passed under the repository's deterministic kernels, alongside an exhaustive programmatic scan of Table 1:

1. `chk-t1-weekday-weekend-30d-mortality` (`contingency`). Weekday (`18 313 / 385 647 = 4.749%`) and weekend (`6070 / 118 291 = 5.131%`) counts sum to `24 383 / 503 938` (`4.838%`), with an exact uncorrected chi-square statistic of `28.81` (`p = 8.00e-08 < 0.0001`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sex-by-admission-day` (`contingency`). Row totals (`385 647` and `118 291`), column totals (`255 330` and `248 608`), and all four cell percentages (`50.9%`, `49.1%`, `49.9%`, `50.1%`) match exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-arr-saturday-model-a` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.03` and `1.14` is `1.084`, matching `1.08`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-arr-sunday-model-a` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.03` and `1.14` is `1.084` (bound-rounding interval `1.079-1.089`), overlapping `[1.085, 1.095]` for `1.09`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-arr-weekend-1100-1500` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.10` and `1.27` is `1.182`, matching `1.18`. Verdict: `REPRODUCED_CLEAN`.

Exhaustive programmatic checks across every row and column of Table 1 confirmed that weekday (`80 950 + 75 596 + 75 732 + 74 975 + 78 394 = 385 647`) and weekend (`59 242 + 59 049 = 118 291`) admission counts, 30-day death counts (`18 313 + 6070 = 24 383`), and all reported percentages across all five columns reproduce within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under Cox proportional hazards regression, reported relative risks and symmetric 95% confidence bounds must satisfy log-scale midpoint equality within rounding of the two-decimal bounds. Bound-rounding intervals are `1.079-1.089` for `[1.03, 1.14]` and `1.177-1.187` for `[1.10, 1.27]`, both overlapping the printed point estimates. Likewise, `18 313 / 385 647 = 4.749%` rounds to `4.7%` under standard one-decimal rounding (`4.75` half-to-even or `4.7486` half-up), leaving zero percentage discrepancy.

## Falsification Checks & Alternative Explanations

In Table 1, the column `Deaths within 30 days (n=24 383)*` prints row-wise case fatality rates (`deaths / row total emergency admissions`) rather than column percentages, as explicitly disclosed in the table footnote (`*Column shows number of deaths as a proportion of emergency admissions`). Accounting for that denominator rule confirms every percentage in all five columns of Table 1 (`0` mismatches). Additionally, the residual adjusted relative risks after model B adjustment (`1.07 [1.01-1.13]` for Saturday and `1.05 [1.00-1.11]` for Sunday) and complete-test subgroup risks (`1.11 [1.05-1.17]` and `1.11 [1.05-1.18]`) are likewise log-symmetric around `1.068`, `1.054`, `1.108`, and `1.113`.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers Table 1 counts and percentages, the unadjusted weekday-versus-weekend mortality comparison, and the printed Cox regression adjusted relative risks and 95% confidence intervals. Individual-level IORD electronic health records, spline knots, and appendix regression tables were not available in the source snapshot.

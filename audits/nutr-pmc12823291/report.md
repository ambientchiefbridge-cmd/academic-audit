# Audit Report: Maternal and neonatal outcomes after infection with monkeypox virus clade I during pregnancy in DR Congo: a pooled, prospective cohort study

- Work ID: `nutr-pmc12823291`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)02309-8`
- PMCID: `PMC12823291`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a pooled prospective cohort study of 89 pregnant women and adolescent girls with PCR-confirmed monkeypox virus (MPXV) clade I infection across three provinces in DR Congo, combining three cohort studies (MBOTE-SK, PREGMPOX, Uvira mpox) and pregnant participants from the PALM007 trial (DOI `10.1016/s0140-6736(25)02309-8`). The canonical source anchor is the JATS XML full text (`pmc_pmc12823291`), hashed in `source_snapshot.json`.

All numerical figures in this report are taken verbatim from the JATS XML tables and text unless labelled as derived. The precheck reference check returned HTTP 429, so no citation-level checks were performed, and the figure was not read.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover Table 3 (`tbl3`) pregnancy outcome denominators and Table 4 (`tbl4`) contingency counts, percentages, and p values for HIV co-infection, MPXV exposure type, maternal age group, and gestational trimester. In Table 4, footnote `†` states `†Fisher's exact test for categorical variables and Wilcoxon rank-sum test for continuous variables.` Under that `p value†` column, `Living with HIV` reports `No 28/31 (90%) 14/28 (50%) 14/28 (50%) 1 (ref) 0·0002` and `Yes 3/31 (10%) 0 3/3 (100%) 2·0 (1·4-2·9)`, while `Type of MPXV exposure` reports `14/30 (47%) 16/30 (53%)` versus `2/13 (15%) 11/13 (85%)` with `RR 1·6 (1·1-2·4)` and `p=0·026`. Both `p=0·0002` and `p=0·026` are also highlighted in the Abstract. Table 3 prints `Missed abortion (<20 weeks of gestation) 4/89 (5%)` among sub-rows using denominator `69`. Table 4 prints `19-34 46/69 (67%) 20/46 (44%) 26/46 (57%)`.

## Deterministic Forensic Verification

1. `chk-t4-hiv-fisher-mismatch` (`contingency`). For `[[14, 14], [0, 3]]`, two-sided Fisher's exact test (specified by footnote `†`) yields `p=0.2323` (derived); uncorrected chi-squared yields `p=0.0982` and Yates-corrected chi-squared yields `p=0.2967`. All three tests exceed `0.05`, reversing the significance decision of the printed `p=0.0002`. Verdict: DECISION_P_MISMATCH.
2. `chk-t4-exposure-fisher-mismatch` (`contingency`). For `[[14, 16], [2, 11]]`, two-sided Fisher's exact test yields `p=0.0855` (derived; uncorrected chi2 `p=0.0513`, Yates `p=0.1084`), all `>= 0.05`, reversing the significance decision of the printed `p=0.026`. Verdict: DECISION_P_MISMATCH.
3. `chk-t3-missed-abortion-denom` (`contingency`). `Missed abortion` prints `4/89 (5%)`, switching denominator from `69` (participants with known outcomes) to `89` (all enrolled women), even though `16 + 4 + 11 + 3 + 1 = 35` sums the `35/69` adverse outcomes. Moreover, `4/89 = 4.49%` (derived, rounds to `4%`) and `4/69 = 5.80%` (rounds to `6%`), so neither denominator produces `5%`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t4-age-19-34-pct` (`contingency`). In the `19-34` age row, `20/46 = 43.48%` (derived), which rounds to `43%` rather than printed `44%`, causing row percentages to sum to `101%`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
5. `chk-t4-trimester` (`contingency`). Trimester counts `[[1, 17], [9, 13], [24, 5]]` sum to `18`, `22`, and `29` (`69` total) and reproduce all six printed percentages (`6%`, `94%`, `41%`, `59%`, `83%`, `17%`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputation of log-scale Wald tests from every printed Poisson robust `RR (95% CI)` in Table 4 explains the origin of the discordant p values. For `Living with HIV`, `RR = 2.0 (1.4–2.9)` implies a log-scale SE of `0.1857` and Wald `p = 0.00019` (derived, rounding to `0.0002`). Because all `3` HIV-positive participants had adverse outcomes (`0` healthy), the robust sandwich variance collapses at the `100%` boundary, producing an extreme Wald p value despite only `n=3` exposed observations and Fisher's exact `p=0.2323`. Across the rest of Table 4, printed p values track Poisson Wald tests (`sexual contact` Wald `p=0.018` vs printed `0.026` vs Fisher `0.0855`; `skin lesion viral load` Wald `p=0.050` vs printed `0.045` vs Fisher `0.0088`) rather than the footnoted Fisher's exact test.

## Falsification Checks & Alternative Explanations

We checked whether any alternative contingency test (`chi2_uncorrected`, `chi2_yates`, or one-sided Fisher) could reproduce `p=0.0002` for `[[14, 14], [0, 3]]` or `p=0.026` for `[[14, 16], [2, 11]]`. Even one-sided Fisher's exact p is `0.1513` for HIV and `0.0480` for sexual exposure, confirming that the printed `0.0002` and `0.026` came from the Poisson robust regression model rather than Fisher's exact test as footnoted.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies to the two Table 4 p-value mismatches (`DECISION_P_MISMATCH`) and the two percentage/denominator errors in Tables 3 and 4 (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). As stated in `what_still_stands`, the pooled cohort's descriptive clinical data, overall fetal loss count (`31/69`), congenital mpox observations (`4/69`), and first-trimester risk gradient remain supported by the reported counts.

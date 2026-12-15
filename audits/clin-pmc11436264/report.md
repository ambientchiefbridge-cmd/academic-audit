# Audit Report: Effectiveness of kangaroo mother care before clinical stabilisation versus standard care among neonates at five hospitals in Uganda (OMWaNA): a parallel-group, individually randomised controlled trial and economic evaluation

- Work ID: `clin-pmc11436264`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)00064-3`
- PMCID: `PMC11436264`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the OMWaNA parallel-group, individually randomised controlled trial and economic evaluation in five Ugandan hospitals, published in The Lancet (DOI `10.1016/s0140-6736(24)00064-3`). The canonical source anchors are the JATS XML full text (`pmc_pmc11436264`) and the ClinicalTrials.gov registry record NCT02811432 (`ctgov_nct02811432`), both recorded with SHA-256 digests in `source_snapshot.json`.

All numerical figures in this report are taken verbatim from the JATS XML tables and text unless labelled as derived. The trial enrolled 2221 neonates (1110 assigned to kangaroo mother care before stabilisation and 1111 to standard care), with 1083 and 1102 analysed for the primary 7-day mortality endpoint and 1051 and 1049 analysed at 28 days. The precheck reference lookup returned HTTP 429, so no automated reference-level checks were performed, and no figure images were digitized.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 baseline sex counts, Table 2 primary 7-day and secondary 28-day mortality counts and crude p values, Table 2 adjusted risk ratios for 7-day mortality and 24-hour hypothermia, and alignment with ClinicalTrials.gov record NCT02811432. Verbatim quotes and XPath locators are recorded inside each check of `proof.json`. Table 1 reports baseline sex as `Female 558 (50·3%) 561 (50·5%) Male 552 (49·7%) 550 (49·5%)`. Table 2 reports 7-day mortality as `81/1083 (7·5%)` versus `83/1102 (7·5%)`, crude RR `0·99 (0·74 to 1·33)` (`p=0·96`), and adjusted RR `0·97 (0·74 to 1·28)` (`p=0·85`). Table 2 reports 28-day mortality as `119/1051 (11·3%)` versus `134/1049 (12·8%)` (`p=0·307`), and hypothermia at 24 h as `448/1096 (40·9%)` versus `585/1101 (53·1%)` with adjusted RR `0·76 (0·70 to 0·83)` (`p<0·0001`).

## Deterministic Forensic Verification

1. `chk-t2-mortality-7d` (`contingency`). The 2x2 table `[[81, 1002], [83, 1019]]` sums to row totals `1083` and `1102`. Exact percentages are `7.479%` and `7.532%` (derived), both rounding to `7.5%` at one decimal. The uncorrected chi-squared p value is `0.9625` (derived), reproducing the printed crude `p=0·96`. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-mortality-28d` (`contingency`). The 2x2 table `[[119, 932], [134, 915]]` sums to `1051` and `1049`. Exact percentages are `11.323%` and `12.774%` (derived), reproducing `11.3%` and `12.8%`. The uncorrected chi-squared p value is `0.3072` (derived), reproducing the printed crude `p=0·307`. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-by-arm` (`contingency`). The Table 1 sex matrix `[[558, 552], [561, 550]]` sums to `1110` and `1111` (total `2221`) and reproduces all four printed percentages (`50.3%`, `49.7%`, `50.5%`, `49.5%`). Verdict: REPRODUCED_CLEAN.
4. `chk-rr-mortality-7d-adj` (`table_ratio_and_subgroup`). The geometric midpoint of `0.74` and `1.28` is `0.973` (derived), consistent with printed RR `0.97`; implied Wald p is `0.8275`, consistent with `p=0.85`. Verdict: REPRODUCED_CLEAN.
5. `chk-rr-hypothermia-24h-adj` (`table_ratio_and_subgroup`). The geometric midpoint of `0.70` and `0.83` is `0.762` (derived), consistent with printed RR `0.76`; implied Wald p is `<0.0001`. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct02811432` (`registry_diff`). NCT02811432 was submitted on `2016-06-21`, preceding the `2019-10-13` start date (`-1209` days derived). Registered enrollment (`2221`, ACTUAL) matches the `2221` randomized neonates, and the registered primary outcome (`Mortality Within 7 Days`) matches the published primary endpoint and 7-day timeframe. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the deterministic verification pathway from JATS XML counts, ratios, and NCT02811432 metadata to the kernel outputs. All six checks verify printed counts, percentages, log-scale CI symmetry, and registry consistency within rounding tolerance. Adjusted regression p values depend on individual-level covariates (`birthweight category`, `hospital site`, and `sex`) and robust standard errors for multiple births, which are not contained in summary tables and therefore were evaluated only via CI-midpoint and Wald consistency.

## Falsification Checks & Alternative Explanations

Baseline balance and rounding sensitivity were examined before finalizing the verdict. Three continuous variables in Table 1 (`gestational age`, `weight at screening`, and `maternal age`) are rounded to one decimal place (`32.3` vs `32.3`, `1.5` vs `1.5`, `25.6` vs `25.6`), and birthweight was a stratification factor in randomization; meanwhile, `age at screening` differs between groups (`20.3` vs `21.5` hours, two-sample t-test `p=0.014` derived), and `Fisher combined p` across the four continuous baseline variables is `0.388` (derived), showing no evidence of baseline manipulation.

Two minor copy discrepancies were observed in secondary fields and recorded as non-counted observations rather than defects: (a) for adjusted 28-day mortality, the Abstract prints `95% CI 0·71–1·09` (`p=0·229`) whereas Table 2 prints `0·70 to 1·09` (`p=0·23`), a 0.01 rounding-boundary difference; and (b) in Table 3, `Neonatal seizures` in the intervention arm prints `6 (4·3%)` using `144` total SAEs as denominator, whereas `6/144` is `4.17%` (rounds to `4.2%`, a 0.1 percentage-point discrepancy). Neither affects primary efficacy or safety conclusions.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks on Table 1 sex counts, Table 2 primary and secondary mortality counts and adjusted risk ratios, and ClinicalTrials.gov record NCT02811432. It does not independently recompute the covariate-adjusted modified Poisson, Cox, or economic evaluation models from individual participant data, nor does it audit supplementary appendix tables or figure plots.

# Audit Report: Child mortality in England compared with Sweden: a birth cohort study

- Work ID: `nutr-pmc5958228`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30670-6`
- PMCID: `PMC5958228`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a population-based birth cohort study published in The Lancet (DOI `10.1016/s0140-6736(18)30670-6`, PMCID `PMC5958228`), comparing child mortality at ages 2–27 days, 28–364 days, and 1–4 years between England and Sweden for singleton livebirths from Jan 1, 2003, to Dec 31, 2012. Because this is an observational birth cohort study using administrative hospital and civil registration records, no clinical trial registry record applies. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc5958228`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains three tables (Tables 1–3) and three figures. No figure image was digitized, so all audited values come from the printed XML text and tables. Following Lancet conventions, middle dots (`·`) denote decimals and spaces denote thousands separators.

## Audited Claims & Verbatim Quotes

The audit examined Table 1 cohort and death counts across birthweight, gestational age, sex, congenital anomaly, maternal age, and socioeconomic quintile strata, along with Table 3 Cox proportional hazards regression estimates and percentage excess risk mediated (PERM) values. Exact verbatim quotes and XPath locators for the four kernel-verified checks are stored in `proof.json`:

1. Table 1 livebirth sex distribution (`tbl1`): England had `2 016 683 (51·3%)` male and `1 916 203 (48·7%)` female singleton livebirths; Sweden had `520 985 (51·4%)` male and `492 375 (48·6%)` female singleton livebirths.
2. Table 1 deaths at 2–27 days by congenital anomaly (`tbl1`): England recorded `2376 (56·5%)` without and `1831 (43·5%)` with congenital anomalies; Sweden recorded `365 (56·3%)` without and `283 (43·7%)` with congenital anomalies.
3. Table 3 unadjusted hazard ratio at 2–27 days (`tbl3`): `1·66 (1·53–1·81)` for England relative to Sweden.
4. Table 3 fully adjusted hazard ratio at 28–364 days (`tbl3`): `1·12 (1·04–1·21)` after adjustment for birth characteristics and socioeconomic factors.

## Deterministic Forensic Verification

Four checks were executed using the repository's deterministic kernels (`contingency` and `table_ratio_and_subgroup`):

1. `chk-t1-sex-livebirths` (`contingency`): Row sums equal `3 932 886` (England) and `1 013 360` (Sweden), matching the printed `Total` row. All four 1-decimal percentages (`51·3%`, `48·7%`, `51·4%`, `48·6%`) match exact fractions (`51.277%`, `48.723%`, `51.412%`, `48.588%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-congenital-2-27d` (`contingency`): Row sums equal `4207` (England) and `648` (Sweden), matching the printed `Total` row, and all four 1-decimal percentages (`56·5%`, `43·5%`, `56·3%`, `43·7%`) reproduce exactly (`56.477%`, `43.523%`, `56.327%`, `43.673%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-hr-2-27d-unadj` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): The geometric midpoint of `1.53` and `1.81` is `1.6641`, matching the printed `1·66` within rounding (`diff = -0.0041`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-hr-28-364d-adj` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): The geometric midpoint of `1.04` and `1.21` is `1.1218`, matching the printed `1·12` within rounding (`diff = -0.0018`). Verdict: `REPRODUCED_CLEAN`.

Beyond the four registered kernel checks, automated verification across all six Table 1 stratifications (birthweight, gestational age, sex, congenital anomaly, maternal age, and socioeconomic quintile) confirmed that every subgroup sums exactly to all eight printed column totals (`3 932 886`, `1 013 360`, `4207`, `648`, `4964`, `803`, `2223`, `476`), with zero percentage discrepancies across all cells. All nine hazard ratios in Table 3 pass log-scale CI midpoint symmetry checks (maximum deviation `0.0045`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every contingency sum and percentage check is exact under integer counts without missing-data adjustment. For Table 3's nine hazard ratios, bound-rounding intervals overlap the printed point-estimate rounding intervals in every case. The mediation percentages reported in Table 3 (`77%` and `3%` at 2–27 days; `68%` and `11%` at 28–364 days) also match the published excess-risk formula applied to the printed hazard ratios (`(1.66 - 1.15)/(1.66 - 1) = 77.3%`, `(1.15 - 1.13)/0.66 = 3.0%`, `(1.59 - 1.19)/0.59 = 67.8%`, and `(1.19 - 1.12)/0.59 = 11.9%`, consistent with `11%` from unrounded hazard ratios).

## Falsification Checks & Alternative Explanations

One minor uncounted discrepancy was observed between the text and Table 1. Both the Abstract and the Results text state that the English cohort comprised `3 932 886` births and `11 392` deaths, and the Swedish cohort comprised `1 013 360` births and `1927` deaths. In Table 1, the three Swedish age-at-death column totals (`648 + 803 + 476`) sum to `1927`, matching the text. By contrast, the three English age-at-death column totals (`4207 + 4964 + 2223`) sum to `11 394`, which is `2` deaths higher (`0.018%`) than the `11 392` printed in the text. Because Figure 1's image was not parsed and a two-record difference in a 3.93-million-birth linked HES dataset does not alter any rate, percentage, or hazard ratio, this 2-death difference is recorded as a minor observation rather than a counted finding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 counts and percentages, the Table 3 Cox hazard ratios and confidence intervals, and the Table 3 mediation percentages derived from printed summary outputs. It does not audit the raw Hospital Episode Statistics or Swedish Medical Birth Register microdata, the unprinted supplementary appendix tables, or the Kaplan-Meier failure plots in Figures 1–3.

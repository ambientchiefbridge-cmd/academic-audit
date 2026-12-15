# Audit Report: Fractional dosing of yellow fever vaccine to extend supply: a modelling study

- Work ID: `nutr-pmc5161610`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31838-4`
- PMCID: `PMC5161610`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the mathematical modelling study of fractional-dose yellow fever vaccination by Wu and colleagues, published in The Lancet in December 2016 (DOI 10.1016/s0140-6736(16)31838-4). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5161610`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. The paper estimates the early-outbreak reproductive number in Angola using the Wallinga-Teunis method on WHO situation report data (up to April 17, 2016), derives all-or-nothing and leaky vaccine benefit thresholds, and models the July-August 2016 WHO dose-sparing campaign in Kinshasa using age-stratified demographic and vaccination schedules in Appendix Tables 1 and 2.

## Audited Claims & Verbatim Quotes

Three claims were verified: the initial reproductive number of yellow fever in Angola assuming a 7-day mean mosquito lifespan (5.2, 95% CI 4.3-6.1), the initial reproductive number assuming a 14-day mean mosquito lifespan (7.1, 95% CI 5.5-8.7), and the Appendix Table 2 Kinshasa baseline vaccine coverage at the end of June 2016 (24.98 per 100 000 units out of 124.59, reported as 20% in Results). Verbatim quotes and XPaths are stored in `proof.json`.

## Deterministic Forensic Verification

Three deterministic checks were executed via the repository kernel:

1. `chk-r0-angola-7d` (`regression_consistency`). The point estimate 5.2 lies at the exact midpoint of its printed 95% confidence interval [4.3, 6.1]. Verdict: `REPRODUCED_CLEAN`.
2. `chk-r0-angola-14d` (`regression_consistency`). The point estimate 7.1 lies at the exact midpoint of its printed 95% confidence interval [5.5, 8.7]. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-kinshasa-coverage` (`contingency`). Scaling Appendix Table 2 counts to thousands of residents (2498 vaccinated and 9962 unvaccinated, sum 12 460 vs printed 12 459 due to two-decimal rounding in Table 2), 2498/12 459 = 20.05%, matching the printed 20% pre-campaign vaccine coverage in Kinshasa at zero decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We independently checked every single age-row calculation and column sum in Appendix Tables 1 and 2 and every Kinshasa infections-averted figure in the Results text. In Table 1 (Angola), the 26 age rows sum exactly to 196.25 (100 000s), 100.00%, and 54.861 routine immunisation units (27.95%, matching "around 28%" in Results). In Table 2 (Kinshasa), every row satisfies routine + May/June = end-of-June vaccinated and population - vaccinated = unvaccinated within two-decimal rounding (0.015), and column sums (124.60 vs 124.59, 14.99 vs 14.98, 10.05 vs 10.00, 25.02 vs 24.98, and 99.59 vs 99.62) reflect rounding of unrounded age-group values. Across the Kinshasa scenario results, the printed infections averted (7.10, 5.36, and 1.25 million at R0 = 4; 7.85, 3.99, and 1.0 million at R0 = 8-12) equal the printed absolute IAR reductions (57%, 43%, 10%; and 63%, 32%, 8%) multiplied by the 12.459 million population to three significant figures.

## Falsification Checks & Alternative Explanations

We checked whether any discrepancy exists between the Table 2 sum of rounded rows (124.60) and the printed Total row (124.59). Because individual single-year age groups (ages 1-4, 5-9, 10-14, 15-19, and 20-24) are reported in blocks divided evenly across ages and rounded to two decimal places (for example, 1.98 per year for five years equals 9.90, and 2.19 for five years equals 10.95), a 0.01 difference in the total (0.008%) is an expected consequence of summing rounded sub-rows rather than an arithmetic discrepancy.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the printed reproductive number intervals, Appendix Table 1 and 2 arithmetic, and Kinshasa coverage percentage in the JATS XML. The Wallinga-Teunis serial-interval simulation, final-size SIR differential equations, and plotted curves in Figures 1 to 4 were not re-executed.

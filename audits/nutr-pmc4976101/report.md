# Audit Report: Changes in conceptions in women younger than 18 years and the circumstances of young mothers in England in 2000-12: an observational study

- Work ID: `nutr-pmc4976101`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)30449-4`
- PMCID: `PMC4976101`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the observational evaluation of England's Teenage Pregnancy Strategy by Wellings and colleagues, published in The Lancet in August 2016 (DOI 10.1016/s0140-6736(16)30449-4). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4976101`), hashed in `source_snapshot.json`.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. The paper combines ecological random-effects meta-regression across 148 top-tier local authorities in England (Table 1) with individual-level survey analyses of women aged 18-24 years across Natsal-1 (1990-91), Natsal-2 (1999-2001; unweighted n = 967, weighted n = 993), and Natsal-3 (2010-12; unweighted n = 1368, weighted n = 817) in Tables 2 and 3.

## Audited Claims & Verbatim Quotes

Five claims were verified: the Table 2 weighted area-level deprivation distribution across quintiles in Natsal-2 and Natsal-3, the most-deprived quintile adjusted odds ratios in Natsal-2 (5.18, 95% CI 1.91-14.05) and Natsal-3 (2.89, 95% CI 1.25-6.67), the minimum-qualification adjusted odds ratio in Natsal-2 (5.61, 95% CI 2.97-10.62), and the Results odds ratio for participation in education, work, or training among young mothers between Natsal-2 and Natsal-3 (1.99, 95% CI 0.99-4.00). Verbatim quotes and XPaths are recorded in `proof.json`.

## Deterministic Forensic Verification

Five deterministic checks were run via the repository kernel:

1. `chk-t2-deprivation-weighted` (`contingency`). Weighted counts across the five deprivation quintiles sum exactly to 993 in 1999-2001 (115 + 124 + 156 + 256 + 342) and 817 in 2010-12 (131 + 133 + 164 + 194 + 195), and all ten printed weighted percentages (12%, 12%, 16%, 26%, 34%; and 16%, 16%, 20%, 24%, 24%) reproduce at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-deprivation-aor-1999` (`table_ratio_and_subgroup`). The geometric midpoint of 1.91 and 14.05 is 5.1803, matching the printed AOR 5.18. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-deprivation-aor-2010` (`table_ratio_and_subgroup`). The geometric midpoint of 1.25 and 6.67 is 2.8875, matching the printed AOR 2.89 within bound rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-qualifications-aor-1999` (`table_ratio_and_subgroup`). The geometric midpoint of 2.97 and 10.62 is 5.6162, overlapping the printed 5.61 interval under bound rounding. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-young-mother-or` (`table_ratio_and_subgroup`). The geometric midpoint of 0.99 and 4.00 is 1.9900, matching the printed OR 1.99 identically. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 20 reported odds ratios and adjusted odds ratios in Table 2 and the Results text for Table 3, the maximum deviation between the printed point estimate and the log-scale geometric midpoint of the printed 95% CI bounds is 0.0076 (Table 2, deprivation quintile 4 in 1999-2001: 3.48 vs geometric midpoint 3.4876). Every ratio lies well inside the interval implied by two-decimal rounding of its printed lower and upper confidence limits. Similarly, unweighted participant counts across deprivation quintiles sum to 967 (113 + 115 + 137 + 229 + 373) in Natsal-2 and 1368 (219 + 227 + 259 + 307 + 356) in Natsal-3, matching the header totals exactly.

## Falsification Checks & Alternative Explanations

We checked Table 1 meta-regression coefficients (-11.4 [-13.2 to -9.6], -11.5 [-13.5 to -9.5], -8.2 [-10.5 to -5.8], and -6.2% [-10.2 to -2.3], p = 0.0023) to verify whether any estimate showed asymmetric bounds or p-value mismatch. The midpoint of -10.2 and -2.3 is -6.25, consistent with one-decimal rounding from true values near -6.24 (SE = 2.02, t = -3.09, p = 0.0024 across 148 authorities). We also checked unweighted vs weighted percentages in Table 2; percentages are explicitly footnoted as weighted ("Percentages were calculated for weighted participants"), and unweighted denominators reproduce none of the printed percentages cleanly whereas weighted denominators reproduce all ten.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the printed table margins, percentages, and confidence-interval consistency checks in the JATS XML. Underlying ONS conception series, local-authority expenditure files, Natsal microdata, and the plotted trends in Figures 1 and 2 were not independently re-estimated.

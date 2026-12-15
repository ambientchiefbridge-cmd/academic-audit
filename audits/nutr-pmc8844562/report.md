# Audit Report: Estimating total spending by source of funding on routine and supplementary immunisation activities in low-income and middle-income countries, 2000–17: a financial modelling study

- Work ID: `nutr-pmc8844562`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01591-9`
- PMCID: `PMC8844562`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a financial modelling study of immunisation spending across 135 low-income and middle-income countries (LMICs) from 2000 to 2017, published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01591-9`, PMCID `PMC8844562`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc8844562`), verified by SHA-256 in `source_snapshot.json`.

The study models government, out-of-pocket, prepaid private, and development assistance spending using spatiotemporal Gaussian process regression (ST-GPR) and accounting disaggregation, reporting 95% uncertainty intervals (95% UIs) from the 2.5th and 97.5th percentiles of 1000 random draws. The JATS file contains two tables (`tbl1`, `tbl2`) and four figures. No figure images or supplementary PDFs were parsed, and no clinical trial registry applies.

## Audited Claims & Verbatim Quotes

The audited claims are the country-level counts and percentages reported in Results (`cesec100`): `132 (97·8%) of 135 countries and territories increasing spending, and three (2·2%) countries decreasing`, `56 (60·9%) countries` and `27 (29·3%) countries` for pentavalent vaccine coverage trends among `the 92 countries` with dose volume data, and `115 (85·2%) of the 135 low-income and middle-income countries` experiencing reductions in lower respiratory tract infection incidence alongside increased government spending. Methods (`cesec20`) state: `We generated 95% UIs by taking the 2·5th and 97·5th percentile of the 1000 estimated random draws.`

## Deterministic Forensic Verification

Three deterministic `contingency` kernel checks were executed:

1. `chk-results-135-spending-direction` (contingency). Country counts `[132, 3]` sum to `135` and reproduce `97.8%` and `2.2%` at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-results-92-pentavalent` (contingency). Out of `92` countries with dose volume data, `56` (`60.9%`) and `27` (`29.3%`) reproduce exactly at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-results-135-lrti` (contingency). Out of `135` countries, `115` (`85.2%`) reproduces exactly at one decimal place. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 2 (`tbl2`), the four 2017 funding-source shares (government, out-of-pocket, prepaid private, and development assistance for health) were checked across all 135 country rows and all aggregate strata (Global, World Bank income groups, GBD super-regions, and Gavi status). Every row sums to `100.0%` within `+/- 0.2%` one-decimal rounding tolerance (for instance, Global `63.2 + 3.6 + 2.8 + 30.4 = 100.0%`, and Namibia `82.9 + 2.5 + 14.6 = 100.0%` with no DAH). Because the 95% UIs are empirical 2.5th-97.5th percentiles of 1000 ST-GPR Monte Carlo draws rather than parametric Wald intervals, asymmetry in those intervals is expected from the stated method.

## Falsification Checks & Alternative Explanations

We checked all 2017 component share breakdowns in Results (`cesec100`): government vaccines vs delivery (`62.2% + 37.8% = 100.0%`), government routine vs supplementary (`86.5% + 13.5% = 100.0%`), development assistance routine, supplementary, R&D/admin, and non-specified (`57.5% + 6.1% + 14.6% + 21.8% = 100.0%`), and out-of-pocket vaccines vs delivery (`75.1% + 24.9% = 100.0%`). One minor uncounted discrepancy was observed between the Figure 4 caption (`cesec100`), which states `Of the 135 low-income and middle-income countries, 123 increased government spending per surviving infant between 2010 and 2017`, and the Discussion (`cesec110`), which states `124 increased government spending per surviving infant between 2010 and 2017`. Because Table 2 prints 2000-17 annualised rates of change rather than 2010-17 country-level trajectories (and South Sudan enters in 2011 per the Figure 4 caption), the underlying 2010-17 panel is not present in the JATS XML to resolve 123 versus 124.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is restricted to the three count-and-percentage checks in `proof.json` and the Table 2 funding-share sum checks. It does not re-estimate the ST-GPR models, check the 2010-17 panel figure counts (`123` vs `124`), or inspect the supplementary appendix PDF or Global Health Data Exchange files.

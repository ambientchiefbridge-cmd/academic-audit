# Audit Report: Halving premature death and improving quality of life at all ages: cross-country analyses of past trends and future directions

- Work ID: `nutr-pmc11667436`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)02417-6`
- PMCID: `PMC11667436`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a cross-country demographic analysis published in The Lancet (DOI `10.1016/s0140-6736(24)02417-6`, PMCID `PMC11667436`, 2024), indexed under the `nutrition-epi` track with 20 OpenAlex citations recorded in the catalog. The sole canonical source anchor is the JATS XML full text (`pmc_pmc11667436`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov identifier appears in the paper or catalog metadata because this is a demographic life-table analysis using UN World Population Prospects 2024 estimates rather than an interventional trial.

The paper reports two tables and four figures. All numerical values verified here come directly from the Methods, Results, and Tables 1 and 2 of the JATS XML. No figure images or external appendix PDFs were extracted or audited.

## Audited Claims & Verbatim Quotes

Two structural conservation claims from Table 2 and the Results narrative were verified deterministically. First, Table 2 groups the 30 most-populous countries in 2019 into three annualised rate of improvement strata for probability of premature death (PPD) over 2010–19: higher than 2·2% (7 countries: South Korea, Bangladesh, Russia, Ethiopia, Iran, South Africa, and Türkiye), 1·0% to 2·2% (14 countries: China through UK), and lower than 1·0% (9 countries: Germany through USA), plus a World summary row. The top stratum header and entries read "Countries with rates of improvement higher than 2·2% South Korea 12% 3·9% 71% Bangladesh 32% 2·8% 58% Russia 36% 2·7% 57% Ethiopia 42% 2·4% 52% Iran 20% 2·4% 52% South Africa 49% 2·4% 53% Türkiye 22% 2·3% 52%".

Second, the Results text reports the count conservation across these strata: "Of the 30 most populous countries, seven had a rate of improvement equal to or better than 2·2% (the required rate to achieve 50 by 50) from 2010 to 2019 ( table 2 ). Conversely, nine of 30 countries had a rate of improvement lower than 1·0%".

## Deterministic Forensic Verification

Two deterministic kernel checks were run against the JATS XML anchors:

1. `chk-t2-stratum-partition` (`supplement_conservation`, mode `denominator_conservation`). The three Table 2 country strata contain 7, 14, and 9 countries respectively, summing to 30 and matching the stated 30 most-populous countries with 0 unexplained exclusion. Verdict: `REPRODUCED_CLEAN`.
2. `chk-res-t2-sample-conservation` (`economics_forensics`, mode `cross_table_sample_conservation`). The Results text count (30 countries) matches the 30 country rows tabulated in Table 2 (excluding the World total row). Verdict: `REPRODUCED_CLEAN`.

Beyond the two formal kernel checks, all 30 country rows and the World row in Table 2 were checked for arithmetic consistency between the printed 2010–19 annualised rate of improvement (`r`) and the implied 2050 reduction (`1 - (1 - r)^31` over 31 years from 2019 to 2050). Every single row reconciles within the 1-decimal rounding interval `[r - 0.05%, r + 0.05%]`. For example, Germany (`0·9%` -> `23%`) and Pakistan (`0·9%` -> `25%`) both lie inside the 31-year compounding range `[23.3%, 25.6%]` for `r` in `[0.85%, 0.95%]`, and Türkiye (`2·3%` -> `52%`) lies inside `[50.6%, 52.2%]`. Likewise, the stated 2·2% threshold for halving PPD over 31 years matches `1 - 0.5^(1/31) = 2.21%`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the 31-year compounding formula `1 - (1 - r)^31`, 1-decimal rounding of the annual rate of improvement creates a spread of roughly 2 percentage points in the implied 2050 reduction. This explains why countries sharing the same printed 1-decimal rate (such as Ethiopia at `2·4%` -> `52%` and South Africa at `2·4%` -> `53%`, or Germany at `0·9%` -> `23%` and Pakistan at `0·9%` -> `25%`) differ by 1–2 percentage points in printed 2050 reduction. In contrast, the Methods section writes the AARI definition as `(q_t / q_{t+n})^(1/n) - 1`; under exact compounding `1 - (1 + r)^(-31)`, the halving threshold would be `2.26%` (rounding to `2.3%`) rather than `2.2%`, indicating that the projection calculations used `1 - (1 - r)^31` or continuous compounding.

## Falsification Checks & Alternative Explanations

One minor cross-table discrepancy was observed between Table 1 and Table 2: Table 1 lists China's 2010–19 average annualised rate of improvement as `1·8%` (with PPD `21%`), whereas Table 2 lists China as `1·9%` (with PPD `21%` and implied 2050 reduction `44%`). Under `1 - (1 - r)^31`, `44%` requires `r >= 1.85%` (which rounds to `1.9%`), whereas `1.8%` (`1.75%–1.849%`) gives `42.2%–43.9%`. Possible explanations include differing territorial definitions between the CIH3 China region in Table 1 and the single-country UN WPP series in Table 2, or a 0.1 percentage point typographical difference; without the external appendix life tables, this cannot be resolved from the main JATS XML alone and is recorded as a minor non-counted observation.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the Table 2 country stratum conservation checks and the internal compounding consistency of Table 2's printed rates and 2050 projections. It does not audit the underlying UN World Population Prospects 2024 life tables, the age-specific mortality decompositions (`15q0`, `35q15`, `20q50`), the figures, or the supplementary appendix tables.

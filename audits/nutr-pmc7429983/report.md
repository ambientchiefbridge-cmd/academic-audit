# Audit Report: COVID-19 pandemic and admission rates for and management of acute coronary syndromes in England

- Work ID: `nutr-pmc7429983`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31356-8`
- PMCID: `PMC7429983`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc7429983` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7429983&retmode=xml` (SHA-256: `9ca1ca1892726e2dd88dd91a7de0ca66060037a52ca223eb735bd3938da286cd`)

The target study analyzes Secondary Uses Service Admitted Patient Care (`SUSAPC`) hospital admission records across all 147 acute National Health Service hospital trusts in England from January 1, 2019, to May 24, 2020 (`54,701` admissions across January to May 2020). It compares coding-adjusted weekly acute coronary syndrome (`ACS`) admissions and coronary procedure volumes during the trough week of March 23 to 30, 2020, against the 2019 weekly baseline under a Poisson assumption. The audit verified the canonical JATS full-text XML (`pmc_pmc7429983`), which includes Tables 1 and 2 and Figures 1 to 3. Supplementary appendix pages (`pp 2-10`) and figure images were not read.

## Audited Claims & Verbatim Quotes

Four claims from Tables 1 and 2 were verified: (1) Table 1 age-group distributions across January to May 2020 (`n=13,645`, `12,443`, `10,118`, `8,739`, and `9,756`); (2) Table 1 Charlson comorbidity index distributions (`0`, `1`, `2`, `3+`) across the same five months; (3) Table 2 proportional reduction in all ACS admissions (`40%`, 95% CI `37 to 43`, comparing `1,813` against `3,017` per week); and (4) Table 2 proportional reduction in NSTEMI admissions (`42%`, 95% CI `38 to 46`, comparing `733` against `1,267` per week). Exact verbatim quotes are stored in each check's `source_locator` and `additional_locators`.

## Deterministic Forensic Verification

1. `chk-t1-age-by-month` (`contingency`): Five-stratum age counts sum exactly to `13,645` (January), `12,443` (February), `10,118` (March), `8,739` (April), and `9,756` (May), totaling `54,701` admissions, and all tested zero-decimal percentages match exact rounding. Result: `REPRODUCED_CLEAN`.
2. `chk-t1-charlson-by-month` (`contingency`): Four-level Charlson index counts (`0`, `1`, `2`, `3+`) sum exactly to all five monthly denominators (`13,645`, `12,443`, `10,118`, `8,739`, `9,756`), and all tested percentages match exact rounding. Result: `REPRODUCED_CLEAN`.
3. `chk-t2-rr-acs-all` (`table_ratio_and_subgroup`): Mapping the `40% (37 to 43)` reduction to rate ratio `RR = 1 - reduction/100 = 0.60 (0.57 to 0.63)` yields a geometric midpoint of `0.5992`, inside `[0.595, 0.605]`, and matches the crude ratio `1,813 / 3,017 = 0.6009` (`39.91%` reduction). Result: `REPRODUCED_CLEAN`.
4. `chk-t2-rr-nstemi-all` (`table_ratio_and_subgroup`): Mapping `42% (38 to 46)` to rate ratio `0.58 (0.54 to 0.62)` yields a geometric midpoint of `0.5786`, inside `[0.575, 0.585]`, and matches `733 / 1,267 = 0.5785` (`42.15%` reduction). Result: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every Table 2 cell was also recomputed independently using a 52-week Poisson baseline variance (`Var[log RR] = 1/c_2020 + 1/(52 * c_2019)`). All 24 percent-reduction point estimates in Table 2 (across ACS, AMI, STEMI, NSTEMI, and all six procedure columns) match `(1 - c_2020 / c_2019) * 100` to the nearest integer percent, and their 95% CIs match the Poisson rate-ratio confidence intervals (`e.g.`, ACS `37.1%` to `42.6%` vs printed `37 to 43`; STEMI `15.9%` to `29.8%` vs `16 to 30`; NSTEMI `37.8%` to `46.2%` vs `38 to 46`; CABG `67.9%` to `87.0%` vs `68 to 87`; NSTEMI day-of-admission PCI `-29.0%` to `20.2%` vs `-29 to 20`). This confirms that the paper's Poisson variance formula and log-link rate-ratio transformation are internally consistent across all 24 estimates.

## Falsification Checks & Alternative Explanations

In Table 1, two demographic variables have partial row sums slightly below the printed monthly totals: `Sex` sums to `13,644` of `13,645` in January, `12,439` of `12,443` in February, `10,111` of `10,118` in March, `8,690` of `8,739` in April (`49` missing), and `9,705` of `9,756` in May (`51` missing); `Ethnic group` sums to `8,731` of `8,739` in April (`8` missing). Also in Table 1, the 2019 monthly average column lists `196 (2%)` Black admissions out of `13,075` (`1.499%`), consistent with rounding unrounded 12-month totals (`e.g.`, `2,354 / 156,900 = 1.5003%`), and regional counts are explicitly rounded to the nearest multiple of 5 per Table 1's footnote (`sum = 8,735` vs `8,739` in April). None of these reflect arithmetic errors, and they are documented here for completeness.

## Limitations & Scope of Verdict

This audit checks internal count and percentage conservation in Table 1 and Poisson rate-ratio arithmetic and CI symmetry in Table 2. It does not inspect raw NHS SUSAPC patient-level records, re-verify the ICD-10 or OPCS-4 coding completeness adjustment described in the Methods and appendix (`pp 2-4`), or evaluate subgroup heterogeneity tests in the appendix (`pp 7, 10`).

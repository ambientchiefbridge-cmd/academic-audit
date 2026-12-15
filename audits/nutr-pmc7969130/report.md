# Audit Report: Assessment of protection against reinfection with SARS-CoV-2 among 4 million PCR-tested individuals in Denmark in 2020: a population-level observational study

- Work ID: `nutr-pmc7969130`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00575-4`
- PMCID: `PMC7969130`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the nationwide Danish cohort study assessing protection against SARS-CoV-2 reinfection in 2020 using Danish Microbiology Database (MiBa) PCR test records (The Lancet, 2021, DOI `10.1016/s0140-6736(21)00575-4`, PMCID `PMC7969130`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc7969130`), verified by SHA-256 hash in `source_snapshot.json`.

All audited values come directly from the printed JATS XML tables (Tables 1 and 2) and Results text. No figure images or external microdata were used. The main second-surge analysis includes 525 339 individuals tested during the first surge (11 068 positive and 514 271 negative), and the alternative year-round cohort analysis includes 2 432 509 individuals contributing 28 875 exposed and 2 405 683 unexposed periods (with 2049 individuals contributing to both).

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim quotes from the JATS XML:

1. Table 1 main analysis adjusted rate ratio: `"Positive during first surge 11 068 72 1 346 920 5·35 0·195 (0·155-0·246) 80·5% (75·4-84·5)"`.
2. Table 1 alternative cohort adjusted rate ratio: `"Exposed periods 28 875 138 2 447 924 5·64 0·212 (0·179-0·251) 78·8% (74·9-82·1)"`.
3. Table 2 age 65 years and older adjusted rate ratio: `"≥65 31 4980 8·01 16·92 0·529 (0·372-0·753) 47·1% (24·7-62·8)"`.
4. Main analysis contingency counts and percentages in Results: `"11 068 (2·11%) individuals tested positive during the first surge, of whom 72 (0·65% [95% CI 0·51-0·82]) tested positive again during the second surge compared with 16 819 (3·27% [95% CI 3·22-3·32]) of 514 271 people"`.
5. Table 2 overall and subgroup reinfection counts: `"Overall 138 53 991 5·64 30·94 0·212 (0·179-0·251)"`, alongside age strata `49`, `32`, `26`, and `31`.

## Deterministic Forensic Verification

1. `chk-t1-main-second-surge-rr` (`table_ratio_and_subgroup`): The printed adjusted rate ratio 0.195 (95% CI 0.155–0.246) yields a log-scale geometric midpoint of 0.1953, matching 0.195 within three-decimal rounding bounds. Verdict: clean.
2. `chk-t1-alt-cohort-rr` (`table_ratio_and_subgroup`): The printed adjusted rate ratio 0.212 (95% CI 0.179–0.251) yields a geometric midpoint of 0.2120, matching 0.212. Verdict: clean.
3. `chk-t2-age65plus-rr` (`table_ratio_and_subgroup`): The printed adjusted rate ratio 0.529 (95% CI 0.372–0.753) yields a geometric midpoint of 0.5293, matching 0.529. Across all 14 rate ratios and 95% CIs printed in Tables 1 and 2, zero midpoint discrepancies occurred. Verdict: clean.
4. `chk-t1-main-contingency` (`contingency`): First-surge positive (11 068) plus first-surge negative (514 271) equals 525 339 exactly, and the printed percentages 2.11% (`11 068 / 525 339`), 0.65% (`72 / 11 068`), and 3.27% (`16 819 / 514 271`) reproduce at two decimal places. Verdict: clean.
5. `chk-t2-age-subgroup-sum` (`supplement_conservation`): The four age-group exposed reinfection counts (`49 + 32 + 26 + 31`) sum exactly to 138, matching the printed overall count. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five formal kernel checks, all ten person-time infection rates printed per 100 000 person-days in Table 1 reproduce directly from the printed numerators and denominators (`72 / 1 346 920 × 100 000 = 5.35`, `16 819 / 62 151 056 × 100 000 = 27.06`, `138 / 2 447 924 × 100 000 = 5.64`, `53 991 / 174 487 793 × 100 000 = 30.94`), and every printed estimated protection percentage matches `100 × (1 − RR)` to one decimal place (`100 × (1 − 0.195) = 80.5%`, `100 × (1 − 0.212) = 78.8%`, `100 × (1 − 0.529) = 47.1%`). The alternative cohort sample size reconciliation (`28 875 + 2 405 683 − 2049 = 2 432 509`) also closes with zero unexplained remainder.

## Falsification Checks & Alternative Explanations

No discrepancy or unexplained exclusion was detected. In the alternative cohort analysis, the exposed-period and unexposed-period counts exceed the unique-person total by 2049, which the Results text explicitly explains by stating that 2049 individuals contributed both unexposed and exposed follow-up time during 2020.

## Limitations & Scope of Verdict

This clean verdict is scoped strictly to the five deterministic checks and accompanying arithmetic cross-checks on the printed JATS XML tables and Results text. It does not re-estimate Poisson regression models from individual-level MiBa microbiology records, nor does it audit supplementary appendix tables.

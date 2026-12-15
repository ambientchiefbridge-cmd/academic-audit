# Audit Report: Global, regional, and national burden of chronic kidney disease, 1990–2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc7049905`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30045-3`
- PMCID: `PMC7049905`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2017 systematic analysis of chronic kidney disease (CKD) and impaired kidney function across 195 countries and territories from 1990 to 2017 (DOI `10.1016/s0140-6736(20)30045-3`, PMCID `PMC7049905`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc7049905`), whose SHA-256 hash is recorded in `source_snapshot.json`. The XML contains two tables (Table 1 staging definitions and Table 2 with 224 location rows).

## Audited Claims & Verbatim Quotes

Three quantitative claims in Results and Table 2 were extracted and verified:

1. Country burden thresholds in Results (`.//sec[@id='cesec100']`): `"Bangladesh, Brazil, Indonesia, Japan, Mexico, Nigeria, Pakistan, Russia, the USA, and Vietnam had more than 10 million cases of CKD each. 79 of 195 countries included in GBD had more than 1 million prevalent cases of CKD in 2017."` (following China and India, 12 countries total over 10 million).
2. Global 2017 CKD prevalence in Table 2 (`.//table-wrap[@id='tbl2']`): `"697 509 472 (649 209 403 to 752 050 655)"`.
3. Global 2017 CKD deaths in Table 2 (`.//table-wrap[@id='tbl2']`): `"1 230 168 (1 195 114 to 1 258 829)"`.

## Deterministic Forensic Verification

Three deterministic checks were executed:

1. `chk-t2-countries-thresholds` (`contingency`): Programmatic enumeration of all country rows in Table 2 confirms exactly `195` countries, `12` with `> 10,000,000` prevalent cases (China, India, USA, Indonesia, Brazil, Russia, Japan, Pakistan, Bangladesh, Nigeria, Vietnam, Mexico), `67` additional countries between `1,000,000` and `10,000,000` (`12 + 67 = 79`), and `116` below `1,000,000` (`REPRODUCED_CLEAN`).
2. `chk-t2-global-prevalence` (`regression_consistency`): `697,509,472` lies inside `[649,209,403, 752,050,655]` (`REPRODUCED_CLEAN`). Summing the 21 GBD region rows in Table 2 yields `697,509,471` (within 1 count of `697,509,472` due to integer rounding of posterior means).
3. `chk-t2-global-deaths` (`regression_consistency`): `1,230,168` lies inside `[1,195,114, 1,258,829]` (`REPRODUCED_CLEAN`). Summing the 21 GBD region rows in Table 2 yields `1,230,168`, an exact integer match.

Every numeric cell across all 222 data rows of Table 2 was also checked for point-estimate containment inside its printed 95% UI; zero containment violations were found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Any omitted country row or misclassified prevalence count in Table 2 would alter the `195`-country partition (`12 + 67 + 116 = 195`) or break the `1,230,168` death sum across the 21 GBD regions. Note that the five Socio-demographic Index (SDI) quintile rows sum to `694,851,436` prevalent cases and `1,226,196` deaths (respectively `0.38%` and `0.32%` below the Global totals), which reflects GBD 2017's exclusion of small non-SDI territories from SDI quintile aggregates rather than an error, since the 21 mutually exclusive geographical regions sum exactly to `1,230,168` deaths.

## Falsification Checks & Alternative Explanations

In addition to Table 2, prose DALY decompositions were checked: impaired kidney function DALYs (`61.3 million`) split into `58.4%` CKD and `41.6%` cardiovascular disease (`58.4 + 41.6 = 100.0%`), and cardiovascular DALYs (`25.3 million`) split into `58.8%` ischaemic heart disease, `40.2%` stroke, and `1.0%` peripheral artery disease (`58.8 + 40.2 + 1.0 = 100.0%`). China (`132.3M`) plus India (`115.1M`) equals `247.4M` of `697.5M` (`35.5%`), consistent with `"almost a third"`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic consistency, regional additivity, country count thresholds, and UI containment across the JATS XML and Table 2. Primary vital registration, household survey, and ESKD registry microdata were not accessed.

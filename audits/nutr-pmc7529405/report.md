# Audit Report: Plasma ACE2 and risk of death or cardiometabolic diseases: a case-cohort analysis

- Work ID: `nutr-pmc7529405`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31964-4`
- PMCID: `PMC7529405`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the 2020 case-cohort analysis of plasma angiotensin-converting enzyme 2 (ACE2) concentrations in the Prospective Urban Rural Epidemiology (PURE) study published in The Lancet (DOI `10.1016/s0140-6736(20)31964-4`, PMCID `PMC7529405`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7529405`), whose SHA-256 hash is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this is an observational biomarker case-cohort study nested within PURE rather than a clinical trial.

The JATS XML contains two tables (`tbl1` and `tbl2`) and two figure captions. No figure bitmap was digitized or read, so every checked figure comes directly from the printed JATS tables and text. From 55 246 eligible PURE participants across 14 countries, 5084 were retained in the random subcohort and 5669 were added as incident outcome cases outside the subcohort, yielding 10 753 analyzed participants over a median follow-up of 9.42 years.

## Audited Claims & Verbatim Quotes

Five quantitative claims across Table 1 and Table 2 were selected for deterministic verification:

1. Table 1 (`tbl1`) sex distribution across the seven case-cohort columns (`Subcohort n=5084`, `Death n=1985`, `Cardiovascular death n=561`, `Myocardial Infarction n=882`, `Stroke n=663`, `Heart failure n=264`, and `Diabetes n=1715`), beginning with `"Sex Female 2149 (42·3%) 1099 (55·4%) 340 (60·6%) 553 (62·7%) 349 (52·6%) 140 (53·0%) 721 (42·0%) Male 2935 (57·7%)"`.
2. Table 1 (`tbl1`) geographic ancestry counts across all seven ethnic groups in the subcohort and death columns, beginning with `"Ethnicity African 396 (7·8%) 289 (14·6%)"`.
3. Table 2 (`tbl2`) Model 3 hazard ratio per 1 SD ACE2 increase for all-cause mortality: `"1·35 (1·29-1·43)"`.
4. Table 2 (`tbl2`) Model 3 hazard ratio for cardiovascular death: `"1·40 (1·27-1·54)"`.
5. Table 2 (`tbl2`) Model 3 hazard ratio for incident diabetes: `"1·44 (1·36-1·52)"`.

## Deterministic Forensic Verification

All five checks executed cleanly through the repository's forensic verifiers:

1. `chk-t1-sex-by-cohort` (`contingency`). Female and male counts in Table 1 sum to `5084`, `1985`, `561`, `882`, `663`, `264`, and `1715`, matching every printed column header total. All 14 printed percentages match exact 1-decimal rounding (`42.3%`, `57.7%`, `55.4%`, `44.6%`, `60.6%`, `39.4%`, `62.7%`, `37.3%`, `52.6%`, `47.4%`, `53.0%`, `47.0%`, `42.0%`, and `58.0%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-ethnicity-subcohort-death` (`contingency`). Ancestry counts across African, Arab, East Asian, European, Latin American, Persian, and South Asian categories sum to `5084` in the subcohort (`396 + 129 + 97 + 1060 + 2291 + 746 + 365`) and `1985` in the death stratum (`289 + 27 + 60 + 372 + 1043 + 103 + 91`). All 14 printed percentages match exact 1-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-hr-all-cause-mortality` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.29` and `1.43` is `1.358`, and the bound-rounding interval overlaps the printed HR `1.35` (`[1.345, 1.355]`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-hr-cv-death` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.27` and `1.54` is `1.399`, matching the printed HR `1.40`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-hr-diabetes` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.36` and `1.52` is `1.438`, matching the printed HR `1.44`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every contingency check depends directly on printed integer counts and printed column headers, and every hazard-ratio check depends on log-scale symmetry of case-cohort weighted Cox regression confidence intervals. For all-cause mortality, cardiovascular death, and incident diabetes, the unrounded geometric midpoints (`1.358`, `1.399`, and `1.438`) lie within `0.008` of the printed 2-decimal point estimates (`1.35`, `1.40`, and `1.44`), confirming that rounding of the underlying log-HR and standard error accounts for any 0.01-unit difference.

Scanning all remaining Table 1 percentages across all seven outcome columns (including diabetes, smoking, hypertension, coronary heart disease, blood pressure medication, and cholesterol medication) and all remaining Table 2 hazard ratios (Models 1, 2, 3, and BNP-adjusted models) likewise found zero arithmetic or log-symmetry discrepancies.

## Falsification Checks & Alternative Explanations

Case-cohort column overlap. Because Table 1's footnote states that outcome columns include cases inside and outside the subcohort and that participants may have multiple incident events, the sum of the seven column headers (`11 154`) exceeds the unique sample size (`10 753`). This is expected in a case-cohort summary table and does not represent double-counting; therefore, `stated_subject_n` was not enforced across overlapping outcome columns.

Genome-wide association p-values. The two genome-wide significant loci reported in Results (`rs5936022`, `beta=0.14`, `95% CI 0.12-0.17`, `p=2.2e-28`; `rs2464190`, `beta=-0.16`, `95% CI -0.18 to -0.13`, `p=5.1e-26`) depend on unprinted 3-to-4 decimal standard errors from multi-ancestry meta-analysis and were not treated as mismatches because rounding of `beta` and the CI bounds easily spans those p-values.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited Table 1 contingency counts and percentages and the audited Table 2 Cox regression hazard ratios and 95% confidence intervals. Individual-level PURE proteomic NPX measurements, rank-based normal transformation inputs, online appendix tables (pp 2-39), and plotted values in Figures 1 and 2 were outside the JATS XML snapshot and were not audited.

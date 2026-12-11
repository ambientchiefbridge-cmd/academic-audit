# Audit Report: High-dose saccharin supplementation does not induce gut microbiota changes or glucose intolerance in healthy humans and mice.

- Work ID: `clin-pmc7802287`
- Track: `clinical-trials`
- DOI: `10.1186/s40168-020-00976-w`
- PMCID: `PMC7802287`
- Journal: Microbiome

## Target Work & Canonical Source Anchors

- `pmc_pmc7802287` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7802287&retmode=xml` (SHA-256: `a87d5cc49cd7ba69cb62e36f9d1179a460ac0cdcd7f8bb50e175f4b278c0d0e7`)
- `ctgov_nct02835859` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02835859` (SHA-256: `1b88469aa9afb6c83dbecc1dcb01dcda671ec2f0350382f27ff719a83fc51f88`)
- `ctgov_nct03032640` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03032640` (SHA-256: `ae4ac2378ba5fa34a569ac36786f439965a9d43d590bb05c7d1c7b3185aaf1e6`)

Serrano et al. (2021) reported a two-part investigation testing whether pure saccharin supplementation alters gut microbiota or glucose tolerance. The human arm was a double-blind, placebo-controlled, four-arm parallel randomized trial conducted at the AdventHealth Translational Research Institute between January 2017 and February 2018 (Placebo, Saccharin 400 mg/day, Lactisole 670 mg/day, and Saccharin + Lactisole for 2 weeks followed by a 2-week placebo recovery). Fifty-four participants were randomized, eight were excluded for non-compliance, and 46 completers (Placebo n = 11, Saccharin n = 13, Lactisole n = 12, Sac + Lac n = 10) were reported as included in all analyses. A parallel 10-week mouse study tested wild-type and T1R2-knockout C57BL/6J mice. The JATS XML records receipt on 2020-07-14, acceptance on 2020-12-07 (146 days), and publication on 2021-01-12.

## Audited Claims & Verbatim Quotes

- Results (`pmc_pmc7802287`, `.//sec[@id='Sec2']`): `"A total of fifty-four participants were randomized to four treatment groups. Forty-six subjects completed the study and were included in all analyses. Eight participants were excluded from the analysis"`
- Table 1 header and Age (`pmc_pmc7802287`, `.//table-wrap[@id='Tab1']`): `"Saccharin Lactisole Sac + Lac P value 11 (3/8) 13 (4/9) 12 (2/10) 10 (5/5) Age, year 24.91 ± 1.59 28.91 ± 2.60 32.92 ± 2.78 28.80 ± 2.91 0.199"`
- Table 1 lipids (`pmc_pmc7802287`, `.//table-wrap[@id='Tab1']`): `"Triglycerides, mg/dL 72.36 ± 7.93 71.82 ± 13.88 87.42 ± 12.85 65.70 ± 7.57 0.605 Total cholesterol, mg/dL 166.91 ± 9.38 163.82 ± 10.09 182.33 ± 8.25 154.60 ± 7.47 0.333 HDL, mg/dL 66.55 ± 4.12 57.55 ± 3.74 62.58 ± 4.60 64.80 ± 3.96 0.236 LDL, mg/dL 85.91 ± 7.92 91.82 ± 7.47 102.25 ± 7.29 76.50 ± 9.24 0.162"`
- Table 1 footnote (`pmc_pmc7802287`, `.//table-wrap[@id='Tab1']`): `"All values are mean ± SEM. Baseline differences between groups were assessed by ANCOVA using sex as covariate"`
- Trial registration (`pmc_pmc7802287`, `.//abstract`): `"Trial registration Trial registration number NCT03032640 , registered on January 26, 2017."`
- Methods NCT reference (`pmc_pmc7802287`, `.//sec[@id='Sec9']`): `"We conducted a randomized, placebo-controlled, double-blind, interventional study ( NCT02835859 ) at the Advent-Health Translational Research Institute (TRI) in healthy lean male and female"`

## Deterministic Forensic Verification

Five Granularity-Related Inconsistency of Means (GRIM) checks on Table 1's Saccharin column (`n = 13`) returned `ARITHMETIC_IMPOSSIBILITY`:

1. `chk_grim_saccharin_age` (`grim`): For `n = 13` and `mean = 28.91` (`decimals = 2`, `items_per_score = 1`), `28.91 * 13 = 375.83`; nearest feasible integer sums give `28.85` (`375/13`) or `28.92` (`376/13`).
2. `chk_grim_saccharin_triglycerides` (`grim`): For `n = 13` and `mean = 71.82`, `71.82 * 13 = 933.66`; nearest feasible means are `71.77` (`933/13`) or `71.85` (`934/13`).
3. `chk_grim_saccharin_total_chol` (`grim`): For `n = 13` and `mean = 163.82`, `163.82 * 13 = 2129.66`; nearest feasible means are `163.77` (`2129/13`) or `163.85` (`2130/13`).
4. `chk_grim_saccharin_hdl` (`grim`): For `n = 13` and `mean = 57.55`, `57.55 * 13 = 748.15`; nearest feasible means are `57.54` (`748/13`) or `57.62` (`749/13`).
5. `chk_grim_saccharin_ldl` (`grim`): For `n = 13` and `mean = 91.82`, `91.82 * 13 = 1193.66`; nearest feasible means are `91.77` (`1193/13`) or `91.85` (`1194/13`).

Six independent verification checks returned `REPRODUCED_CLEAN`:

- `chk_grim_placebo_age_clean` (`grim`): Placebo baseline age `24.91` at `n = 11` matches integer sum `274` (`274/11 = 24.9091`).
- `chk_contingency_sex_table1` (`contingency`): Table 1 M/F counts `[[3,8],[4,9],[2,10],[5,5]]` sum cleanly to `14` males, `32` females, and `46` total (`chi2 = 2.94`, `p = 0.402`).
- `chk_baseline_carlisle_table1` (`baseline_carlisle`): Across 9 continuous variables comparing Placebo and Saccharin, correlation-adjusted Carlisle-Stouffer `Z = 0.2064` (`p = 0.8365`; Fisher `p = 0.3312`) shows normal baseline balance.
- `chk_registry_nct03032640` (`registry_diff`): `NCT03032640` was prospectively submitted on 2016-11-11 (`-76` days relative to the 2017-01-26 start date) with matching NOVA StatStrip Meter and Milliplex Map Kit primary assays; Supplementary Figure 1 accounts for the drop from 102 screened to 54 included and 46 analyzed.
- `chk_editorial_timeline` (`editorial_and_cartel_forensics`): JATS timeline dates show no inversion (`146`-day review).
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`): Full-text scan found zero conversational LLM prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every one of the five GRIM-infeasible Saccharin means in Table 1 equals an exact integer sum divided by `n = 11`: `318/11 = 28.9091` (Age), `790/11 = 71.8182` (Triglycerides), `1802/11 = 163.8182` (Total cholesterol), `633/11 = 57.5455` (HDL), and `1010/11 = 91.8182` (LDL). Glucose (`92.00`) is divisible by both `11` (`1012/11`) and `13` (`1196/13`). Under standard two-decimal rounding (`± 0.005`), no integer dataset of size `13` can yield any of those five means; the minimum discrepancy from the nearest `n = 13` feasible mean ranges from `0.01` to `0.06` units across all five variables simultaneously.

Inspection of the companion supplementary workbook (`40168_2020_976_MOESM3_ESM.xlsx`, Table S1) corroborates the `n = 11` denominator across all 11 baseline variables, including non-integer measures (`Height`, `Weight`, `BMI`). Although Table S1's header states `46 (14/32)`, pooling Table 1's four arm means and SEMs with weights `[11, 11, 12, 10]` (`N = 44`) reproduces all 11 Table S1 means to within `0.005` (for example, HDL `62.82 ± 2.07`), whereas weights `[11, 13, 12, 10]` (`N = 46`) miss Table S1 (`HDL = 62.59`, `Total cholesterol = 167.38`, `Triglycerides = 74.69`). Likewise, Table S12 (`Placebo vs. Saccharin` microbiota) reports `Subject DF = 20` (`22 = 11 + 11` participants), and Table S3 (`Supp. Fig. 4B`) reports `df = 42` (`44` participants).

## Falsification Checks & Alternative Explanations

1. **Multi-item or decimal granularity (`items_per_score > 1`)**: Ruled out for Age, Triglycerides, Total cholesterol, HDL, and LDL. Across the other three arms (`Placebo n = 11`, `Lactisole n = 12`, `Sac + Lac n = 10`), all 15 out of 15 cells for those five variables equal `integer / N` to two decimal places (for example, Placebo `274/11`, `796/11`, `1836/11`, `732/11`, `945/11`; Lactisole `395/12`, `1049/12`, `2188/12`, `751/12`, `1227/12`; Sac + Lac `288/10`, `657/10`, `1546/10`, `648/10`, `765/10`). By contrast, Lactisole baseline Glucose (`91.63`) was not flagged because Methods specifies two baseline draws (`t = -10, 0 min`), allowing `0.5`-unit averages (`1099.5/12 = 91.625`).
2. **Weighted or covariate-adjusted means**: Ruled out. Table 1 specifies raw `mean ± SEM`, and Table S1's pooled means and ANOVA-pooled SEMs match the unweighted `[11, 11, 12, 10]` summary.
3. **Disclosed missingness or exclusions**: Ruled out. Results state `"Forty-six subjects completed the study and were included in all analyses"`, Supplementary Figure 1 reports `"Analysed (n=46); Excluded from analysis (n=0)"`, and Table 1 lists `13 (4/9)` with no footnote indicating missing data in two Saccharin subjects.
4. **Trial registration ambiguity (`NCT02835859` vs `NCT03032640`)**: The Methods section cites `NCT02835859`, which is an earlier 2014–2016 single-group `n = 10` trial (`PMID: 28251932`). Because `Trial registration` and `Ethics approval` explicitly identify `NCT03032640` (prospectively registered for this four-arm double-blind study), this audit treats `NCT03032640` as the authoritative registry record and classifies the Methods `NCT02835859` citation as an internal cross-reference error rather than an endpoint switch.

## Limitations & Scope of Verdict

This audit verifies published summary tables in JATS XML, ClinicalTrials.gov APIv2 records, and public supplementary workbooks (`MOESM2_ESM.pdf`, `MOESM3_ESM.xlsx`) without access to individual participant raw anthropometrics, OGTT time-series spreadsheets, or SAS output logs. The five confirmed `ARITHMETIC_IMPOSSIBILITY` findings demonstrate that Table 1's Saccharin baseline means and Table S1's pooled baseline summary were calculated on `n = 11` Saccharin participants (`N = 44` total) despite a stated `n = 13` (`N = 46`). Whether the discrepancy reflects an unrecorded `n = 2` data omission in the Saccharin arm or a clerical count error in the CONSORT flow and headers cannot be determined without participant-level data; it does not alter the study's reported null OGTT or microbiota conclusions.

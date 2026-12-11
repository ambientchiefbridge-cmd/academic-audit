# Audit Report: Impact of combined hormonal contraceptives and metformin on metabolic syndrome in women with hyperandrogenic polycystic ovary syndrome and obesity: The COMET-PCOS randomized clinical trial.

- Work ID: `clin-pmc12697981`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004662`
- PMCID: `PMC12697981`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12697981` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12697981&retmode=xml` (SHA-256: `1df4a0508f1be1b774af44338f6c0582fbf07fc6223e3a6ef587fa9f7d90a6d5`)
- `ctgov_nct03229057` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03229057` (SHA-256: `fe5cde136598d1fddccb307add93c382b6cae9117b95fe775090c6720420d952`)

The target study is the COMET-PCOS multicenter, double-blind, double-dummy, parallel-group randomized clinical trial conducted at the University of Pennsylvania and Penn State Health M.S. Hershey Medical Center between January 15, 2018, and June 28, 2023. Investigators screened 343 women aged 18 to 40 years with hyperandrogenic polycystic ovary syndrome and BMI 25 to 48 kg/m^2, randomized 240 participants 1:1:1 to 24 weeks of low-dose combined oral contraceptive pills (COCP, N = 79), extended-release metformin (Metformin, N = 81), or both (Combined, N = 80), and evaluated metabolic syndrome (MetS) prevalence at end of study (N = 187 with an end-of-study visit at >=16 weeks or early termination >12 weeks; N = 169 completing 24 weeks). The trial was submitted to ClinicalTrials.gov (`NCT03229057`) on 2017-07-13, started 2018-01-15, reached primary completion 2024-01-23, and was received by *PLoS Medicine* on 2025-06-02, accepted 2025-11-17, and published 2025-12-08 (168-day editorial turnaround).

## Audited Claims & Verbatim Quotes

1. **Abstract primary endpoint (`pmc_pmc12697981`, `.//abstract`)**: "At the end of the study, the prevalence of MetS was 26.2% (17/65) in the metformin group, 28.6% (17/59) in the Combined group, and 28.8% (17/59) in COCP group with no significant difference in trend of MetS prevalence between groups (adjusted p = 0.26)."
2. **Results primary endpoint (`pmc_pmc12697981`, `.//sec[@id='sec015']` & `ctgov_nct03229057`)**: "Primary outcome The unadjusted prevalence of MetS at the end of the study was 26.2% in the metformin group (17/65), 28.6% in the combined group (18/63), and 28.8% in the COCP group (17/59); the test for a linear trend over the 3 groups, adjusted for the 3 randomization factors, was not significant (OR for linear trend = 1.32 95% CI [0.82, 2.15], p = 0.26)." ClinicalTrials.gov `NCT03229057` (`outcomeMeasuresModule`) records end-of-study denominators `[59, 65, 63]` and MetS counts `[17, 17, 18]`.
3. **Results full-dose metformin sensitivity analysis (`pmc_pmc12697981`, `.//sec[@id='sec015']`)**: "The prevalence of MetS at the end of study was 21.2% in the metformin group (11/52), 27.9% in the combined group (12/43), and 28.3% in the COCP only group (17/59) (OR 1.42, 95% CI [0.83-2.4], p = 0.19)."
4. **Table 4 adverse events (`pmc_pmc12697981`, `.//table-wrap[@id='pmed.1004662.t004']`)**: Under columns `COCP (N = 79) | Metformin (N = 81) | Combined (N = 80) | P-valuea`, the row `Dysmenorrhea b` reports `0 (0%) | 3 (4.7%) | 5 (6.3%) | 0.09`, with footnotes `a Freeman-Halton test. b Severe dysmenorrhea reported by patient.`
5. **Table 1 baseline prediabetes (`pmc_pmc12697981`, `.//table-wrap[@id='pmed.1004662.t001']`)**: Under `COCP (N = 79) | Metformin (N = 81) | Combined (N = 80)`, `Prediabetes (based on HbA1c): N (%)` reports `27 (34.1%) | 27 (33.1%) | 27 (33.7%)`, while `H/o depression/anxiety: N (%)` reports `42 (53.2%) | 50 (62.5%) | 46 (57.5%)` and `Metabolic syndrome (%)` reports `24 (30.4%) | 25 (31.3%) | 25 (31.2%)`.
6. **Clean comparator claims (`pmc_pmc12697981` & `ctgov_nct03229057`)**: Table 1 reports baseline Age `29.1 (4.8) | 30.1 (5.3) | 29.2 (5.4)` years against cohort mean `29.5` years; Table 2 reports COCP `Triglyceride >=150 mg/dl` `OR = 2.37 (1.34, 4.18), p = 0.003`.

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical XML and ClinicalTrials.gov JSON records:

- **`chk_abstract_mets_contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the Abstract, `17/59` in the Combined arm yields `28.814%`, contradicting the reported `28.6%` (`impossible_for_any_integer_denominator = true`), while Results and `NCT03229057` record `18/63` (`28.571%`).
- **`chk_results_sensitivity_cocp_contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the Results sensitivity analysis, `17/59` in the COCP-only arm is printed as `28.3%` rather than `28.814%`, contradicting the `28.8%` reported for the same `17/59` fraction two paragraphs earlier.
- **`chk_table4_dysmenorrhea_contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In Table 4 (`N = 81`), `3` severe dysmenorrhea events in Metformin equal `3.704%` (`3.7%`), not `4.7%` (five other Table 4 rows with `k = 3` in Metformin correctly report `3.7%`).
- **`chk_table1_prediabetes_contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In Table 1, `27` prediabetes cases yield `34.177%` (`N = 79`, reported `34.1%`), `33.333%` (`N = 81`, reported `33.1%`), and `33.750%` (`N = 80`, reported `33.7%`); all three fail standard rounding conservation, and `33.1%` and `34.1%` cannot arise from 27 cases under any integer denominator.
- **Clean verification checks (`REPRODUCED_CLEAN`)**: `chk_table2_triglyceride_log_ci` (`table_ratio_and_subgroup`: log-scale midpoint `2.367`, implied Wald `p = 0.0029`; all 18 Table 2 ORs and all log-transformed Table 3 RGMs reproduced), `chk_table1_weighted_age_conservation` (`table_ratio_and_subgroup`: weighted Age `29.471` years, feasible pooled SD `[5.120, 5.227]`), `chk_table1_carlisle_baseline` (`baseline_carlisle`: 12 continuous baseline variables COCP vs. Metformin, correlation-adjusted Stouffer `Z = -0.3774, p = 0.706`), and `chk_ctgov_registry_alignment` (`registry_diff`: prospective registration `-186` days, primary outcome Jaccard overlap `0.444`, disclosed `22.1%` attrition from `240` to `187`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each confirmed percentage discrepancy exceeds standard 0.05 percentage-point rounding tolerance:

1. **Abstract Combined MetS (`28.6%` vs. `17/59`)**: Exact `17/59 = 28.814%` (+0.214 percentage points above `28.6%`). For `17` cases, `N = 59` gives `28.8%` and `N = 60` gives `28.3%`, so no integer denominator yields `28.6%`. Replacing `(17/59)` with `(18/63)` from Results and `NCT03229057` gives `18/63 = 28.571%`, which rounds to `28.6%` and restores exact consistency across Abstract, Results, and registry.
2. **Results sensitivity COCP (`28.3%` vs. `17/59`)**: Exact `17/59 = 28.814%` (+0.514 percentage points above `28.3%`). Reproducing `28.3%` from `17` events would require `N = 60` (`17/60 = 28.333%`), whereas `17/59` rounds to `28.8%` as printed in the primary Results paragraph.
3. **Table 4 Metformin Dysmenorrhea (`4.7%` vs. `3/81`)**: Exact `3/81 = 3.704%` (-0.996 percentage points below `4.7%`). Reproducing `4.7%` from `3` events requires `N = 64` (`3/64 = 4.688%`). Additionally, Table 1 shows single-subject denominator shifts in Metformin (`N = 80` instead of `81`) for `H/o depression/anxiety` (`50/80 = 62.5%` vs. `50/81 = 61.7%`) and baseline `Metabolic syndrome` (`25/80 = 31.25%` vs. `25/81 = 30.9%`).
4. **Table 1 Prediabetes (`34.1%`, `33.1%`, `33.7%` for `27` cases)**: Exact values are `34.177%` (`N = 79`), `33.333%` (`N = 81`), and `33.750%` (`N = 80`). Truncation rather than rounding explains `34.1%` and `33.7%`, whereas `33.1%` (`-0.233` percentage points below `33.333%`) would require `27/81.57` or `26/78.5` and cannot arise from `27` events with any integer denominator.

## Falsification Checks & Alternative Explanations

All required falsification predicates were tested against footnotes, ClinicalTrials.gov records, and exact contingency p-values:

- **Undisclosed missing data in Table 4 (`N = 64` hypothesis)**: Footnote `b` reads only `Severe dysmenorrhea reported by patient.` with no declared denominator reduction. Computing the exact Freeman-Halton test on `[0, 3, 5]` yields `p = 0.0942` (`0.09`, matching Table 4) under `[79, 81, 80]`, whereas `[79, 64, 80]` yields `p = 0.0679` (`0.07`), falsifying `N = 64` as the analysis denominator and confirming `4.7%` is a tabular percentage error for `3.7%`.
- **Undisclosed missing HbA1c in Table 1**: Table 1 footnotes `a` through `e` explicitly declare missing observations for five other baseline variables (menses, free testosterone, ovarian volume/AFC, oGTT, and DXA), not for prediabetes. Moreover, any missing HbA1c values (`N < 81`) would increase `27/N` above `33.333%`, moving farther away from `33.1%`, and `NCT03229057` baseline data explicitly report `27/79`, `27/81`, and `27/80` (`81/240` total).
- **Abstract vs. 24-week completer discrepancy**: The Abstract reports dropouts of `20/79`, `16/81`, and `17/80` (`53` total, leaving `187` participants) alongside `169` completers (`70.4%`); Methods and `NCT03229057` clarify that `187` (`59 + 65 + 63`) had an end-of-study outcome (`>=16` weeks or early termination `>12` weeks) while `169` (`52 + 60 + 57`) completed week 24. That count distinction is documented in Methods and `NCT03229057`, whereas `(17/59)` alongside `28.6%` in the Abstract remains an unflagged transcription mismatch against `18/63`.

## Limitations & Scope of Verdict

This audit is restricted to the canonical PMC JATS XML (`PMC12697981`) and ClinicalTrials.gov v2 JSON (`NCT03229057`). The 14 `.docx` supplementary tables (`S1`–`S14`), raw participant-level trial data, and unadjusted regression models behind the GEE and mixed-effects estimates were not available in the canonical cache and were not re-executed. Within the audited tables and text, baseline randomization balance, log-ratio confidence intervals, weighted means, adverse-event Freeman-Halton p-values, and trial registration timing all reproduced cleanly. The confirmed findings establish specific count-and-percentage transcription and rounding errors in the Abstract (`17/59` vs. `18/63`), Results sensitivity text (`28.3%` for `17/59`), Table 4 (`4.7%` for `3/81`), and Table 1 (`33.1%` and `34.1%` for `27/81` and `27/79`), without altering the trial's primary null conclusion (`p = 0.26`).

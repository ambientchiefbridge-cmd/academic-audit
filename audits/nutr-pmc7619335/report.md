# Audit Report: Metabolic traits in obesity and normal BMI in industrialised countries: a multi-country analysis of national population-based studies

- Work ID: `nutr-pmc7619335`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(26)00758-0`
- PMCID: `PMC7619335`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the NCD Risk Factor Collaboration (NCD-RisC) study in The Lancet (DOI `10.1016/s0140-6736(26)00758-0`, PMCID `PMC7619335`), which analyses 110 population-based surveys across seven industrialised countries from 1990 to 2024 (978,425 participants aged 20–79 years). Two canonical sources are recorded with SHA-256 hashes in `source_snapshot.json`: the PubMed Central JATS XML full text (`pmc_pmc7619335`, SHA-256 `90d9b0d7f283f9d2ca4217f9237aed21fa1e8ef7f7921610cbf50eb7d84c3de8`) and the peer-reviewed Supplementary Appendix PDF (`supp_pmc7619335`, SHA-256 `4126d8e11b228693447b0aa9aa5707baac94b04c31785bea8c2126bed8f3dec4`).

The JATS XML contains zero embedded tables and six multi-panel figure groups, whereas the Supplementary Appendix provides the complete country-sex-age-BMI slope estimates (Appendix Tables 5–6), study-level metadata (Appendix Table 1), and the participant cleaning flowchart (Appendix Figure 1). Cross-checks also consulted the public Zenodo archive (`10.5281/zenodo.19856243`, containing `Scripts/3_meta.R` and `Data/NCD_RisC_Lancet_2026_input_data.xlsx`).

## Audited Claims & Verbatim Quotes

Eight audited claims span pooled random-effects meta-analyses, study-level measurement and medication availability counts, participant cleaning flow conservation, and full-text residue screening:

1. Pooled female non-HDL cholesterol trend difference: "When pooled across all countries, age groups, and obesity and overweight BMI ranges, the difference in mean non-HDL cholesterol with normal BMI became smaller by –0·05 mmol/L per decade (95% CI –0·07 to –0·03) for females and –0·07 mmol/L per decade (–0·09 to –0·05) for males." (with `I² = 48·4%` for females in Results).
2. Pooled male non-HDL cholesterol trend difference: "When pooled across all countries, age groups, and obesity and overweight BMI ranges, the difference with normal BMI shrank by –0·05 mmol/L per decade (95% CI –0·07 to –0·03) for females and –0·07 mmol/L per decade (–0·09 to –0·05) for males ( figure 3 )." (with `I² = 42·6%` for males in Results).
3. Pooled older-female (60–79 years) lipid-lowering medicine difference: "The pooled results were 3·1 (2·1–4·2) percentage points per decade for older females and 4·2 (3·0–5·4) percentage points per decade for older males."
4. Blood pressure measurement device and medication availability across 110 studies (`71 (65%)`, `35%`, and `106 (96%)` of 110).
5. Lipid measurement standardisation and lipid-lowering medication availability across 97 studies (`93 (96%)` and `81 (84%)` of 97).
6. Participant cleaning conservation from 978,425 participants aged 20–79 years to 704,552 with BMI ≥20 kg/m² (`supp_pmc7619335`, Appendix Text 2 / Appendix Figure 1).
7. Blood pressure branch sample conservation from 704,552 participants to 606,916 analysed participants (`supp_pmc7619335`, Appendix Figure 1).
8. Full-text LLM prompt residue check anchored to `pmc_pmc7619335`.

## Deterministic Forensic Verification

All eight checks passed deterministic verification and returned `REPRODUCED_CLEAN`.

1. `chk-1-meta-nonhdl-females` (`clinical_psych_algebra`, `meta_analysis_recalculation`): Pooling the 49 female country-age-BMI per-decade slopes from Appendix Table 5 under a DerSimonian-Laird random-effects model yields `-0.0512 mmol/L per decade` (95% CI `-0.0692` to `-0.0331`, `I² = 48.42%`), reproducing the printed `-0.05 (-0.07 to -0.03)` and `I² = 48.4%`.
2. `chk-2-meta-nonhdl-males` (`clinical_psych_algebra`, `meta_analysis_recalculation`): Pooling the 48 male per-decade slopes from Appendix Table 5 yields `-0.0734 mmol/L per decade` (95% CI `-0.0924` to `-0.0543`, `I² = 42.78%`), reproducing `-0.07 (-0.09 to -0.05)` and `I² = 42.6%`.
3. `chk-3-meta-lipidmeds-older-females` (`clinical_psych_algebra`, `meta_analysis_recalculation`): Pooling the 15 older-female (60–79 years) per-decade slopes from Appendix Table 6 yields `3.164` percentage points per decade (95% CI `2.120` to `4.208`), reproducing `3.1 (2.1–4.2)`.
4. `chk-4-bp-studies-counts` (`contingency`): Across 110 studies, `71` standard mercury plus `39` digital oscillometric devices equal `110` (`64.55%` and `35.45%`, printed `65%` and `35%`); antihypertensive medicine availability is `106` of `110` (`96.36%`, printed `96%`).
5. `chk-5-lipid-studies-counts` (`contingency`): Across 97 lipid studies, `93/97 = 95.88%` (printed `96%`) and `81/97 = 83.51%` (printed `84%`).
6. `chk-6-sample-cleaning-bmi20` (`supplement_conservation`): Starting from `978,425` participants aged 20–79 years, `704,552` retained participants plus `273,873` declared exclusions (`6,854` pregnant + `168,992` missing height/weight + `35` extreme anthropometry + `97,992` BMI `<20 kg/m²`) equals `978,425` with zero unexplained gap.
7. `chk-7-sample-cleaning-bp-branch` (`supplement_conservation`): Starting from `704,552` participants with BMI `≥20 kg/m²`, `606,916` final blood pressure participants plus `97,636` declared exclusions (`95,352` missing BP + `274` missing survey design + `15` extreme BP + `27` pulse pressure `≤10 mmHg` + `1,968` sparse strata removed) equals `704,552` with zero gap.
8. `chk-8-llm-residue` (`llm_and_reference_forensics`): Zero LLM prompt or refusal boilerplate patterns detected.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputing the DerSimonian-Laird random-effects model directly from printed two-decimal/four-decimal Appendix Table 5 and 6 strata confirms both the pooled point estimates and heterogeneity (`I²`) within rounding tolerances of the underlying unrounded `meta::metagen` outputs in `Scripts/3_meta.R`. Similarly, in the sample-flow checks, any missing exclusion category creates a non-zero gap against the initial `1,386,728` and intermediate `978,425` and `704,552` totals.

## Falsification Checks & Alternative Explanations

Two minor discrepancies between the Supplementary Appendix tables and external materials were inspected and resolved without finding an error in the main results:

1. In Supplementary Appendix Table 1, 90 of 97 cholesterol studies are labelled `Yes` for lipid standardisation, 4 are labelled `No` (South Korea 1998–2007), and 3 (Thailand 2009–2020) are labelled `Unknown`. Inspection of the Zenodo workbook (`Data/NCD_RisC_Lancet_2026_input_data.xlsx`, `Study metadata`) confirms all three Thailand surveys are classified as `Yes (CDC/CRMLN)`, matching `93 (96%) of 97` in the main text.
2. Summing the study-level blood pressure sample sizes in Appendix Table 1 and in the Zenodo `Study metadata` sheet gives `330,932` females plus `277,962` males = `608,894`, compared with `608,884` before sparse-strata removal in Appendix Figure 1 (a 10-participant difference, `0.0016%`). Cholesterol study sums match `438,581` (`238,682 + 199,899`) exactly.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the eight deterministic checks anchored to `pmc_pmc7619335` and `supp_pmc7619335`. Because individual-level national health survey microdata are governed by third-party data-sharing protocols and are not included in the Zenodo archive, this audit did not re-run survey-weighted age-standardisation or the 10,000-draw simulation regressions from raw participant records. Country-level 95% confidence intervals represent empirical 2.5th–97.5th simulation percentiles as disclosed in Methods. Note also that Crossref records an October 2026 erratum (`10.1016/s0140-6736(26)02108-2`) whose full text was not available in PMC or open repositories during this audit.

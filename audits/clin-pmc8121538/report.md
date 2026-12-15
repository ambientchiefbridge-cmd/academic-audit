# Audit Report: Convalescent plasma in patients admitted to hospital with COVID-19 (RECOVERY): a randomised controlled, open-label, platform trial

- Work ID: `clin-pmc8121538`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00897-7`
- PMCID: `PMC8121538`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RECOVERY platform trial evaluation of convalescent plasma versus usual care in patients admitted to hospital with COVID-19, published in The Lancet in 2021 (`10.1016/s0140-6736(21)00897-7`, `PMC8121538`, OpenAlex `W3135646190`, cited 572 times in the catalog snapshot). Canonical source anchors recorded in `source_snapshot.json` are the Europe PMC / NCBI JATS full-text XML (`pmc_pmc8121538`) and the ClinicalTrials.gov API v2 record `NCT04381936` (`ctgov_nct04381936`), each verified by SHA-256 digest.

Printed text and tables establish that 11,558 patients were included in the convalescent plasma comparison: 5795 allocated to convalescent plasma plus usual care and 5763 allocated to usual care alone. The Methods describe an individually randomised, open-label, adaptive platform trial registered with both ISRCTN (`50189673`) and ClinicalTrials.gov (`NCT04381936`). The JATS XML contains two main tables (Table 1 baseline characteristics and Table 2 primary, secondary, and subsidiary outcomes) and four figure records. No figure image bitmap was digitized or read for numeric extraction.

## Audited Claims & Verbatim Quotes

Four printed claims were anchored to exact XML and registry elements and tested deterministically:

1. Table 1 baseline sex distribution (`tbl1`): `Convalescent plasma group (n=5795) Usual care group (n=5763) ... Sex Men 3643 (63%) 3787 (66%) Women † 2152 (37%) 1976 (34%)`.
2. Table 2 primary outcome counts (`tbl2`): `Primary outcome Mortality at 28 days 1399 (24%) 1408 (24%) 1·00 (0·93 to 1·07) 0·95`.
3. Table 2 primary rate ratio and confidence interval (`tbl2`): `1·00 (0·93 to 1·07)`.
4. Platform trial scope and registration (`cesec20`): `The RECOVERY trial is an investigator-initiated, individually randomised, controlled, open-label, adaptive platform trial to evaluate the effects of potential treatments in patients hospitalised with COVID-19.`

## Deterministic Forensic Verification

All four deterministic checks executed cleanly with zero discrepancies:

1. `chk-t1-sex-by-arm` (`contingency`): Summing male and female counts yields `3643 + 2152 = 5795` and `3787 + 1976 = 5763`, totaling `11,558` subjects and matching the printed arm totals. Exact percentages are `62.86%`, `37.14%`, `65.71%`, and `34.29%`, which round to the printed `63%`, `37%`, `66%`, and `34%`. Verdict: clean.
2. `chk-t2-mortality-28d` (`contingency`): The 28-day mortality proportions are `1399/5795 = 24.14%` and `1408/5763 = 24.43%`, both matching the printed `24%` in each arm, with survivors `4396` and `4355` summing to the exact arm totals. Verdict: clean.
3. `chk-t2-rr-mortality-28d` (`table_ratio_and_subgroup`): For `RR = 1.00` (`95% CI 0.93 to 1.07`), the log-scale geometric midpoint is `0.9975`, and the bound-rounding interval (`0.9904` to `1.0047`) overlaps the printed `1.00` rounding interval (`0.995` to `1.005`). Verdict: clean.
4. `chk-registry-nct04381936` (`registry_diff`): The live `NCT04381936` registry record reflects the ongoing multi-disease platform trial (70,000 estimated total enrollment; `All-cause mortality ... Within 28 days after randomisation` primary endpoints for newer community-acquired pneumonia and influenza domains, with COVID-19 arms listed in the study summary). The trial started `2020-03-19` and was first submitted to ClinicalTrials.gov on `2020-05-07` (49 days, under the 90-day retrospective threshold) alongside ISRCTN `50189673`. The enrollment difference (`11,558` analyzed in this comparison vs `70,000` platform target) is explicitly explained by the platform-trial structure. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified quantity in this report derives directly from printed counts, denominators, confidence bounds, and registry metadata. For the rate ratio check, perturbing the printed CI bounds by `±0.005` shifts the geometric midpoint between `0.9904` and `1.0047`, confirming consistency with `1.00` under standard log-scale symmetry. Across Table 1 (`Age groups`, `Ethnicity`, `Respiratory support received`, `SARS-CoV-2 PCR test result`, `Patient SARS-CoV-2 antibody test result`, `Corticosteroids received`) and Table 2 (`Discharged from hospital`, `Invasive mechanical ventilation or death`, `Use of ventilation`, `Renal replacement therapy`), supplemental manual arithmetic checks likewise confirmed exact row sums and integer percentages.

## Falsification Checks & Alternative Explanations

Before finalizing the registry verdict, we verified whether the 2026 ClinicalTrials.gov primary outcome titles (which now highlight community-acquired pneumonia and influenza domains) represented an undisclosed endpoint switch. The `NCT04381936` `briefSummary` explicitly lists `Convalescent plasma` among the trial's investigated COVID-19 treatments, and the primary outcome across all RECOVERY domains remains 28-day all-cause mortality. Thus, the registry difference reflects longitudinal platform-trial expansion rather than an undisclosed endpoint change. We also confirmed that Lancet middle-dot decimal notation (`1·00`) and space thousands separators (`11 558` in prose) were parsed accurately without truncation.

## Limitations & Scope of Verdict

This verification is limited to the published JATS XML tables, Methods disclosures, and the `NCT04381936` API v2 JSON record. Individual participant-level data, the online appendix (`pp 1-151`), and the four figure images were not re-analyzed, and the automated reference-retraction lookup returned HTTP 429 during precheck. Within this scope, all checked counts, percentages, rate ratio confidence bounds, and disclosed platform-trial registry alignments reproduce cleanly.

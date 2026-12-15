# Audit Report: Cancer prevention with aspirin in hereditary colorectal cancer (Lynch syndrome), 10-year follow-up and registry-based 20-year data in the CAPP2 study: a double-blind, randomised, placebo-controlled trial

- Work ID: `clin-pmc7294238`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30366-4`
- PMCID: `PMC7294238`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 10-year and registry-based 20-year follow-up report of the CAPP2 randomised trial of 600 mg daily aspirin versus placebo in carriers of Lynch syndrome, published in The Lancet in 2020 (`10.1016/s0140-6736(20)30366-4`, `PMC7294238`, OpenAlex `W3034846243`, cited 517 times in the catalog snapshot). The canonical source anchor in `source_snapshot.json` is the Europe PMC / NCBI JATS full-text XML (`pmc_pmc7294238`), verified by SHA-256 hash.

The Methods state that 861 consented carriers were randomly assigned to aspirin (`n=427`) or placebo (`n=434`), and that the trial is registered under `ISRCTN59521990`. No ClinicalTrials.gov `NCT` identifier is associated with the paper. The JATS file contains two tables (Table 1 cohort follow-up and cancer incidence counts; Table 2 Cox proportional hazards and negative binomial regression estimates) and two figure entries. No figure images were read for numeric extraction.

## Audited Claims & Verbatim Quotes

Five quantitative claims from Tables 1 and 2 were verified against exact JATS XML locators:

1. Table 1 colorectal cancer incidence (`tbl1`): `Participants with first colorectal cancer Since randomisation 40 (9%) 58 (13%) 98 (11%)`.
2. Table 1 all Lynch syndrome cancers (`tbl1`): `Participants with one or more Lynch syndrome cancers (including colorectal) Since randomisation 74 (17%) 89 (21%) 163 (19%)`.
3. Table 2 intention-to-treat colorectal cancer hazard ratio (`tbl2`): `Aspirin vs placebo 0·65 (0·43-0·97) 0·035`.
4. Table 2 intention-to-treat colorectal cancer incidence rate ratio (`tbl2`): `0·58 (0·39-0·87) 0·0085`.
5. Table 2 per-protocol colorectal cancer hazard ratio (`tbl2`): `≥2 years' aspirin 0·56 (0·34-0·91) 0·019`.

## Deterministic Forensic Verification

All five deterministic kernel checks returned clean results:

1. `chk-t1-crc-incidence` (`contingency`): First colorectal cancer counts (`40/427`, `58/434`, `98/861`) equal `9.37%`, `13.36%`, and `11.38%`, rounding exactly to the printed `9%`, `13%`, and `11%`. Complementary non-event counts (`387`, `376`) sum to `427` and `434`. Verdict: clean.
2. `chk-t1-all-lynch-cancers` (`contingency`): Combined Lynch syndrome cancer counts (`74/427`, `89/434`, `163/861`) equal `17.33%`, `20.51%`, and `18.93%`, matching the printed `17%`, `21%`, and `19%`. Verdict: clean.
3. `chk-t2-hr-itt-crc` (`table_ratio_and_subgroup`): For ITT hazard ratio `0.65 (0.43-0.97)`, the geometric midpoint is `0.6458` with bound-rounding range `0.6404` to `0.6512`, overlapping the printed `0.65` rounding interval (`0.645` to `0.655`). Verdict: clean.
4. `chk-t2-irr-itt-crc` (`table_ratio_and_subgroup`): For ITT incidence rate ratio `0.58 (0.39-0.87)`, the geometric midpoint is `0.5825`, inside `0.575` to `0.585`. Verdict: clean.
5. `chk-t2-hr-pp-crc` (`table_ratio_and_subgroup`): For per-protocol hazard ratio `0.56 (0.34-0.91)`, the geometric midpoint is `0.5562` with bound-rounding range `0.5506` to `0.5618`, overlapping `0.555` to `0.565`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All checked counts, percentages, and regression interval midpoints rely strictly on published table values. Full manual conservation checks across every sub-row of Table 1 confirm that follow-up duration strata sum to `427`, `434`, and `861`, extracolonic cancer site counts sum to `36`, `36`, and `72`, and within-2-year plus post-2-year cancer counts reconcile without remainder. Across Table 2, every remaining hazard ratio and incidence rate ratio (`0.50`, `0.94`, `1.05`, `0.75`, `0.87`, `0.76`, `0.75`, `0.63`, `0.65`, `0.81`, `0.79`, `0.81`, `0.71`) is likewise consistent with its printed confidence interval on the log scale.

## Falsification Checks & Alternative Explanations

Because CAPP2 recruited between 1999 and 2005 and is registered under `ISRCTN59521990` rather than ClinicalTrials.gov, no ClinicalTrials.gov `registry_diff` check was run; this absence is expected for a European trial initiated in 1999 and does not constitute retrospective registration. Note that in Table 1 (`Time in CAPP2 intervention study`), the total range is printed as `0·8–74.4` (using a standard period rather than a middle dot in `74.4`), which is a minor typographical variation that does not affect any numerical value.

## Limitations & Scope of Verdict

This audit is limited to internal arithmetic and log-scale confidence-interval verification of the published JATS XML tables and Methods text. Participant-level time-to-event records and the online appendix were not examined, and the automated reference-retraction lookup returned HTTP 429 during precheck. Within this scope, all checked values reproduce cleanly.

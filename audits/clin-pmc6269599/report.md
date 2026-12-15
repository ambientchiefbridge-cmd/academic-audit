# Audit Report: Radiotherapy to the primary tumour for newly diagnosed, metastatic prostate cancer (STAMPEDE): a randomised controlled phase 3 trial

- Work ID: `clin-pmc6269599`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32486-3`
- PMCID: `PMC6269599`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the STAMPEDE M1 radiotherapy phase 3 trial comparison published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)32486-3`), evaluated under the clinical-trials track. The canonical source anchors are the NCBI PMC JATS full-text XML (`pmc_pmc6269599`) and the ClinicalTrials.gov record NCT00268476 (`ctgov_nct00268476`), both recorded with SHA-256 hashes in `source_snapshot.json`.

Between Jan 22, 2013, and Sept 2, 2016, 2,061 men with newly diagnosed metastatic prostate cancer were randomly assigned to standard of care (`n=1,029`) or standard of care plus prostate radiotherapy (`n=1,032`) across 117 hospitals in Switzerland and the UK. The comparison is incorporated within the multi-arm multi-stage (MAMS) STAMPEDE platform registered under ClinicalTrials.gov `NCT00268476` (and `ISRCTN78818544`, EudraCT `2004-000193-31`).

## Audited Claims & Verbatim Quotes

Five claims were audited from Tables 1, 2, and 4 and the Methods registration statement. In Table 1, WHO performance status counts are `732 (71%)` and `297 (29%)` in the control arm (`n=1029`) and `734 (71%)` and `298 (29%)` in the radiotherapy arm (`n=1032`). In Table 4, acute RTOG bladder toxicity counts across `Weekly schedule (n=437)` and `Daily schedule (n=483)` (`Total n=920`) are Grade 0 `152 (35%)` and `142 (29%)` (`294 [32%]`), Grade 1–2 `262 (60%)` and `318 (66%)` (`580 [63%]`), and Grade 3–4 `20 (5%)` and `23 (5%)` (`43 [5%]`), with `3` missing in the weekly group. In Table 2, overall survival for all patients has adjusted HR `0·92 (0·80–1·06)` (`p=0·266` in Results) and low metastatic burden overall survival has adjusted HR `0·68 (0·52–0·90)` (`p=0·007` in Results).

## Deterministic Forensic Verification

Five deterministic checks were executed by the repository verification kernel.

1. `chk-t1-who-ps` (contingency): Control (`732 + 297 = 1,029`) and radiotherapy (`734 + 298 = 1,032`) counts sum to `2,061`, and all four percentages (`71%`, `29%`, `71%`, `29%`) reproduce exactly at 0 decimals. Verdict: clean.
2. `chk-t4-bladder-rtog` (contingency): Excluding the 3 missing entries in the weekly schedule (`437 - 3 = 434`), row sums (`434` and `483`), column sums (`294`, `580`, `43` totaling `917`), and all nine percentages reproduce at 0 decimals. Verdict: clean.
3. `chk-registry-nct00268476` (registry_diff): The registered primary outcome (`Overall survival`) matches the paper's overall survival primary outcome. The total platform enrollment of `11,992` (ACTUAL across all STAMPEDE arms) differs from the `2,061` analyzed in this comparison (`ratio = 0.1719`), which is explicitly disclosed in Methods as one pairwise comparison within the MAMS STAMPEDE platform. Verdict: clean.
4. `chk-t2-os-all-hr` (log-ratio CI midpoint): For HR `0.92 (95% CI 0.80–1.06)`, the geometric midpoint is `0.9209` and aligns with the printed `0.92` and `p=0.266` (implied Wald `p=0.251`). Verdict: clean.
5. `chk-t2-os-low-hr` (log-ratio CI midpoint): For HR `0.68 (95% CI 0.52–0.90)`, the geometric midpoint is `0.6841`, matching `0.68` and `p=0.007` (implied Wald `p=0.0069`). Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Every verified quantity reconciles directly from printed integers or log-scale CI bounds. For Table 4 bladder toxicity, removing the explicitly printed `Missing = 3` from `n=437` gives `434` evaluable weekly patients (`152/434 = 35.02%`, `262/434 = 60.37%`, `20/434 = 4.61%`) and `917` total evaluable patients (`294/917 = 32.06%`, `580/917 = 63.25%`, `43/917 = 4.69%`), explaining every percentage without ambiguity.

## Falsification Checks & Alternative Explanations

Although `NCT00268476` shows `studyFirstSubmitDate` (`2005-12-20`) 165 days after the overall STAMPEDE start date (`2005-07-08`), the ClinicalTrials.gov record also carries `EUDRACT_NUMBER 2004-000193-31` and `ISRCTN78818544`, and randomisation for this M1 radiotherapy comparison did not begin until Jan 22, 2013—more than 7 years after initial NCT registration. Thus no retrospective registration issue applies to this comparison. Notice also that in Results prose for prostate cancer-specific survival, the Fine and Gray competing-risks `sub-HR` (`0.94 [0.81–1.10]` overall; `1.11 [0.92–1.33]` high burden) differs slightly from the cause-specific HRs printed in Table 2 (`0.93 [0.80–1.09]` and `1.10 [0.92–1.32]`), which Table 2 footnote `†` explicitly distinguishes.

## Limitations & Scope of Verdict

This clean verdict covers the five audited baseline, toxicity, hazard-ratio, and registration checks from the JATS XML and `NCT00268476`. It does not re-analyze individual patient survival curves, flexible parametric RMST models, or supplementary appendix tables.

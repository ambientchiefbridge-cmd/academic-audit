# Audit Report: The clinical and cost-effectiveness of total versus partial knee replacement in patients with medial compartment osteoarthritis (TOPKAT): 5-year outcomes of a randomised controlled trial

- Work ID: `clin-pmc6727069`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31281-4`
- PMCID: `PMC6727069`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target is the 5-year primary report of the TOPKAT multicentre randomised controlled trial comparing partial knee replacement (PKR) versus total knee replacement (TKR), published in The Lancet (DOI 10.1016/s0140-6736(19)31281-4, PMCID PMC6727069). Canonical source anchors are the JATS XML full text (`pmc_pmc6727069`) and ClinicalTrials.gov record NCT01352247 (`ctgov_nct01352247`), both verified by SHA-256 against live public endpoints in `source_snapshot.json`.

Between Jan 18, 2010, and Sept 30, 2013, 962 patients were assessed and 528 were randomly assigned (`264` PKR, `264` TKR). Three patients were randomly assigned twice in error and their second randomisation was excluded post-randomisation.

## Audited Claims & Verbatim Quotes

Five claims were audited: (1) Table 1 continuous baseline characteristics across 11 variables (`Age`, `BMI`, `General health`, `General health relative to 1 year ago`, `Oxford Knee Score`, `High Activity Arthroplasty Score`, `UCLA Activity score`, `AKSS objective`, `AKSS functional`, `EQ-5D-3L`, `EQ-5D VAS`); (2) Table 3 patient satisfaction counts and percentages; (3) Table 3 risk ratio and 95% confidence interval for whether the patient would choose the operation again; (4) Table 4 as-treated re-operation counts; and (5) ClinicalTrials.gov NCT01352247 endpoint and sample-size alignment.

Table 1 (`tbl1`) prints `Age, years 65·2 (8·8) 64·7 (8·5)`. Table 3 (`tbl3`) prints `Satisfied with knee 190 (82%) 233 173 (77%) 225 1·06 (0·99-1·13) 0·097` and `Would choose to have knee operation again 208 (91%) 228 183 (84%) 217 1·08 (1·02-1·15) 0·010`. Table 4 (`tbl4`) prints `Number of participants receiving a re-operation 15 (6%) 21 (8%) 14 (5%) 22 (9%)`.

## Deterministic Forensic Verification

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`). Across all 11 continuous baseline variables, the correlation-adjusted Stouffer Z is `-0.3947` (`p=0.6931`; independent `p=0.3336`; Fisher combined `p=0.3151`), showing normal randomized balance. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-anchor-satisfaction` (`contingency`). Satisfaction counts reproduce `190/233 = 81.55%` (`82%`) and `173/225 = 76.89%` (`77%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-rr-satisfaction` (`table_ratio_and_subgroup`). The geometric midpoint of `1.02` and `1.15` is `1.083`, matching the printed risk ratio `1.08` within rounding, and the CI strictly excludes `1.0` consistent with `p=0.010`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-reoperations` (`contingency`). As-treated re-operation counts (`15/245 = 6.12%` -> `6%`; `21/269 = 7.81%` -> `8%`) sum to the `514` patients who underwent surgery. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct01352247` (`registry_diff`). NCT01352247 primary outcome (`Pain and Function`, measured by Oxford Knee Score at 5 years) matches the paper's primary endpoint (token overlap 0.33), and `528` randomized patients aligns with the `500`-patient registry target (ratio 1.056). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 1 categorical percentages, all Table 3 risk ratios (`1.06 [0.99-1.13]`, `1.06 [1.01-1.11]`, `1.08 [1.02-1.15]`), and all Table 4 revision and other-procedure sub-row sums (`10 = 2+3+2+1+1+1` and `10 = 5+1+1+1+2` for as-treated revisions; `12` and `18` for other procedures) reconcile cleanly.

## Falsification Checks & Alternative Explanations

We checked Table 1 missingness notes and crossover explanations in Results (`44` crossovers: `31` PKR to TKR, `13` TKR to PKR, yielding `245` PKR and `269` TKR as treated out of `514` operated participants). On registry timing, although NCT01352247 was submitted on April 20, 2011 after Jan 18, 2010 enrollment start, the trial was prospectively registered in ISRCTN03013488 on April 9, 2009 before first enrollment.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five verified checks across Tables 1, 3, and 4 and NCT01352247. Multiple-imputation health economic models and mixed-effects longitudinal regressions in Table 2 were not re-estimated from raw participant-level data.

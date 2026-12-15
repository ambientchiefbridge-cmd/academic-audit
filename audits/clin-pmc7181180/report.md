# Audit Report: Adjuvant chemotherapy in upper tract urothelial carcinoma (the POUT trial): a phase 3, open-label, randomised controlled trial

- Work ID: `clin-pmc7181180`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30415-3`
- PMCID: `PMC7181180`
- Journal: The Lancet (2020)

## Target Work & Canonical Source Anchors

The target is the phase 3 POUT randomised controlled trial of adjuvant platinum-based chemotherapy versus surveillance in upper tract urothelial carcinoma, published in The Lancet (DOI 10.1016/s0140-6736(20)30415-3, PMCID PMC7181180). Canonical source anchors are the JATS XML full text (`pmc_pmc7181180`) and ClinicalTrials.gov record NCT01993979 (`ctgov_nct01993979`), both verified by SHA-256 against live public endpoints in `source_snapshot.json`.

Between June 19, 2012, and Nov 8, 2017, 261 participants were enrolled (132 allocated chemotherapy, 129 allocated surveillance). One participant allocated chemotherapy withdrew consent for data use, leaving 260 in the intention-to-treat population (131 chemotherapy, 129 surveillance). In the chemotherapy arm, 7 participants did not start chemotherapy and 2 surveillance participants crossed over within the 90-day window, resulting in 126 participants who started chemotherapy.

## Audited Claims & Verbatim Quotes

Four claims were audited: (1) the safety-population serious adverse event (SAE) proportion in the Results; (2) Table 1 pathological T-stage counts and percentages; (3) the primary disease-free survival hazard ratio and 95% confidence interval; and (4) ClinicalTrials.gov NCT01993979 endpoint and enrollment alignment.

In Results (`cesec90`), the SAE sentence reads: `54 serious adverse events were reported for 42 (32%) of 126 participants who received chemotherapy; 39 events were related to treatment.` In Table 1 (`tbl1`), pathological T-stage counts read `pT2 30 (23%) 44 (34%) 74 (28%) pT3 88 (68%) 83 (63%) 171 (66%) pT4 11 (9%) 4 (3%) 15 (6%)`. The primary efficacy sentence reads `HR 0·45, 95% CI 0·30-0·68; log-rank p=0·0001`.

## Deterministic Forensic Verification

1. `chk-sae-chemotherapy-pct` (`contingency`). Dividing `42` participants with serious adverse events by the stated denominator `126` gives `33.333%`, which rounds to `33%` at 0 decimal places rather than the printed `32%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-pathological-t-stage` (`contingency`). Pathological T-stage counts sum cleanly to `129` (surveillance), `131` (chemotherapy), and `260` (total), and all nine 0-decimal percentages reproduce exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-dfs-primary-hr` (`table_ratio_and_subgroup`). The geometric midpoint of 0.30 and 0.68 is 0.452, matching the printed HR of 0.45 to two decimal places, and the confidence interval strictly excludes 1.0 consistent with `p=0.0001`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct01993979` (`registry_diff`). NCT01993979 primary outcome (`Disease-free survival (DFS)`) matches the paper's primary endpoint (token overlap 0.75), and the analyzed sample (`260`) aligns with `261` enrolled minus one disclosed consent withdrawal. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every other adverse event proportion in the same Results subsection uses `126` as the exact denominator: `55 (44%) of 126` (`43.65%`), `45 [36%] of 126` (`35.71%`), `13 [10%]` (`10.32%`), `eight [6%]` (`6.35%`), and `seven [6%]` (`5.56%`). For `42` participants, `42 / 126 = 33.33%` (`33%`), whereas dividing by the intention-to-treat chemotherapy count `131` yields `42 / 131 = 32.06%` (`32%`) and dividing by `132` (randomized) yields `31.82%` (`32%`). Thus, the printed `32%` is consistent with inadvertently using the ITT denominator (`131`) or randomized denominator (`132`) while printing the safety-population denominator (`126`).

## Falsification Checks & Alternative Explanations

We checked the Statistical analysis section for any alternative denominator rule for serious adverse events. The Methods state that toxicity and treatment compliance data are reported in the safety population (`126`) by treatment received at cycle one. No subgroup exclusion of the `126` treated participants is mentioned for SAEs; rather, `54` SAEs occurred in `42` of those `126` participants. On registration timing, although NCT01993979 was submitted on Nov 19, 2013 after enrollment began on June 19, 2012, the trial was prospectively registered in ISRCTN98387754 on Jan 31, 2012 before enrollment started.

## Limitations & Scope of Verdict

This audit verified the SAE proportion, Table 1 pathological T-stage counts and percentages, the primary DFS hazard ratio, and NCT01993979 alignment. Kaplan-Meier survival curves, multivariable Cox models, and quality-of-life figures were not re-estimated from raw patient-level data. As noted in `what_still_stands`, the 1-percentage-point SAE rounding or denominator mismatch does not alter the trial's primary disease-free survival efficacy finding or overall toxicity profile.

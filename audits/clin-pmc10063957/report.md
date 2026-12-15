# Audit Report: Monthly IPTp with dihydroartemisinin-piperaquine with and without azithromycin versus sulfadoxine-pyrimethamine (IMPROVE)

- Work ID: `clin-pmc10063957`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)02535-1`
- PMCID: `PMC10063957`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the phase 3 randomised trial comparing monthly intermittent preventive treatment in pregnancy (IPTp) with sulfadoxine-pyrimethamine (SP), dihydroartemisinin-piperaquine (DP), and DP plus azithromycin (DPAZ) across 12 antenatal clinics in Malawi, Tanzania, and Kenya, published in The Lancet (DOI 10.1016/s0140-6736(22)02535-1). The canonical sources are the PubMed Central JATS XML full text (`pmc_pmc10063957`) and the ClinicalTrials.gov record NCT03208179 (`ctgov_nct03208179`), both pinned by SHA-256 hashes in `source_snapshot.json`.

Between March 29, 2018, and July 5, 2019, 4680 pregnant women were randomly assigned (1561 SP, 1561 DP, 1558 DPAZ), and 4310 (92.1%) contributed to the modified intention-to-treat primary endpoint analysis. No figure image was read, and no supplementary appendix file was parsed.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the primary composite adverse pregnancy outcome counts and percentages, Table 1 baseline residence distribution, the two primary pairwise risk ratios and confidence intervals, and trial registry alignment:

1. Primary composite endpoint counts (`sec[@id='cesec90']`): 335 (23.3%) of 1435 in SP, 403 (27.9%) of 1442 in DP, and 396 (27.6%) of 1433 in DPAZ.
2. Table 1 residence counts (`tbl1`): Rural 1154/1561 (73.9%) SP, 1134/1560 (72.7%) DP, 1139/1557 (73.2%) DPAZ; semi-urban or urban 407/1561 (26.1%) SP, 426/1560 (27.3%) DP, 418/1557 (26.8%) DPAZ.
3. Primary DP vs SP risk ratio (`abstract`): RR 1.20 (95% CI 1.06-1.36; p=0.0040).
4. Primary DPAZ vs SP risk ratio (`abstract`): RR 1.16 (95% CI 1.03-1.32; p=0.017).
5. Trial registration (`sec[@id='cesec20']`): NCT03208179.

## Deterministic Forensic Verification

All five checks passed under the repository kernel with zero discrepancies:

1. `chk-primary-composite-contingency` (contingency): Row totals 1435, 1442, and 1433 sum to 4310 (within 4680 randomised). Exact percentages are 23.34% (335/1435), 27.95% (403/1442), and 27.63% (396/1433), matching the printed one-decimal values (23.3%, 27.9%, 27.6%). Verdict: REPRODUCED_CLEAN.
2. `chk-t1-residence-contingency` (contingency): Residence cells sum to the printed group denominators (1561, 1560, 1557; total 4678 of 4680 randomised). All six printed percentages match exact fractions at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-rr-dp-vs-sp` (table_ratio_and_subgroup): Geometric midpoint of 1.06 and 1.36 is 1.2007 (printed 1.20), and the implied Wald p-value is 0.0041 (printed 0.0040). Verdict: REPRODUCED_CLEAN.
4. `chk-rr-dpaz-vs-sp` (table_ratio_and_subgroup): Geometric midpoint of 1.03 and 1.32 is 1.1660 (within bound-rounding tolerance of 1.16), and the implied Wald p-value is 0.0189 (printed 0.017). Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct03208179` (registry_diff): NCT03208179 was first submitted on 2017-06-30 and posted on 2017-07-05, preceding the 2018-03-29 start date by 273 days. Actual enrollment (4680) matches the randomised count, the analyzed sample ratio is 0.9209 (4310/4680), and the registered composite adverse pregnancy outcome matches the published primary endpoint. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the audited endpoints, unadjusted risk ratios from raw counts are 1.197 (DP vs SP) and 1.184 (DPAZ vs SP), whereas the Methods specify log-binomial regression adjusted for stratification factors (study site and gravidity), accounting for the small shift to 1.20 and 1.16. On the log scale, bound-rounding intervals for the two printed 95% CIs overlap the rounding intervals of 1.20 and 1.16.

## Falsification Checks & Alternative Explanations

We scanned all `n/N (%)` entries across Tables 1 and 3 and all `n (%) of N` phrases in the main text. One minor prose rounding note appears in the QTc >500 ms summary, where the Results text writes "two (2%) of 97 compared with three (3%) of 84" (2/97 = 2.06%, 3/84 = 3.57%) while Table 3 prints 2/97 (2.1%) and 3/84 (3.6%); because Table 3 reports the exact one-decimal percentages, this reflects integer truncation in prose rather than an arithmetic error. No Table 1 baseline imbalance or endpoint-switching discrepancy was detected.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the five deterministic checks above and does not verify appendix tables, individual-level regression inputs, or figures. Crossref citation-integrity lookups returned HTTP 429 during precheck, so reference-level retraction status was not checked externally.

# Audit Report: Trametinib versus standard of care in patients with recurrent low-grade serous ovarian cancer (GOG 281/LOGS): an international, randomised, open-label, multicentre, phase 2/3 trial

- Work ID: `clin-pmc8819271`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02175-9`
- PMCID: `PMC8819271`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The audited work is the international, randomised, open-label, phase 2/3 GOG 281/LOGS trial comparing trametinib against physician's choice standard of care in 260 patients with recurrent low-grade serous ovarian or peritoneal carcinoma, reported by Gershenson and colleagues in The Lancet (DOI `10.1016/s0140-6736(21)02175-9`, 2022). Canonical verification uses the PMC JATS full-text XML (`pmc_pmc8819271`) and the ClinicalTrials.gov APIv2 study record `NCT02101788` (`ctgov_nct02101788`), hashed in `source_snapshot.json`.

Between Feb 27, 2014, and April 10, 2018, 260 eligible patients were randomly assigned (130 trametinib, 130 standard of care). One patient assigned to standard of care received trametinib instead and was analysed in the trametinib safety population (`n = 128` trametinib, `n = 127` standard of care; total `255` treated patients).

## Audited Claims & Verbatim Quotes

Four core claims across safety, primary efficacy, baseline balance, and trial registration were anchored:

1. Table 2 vomiting adverse events (`tbl2`): "Vomiting 59 (46%) 40 (31%) 10 (8%) 10 (7%) 44 (35%) 24 (19%) 10 (8%) 10 (8%)".
2. Primary progression-free survival hazard ratio in the Abstract (`ceab10`): "Median progression-free survival in the trametinib group was 13·0 months (95% CI 9·9–15·0) compared with 7·2 months (5·6–9·9) in the standard-of-care group (hazard ratio 0·48 [95% CI 0·36–0·64]; p<0·0001)."
3. Table 1 performance status stratification (`tbl1`): "Performance status 0 93 (72%) 93 (72%) 1 37 (28%) 37 (28%)".
4. Trial registration in the Abstract (`ceab10`): "This trial is registered with ClinicalTrials.gov , NCT02101788 , and is active but not recruiting."

## Deterministic Forensic Verification

Four deterministic checks were run:

1. `chk-tbl2-vomiting-margin` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In the trametinib safety arm (`n = 128`), the grade-specific vomiting counts are printed as `40` (grade 1), `10` (grade 2), and `10` (grade >3), which sum to `60` rather than the printed any-grade total of `59`. Furthermore, `10 / 128 = 7.8125%` rounds to `8%` (as printed in the adjacent grade 2 column and in the standard-of-care arm), not the printed `7%`.
2. `chk-pfs-primary-hr` (`table_ratio_and_subgroup`) returned `REPRODUCED_CLEAN`. The geometric midpoint of `[0.36, 0.64]` is exactly `0.4800`, matching the printed primary PFS HR `0.48`, and the Wald p-value is `<0.0001`.
3. `chk-tbl1-performance-status` (`contingency`) returned `REPRODUCED_CLEAN`. Performance status counts sum to `130` per arm (`93 + 37 = 130`) and both percentages match zero-decimal rounding (`72%` and `28%`).
4. `chk-registry-nct02101788` (`registry_diff`) returned `REPRODUCED_CLEAN`. `NCT02101788` was submitted on March 28, 2014 (14 days before the registry start date of April 11, 2014, and 29 days after the paper's Feb 27, 2014 recruitment start). Registered primary outcome (`Progression-free Survival (PFS)`) and enrollment (`260`) match the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2, `9 / 128 = 7.031%` rounds to `7%` and satisfies `40 + 10 + 9 = 59` (`59 / 128 = 46.09%`, printed `46%`). Thus, the printed tuple `59 (46%) | 40 (31%) | 10 (8%) | 10 (7%)` is arithmetically consistent with a true grade >3 count of `9` misprinted as `10`, or alternatively with a true grade >3 count of `10` (`8%`) and an any-grade total of `60` (`47%`). Across the rest of Table 2, two additional minor percentage rounding discrepancies were observed without count-sum failure: trametinib peripheral oedema `62/128 = 48.44%` (rounds to `48%`, printed `49%`) and standard-of-care grade >3 anaemia `12/127 = 9.45%` (rounds to `9%`, printed `10%`).

## Falsification Checks & Alternative Explanations

Multiple-grade counting in the same patient cannot explain `59 < 40 + 10 + 10 = 60`, because patient-level highest-grade deduplication requires any-grade patient counts to be less than or equal to the sum of grades, and each row in Table 2 sums exactly (`grade 1 + grade 2 + grade >3 = any grade`) across every other AE row in both arms. Separately, an uncounted discrepancy was noted between Table 1 (`Current status as of July 16, 2019`: `61` SOC + `52` trametinib = `113` deaths) and the Results overall-survival paragraph (`at data cutoff ... 111 [43%] had died: 51 [39%] trametinib and 60 [46%] SOC`). All eight subgroup HRs and ORs in Tables 3 and 4 reproduced cleanly (`max |r - mid| <= 0.014`).

## Limitations & Scope of Verdict

This audit covers only the canonical JATS XML and ClinicalTrials.gov record `NCT02101788`; patient-level case report forms and the online appendix were not examined. What still stands: the primary PFS benefit (`HR 0.48`, `p<0.0001`), objective response advantage (`26%` vs `6%`), baseline Table 1 balance, mutation subgroup analyses in Tables 3 and 4, and prospective registration all stand unaffected by the Table 2 toxicity count and rounding defect.

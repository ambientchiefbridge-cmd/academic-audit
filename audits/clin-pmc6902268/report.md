# Audit Report: Weekly dose-dense chemotherapy in first-line epithelial ovarian, fallopian tube, or primary peritoneal carcinoma treatment (ICON8): primary progression free survival analysis results from a GCIG phase 3 randomised controlled trial

- Work ID: `clin-pmc6902268`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32259-7`
- PMCID: `PMC6902268`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the ICON8 phase 3 randomised controlled trial published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)32259-7`), evaluated under the clinical-trials track. The canonical source anchors are the NCBI PMC JATS full-text XML (`pmc_pmc6902268`) and the ClinicalTrials.gov record NCT01654146 (`ctgov_nct01654146`), both recorded with SHA-256 hashes in `source_snapshot.json`.

Between June 6, 2011, and Nov 28, 2014, 1,566 women were randomly assigned across Group 1 (`n=522`), Group 2 (`n=523`), and Group 3 (`n=521`). The trial is registered under NCT01654146, ISRCTN10356387, and EudraCT 2010-022209-16.

## Audited Claims & Verbatim Quotes

Five checks cover Table 2 adverse-event percentages against the Table 2 column headers (`Group 1 (n=508)`, `Group 2 (n=513)`, `Group 3 (n=510)`), Table 1 surgical-timing counts, the Table 3 Group 3 versus Group 1 progression-free survival hazard ratio (`0·93 [0·78–1·08]`), and NCT01654146 registration alignment.

In Table 2, Grade 1–2 alopecia is printed under `n=508`, `n=513`, `n=510` as `36 (7%)` and `428 (82%)` in Group 1, `62 (12%)` and `404 (77%)` in Group 2, and `66 (13%)` and `382 (73%)` in Group 3. Anaemia Grades 1–4 are printed as `178 (34%)`, `134 (26%)`, `24 (5%)`, `1 (<1%)` in Group 1; `101 (19%)`, `268 (51%)`, `65 (12%)`, `0` in Group 2; and `173 (33%)`, `183 (35%)`, `24 (5%)`, `0` in Group 3. Meanwhile, Results prose states grade 3 or higher anaemia occurred in `25 [5%] in group 1 vs 65 [13%] in group 2`.

## Deterministic Forensic Verification

Five deterministic checks were run through the verification kernel.

1. `chk-t2-alopecia-denom-mismatch` (contingency): Testing the Table 2 alopecia counts against the printed Table 2 column headers (`508`, `513`, `510`) fails rounding for Grade 2 alopecia in all three groups: `428/508 = 84.25%` (`84%` vs printed `82%`), `404/513 = 78.75%` (`79%` vs printed `77%`), and `382/510 = 74.90%` (`75%` vs printed `73%`). Verdict: contingency margin impossibility.
2. `chk-t2-anaemia-denom-mismatch` (contingency): Testing the Table 2 anaemia counts against the printed Table 2 column headers (`508`, `513`, `510`) fails rounding in six cells: `178/508 = 35.04%` (vs `34%`), `101/513 = 19.69%` (vs `19%`), `268/513 = 52.24%` (vs `51%`), `65/513 = 12.67%` (vs `12%`), `173/510 = 33.92%` (vs `33%`), and `183/510 = 35.88%` (vs `35%`). Verdict: contingency margin impossibility.
3. `chk-t1-surgery-timing` (contingency): Table 1 surgical-timing counts (`251, 257, 14`; `247, 263, 13`; `248, 259, 14`) sum to `522`, `523`, and `521`, and all nine percentages reproduce cleanly. Verdict: clean.
4. `chk-t3-icon8-pfs-hr` (log-ratio CI midpoint): The Table 3 PFS hazard ratio `0.93 (95% CI 0.78–1.08)` has geometric midpoint `0.9178` and reproduces within tolerance. Verdict: clean.
5. `chk-registry-nct01654146` (registry_diff): Registered Stage 3 coprimary outcomes match progression-free and overall survival, and analyzed `n=1,566` aligns with estimated `1,485`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Exhaustive testing across all 297 non-zero percentage cells in Table 2 shows the exact mechanism: `76 of 297` cells fail rounding against the Table 2 column headers (`508, 513, 510`), whereas `297 of 297` cells (`100%`) match rounding against the ITT denominators (`522, 523, 521`). This aligns with the Statistical analysis sentence (`Safety was analysed as the worst grade reported for each event in the intention-to-treat population`), but leaves the Table 2 column headers (`n=508, n=513, n=510`) inconsistent with the percentages inside the table. Moreover, the Results prose switches denominators mid-paragraph: `213 (42%)` (`213/508`), `320 (62%)` (`320/513`), `269 (53%)` (`269/510`), `76 (15%) of 508`, `181 (35%) of 513`, `152 (30%) of 510`, and `65 [13%]` (`65/513 = 12.67%`) all use the safety denominators, directly contradicting Table 2's `65 (12%)` (`65/523 = 12.43%`) for the identical count.

## Falsification Checks & Alternative Explanations

Table 2 carries no footnote declaring missing data or explaining that ITT denominators were used for percentages despite the `n=508, n=513, n=510` headers; its only footnote defines `ALT` and `AST`. Regarding registration timing on ClinicalTrials.gov (`NCT01654146` submitted June 20, 2012, after June 2011 enrollment start), the record lists EudraCT `2010-022209-16` and `ISRCTN10356387`, so retrospective registration is not flagged. A minor text repetition in Results (`group 1 vs group 2 p=0·011; group 1 vs group 2 p=0·051`) is recorded as an uncounted editorial typo.

## Limitations & Scope of Verdict

The confirmed discrepancy is confined to the denominator mismatch between Table 2's printed headers (`508, 513, 510`) and Table 2's percentages (`522, 523, 521`), plus the resulting `12%` vs `13%` prose discrepancy for grade 3 anaemia in Group 2. Primary PFS efficacy results, Table 1 baseline characteristics, and the raw Table 2 counts themselves are unaffected.

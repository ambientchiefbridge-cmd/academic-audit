# Audit Report: Irbesartan in Marfan syndrome (AIMS): a double-blind, placebo-controlled randomised trial

- Work ID: `clin-pmc6934233`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32518-8`
- PMCID: `PMC6934233`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the AIMS double-blind, placebo-controlled randomised trial in Marfan syndrome published in The Lancet (DOI 10.1016/s0140-6736(19)32518-8), audited under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6934233`, PMCID PMC6934233), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical values reported here are printed in the JATS XML unless labelled as derived. Between March 14, 2012, and May 1, 2015, 192 participants aged 6-40 years across 22 UK centres were randomly assigned to irbesartan (n=104) or placebo (n=88). The trial was registered on ISRCTN (ISRCTN90011794), so no ClinicalTrials.gov NCT record applies. The JATS file contains three tables and three figures; no values were read from figures.

## Audited Claims & Verbatim Quotes

Three claims were audited with verbatim quotes in `pmc_pmc6934233`: (1) the Results serious adverse event sentence ("The numbers of patients reporting at least one serious adverse event were 21 (24%) in the irbesartan group and 24 (23%) in the placebo group."), (2) Table 1 sex counts ("Sex Female 42 (48%) 57 (55%) Male 46 (52%) 47 (45%)"), and (3) Table 1 baseline beta-blocker use ("β-blocker use 52 (59%) 56 (54%)").

## Deterministic Forensic Verification

1. `chk-sae-arm-transposition` (contingency): Using the trial's group denominators of n=104 (irbesartan) and n=88 (placebo), 21/104 equals 20.19% (vs printed 24%) and 24/88 equals 27.27% (vs printed 23%). Kernel verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-sex` (contingency): Table 1 sex counts (`42 + 46 = 88` for placebo; `57 + 47 = 104` for irbesartan; total 192) reproduce all four percentages (48%, 52%, 55%, 45%). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-beta-blocker` (contingency): Baseline beta-blocker counts (`52/88` and `56/104`) reproduce 59.09% (59%) and 53.85% (54%), and their combined total (`108/192 = 56.25%`) matches the Abstract's `108 (56%)`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The serious adverse event mismatch is explained by a left-to-right column-order transposition. Tables 1, 2, and 3 consistently place Placebo (`n=88`) in the left column and Irbesartan (`n=104`) in the right column, whereas the Abstract and Results prose discuss Irbesartan first and Placebo second. Recomputing with swapped denominators gives 21/88 = 23.86% (rounds to 24%) and 24/104 = 23.08% (rounds to 23%), matching both printed percentages exactly. The identical transposition appears in the Abstract's baseline aortic root diameter sentence: `"Mean baseline aortic root diameter was 34·4 mm in the irbesartan group (SD 5·8) and placebo group (5·5)"`, whereas Tables 1 and 2 report `34.4 (5.8)` for Placebo (`n=88`) and `34.4 (5.5)` for Irbesartan (`n=104`).

## Falsification Checks & Alternative Explanations

We checked whether any withdrawals or subset denominators could yield 24% from 21 cases in the irbesartan group (`21/88 = 23.86%`, requiring denominator 86-89 instead of 104) or 23% from 24 cases in the placebo group (`24/104 = 23.08%`, requiring denominator 103-106 instead of 88). No subset of 88 irbesartan patients or 104 placebo patients exists in the study profile (Figure 1) or follow-up counts (Table 2: year-1 n=85 placebo, n=94 irbesartan). Thus, arm-label transposition is the unique arithmetic explanation. Two additional minor items were noted without counting: Results prints the 3-year Z-score difference as `-0.41 mm` (an extraneous unit on a dimensionless Z score), and three Table 1 continuous variables (`Aortic root diameter`, `Heart rate`, `Creatinine`) have identical rounded means (`34.4`, `72`, `56`) across arms, making an unadjusted Carlisle test uninformative under integer rounding.

## Limitations & Scope of Verdict

The confirmed defect (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) is confined to the serious adverse event arm-label transposition in Results (and parallel SD transposition in the Abstract). The primary aortic root dilatation rate analysis (`0.53` vs `0.74` mm/year; difference `-0.22` mm/year, p=0.030) and Tables 1-3 values are unaffected. This audit did not inspect the unpublished supplementary appendix (pp 8-9).

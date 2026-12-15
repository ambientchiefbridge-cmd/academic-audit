# Audit Report: Clinical features of patients infected with 2019 novel coronavirus in Wuhan, China

- Work ID: `nutr-pmc7159299`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30183-5`
- PMCID: `PMC7159299`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the January 2020 Lancet study by Huang and colleagues reporting the first 41 laboratory-confirmed patients with 2019-nCoV in Wuhan, China (DOI 10.1016/s0140-6736(20)30183-5, PMCID PMC7159299). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc7159299`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study compares 13 patients admitted to an intensive care unit (ICU) with 28 non-ICU patients across Table 1 (demographics and symptoms), Table 2 (admission laboratory findings), and Table 3 (complications, treatments, and outcomes). The Statistical analysis section specifies that categorical variables were compared using the chi-square test or Fisher's exact test in SAS version 9.4 with a two-sided alpha of 0.05. Note that a published Department of Error (`PMC7133585`) updated primer sequences, acknowledgments, and rounding of five p-values to two significant figures, leaving the underlying table p-values analyzed here unchanged.

## Audited Claims & Verbatim Quotes

Six contingency comparisons across Tables 1, 2, and 3 were anchored verbatim in the JATS XML, alongside the Statistical analysis statement (`categorical variables were expressed as number (%) and compared by χ 2 test or Fisher's exact test between ICU care and no ICU care groups`, `.//sec[@id='cesec90']`):

1. Table 1 highest temperature (`Highest temperature, °C ... 0·037`, `.//table-wrap[@id='tbl1']`).
2. Table 2 lymphocyte count category (`<1·0 26/41 (63%) 11/13 (85%) 15/28 (54%) 0·045`, `.//table-wrap[@id='tbl2']`).
3. Table 2 lactate dehydrogenase category (`≤245 11/40 (28%) 1/13 (8%) 10/27 (37%) 0·036`, `.//table-wrap[@id='tbl2']`).
4. Table 1 fever (`Fever 40 (98%) 13 (100%) 27 (96%) 0·68`, `.//table-wrap[@id='tbl1']`).
5. Table 1 dyspnoea (`Dyspnoea 22/40 (55%) 12 (92%) 10/27 (37%) 0·0010`, `.//table-wrap[@id='tbl1']`).
6. Table 3 acute kidney injury (`Acute kidney injury 3 (7%) 3 (23%) 0 0·027`, `.//table-wrap[@id='tbl3']`).

## Deterministic Forensic Verification

Six checks were run using the `contingency` kernel:

1. `chk-t1-highest-temp-p-037`: For the 2x4 highest temperature distribution (ICU: 0, 3, 7, 3; No ICU: 1, 5, 11, 11), Pearson chi-square is 1.7001 (p = 0.6369) and the likelihood-ratio G-test gives p = 0.5661, reversing the printed p = 0.037 from below 0.05 to non-significant. Verdict: DECISION_P_MISMATCH.
2. `chk-t2-lymphocyte-cat-p-045`: For lymphocyte count <1.0 vs >=1.0 (11/13 vs 15/28), uncorrected Pearson chi-square is 3.6879 (p = 0.0548), Yates-corrected chi-square gives p = 0.1160, and two-sided Fisher's exact test gives p = 0.0836 (one-sided p = 0.0549). All three stated tests exceed 0.05, reversing the printed p = 0.045. Verdict: DECISION_P_MISMATCH.
3. `chk-t2-ldh-cat-p-036`: For lactate dehydrogenase <=245 vs >245 (1/13 vs 10/27), uncorrected Pearson chi-square is 3.7900 (p = 0.0516), Yates-corrected chi-square gives p = 0.1167, and two-sided Fisher's exact test gives p = 0.0678 (one-sided p = 0.0531). All three stated tests exceed 0.05, reversing the printed p = 0.036. Verdict: DECISION_P_MISMATCH.
4. `chk-t1-fever-table-prob-68`: For fever (13/13 vs 27/28), two-sided Fisher's exact test gives p = 1.000 and uncorrected chi-square gives p = 0.4903, versus the printed 0.68. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
5. `chk-t1-dyspnoea-clean`: Dyspnoea (12/13 vs 10/27) reproduces uncorrected Pearson chi-square p = 0.0010 cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-t3-aki-clean`: Acute kidney injury (3/13 vs 0/28) reproduces two-sided Fisher's exact p = 0.0268 (0.027) cleanly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two distinct SAS `PROC FREQ` output-transcription mechanisms account for these discrepancies. First, for `Highest temperature, °C`, the exact hypergeometric point probability of observing that specific 2x4 table given fixed margins is `C(1,0)*C(8,3)*C(18,7)*C(14,3)/C(41,13) = 0.036816`, which rounds to `0.037`. SAS `PROC FREQ` prints this quantity as `Table Probability (P)` immediately above the actual exact p-value. The same `Table Probability (P)` substitution explains `Fever` (`28/41 = 0.6829`, printed `0.68`, true Fisher `1.000`) as well as six other sparse rows in Tables 1 to 3: chronic liver disease (`0.68`), diarrhoea (`0.66`), haemoptysis (`0.46`), platelet count <100 (`0.45`), antiviral therapy (`0.46`), and current smoking (`0.31`). Second, for lymphocyte count <1.0 and LDH >245, the likelihood-ratio chi-square (G-test) gives `p = 0.0451` and `p = 0.0358`, matching the printed `0.045` and `0.036` even though the Methods specify only chi-square and Fisher's exact tests.

## Falsification Checks & Alternative Explanations

We tested ordinal Mann-Whitney U (`p = 0.489`) and Mantel-Haenszel linear-by-linear (`p = 0.595`) tests on the four highest-temperature categories; neither yields a p-value near `0.037`, ruling out an ordinal trend test. Notice also that none of the three affected p-values (`0.037`, `0.045`, `0.036`) is cited in the Abstract or Results prose, and all percentage denominators in Tables 1 to 3 reconcile cleanly.

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict applies to the categorical table p-values in Tables 1 to 3 that reflect SAS `Table Probability (P)` transcription or unstated likelihood-ratio G-test reporting. What still stands: the clinical description of the 41 Wuhan cases, all printed counts and percentages, and the primary ICU-versus-non-ICU differences (dyspnoea p=0.0010, ARDS p<0.0001, secondary infection, acute kidney injury p=0.027, shock p=0.027, and D-dimer p=0.0042) stand unaffected.

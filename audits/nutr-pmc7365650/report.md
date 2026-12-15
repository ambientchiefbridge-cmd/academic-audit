# Audit Report: Histopathology and ultrastructural findings of fatal COVID-19 infections in Washington State: a case series

- Work ID: `nutr-pmc7365650`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31305-2`
- PMCID: `PMC7365650`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an autopsy case series of 14 fatal COVID-19 infections examined in Washington State during February and March 2020, published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)31305-2`, PMCID `PMC7365650`, OpenAlex `W3026179563`, cited 886 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc7365650`, SHA-256 `9f91d8183ae8a33fc9b15b47628d307a5eb52c2b3eaa77b690566d23172f342e`). Because this is a post-mortem case series, clinical trial registration rules do not apply.

## Audited Claims & Verbatim Quotes

Three sets of summary counts and percentages in the Results section (`cesec90`) were anchored verbatim and reconciled row by row against Tables 1 and 2 (`tbl1`, `tbl2`): (1) pulmonary diffuse alveolar damage (`"diffuse alveolar damage in 12 (86%) of 14 patients"`); (2) cardiac pathology (`"fibrosis in 14 (100%) patients and myocyte hypertrophy in 13 (93%) patients"`); and (3) hospital admission laboratory findings (`"six patients had acute kidney injury shown by elevated creatinine and three patients had elevated troponins"`), paired with Table 1 sex and patient-level rows.

## Deterministic Forensic Verification

1. `chk-t2-dad-12-of-14` (`contingency`): Counting individual rows in Table 2 (`Lungs` column) shows diffuse alveolar damage in 12 patients (`1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13`) and absence in 2 (`3, 14`). `12 / 14 = 85.71%`, matching `86%` (`REPRODUCED_CLEAN`).
2. `chk-t2-cardiac-fibrosis-hypertrophy` (`contingency`): Table 2 (`Heart` column) lists interstitial fibrosis in all `14` patients (`100%`) and myocyte hypertrophy in `13` of `14` patients (all except patient `11`; `13 / 14 = 92.86%`, matching `93%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-sex-and-labs` (`contingency`): Table 1 lists `6` Male and `8` Female patients (`14` total), `6` with elevated creatinine (`1, 2, 7, 8, 10, 13`), and `3` with elevated troponin (`8, 11, 13`), matching the Results prose (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because every patient in the 14-case cohort is tabulated individually in Tables 1 and 2, all summary proportions and order statistics could be directly recomputed from the raw rows. Beyond the three contingency checks above, we recomputed every printed summary statistic in Results from Table 1 and Table 2: age median (`73.5` years, range `42-84`, weighted-average Q1/Q3 `67.5-77.25` from sorted ages `[42, 54, 57, 71, 71, 73, 73, 74, 74, 75, 76, 81, 84, 84]`), time to intubation among the `8` intubated patients (`[1, 2, 2, 3, 4, 5, 5, 12]`, median `3.5` days, IQR `2-5`), time from onset to death (`[1, 1, 2, 2, 2, 4, 7, 7, 10, 12, 13, 13, 14, 23]`, median `7.0` days, IQR `2-13`), acute/organising diffuse alveolar damage (`11/12 = 91.67% -> 92%`), focal pulmonary microthrombi (`5/14` in patients `3, 8, 9, 13, 14`), and splenic white pulp depletion (`3/14` in patients `5, 9, 12`).

## Falsification Checks & Alternative Explanations

We checked the JATS XML for discrepancies between narrative text and individual patient rows. Two minor narrative anomalies outside the statistical checks were noted: first, Results states `"Splenomegaly was observed in patients 8 and 13 (350 g and 505 g, respectively), whereas splenic atrophy was observed in patient 13 (63 g)"`, assigning both `505 g` splenomegaly and `63 g` splenic atrophy to patient `13` (Table 2 lists `No diagnostic alterations` for patient `13` spleen); second, Results states `"Brain examination was done in five patients (patients 1, 8, 10, 11, and 12)"` while Table 2 lists patient `13`'s brain status as `"Pending"`. The XML also carries a correction notice dated July 30, 2020. Neither observation alters the verified counts, percentages, medians, or IQRs.

## Limitations & Scope of Verdict

This audit verified all tabular counts, percentages, and order statistics derivable from Tables 1 and 2 in the JATS XML full text. Histopathological slides, electron micrographs, PCR cycle-threshold raw files, and the supplementary organ-weight appendix (`appendix p 1`) were not accessed. Within the audited statistical and patient-level summaries, all checks reproduced cleanly.

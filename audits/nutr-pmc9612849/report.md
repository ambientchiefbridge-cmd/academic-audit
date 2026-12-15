# Audit Report: Challenges and opportunities for educating health professionals after the COVID-19 pandemic

- Work ID: `nutr-pmc9612849`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)02092-x`
- PMCID: `PMC9612849`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Health Policy report on global health-professional education published in The Lancet (DOI `10.1016/s0140-6736(22)02092-x`, PMCID `PMC9612849`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9612849`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a health-policy analysis combining institutional, workforce, and educational-expenditure tabulations with a literature review and convenience survey.

The JATS document contains two quantitative tables (`tbl1` and `tbl2`) and two figures. All audited values come directly from `tbl1`, `tbl2`, and the surrounding prose. Both tables partition the global total (`World`) into 12 mutually exclusive sub-regions across Asia, Europe, The Americas, and Africa.

## Audited Claims & Verbatim Quotes

Three regional-sum conservation claims from Table 1 (`tbl1`) were extracted and verified against the JATS XML:

1. `Estimated graduates per year (thousands) — Nurses and midwives†`: `World` prints `541` in 2008 and `1424` in 2018, alongside 12 regional cells (`29, 36, 55, 15, 56, 28, 48, 119, 74, 33, 22, 26` in 2008; `99, 323, 155, 31, 143, 19, 21, 180, 227, 126, 106, 89` in 2018). In Table 2 (`tbl2`), the identical 12 regional counts for 2018 nursing and midwifery graduates appear alongside a `World` total of `1518`.
2. `Estimated graduates per year (thousands) — Doctors` (2008): `World` prints `289`, alongside 12 regional cells (`76, 30, 18, 6, 10, 8, 22, 42, 19, 35, 17, 6`).
3. `Workforce (thousands) — Doctors`: `World` prints `8401` in 2008 and `11 752` in 2018, alongside 12 regional pairs.

## Deterministic Forensic Verification

Three conservation checks were executed using the `contingency` kernel verifier:

1. `chk-t1-nurse-grads-2018-sum`: Tests the 2x12 regional matrix of nursing and midwifery graduates in 2008 and 2018 against `reported_row_totals = [541, 1424]`. The 2008 regional counts sum to `541`, matching the World total. The 2018 regional counts sum to `1519`, which exceeds the printed Table 1 World cell (`1424`) by `95` thousand (`95,000` graduates). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-doctor-grads-2008-sum`: Tests the 12 regional doctor graduate counts in 2008 against `reported_row_totals = [289]`. The regional counts sum to `289` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-workforce-doctors-sum`: Tests the 2x12 regional physician workforce counts in 2008 and 2018 against `[8401, 11752]`. The regional counts sum to `8401` and `11 752` exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the remaining 13 columns of Table 1, every `World` entry matches the sum of its 12 regional rows within `-2` to `+1` units of rounding (for example, population 2008 `7036` vs `7035`, population 2018 `7585` vs `7587`, medical schools 2008 `2420` vs `2420`, medical schools 2018 `3384` vs `3384`, 2018 doctor graduates `542` vs `541`, and 2018 nursing workforce `28 798` vs `28 798`). Only the 2018 nursing and midwifery graduates cell (`1424` vs `1519`) diverges by more than rounding (`-95` thousand).

In Table 2, the exact same 12 regional counts for 2018 nursing and midwifery graduates (`99, 323, 155, 31, 143, 19, 21, 180, 227, 126, 106, 89`) sum to `1519` and are accompanied by a printed `World` total of `1518`. Multiplying `1518` thousand graduates by the printed World unit cost of `$32` thousand gives `$48.58` billion, matching the printed `$48.8` billion total expenditure within unit-cost rounding, whereas `1424 * 32` would yield `$45.57` billion. Thus `1518` in Table 2 is internally consistent with the regional table and expenditure columns, leaving `1424` in Table 1 as an isolated transcription or aggregation discrepancy.

## Falsification Checks & Alternative Explanations

Table 1 footnotes confirm that the nursing and midwifery column represents the sum of nurses and midwives and reference the appendix (`pp 2–28`) for country-level sources, without declaring any global-only exclusion or unallocated category omitted from regional rows. Because Table 2 prints `1518` for the exact same variable and regional partition, omitted unallocated countries cannot explain the lower `1424` figure in Table 1.

Two non-counted discrepancies were also observed in the `Costs and financing` section and Table 2: (a) the prose states that "Expenditures for educating doctors and nurses were highest in North America ($21·4 billion), then in western Europe ($8 billion; table 2)", citing the 2018 nursing and midwifery column values alone rather than the combined doctor-plus-nurse sums (`$13.5B + $21.4B = $34.9B` in North America and `$12.2B + $8.0B = $20.2B` in Western Europe); and (b) Table 2 `World` 2008 `Doctors` prints `$122` thousand per graduate alongside `289` thousand graduates and `$46.2` billion total expenditure (`46.2 / 0.289 = $159.9` thousand per graduate, whereas `289 * 122 = $35.26` billion).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies to the `95` thousand regional-sum discrepancy in the 2018 nursing and midwifery graduates row of Table 1 (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). The paper's overarching trends—medical graduates nearly doubling and nursing graduates nearly tripling from 2008 to 2018, alongside `$109.7` billion in 2018 training expenditure—remain intact using Table 2's `1518` thousand figure. Online appendix tables (`pp 2–28`) were outside the JATS XML source snapshot and were not audited.

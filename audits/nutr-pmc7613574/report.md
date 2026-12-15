# Audit Report: Global, regional, and national disease burden estimates of acute lower respiratory infections due to respiratory syncytial virus in children younger than 5 years in 2019: a systematic analysis

- Work ID: `nutr-pmc7613574`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00478-0`
- PMCID: `PMC7613574`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2022 global burden systematic analysis of respiratory syncytial virus (RSV) acute lower respiratory infections (ALRI) in children younger than 5 years by Li and colleagues in The Lancet (DOI 10.1016/s0140-6736(22)00478-0), classed under `nutrition-epi` with 2,428 recorded citations. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc7613574`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study registered its systematic review protocol in PROSPERO (`CRD42021252400`) and pooled published literature with unpublished site data from RSV GEN across four age- and region-stratified burden tables (Tables 1 to 4). ClinicalTrials.gov identifiers mentioned in the Discussion (`NCT03979313`, `NCT04424316`, `NCT04605159`, `NCT04767373`) refer to external RSV monoclonal antibody and maternal vaccine trials rather than registrations of this systematic analysis.

## Audited Claims & Verbatim Quotes

Four quantitative table relationships from Tables 2, 3, and 4 were anchored to exact XML strings:

1. Table 3 `0-60 months` RSV-associated ALRI in-hospital deaths: `"25 900 (14 500-48 600) 400 (200-900) 26 300 (15 100-49 100)"` (developing countries, industrialised countries, and global total).
2. Table 4 `0-60 months` RSV-attributable overall deaths: `"100 500 (83 600-124 500) 900 (600-1400) 101 400 (84 500-125 200)"`.
3. Table 2 `0-60 months` hospital-admission study counts by World Bank income group and development status: `"0-60 months† Studies‡ 16 (4) 22 (6) 16 (8) 51 (28) 57 (19) 48 (27) 105 (46)"`.
4. Table 3 `0-60 months` in-hospital CFR study counts by World Bank income group and development status: `"0-60 months† Studies 19 26 30 26 77 24 101"`.

## Deterministic Forensic Verification

Four deterministic checks were run with the repository forensic kernels:

1. `chk-t3-inhosp-deaths-conservation` (`supplement_conservation`, `denominator_conservation`). For children aged 0-60 months in Table 3, developing-country in-hospital RSV-associated ALRI deaths (`25,900`) plus industrialised-country deaths (`400`) sum to `26,300`, matching the printed global point estimate (`26,300`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t4-attributable-deaths-conservation` (`supplement_conservation`, `denominator_conservation`). For children aged 0-60 months in Table 4, developing-country RSV-attributable deaths (`100,500`) plus industrialised-country deaths (`900`) sum to `101,400`, matching the printed global total (`101,400`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-t3-study-counts-wb` (`contingency`). Across the four World Bank income tiers (low, lower-middle, upper-middle, high), the 0-60 month study counts `[16, 22, 16, 51]` sum to `105` in Table 2, and `[19, 26, 30, 26]` sum to `101` in Table 3, matching both printed global study totals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-t3-study-counts-dev` (`contingency`). Across UNICEF development status (developing vs industrialised), the 0-60 month study counts `[57, 48]` sum to `105` in Table 2 and `[77, 24]` sum to `101` in Table 3. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Per the footnotes to Tables 1 to 4, global burden totals were constructed by summing developing and industrialised country draws across 1,000 Monte Carlo simulation samples rather than summing the four World Bank income-region medians. When comparing point estimates in Tables 3 and 4, developing plus industrialised point estimates conserve the printed global totals to the nearest 100 (`25,900 + 400 = 26,300` and `100,500 + 900 = 101,400`). By contrast, summing the four independent World Bank strata gives `27,500` in Table 3 and `101,100` in Table 4, which reflects separate regional generalized linear mixed-effects models as disclosed in the Methods and table footnotes.

## Falsification Checks & Alternative Explanations

We inspected two potential pitfalls in the PMC XML. First, the XML shows digitization/OCR artifacts in Table 1 (`55–3`, `15O·0`, `81✓-151·2`, `1010`) and in one Results sentence (`101 400 (2·0%, UR 84 500-125 200) of 52 million all-cause deaths`), where a middle-dot decimal in `5·2 million` was dropped in the XML text (`101,400 / 5,200,000 = 1.95%`, matching `2.0%`). These are XML conversion artifacts rather than statistical errors. Second, all uncertainty intervals in the paper are Monte Carlo or GLMM-derived 95% uncertainty ranges (`95% UR`), so log-scale Wald symmetry checks were not applied.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the four deterministic conservation and study-count checks in `proof.json`. Underlying site-level RSV GEN inputs, country-level risk-factor regressions in the appendix, and Monte Carlo simulation code were not part of the canonical source snapshot and were not re-executed.

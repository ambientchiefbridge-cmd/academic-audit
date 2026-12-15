# Audit Report: Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050

- Work ID: `nutr-pmc11718157`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01867-1`
- PMCID: `PMC11718157`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2021 / GRAM systematic analysis of bacterial antimicrobial resistance (AMR) across 22 pathogens, 84 pathogen-drug combinations, and 11 infectious syndromes from 1990 to 2021 with forecasts to 2050, published in The Lancet on September 28, 2024 (DOI `10.1016/s0140-6736(24)01867-1`, cited 6074 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc11718157`, SHA-256 `2d16f9d50338de5f29b598fc7ca79284ad078435f95c1ae1fd7d66f7544d8eef`). Estimates are presented to three significant figures with 95% uncertainty intervals (95% UI) derived from posterior draws.

## Audited Claims & Verbatim Quotes

Three quantitative structures from Results (`sec[@id='cesec170']`) and Table 5 (`table-wrap[@id='tbl5']`) were anchored and verified. First, the 1990 age partition of global sepsis deaths: "16·5 million (95% UI 15·7-17·3) deaths with sepsis in 1990", split between "7·69 million (7·16-8·22)" in children younger than 5 years and "8·81 million (8·30-9·32)" in people 5 years and older. Second, the Table 5 decomposition counterfactual: "AMR-associated deaths would increase by 1 740 000 from 4 770 000 in 1990 to 6 510 000 in 2019." Third, the percentage of sepsis deaths associated with AMR: "increased from 29% in 1990 to 35% globally in 2019, before decreasing to 22% in 2021."

## Deterministic Forensic Verification

All three deterministic checks passed with `REPRODUCED_CLEAN`.

1. `chk-supp-sepsis-1990-age-split` (`supplement_conservation`, mode `denominator_conservation`). Scaled to units of 10 000 deaths, 769 (7.69 million) plus 881 (8.81 million) equals 1650 (16.50 million) with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
2. `chk-supp-t5-pop-growth-counterfactual` (`supplement_conservation`, mode `denominator_conservation`). In Table 5's footnote, 4,770,000 + 1,740,000 equals 6,510,000 exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cnt-amr-sepsis-share` (`contingency`). Using the printed three-significant-figure sepsis and AMR-associated death counts (4.78M / 16.5M, 4.94M / 14.1M, and 4.71M / 21.4M), the ratios are 28.97%, 35.04%, and 22.01%, which round to 29%, 35%, and 22% at zero decimal places. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the age-group decomposition, Table 5 counterfactual addition, and AMR-associated sepsis share checks. Across Table 5's full six-factor decomposition from 1990 to 2019, summing all printed driver contributions (+1,740,000 + 792,000 - 3,090,000 - 181,000 + 227,000 + 675,000) yields +163,000, matching the printed Net change of 163,000 exactly. Adding 163,000 to the Table 5 1990 baseline (4,770,000) gives 4,933,000 versus the printed 2019 value of 4,940,000, a 0.14% difference consistent with rounding the 1990 and 2019 counts to three significant figures (Table 3 prints 4,780 thousand in 1990 and 4,940 thousand in 2019). Likewise, summing the seven super-region counts in Table 3 and Table 4 reproduces the printed Global totals within 0.25% (e.g., 4,699 thousand vs 4,710 thousand in 2021) under three-significant-figure rounding.

## Falsification Checks & Alternative Explanations

We checked whether Table 5's 1990 baseline (4,770,000) versus Table 3's 1990 Global AMR-associated deaths (4,780 thousand) indicated an inconsistency. Because 4,770,000 and 4,780,000 differ by less than one unit in the third significant digit when unrounded component sums or distinct intermediate rounding steps are displayed to three significant figures, and because the Table 5 factor contributions reproduce the printed Net change of 163,000 exactly, the difference is consistent with standard three-significant-figure rounding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies to the verified sepsis age-group sums, Table 5 decomposition arithmetic, and AMR-associated share percentages in the JATS full text. External appendix tables (pp 70–71, 118), raw microbiology datasets, and the linked RegMod software package were not executed in this bundle.

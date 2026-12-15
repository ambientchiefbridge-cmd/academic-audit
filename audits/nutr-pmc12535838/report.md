# Audit Report: Global burden of 292 causes of death in 204 countries and territories and 660 subnational locations, 1990–2023: a systematic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12535838`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01917-8`
- PMCID: `PMC12535838`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Study 2023 (GBD 2023) cause-of-death analysis published in The Lancet in October 2025 (DOI `10.1016/S0140-6736(25)01917-8`, PMCID `PMC12535838`). The canonical anchors are the NCBI PMC JATS XML full text (`pmc_pmc12535838`) and two immutable OpenAlex canonical snapshots (`oa_10_1038_s41591_022_01990_1` and `oa_10_1016_s0140_6736_24_01439_9`), all recorded with SHA-256 digests in `source_snapshot.json`.

The study estimates global, regional, and national mortality and years of life lost (YLLs) across 292 causes of death in 204 countries and territories and 660 subnational locations from 1990 to 2023. Table 1 prints global all-age deaths, age-standardised death rates, all-age YLLs, and age-standardised YLL rates for 2000 and 2023 with 95% uncertainty intervals (UIs) derived from 1000 posterior draws.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact XML XPaths in `proof.json`. In Table 1 (`tbl1`), `All causes` prints `50 746·1` thousand deaths in 2000 (`2 058 941·2` thousand YLLs) and `60 043·1` thousand deaths in 2023, decomposed across the three Level 1 cause groups (`Communicable, maternal, neonatal, and nutritional diseases`, `Non-communicable diseases`, and `Injuries`), as well as `Total cancers` (`7002·9` and `10 443·4`) vs `Total cancers excluding non-melanoma skin cancer` (`6972·7` and `10 379·5`) and `Non-melanoma skin cancer` (`30·2` and `63·9`). Two reference-list checks anchor References 4 and 5 in `ref-list`.

## Deterministic Forensic Verification

1. `chk-t1-level1-deaths-conservation` (`contingency`): Expressing printed Table 1 death counts (in thousands to one decimal) in integer units of 100 deaths gives `150 546 + 311 305 + 45 610 = 507 461` for 2000 and `103 260 + 448 426 + 48 745 = 600 431` for 2023, matching `All causes` exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-cancers-conservation` (`contingency`): In units of 100 deaths, `Total cancers excluding non-melanoma skin cancer` plus `Non-melanoma skin cancer` sums to `69 727 + 302 = 70 029` (2000) and `103 795 + 639 = 104 434` (2023), matching `Total cancers` exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-level1-ylls-2000` (`supplement_conservation`, `denominator_conservation`): In units of 100 YLLs, Level 1 YLLs in 2000 (`10 054 581 + 8 139 929 + 2 394 902`) sum to `20 589 412`, matching `All causes` (`2 058 941.2` thousand) exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-ref-murray-2022` (`citation_forensics`): Reference 4 DOI `10.1038/s41591-022-01990-1` matches OpenAlex metadata for Murray (2022), title Jaccard `1.0`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-ref-jamison-2024` (`citation_forensics`): Reference 5 DOI `10.1016/S0140-6736(24)01439-9` matches OpenAlex metadata for Jamison, Summers, and Chang (2024), title Jaccard `1.0`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the entire Table 1 hierarchy, additive conservation holds within `0.1` thousand (one printed rounding unit in the last decimal place). For example, Level 1 YLLs in 2023 sum to `553 137.9 + 1 035 074.3 + 220 643.9 = 1 808 856.1` thousand versus printed `1 808 856.0` thousand, and Level 2 sums inside Communicable (`15 054.6` in 2000; `10 326.0` in 2023), NCDs (`31 130.6` vs `31 130.5` in 2000; `44 842.6` in 2023), and Injuries (`4561.0` in 2000; `4874.6` vs `4874.5` in 2023) all agree within `0.1` thousand.

## Falsification Checks & Alternative Explanations

GBD 2023 reports Bayesian 95% uncertainty intervals (UIs) computed from 1000 posterior draws and reports mean percentage changes across draws rather than ratios of printed posterior means. Accordingly, asymmetric 95% UIs and minor differences between mean percentage change and `(mean_2023 - mean_2000) / mean_2000` are expected properties of posterior draw summarization rather than arithmetic errors and were not flagged.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the deterministic additive conservation of global Level 1 and cancer-aggregate death and YLL counts in Table 1 and two cited OpenAlex references. It does not independently re-run CODEm cause-of-death ensemble models, inspect supplementary appendix tables, or re-evaluate subnational vital registration inputs across the 204 countries and territories.

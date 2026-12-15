# Audit Report: Transmission of SARS-CoV-2 (Variant Delta) from Pet Hamsters to Humans and Onward Human Propagation of the Adapted Strain: A Case Study

- Work ID: `nutr-pmc8912929`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00326-9`
- PMCID: `PMC8912929`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the One Health investigation of SARS-CoV-2 delta variant (`AY.127`) transmission between pet Syrian hamsters and humans in Hong Kong, published in The Lancet (DOI 10.1016/s0140-6736(22)00326-9). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc8912929`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registration applies to this outbreak case study.

The JATS XML includes four tables (Tables 1–4) and one phylogenetic figure. No figure image or supplementary appendix (`mmc1.pdf`) was extracted for numeric verification; every deterministic check uses printed JATS table counts and Results prose.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks were conducted across Table 2 (initial screening swabs at pet shop A and the supplying warehouse) and Table 3 (follow-up serological and RT-qPCR detection in Syrian hamsters).

In Table 2, the swab matrix reads "Pet shop 69 (7) 42 (0) 14 (0) 0 0 125 (7) Warehouse 137 (1) 204 (0) 52 (0) 116 (0) 2 (0) 511 (1)". In Table 3, the Syrian hamster rows read "Pet shop Syrian hamster 16 5 (31%) 7 (44%) 2 (13%) 8 (50%) 3 2 (67%)" and "Warehouse Syrian hamster 12 7 (58%) 2 (17%) 2 (17%) 7 (58%) 7 5 (71%)".

## Deterministic Forensic Verification

1. `chk-t2-screening-swabs` (contingency). Summing species swabs at pet shop A (`69 + 42 + 14 = 125`, `7` positive) and the warehouse (`137 + 204 + 52 + 116 + 2 = 511`, `1` positive) gives `636` total swabs and `8` confirmed positives; `7/69 = 10.1%` reproduces the `10%` hamster swab rate stated in the Results. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-syrian-svnt` (contingency). Surrogate virus neutralisation test (sVNT) counts in Syrian hamsters (`[5, 11]` of `16` at pet shop A; `[7, 5]` of `12` at the warehouse) reproduce `31%` (`31.25%`) and `58%` (`58.33%`) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-syrian-pcr` (contingency). Confirmed RT-qPCR counts in Syrian hamsters (`[7, 9]` of `16`; `[2, 10]` of `12`) reproduce `44%` (`43.75%`) and `17%` (`16.67%`) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-syrian-any-positive` (contingency). Combined sVNT-or-PCR counts (`[8, 8]` of `16`; `[7, 5]` of `12`) reproduce `50%` and `58%` (`58.33%`) at 0 decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four audited checks involve exact integer counts with small denominators (`n = 12` to `n = 636`), leaving zero margin ambiguity. In Table 3, the combined positivity totals (`8` at pet shop A and `7` at the warehouse) also obey exact inclusion–exclusion with the Results overlap breakdown: `4` hamsters at pet shop A were positive on both tests, `3` by RT-qPCR alone (`4 + 3 = 7`), and `1` by serology alone (`4 + 1 = 5`, `4 + 3 + 1 = 8`); at the warehouse, `2` were positive on both and `5` by serology alone (`2 + 5 = 7`).

## Falsification Checks & Alternative Explanations

Additional counts in the Abstract, Table 1, and Table 3 were cross-checked against Table 2 and the shipment inventory in the Results. The Jan 7, 2022 shipment composition (`116` rabbits `+ 720` white dwarf hamsters `+ 118` Syrian hamsters `+ 25` guinea pigs `+ 30` chinchillas) sums exactly to `1,009`, matching Table 1 (`Arrival of 1009 pet animals to warehouse, with 118 Syrian hamsters`). Abstract negative species denominators (`75` dwarf hamsters `= 20 + 55` in Table 3; `246` rabbits `= 42 + 204` in Table 2; `66` guinea pigs `= 14 + 52`; `116` chinchillas; `2` mice) also reconcile across tables.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four Table 2 and Table 3 contingency checks and the cross-table species and shipment reconciliations. Viral genome assemblies on GISAID, IQ-TREE/LSD2 phylogenetic divergence dating (`Oct 14, 2021`, `95% CI Sept 15 to Nov 9, 2021`), and raw RT-qPCR cycle-threshold or PRNT50 assay curves were not re-executed.

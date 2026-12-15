# Audit Report: How long does a knee replacement last? A systematic review and meta-analysis of case series and national registry reports with more than 15 years of follow-up

- Work ID: `nutr-pmc6381229`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32531-5`
- PMCID: `PMC6381229`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 systematic review and meta-analysis of total knee replacement (TKR) and unicondylar knee replacement (UKR) longevity published in The Lancet (DOI 10.1016/s0140-6736(18)32531-5; PMCID PMC6381229). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc6381229`), whose SHA-256 hash is stored in `source_snapshot.json`. The review was registered with PROSPERO (`CRD42018105188`); no ClinicalTrials.gov record applies.

All values inspected are from the JATS XML Abstract, Methods, Results, Table 1, and Table 2. Individual series survival estimates and standard errors reside in the supplementary appendix and forest plots (Figures 2-4), outside the JATS XML.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks verify the 33-series quality assessment proportions and the Table 1 national registry TKR counts and series totals. In Results (`cesec70`), the quality assessment reads: "22 (67%) of 33 were consecutive, 1 (3%) of 33 were multicentre, all 33 (100%) had less than 20% loss to follow-up, and only 4 (12%) of 33 included multivariable analyses." In Table 1 (`tbl1`), registry TKR counts are 209 435 (Australia, 24 series) and 89 856 (Finland, 23 series), and Results (`cesec70`) state: "All 47 TKR series reported survival analyses at 15 years (299 291 TKRs)".

## Deterministic Forensic Verification

1. `chk-quality-consecutive` (contingency). Out of 33 case series, 22 consecutive series equals 66.67%, matching the printed 67% at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-quality-multicentre-multivar` (contingency). Out of 33 case series, 1 multicentre series equals 3.03%, matching the printed 3% at zero decimals (and 4 of 33 multivariable equals 12.12%, matching 12%). Verdict: REPRODUCED_CLEAN.
3. `chk-tkr-registry-counts` (contingency). Table 1 TKR counts for Australia (209 435) and Finland (89 856) sum exactly to 299 291, matching the Abstract and Results. Case-series totals (6490 TKRs + 742 UKRs) also sum exactly to the 7232 knee replacements reported in Results. Verdict: REPRODUCED_CLEAN.
4. `chk-tkr-series-totals` (contingency). Table 1 TKR series counts (24 Australia + 23 Finland) sum to 47, matching the 47 TKR series reported in the Abstract and Results. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We checked all summary counts across Table 1 and Results: the 26 TKR plus 7 UKR case series sum to 33 unique series; the 47 TKR plus 5 UKR registry series match the 52 registry series in the Abstract; and the 299 291 TKRs plus 7714 UKRs across registries match Table 1 column entries. For the 33-series quality check, 33 is the only integer denominator between 25 and 40 that simultaneously yields 67%, 3%, and 12% for counts 22, 1, and 4.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted: (a) in Results (`cesec70`), the text states "14 series reported survival at 15 years (4137 TKRs)", whereas Table 2 lists "15 years | 15 | 4137 | 96·3% (95·7–96·9)" for TKR at 15 years; (b) for 20-year UKR case-series survival, the Results text prints "81·9% (77·9–85·9)" while Table 2 prints "81·9% (77·8–85·9)", a 0.1 percentage-point difference in the lower CI bound. Because individual series estimates and standard errors reside in the supplementary appendix rather than the JATS XML, neither minor discrepancy can be resolved via deterministic meta-analysis recalculation here, so both are logged neutrally as text-vs-table discrepancies not counted as kernel failures.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the audited quality counts, proportions, and registry totals in the JATS XML. Fixed-effects pooled survival recalculation across the underlying case series and registry series was not performed because per-series survival inputs are stored in the supplementary appendix and figure images.

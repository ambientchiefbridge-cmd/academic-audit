# Audit Report: How long does a hip replacement last? A systematic review and meta-analysis of case series and national registry reports with more than 15 years of follow-up

- Work ID: `nutr-pmc6376618`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31665-9`
- PMCID: `PMC6376618`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 systematic review and meta-analysis of total hip replacement longevity published in The Lancet (DOI 10.1016/s0140-6736(18)31665-9; PMCID PMC6376618). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc6376618`), hashed in `source_snapshot.json`. The review was registered with PROSPERO (`CRD42018085642`); no ClinicalTrials.gov record applies.

All values examined come from the JATS XML Abstract, Methods, Results, Discussion, and Table 1. Individual case-series survival estimates and registry series estimates are plotted in Figures 2 and 3 and tabulated in the supplementary appendix, which was not part of the canonical source snapshot.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks verify the case-series methodological quality counts out of 44 series and the national joint registry hip counts across Australia and Finland. In Results (`cesec70`), the quality assessment states: "24 (54·5%) of 44 series were consecutive, none were multicentre, five (11·4%) had less than 20% follow-up, and seven (15·9%) used multivariable analyses." In Table 1 (`tbl1`), total joint replacements included are "13 212" (case series), "121 384" (Australian registry), and "94 292" (Finnish registry), alongside "36" and "56" registry series respectively, matching the Abstract's "92 series (215 676 total hip replacements)".

## Deterministic Forensic Verification

1. `chk-quality-consecutive` (contingency). 24 consecutive series out of 44 equals 54.545% (derived), matching the printed 54.5% at one decimal. Verdict: REPRODUCED_CLEAN.
2. `chk-quality-ltfu` (contingency). Five of 44 equals 11.364%, reproducing the printed 11.4% at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-quality-multivar` (contingency). Seven of 44 equals 15.909%, reproducing the printed 15.9% at one decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-totals` (contingency). The Australian (121 384) and Finnish (94 292) joint replacement counts sum exactly to 215 676, matching the Abstract total. The series counts (36 plus 56) also sum to 92. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 44-series quality proportions, 44 is the unique integer denominator between 35 and 55 that simultaneously reproduces 24/N = 54.5%, 5/N = 11.4%, and 7/N = 15.9% at one decimal place. Registry summary totals in Table 1 reconcile exactly with the Abstract and Results text (92 series, 215 676 hip replacements).

## Falsification Checks & Alternative Explanations

Discrepancy seen but not counted: in the Discussion (`cesec80`), when reporting an exploratory subset of four commonly used constructs still in the 2016 NJR report, the text states: "Compared with our pooled results, these constructs had high 15-year survival (94·9%, 95% CI 93·9–94·8; appendix p 11)." The printed point estimate (94.9%) sits 0.1 percentage point above the printed upper 95% CI bound (94.8%). Under one-decimal rounding, 94.9 has a lower bound of 94.85 and 94.8 has an upper bound of 94.85, representing an exact rounding-boundary tie or a typographical discrepancy relative to appendix p 11 (for example, 94.4% or an upper bound of 95.8%). Because this is a survival proportion citing an external supplementary table not in the canonical JATS XML snapshot, and not a ratio or table accessible to deterministic meta-analysis recalculation here, it is documented neutrally without counting it as a kernel failure.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the printed quality counts, percentages, and registry totals in the JATS XML. Individual series survival estimates and confidence intervals used in the Stata meta-analysis reside in the supplementary appendix and figure images and were not independently pooled.

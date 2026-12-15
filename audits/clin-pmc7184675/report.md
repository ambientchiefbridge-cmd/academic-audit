# Audit Report: Reactive focal mass drug administration and vector control in Namibia

- Work ID: `clin-pmc7184675`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30470-0`
- PMCID: `PMC7184675`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the four-arm, two-by-two factorial cluster-randomised controlled trial evaluating reactive focal mass drug administration (rfMDA) and reactive focal vector control (RAVC) against reactive case detection (RACD) across 56 enumeration areas in Zambezi region, Namibia (DOI 10.1016/s0140-6736(20)30470-0). Canonical sources are the PubMed Central JATS XML (`pmc_pmc7184675`) and ClinicalTrials.gov record NCT02610400 (`ctgov_nct02610400`), hashed in `source_snapshot.json`.

The 56 randomised clusters encompassed 18 803 enumerated residents, with 55 clusters having passively detected index cases included in the primary analysis (1118 eligible index cases; 8948 individuals treated across 342 intervention events). No figure image was inspected.

## Audited Claims & Verbatim Quotes

Four claims were verified against verbatim locators in `proof.json`:

1. Uncovered eligible index cases (`cesec90`): "Of 1118 eligible index cases, 134 (11.7%) were not covered because the study team was unable to visit within 5 weeks" alongside "342 intervention events covering 984 index cases."
2. Table 3 combined-arm crude IRR (`tbl3`): rfMDA plus RAVC vs RACD only `0.62 (0.24-1.59)`, `p=0.32`.
3. Table 3 combined-arm adjusted IRR (`tbl3`): rfMDA plus RAVC vs RACD only `0.26 (0.10-0.68)`, `p=0.006`.
4. ClinicalTrials.gov registration (`abstract`): NCT02610400.

## Deterministic Forensic Verification

1. `chk-index-case-not-covered` (contingency): Covered (984) plus uncovered (134) index cases equal 1118, confirming 1118 as the exact denominator. The proportion 134/1118 equals 11.9857% (12.0% rounded, 11.9% truncated), which cannot yield the printed 11.7%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-combined-crude-irr` (table_ratio_and_subgroup): Geometric midpoint of 0.24 and 1.59 is 0.6177 (printed 0.62), and implied Wald p is 0.321 (printed 0.32). Verdict: REPRODUCED_CLEAN.
3. `chk-t3-combined-adj-irr` (table_ratio_and_subgroup): Geometric midpoint of 0.10 and 0.68 is 0.2608 (printed 0.26), and implied Wald p is 0.0059 (printed 0.006). Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct02610400` (registry_diff): Submitted 2015-09-18 before the 2016-02 start date; registered actual enrollment of 9845 aligns with the 8948 individuals treated (ratio 0.9089) and matches the primary malaria incidence outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-index-case-not-covered`, achieving 11.7% from numerator 134 requires a denominator between 1141 and 1150, whereas `984 + 134 = 1118` exactly. Conversely, 11.7% of 1118 equals 130.8 (131 cases). In addition, Table 1 prints an inverted ecological range for RAVC median enhanced vegetative index (`0.15 [0.9-0.31]`, where the lower bound 0.9 exceeds both the median 0.15 and upper bound 0.31, compared with `0.09-0.31` in the Overall and RACD columns), recorded here as an observational note rather than a separate kernel check.

## Falsification Checks & Alternative Explanations

We checked all two-way marginal IRRs and PRs in Tables 3 and 4 (such as `0.82 [0.26-1.37]`, `p=0.51`; `0.52 [0.16-0.88]`, `p=0.009`; `0.48 [0.16-0.80]`, `p=0.002`; `0.59 [0.21-0.98]`, `p=0.039`; `0.36 [0.13-0.59]`, `p<0.0001`). Those intervals are symmetric on the linear ratio scale rather than the log scale, and their linear-scale Wald z-statistics match the printed p-values (`0.525`, `0.009`, `0.0015`, `0.037`, `<0.0001`), which is consistent with marginal delta-method standard errors from the interaction-containing Stata regression models rather than a reporting error. In Results paragraph 10, `Anopheles arabiensis` (`66%, n=22`) and `Anopheles quadriannulatus` (`33%, n=11`) reflect integer truncation of 66.7% and 33.3%.

## Limitations & Scope of Verdict

The confirmed error affects only an operational coverage percentage in Results paragraph 1 and does not change the cluster-level primary incidence or secondary prevalence analyses. Appendix model tables and historical registry snapshots were not examined, and Crossref reference lookups returned HTTP 429 during precheck.

# Audit Report: Effectiveness of household lockable pesticide storage to reduce pesticide self-poisoning in rural Asia: a community-based, cluster-randomised controlled trial

- Work ID: `clin-pmc5655546`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)31961-x`
- PMCID: `PMC5655546`
- Journal: The Lancet (2017)

## Target Work & Canonical Source Anchors

This audit examines the cluster-randomised controlled trial of household lockable pesticide storage containers in rural Sri Lanka published in The Lancet in 2017 (PMCID PMC5655546). The canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc5655546`) and the ClinicalTrials.gov study record `NCT01146496` (`ctgov_nct01146496`), both recorded with SHA-256 digests in `source_snapshot.json`. Note that the published text prints the registration number with a missing leading zero (`NCT1146496`); the canonical ClinicalTrials.gov identifier is `NCT01146496`.

The trial enrolled 180 community clusters (90 intervention, 90 control) comprising 53 382 consenting households and 223 861 individuals, including 87 751 individuals aged 14 years or older in the intervention group and 84 469 in the control group. The JATS XML contains four tables and three figure entries. No figure images were digitized or inspected.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to verbatim substrings in the JATS XML: (1) Table 1 household construction counts across 27 091 intervention and 26 291 control households; (2) the Table 2 primary outcome rate ratio `0·93 (0·80-1·08)`, `p=0·33` for pesticide self-poisoning at age 14 years or older; (3) the Table 2 secondary rate ratio `0·93 (0·81-1·07)`, `p=0·31` for all pesticide poisoning across all ages; (4) Table 4 fatal hanging counts (`26 (72%)` of 36 vs `14 (67%)` of 21); and (5) alignment of the primary outcome, enrollment (`223 861`), and registration timing against ClinicalTrials.gov `NCT01146496`.

## Deterministic Forensic Verification

1. `chk-t1-household-construction` (contingency). The four mutually exclusive household construction categories (`12 715`, `11 875`, `2474`, `27` in intervention; `12 443`, `11 375`, `2443`, `30` in control) sum to exactly `27 091` and `26 291`, and all six non-truncated integer percentages (`47%`, `44%`, `9%`, `47%`, `43%`, `9%`) reproduce exact division within zero-decimal rounding. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-primary-rate-ratio` (table_ratio_and_subgroup). For the primary outcome rate ratio `0·93 (0·80-1·08)`, the log-scale geometric midpoint is `0.9295`, matching `0.93` at two decimal places, and the implied Wald p-value (`0.354`) matches the printed likelihood-ratio `p=0.33` without any significance threshold mismatch. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-all-pesticide-rr` (table_ratio_and_subgroup). For all pesticide poisoning (`0·93 [0·81-1·07]`), the geometric midpoint is `0.9310` and the implied Wald p-value (`0.313`) agrees with `p=0.31`. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-hanging-fatal` (contingency). Fatal hanging proportions (`26/36 = 72.22%`, `14/21 = 66.67%`) match the printed `72%` and `67%`. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct01146496` (registry_diff). ClinicalTrials.gov `NCT01146496` lists `Incidence of Pesticide Self-poisoning` over three years as primary outcome, actual enrollment `223 861` matching the paper's `223 861` consenting individuals, and `studyFirstSubmitDate` `2010-06-16` prior to the `2010-12` study start date. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks evaluate exact arithmetic identities: integer row summation, decimal percentage rounding, log-scale midpoint symmetry of Poisson rate ratios, and lexical/enrollment alignment with the public registry record. In Table 2, manual recomputation of all nine crude incidence rates (`events / person_years * 100 000`, e.g., `611 / 208 327 * 100 000 = 293.29`, printed `293.3`; `641 / 201 542 * 100 000 = 318.05`, printed `318.0`) also matched within 0.1 per 100 000 person-years.

## Falsification Checks & Alternative Explanations

In Table 3 subgroup tertiles, summing intervention events across tertiles yields `143 + 169 + 299 = 611` and control events `130 + 176 + 335 = 641`, exactly matching Table 2; person-years sum to `208 326` and `201 541`, differing by 1 person-year from `208 327` and `201 542` due to integer rounding of stratum person-years. The minor omission of the leading zero in `NCT1146496` in the published text does not affect identification of `NCT01146496`.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the five verified deterministic checks and manual incidence-rate checks on the JATS XML tables and `NCT01146496`. Individual-level cluster random-effect Poisson regression models, GIS coordinates, and supplementary appendix tables were not re-executed because raw participant-level records are not part of the public source snapshot.

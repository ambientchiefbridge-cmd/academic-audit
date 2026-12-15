# Audit Report: The effect of tranexamic acid on postpartum bleeding in women with moderate and severe anaemia (WOMAN-2): an international, randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc7619756`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)01749-5`
- PMCID: `PMC7619756`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the WOMAN-2 randomised, double-blind, placebo-controlled trial of tranexamic acid in women with moderate or severe anaemia published in The Lancet (DOI `10.1016/s0140-6736(24)01749-5`), audited under the clinical-trials track. Canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc7619756`) and ClinicalTrials.gov record `NCT03475342` (`ctgov_nct03475342`), with SHA-256 digests recorded in `source_snapshot.json`. From August 24, 2019, to September 19, 2023, 15 068 women were randomly assigned (7580 tranexamic acid, 7488 placebo), with primary outcome data available for 15 066 women (7579 and 7487).

## Audited Claims & Verbatim Quotes

Four claims were anchored verbatim in the canonical XML: (1) Table 2 death or near-miss death at 24 hours, `"Death or near-miss death at 24 h§ 122 (1·6%) 137 (1·8%) 0·38 (0·69 to 1·12) 0·30"`; (2) Table 2 primary postpartum haemorrhage estimate, `"Postpartum haemorrhage 530 (7·0%) 497 (6·6%) 1.05 (0-94to 1.19) 0·39"`; (3) Table 2 blood loss categories (`<250 mL` through `>=1500 mL` for `7575` and `7483` participants); and (4) registration reference `"NCT03475342"` in the Abstract.

## Deterministic Forensic Verification

1. `chk-t2-death-rr-outside-ci` (`table_ratio_and_subgroup`): Table 2 prints `0·38 (0·69 to 1·12)` for `Death or near-miss death at 24 h§`. The printed risk ratio `0.38` lies strictly below its own 95% confidence interval lower bound `0.69`, violating point-estimate CI containment and log-scale midpoint symmetry (`implied_log_midpoint_ratio = 0.879`, `asymmetry_z = 6.787`). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-t2-pph-primary-rr` (`table_ratio_and_subgroup`): For the primary outcome of postpartum haemorrhage (`530/7579` vs `497/7487`), the printed risk ratio `1.05` aligns with both the geometric midpoint (`1.058`) of `(0.94 to 1.19)` and the raw count ratio (`1.053`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-blood-loss-cat` (`contingency`): All five blood loss category rows sum exactly to `7575` (tranexamic acid) and `7483` (placebo), accounting for four missing values per arm from `15 066`, and all ten one-decimal percentages match exact rounding. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct03475342` (`registry_diff`): Record `NCT03475342` was first submitted on 2018-02-23, 547 days before the 2019-08-24 study start date. The registered primary outcome (postpartum haemorrhage within 24 hours) and actual enrollment (`15 068`) match the published trial (`15 066` analyzed; ratio `0.9999`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputation directly from the Table 2 event counts (`122/7579 = 1.610%` vs `137/7487 = 1.830%`) yields an exact unadjusted risk ratio of `0.8797` (`0.88`), and the geometric midpoint of `(0.69 to 1.12)` is `0.8791` (`0.88`). Furthermore, the Results prose explicitly states `"There were 122 (1·6%) deaths or near misses in the tranexamic acid group and 137 (1·8%) in the placebo group (RR 0·88, 95% CI 0·69–1·12)"`. These converging values show that Table 2 contains a single-digit typographical or XML transcription error (`0·38` in place of `0·88`).

## Falsification Checks & Alternative Explanations

Exhaustive checks across Table 1, Table 2, and Table 3 identified additional minor XML formatting and transcription artifacts in the canonical PMC file: in Table 2, `1.05 (0-94to 1.19)` uses a hyphen instead of a middle dot and omits a space, and `Adjusted RR` prints `1.09 (0·97 to 1·22)` alongside `p=0·44` (the same p value as the anaemia severity subgroup interaction test; implied Wald `p` from the CI is `0.141`); in Table 3, two `1/6` percentages under MedDRA-defined causes of other maternal death (`HELLP syndrome` and `Shock haemorrhagic`) print `(167%)` instead of `(16·7%)`. None of these affect the primary trial outcomes or safety findings.

## Limitations & Scope of Verdict

This audit relies on the canonical Europe PMC JATS XML and ClinicalTrials.gov JSON without access to individual participant-level datasets or the publisher's proprietary PDF layout. The confirmed Table 2 point-estimate error (`0·38` vs `0·88`) is contradicted within the same paper's Results prose (`0·88`) and does not alter any clinical conclusion.

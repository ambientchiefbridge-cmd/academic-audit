# Audit Report: The African Critical Illness Outcomes Study (ACIOS)

- Work ID: `nutr-pmc11872788`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)02846-0`
- PMCID: `PMC11872788`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the prospective international point-prevalence study of critical illness among 19 872 adult inpatients across 180 acute hospitals in 22 African countries or territories, published in The Lancet (DOI 10.1016/s0140-6736(24)02846-0). Canonical sources are the PubMed Central JATS XML (`pmc_pmc11872788`) and ClinicalTrials.gov record NCT06051526 (`ctgov_nct06051526`), pinned by SHA-256 hashes in `source_snapshot.json`.

Crossref metadata records two subsequent errata (`10.1016/s0140-6736(25)00688-9` and `10.1016/s0140-6736(25)01868-9`); this audit evaluates the cached PMC JATS XML snapshot as archived. No figure image was read.

## Audited Claims & Verbatim Quotes

Five claims were verified against verbatim locators in `proof.json`:

1. Hospital funding distribution (`cesec90`): "152 (71.4%) of 173 hospitals were government funded, 19 (11.0%) of 173 were privately funded, and five (2.9%) of 173 were charitable organisations."
2. Hospital-level participant breakdown (`cesec90`): "56 (32.3%) of 173 level 1 hospitals (representing 2657 [13.3%] of 19 920 participants), 38 (22.0%) of 173 level 2 hospitals (representing 3846 [20.0%] of 19 920 participants), and 79 [45.7%] of 173 level 3 hospitals (representing 12 717 [66.32%] of 19 920 participants)."
3. Table 1 urgency of admission in patients without critical illness (`tbl1`, column header `n=17 282`): Elective `4344/17 291 (25.1%)`, Emergency or acute `12857/17 201 (74.7%)`.
4. Table 4 adjusted odds ratio for critical illness (`tbl4`): adjusted OR 7.72 (95% CI 6.65-8.95), p<0.0001.
5. ClinicalTrials.gov registration (`cesec20`): NCT06051526.

## Deterministic Forensic Verification

1. `chk-hospital-funding-contingency` (contingency): Funding counts sum to `152 + 19 + 5 = 176`, exceeding the stated total of 173 hospitals. Moreover, `152 / 173 = 87.86%`, contradicting the printed `71.4%` (and even `152 / 176 = 86.36%`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-hospital-level-participants` (contingency): Participant counts across hospital levels sum to `2657 + 3846 + 12 717 = 19 220`, contradicting the stated denominator `19 920` (and total recruited cohort `19 872`). With denominator `19 920`, `3846 / 19 920 = 19.31%` (printed `20.0%`, which equals `3846 / 19 220`) and `12 717 / 19 920 = 63.84%` (printed `66.32%`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-urgency-noncrit` (contingency): In Table 1 (`Patients without critical illness`, `n=17 282`), `4344 + 12 857 = 17 201`, matching the second row's denominator (`17 201`) whereas the Elective row prints `17 291` (exceeding both `17 201` and the column total `17 282`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t4-adj-or-critical` (table_ratio_and_subgroup): Geometric midpoint of 6.65 and 8.95 is 7.7148 (within bound-rounding overlap of 7.72), and implied Wald p is <0.0001. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct06051526` (registry_diff): Observational study submitted on 2023-09-01 (same day as study start), actual enrollment 20 159 vs 19 872 analyzed (ratio 0.9858), and both coprimary outcomes match. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Results paragraph 1, `19 920` reflects a transposition or misreading of the actual level sum `19 220` (`2657 + 3846 + 12 717`), while `2657 / 19 920 = 13.34%` was computed against `19 920` and `3846 / 19 220 = 20.01%` against `19 220`. For hospital funding, `152 + 19 + 5 = 176` vs `173` hospitals, while `152 / 213 = 71.36%`. In Table 1, `17 291` appears to be a digit transposition of `17 201`, since `4344 + 12 857 = 17 201` (`4344 / 17 291 = 25.12%` vs `4344 / 17 201 = 25.25%`).

## Falsification Checks & Alternative Explanations

All `n/N (%)` cells in Tables 1, 2, 3, and 5 match their printed denominators within rounding tolerance. One additional prose-versus-table denominator difference was observed: the Abstract reports oxygen receipt in respiratory critical illness as `557/1151 (48.4%)`, whereas Table 5 prints `557/1148 (48.5%)`.

## Limitations & Scope of Verdict

The confirmed discrepancies affect descriptive hospital-level breakdowns and one Table 1 denominator (`17 291` vs `17 201`) in the cached PMC JATS XML and do not affect the coprimary prevalence (`12.5%`), 7-day mortality (`20.7%` vs `2.7%`), or multivariable logistic regression findings. Whether the two Crossref errata (`10.1016/s0140-6736(25)00688-9` and `10.1016/s0140-6736(25)01868-9`) already amended these values on the publisher website was not verified.

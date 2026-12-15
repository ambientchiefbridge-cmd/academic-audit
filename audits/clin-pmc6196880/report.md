# Audit Report: The clinical and cost-effectiveness of corticosteroid injection versus night splints for carpal tunnel syndrome (INSTINCTS trial): an open-label, parallel group, randomised controlled trial

- Work ID: `clin-pmc6196880`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31572-1`
- PMCID: `PMC6196880`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the open-label, parallel-group INSTINCTS randomised controlled trial conducted across 25 English primary and community musculoskeletal clinics, published in The Lancet (DOI 10.1016/s0140-6736(18)31572-1). Canonical sources are the JATS XML full text (`pmc_pmc6196880`) and ClinicalTrials.gov record NCT02038452 (`ctgov_nct02038452`), SHA-256 verified in `source_snapshot.json`.

A total of 234 adults with mild or moderate carpal tunnel syndrome were randomised 1:1 (116 to a single 20 mg methylprednisolone acetate injection and 118 to a night-resting splint for 6 weeks). The primary outcome was the overall Boston Carpal Tunnel Questionnaire (BCTQ) score at 6 weeks, analysed by intention to treat with multiple imputation (35 imputations) and linear regression adjusted for age, sex, symptom duration, and baseline score.

## Audited Claims & Verbatim Quotes

Audited items cover Table 1 baseline sex counts and randomization balance across eight variables, the primary 6-week overall BCTQ regression estimate in Table 2 (`−0·32 (−0·48 to −0·16)`, `p=0·0001`), two secondary logistic regression odds ratios in Table 2 (6-week insomnia OR `0·44 (0·22–0·87)` and 6-month surgery OR `1·28 (0·41–3·98)`), and prospective registration alignment with NCT02038452 (`2014-01-09` submission).

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-t1-sex-by-arm` (contingency). Male and female counts are 43 and 73 in the injection arm and 37 and 81 in the night-splint arm, summing to 116 and 118 (total 234). Printed percentages (37%, 63%, 31%, 69%) reproduce exactly at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-baseline-carlisle` (baseline_carlisle). Across four continuous baseline variables (age, BMI, baseline BCTQ overall score, baseline hand-wrist pain) and four categorical variables (sex, paid employment, diabetes, other upper-limb conditions), the correlation-adjusted Carlisle-Stouffer test yields p = 0.6100 (unadjusted p = 0.4024). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-bctq-6w` (regression_consistency). The adjusted mean difference of -0.32 is centered in the 95% CI [-0.48, -0.16] and consistent with p = 0.0001. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-insomnia-6w-or` (table_ratio_and_subgroup). The 6-week insomnia OR 0.44 (95% CI 0.22 to 0.87, p = 0.018) yields geometric midpoint 0.4375, matching 0.44 at two decimals and consistent with significance at alpha = 0.05. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-surgery-6m-or` (table_ratio_and_subgroup). The 6-month surgery OR 1.28 (95% CI 0.41 to 3.98, p = 0.664) yields geometric midpoint 1.2774, reproducing cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct02038452` (registry_diff). NCT02038452 was submitted on 2014-01-09 before the 2014-04 start date, records ACTUAL enrollment 234 matching the 234 randomised participants, and specifies the 6-week overall BCTQ primary outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each check evaluates printed margins, regression intervals, or registry fields without external assumptions. Supplementary screening across all seven Table 2 odds ratios and all five primary/secondary BCTQ and pain mean differences confirmed symmetric CI bounds throughout. Under bound-rounding perturbations of +/-0.005, both audited ORs remain inside the printed intervals.

## Falsification Checks & Alternative Explanations

In Table 1, minor missingness (1 to 4 participants per row) accounts for row sums slightly below 116 or 118 when missing counts are listed separately; percentage denominators remain 116 and 118 throughout. The trial also reports secondary registration with ISRCTN (`ISRCTN09392969`, May 1, 2014) and EudraCT (`2013-001435-48`) alongside prospective ClinicalTrials.gov registration (`NCT02038452`, Jan 16, 2014), with no retrospective-registration discrepancy.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the six verified checks and does not re-execute the multiple imputation chains or the bootstrap cost-utility ICER (£4193 per QALY gained). One minor prose discrepancy was observed but not counted: in the Results exploratory treatment-preference subgroup sentence, the printed subgroup counts (`n=58` preferred injection, `n=52` preferred splint, `n=128` no preference) sum to 238 versus 234 randomised and differ from Table 1 baseline preference counts (58 preferred injection, 36 preferred splint, 125 no preference, 15 missing), where 52 corresponds to the number who did not receive their preferred allocation (`n=42` received preferred vs `n=52` did not).

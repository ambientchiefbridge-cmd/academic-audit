# Audit Report: Community-Level Interventions for Pre-eclampsia (CLIP) individual participant-level meta-analysis

- Work ID: `clin-pmc7445426`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31128-4`
- PMCID: `PMC7445426`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the individual participant-level meta-analysis of the three CLIP cluster-randomised controlled trials in India, Pakistan, and Mozambique (44 clusters; 69 330 enrolled women; 61 988 followed up), published in The Lancet (DOI 10.1016/s0140-6736(20)31128-4). Canonical sources are the PubMed Central JATS XML (`pmc_pmc7445426`) and ClinicalTrials.gov record NCT01911494 (`ctgov_nct01911494`), hashed in `source_snapshot.json`.

Note that Crossref metadata records a subsequent erratum (`10.1016/s0140-6736(20)31926-7`); the present audit evaluates the cached PMC JATS XML snapshot as archived. No figure image was read.

## Audited Claims & Verbatim Quotes

Five claims were verified against verbatim locators in `proof.json`:

1. Referral acceptance proportion (`cesec70`): "referral to a comprehensive emergency obstetric care facility (864 [81.6%] of 1255 pregnancies with recommended referral)" (also printed as "1255 (6%) were referred ... of whom 864 (82%)" in `abstract`).
2. In-facility magnesium sulfate adverse-event proportion (`cesec70`): "four [2.4%] of 168 in intervention group vs 1386 [3.5%] of 26 698 in the control group, in India only".
3. Table 1 primary composite outcome (`tbl1`): Intervention 7871 (24.4%) of 32 290 vs Control 6516 (21.9%) of 29 698.
4. Table 1 primary composite adjusted OR (`tbl1`): 1.17 (95% CI 0.90-1.51), p=0.24.
5. Trial registration (`cesec10` / `cesec20`): NCT01911494 (and PROSPERO CRD42018102564).

## Deterministic Forensic Verification

1. `chk-referral-acceptance-pct` (contingency): Dividing 864 by 1255 yields 68.8446% (68.8%), contradicting both 81.6% in Results and 82% in the Abstract. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-mgso4-haematoma-pct` (contingency): Dividing 1386 by 26 698 yields 5.1914% (5.2%), contradicting the printed 3.5%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t1-primary-composite` (contingency): 7871/32 290 equals 24.376% (24.4%) and 6516/29 698 equals 21.941% (21.9%), matching Table 1 exactly. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-primary-or` (table_ratio_and_subgroup): Geometric midpoint of 0.90 and 1.51 is 1.1658 (printed 1.17), and implied Wald p is 0.244 (printed 0.24). Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct01911494` (registry_diff): Submitted 2013-06-28 before the 2013-09 start date; primary maternal/perinatal composite outcome matches, and the 69 330 enrolled / 61 988 followed-up sample sizes versus 87 500 estimated in NCT01911494 are disclosed in the Results. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-referral-acceptance-pct`, 864/1255 equals 68.84%, which is 12.76 percentage points below 81.6%. Obtaining 81.6% from denominator 1255 requires 1024 pregnancies (not 864), whereas obtaining 81.6% from numerator 864 requires denominator 1059 (not 1255). For `chk-mgso4-haematoma-pct`, 1386/26 698 equals 5.19%, whereas 3.5% of 26 698 is 934 cases (or 1386/39 600 = 3.5%). Neither discrepancy is consistent with rounding or truncation.

## Falsification Checks & Alternative Explanations

In the preceding sentences of `cesec70`, oral methyldopa acceptance (`162 [89.5%] of 181` = 89.50%), intramuscular magnesium sulfate acceptance (`133 [67.2%] of 198` = 67.17%), and intervention-arm in-facility haematoma (`4 [2.4%] of 168` = 2.38%) all match exact fractions. One additional typographical note appears in Results paragraph 5 (`6062 [9.8%] of 61 998 pregnancies`, vs `61 988` in paragraph 2 and `32 290 + 29 698 = 61 988` in Table 1). In Table 1 secondary outcomes (`15 875 [53.4%]`, `25 397 [85.5%]`, `14 657 [49.3%]`), the percentages correspond to an unprinted delivery denominator near 29 704 rather than 32 290, so those secondary rows were not flagged.

## Limitations & Scope of Verdict

These confirmed errors in the cached PMC JATS XML affect two secondary process/safety percentages in prose and do not affect the primary composite outcome, adjusted odds ratios, or null overall trial conclusion. Whether the Crossref erratum (`10.1016/s0140-6736(20)31926-7`) corrected these prose numbers on the publisher site was not verified because this audit relies on the pinned PMC JATS snapshot.

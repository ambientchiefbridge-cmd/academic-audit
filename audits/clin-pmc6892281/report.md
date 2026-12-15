# Audit Report: Planned early delivery or expectant management for late preterm pre-eclampsia (PHOENIX): a randomised controlled trial

- Work ID: `clin-pmc6892281`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31963-4`
- PMCID: `PMC6892281`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the PHOENIX multicentre, non-masked randomised controlled trial published in The Lancet (DOI 10.1016/s0140-6736(19)31963-4), evaluated under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6892281`, PMCID PMC6892281), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical figures reported here come from the JATS XML unless labelled as derived. Between Sept 29, 2014, and Dec 10, 2018, 901 women across 46 maternity units in England and Wales were assigned to planned delivery (n=450) or expectant management (n=451). Two women withdrew consent for data use, leaving 448 women (471 infants) and 451 women (475 infants) in the intention-to-treat analysis. The trial was prospectively registered on ISRCTN (ISRCTN01879376), so no ClinicalTrials.gov NCT record applies. The JATS file contains five tables and two figures; no values were extracted from figures.

## Audited Claims & Verbatim Quotes

Four claims were verified against `pmc_pmc6892281`: (1) Table 2 maternal co-primary ITT counts ("Maternal co-primary outcome Intention-to-treat analysis 289/448 (65%) 338/451 (75%)"), (2) Table 2 adjusted maternal risk ratio ("RR 0·86 (0·79-0·94); p=0·0005"), (3) Table 2 adjusted perinatal risk ratio ("RR 1·26 (1·08-1·47); p=0·0034"), and (4) Table 1 continuous baseline characteristics across six maternal blood pressure, BMI, and age variables.

## Deterministic Forensic Verification

1. `chk-t2-maternal-primary` (contingency): The 2x2 table (`[[289, 159], [338, 113]]`) sums to 448 and 451 (total 899 women) and reproduces 64.51% (65%) and 74.94% (75%). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-rr-maternal` (table_ratio_and_subgroup): Under log-scale symmetry, the geometric midpoint of 0.79 and 0.94 is 0.862 (matching 0.86), and the implied Wald p is 0.00067, consistent with printed p=0.0005. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-rr-perinatal` (table_ratio_and_subgroup): The geometric midpoint of 1.08 and 1.47 is 1.260 (matching 1.26), and the implied Wald p is 0.0033, matching printed p=0.0034. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-carlisle` (baseline_carlisle): Across six continuous Table 1 variables (age, booking BMI, booking SBP/DBP, and pre-enrolment 48h SBP/DBP), correlation-adjusted Stouffer Z is -1.430 (p=0.153) and Fisher combined p is 0.848, showing no baseline uniformity anomaly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All relative risks in Tables 2, 3, and 4 pass log-scale symmetry checks. Table 2 also reports risk differences (`0.08` and `0.07` ITT; `0.12` and `0.11` per protocol) for the non-inferiority hypothesis; because risk differences are additive rather than multiplicative ratios, they are symmetric on the linear scale and were not tested on the log scale.

## Falsification Checks & Alternative Explanations

Several minor rounding and formatting nuances in secondary columns were checked and not counted as defects: (a) in Table 2 and Table 4, `159/475` (`33.47%` derived) is printed as `34%` (0.026 percentage points below the 33.5% midpoint); Figure 1 footnote `‡` notes one woman in the expectant management group had only delivery date available without further records, and `159/474 = 33.54%` rounds to `34%`; (b) similarly, in Table 4 (`Spontaneous vaginal`, `Assisted vaginal`, `Number admitted for at least 1 day`), percentages align with complete-case denominators of 469/471 and 468-469/475 rather than full column N; (c) in Table 3, `Other (with none of the above)` prints `0 (<1%)` as a template formatting artifact for zero.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the four deterministic checks on Tables 1 and 2 and supplemental screening of relative risks across Tables 2-4. It does not audit the unpublished supplementary appendix, Table 5 bootstrap health-economic costs, or individual participant records.

# Audit Report: Prophylactic antibiotics in the prevention of infection after operative vaginal delivery (ANODE): a multicentre randomised controlled trial

- Work ID: `clin-pmc6584562`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)30773-1`
- PMCID: `PMC6584562`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the ANODE multicentre, blinded, randomised controlled trial published in The Lancet (DOI 10.1016/s0140-6736(19)30773-1), evaluated under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6584562`, PMCID PMC6584562), whose SHA-256 hash is recorded in `source_snapshot.json`.

All counts, percentages, and estimates reported here come directly from the JATS XML unless labelled as derived. Between March 13, 2016, and June 13, 2018, 3427 women were randomly assigned across 27 UK obstetric units (1719 to intravenous amoxicillin and clavulanic acid, 1708 to placebo). Seven women withdrew, leaving an intention-to-treat (ITT) population of 3420 women (1715 active, 1705 placebo) and 3440 births including 20 twin pregnancies. The trial was registered with ISRCTN (ISRCTN11166984), which is a primary WHO/ICMJE registry outside ClinicalTrials.gov, so no NCT JSON anchor was created. The JATS file contains three tables and one trial profile figure; no values were extracted from images.

## Audited Claims & Verbatim Quotes

Four printed claims were selected for deterministic verification: (1) Table 1 baseline labour induction counts ("Labour induction 819 (48%) 852 (50%) Missing 0 0"), (2) Table 2 primary outcome counts and missingness ("Confirmed or suspected maternal infection 180 (11%) 306 (19%) 0·58 (0·49-0·69) † <0·0001 Missing 96 99"), (3) the Table 2 primary risk ratio (RR 0.58, 95% CI 0.49-0.69, p<0.0001), and (4) the Table 3 secondary wound breakdown risk ratio (RR 0.52, 99% CI 0.41-0.67, p<0.0001). All verbatim locators were verified directly against `pmc_pmc6584562`.

## Deterministic Forensic Verification

1. `chk-t1-labour-induction` (contingency): The 2x2 table of labour induction (`[[819, 896], [852, 853]]`) sums to the printed ITT arm sizes of 1715 and 1705 (total 3420). Derived percentages are 47.76% and 49.97%, matching printed 48% and 50% at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-primary-infection` (contingency): Subtracting the printed missing outcome counts (96 and 99) from 1715 and 1705 yields complete-case denominators of 1619 and 1606 (total 3225), which match the Results narrative ("180 [11%] of 1619" and "306 [19%] of 1606"). Derived percentages are 11.12% and 19.05%, matching 11% and 19%. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-rr-primary` (table_ratio_and_subgroup): Under log-scale symmetry, the geometric midpoint of 0.49 and 0.69 is 0.581 (bound-rounding interval overlaps printed 0.58), and the implied Wald p value is 4.42e-10, matching p<0.0001. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-rr-wound-breakdown` (table_ratio_and_subgroup): Using the 99% CI level specified for secondary outcomes in Methods, the geometric midpoint of 0.41 and 0.67 is 0.524 (consistent with 0.52 within bound-rounding tolerances), and the implied Wald p value is 6.91e-12, matching p<0.0001. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each verified check relies strictly on printed integers, missing-data rows, and regression bounds. For `chk-t2-primary-infection`, omitting the missing-count subtraction would yield 180/1715 = 10.50% (10% or 11% depending on tie-breaking) and 306/1705 = 17.95% (18%), confirming that the printed 19% relies specifically on the 1606 non-missing denominator. Across all 14 ratio rows in Tables 2 and 3, log-scale midpoints and p-value directions agree with Poisson regression with robust standard errors.

## Falsification Checks & Alternative Explanations

We checked Table 1 birth-mode sums (`7 + 1086 + 633 = 1726` and `3 + 1148 + 563 = 1714`, total 3440) against arm sizes (1715 and 1705). Table 1 footnote (`* Includes 20 sets of twins; 3440 births in total`) and the twin counts (`11` and `9`) reconcile both columns exactly (`1715 + 11 = 1726`, `1705 + 9 = 1714`). In Table 3, the dyspareunia row prints `280 (54%)` for placebo (`n=514`, `Missing=8`), where `280/514 = 54.47%` (54%) whereas `280/506 = 55.34%` (55%), reflecting use of the attempted-intercourse denominator before missing-item exclusion; this minor secondary-row rounding nuance is noted without flagging.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the four deterministic checks above and supplementary screening of Tables 1-3 ratios and margins. It does not audit the unpublished health-economic appendix, the separate correction notice (`PMC6589933`), or raw participant-level records held by the trial unit.

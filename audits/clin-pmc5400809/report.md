# Audit Report: Doxycycline versus prednisolone as an initial treatment strategy for bullous pemphigoid: a pragmatic, non-inferiority, randomised controlled trial

- Work ID: `clin-pmc5400809`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30560-3`
- PMCID: `PMC5400809`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the BLISTER pragmatic randomised controlled trial by Williams and colleagues published in The Lancet in April 2017 (`10.1016/s0140-6736(17)30560-3`, `PMC5400809`). The trial randomly assigned 278 patients with bullous pemphigoid across 54 UK and seven German dermatology clinics to initial oral doxycycline (200 mg/day) or initial oral prednisolone (0.5 mg/kg/day), with 253 participants (132 doxycycline, 121 prednisolone) included in the primary analysis after pre-specified exclusion of 19 immunofluorescence-negative patients and six others. The canonical source anchored in `source_snapshot.json` is the PMC JATS full-text XML (`pmc_pmc5400809`). The trial is registered at ISRCTN (`ISRCTN13704604`); no ClinicalTrials.gov NCT record is associated with this trial.

## Audited Claims & Verbatim Quotes

Four claims spanning baseline randomization balance, baseline contingency counts, primary 6-week effectiveness, and primary 52-week safety were anchored verbatim:

1. **Table 1 baseline continuous and categorical variables**: Reports "Age (years) 78·1 (9·5) 77·2 (10·0) 77·7 (9·7)", "Karnofsky score 69·0 (18·3) 70·5 (18·6) 69·7 (18·0)", sex counts (63 female / 69 male vs 57 female / 64 male), and severity counts ("Mild (3–9 blisters) 42 (32%) 38 (31%) 80 (32%) Moderate (10–30 blisters) 53 (40%) 46 (38%) 99 (39%) Severe (>30 blisters) 37 (28%) 37 (31%) 74 (29%)").
2. **Table 2 primary 6-week effectiveness outcome**: Reports mITT treatment success in "Prednisolone (n/N, %) 92/101 (91%)" and "Doxycycline (n/N, %) 83/112 (74%)", with unadjusted difference "17·0% (8·7 to 25·2)" and adjusted difference "18·6% (11·1 to 26·1)" (90% CI upper bound below the 37% non-inferiority margin).
3. **Table 3 primary 52-week safety outcome**: Reports severe, life-threatening, or fatal related adverse events in "Prednisolone (n/N, %) 41/113 (36%)" and "Doxycycline (n/N, %) 22/121 (18%)", with unadjusted difference "18·1% (6·9–29·3); p=0·002".

## Deterministic Forensic Verification

All four deterministic kernel checks returned clean verdicts:

1. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across Age (p=0.465), Karnofsky score (p=0.519), Sex (p=0.921), and Severity (p=0.897), Stouffer combined Z is -1.320 (independent p=0.187) and -0.835 (correlation-adjusted rho=0.5, p=0.404), consistent with proper random allocation. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-severity-counts` (`contingency`): Severity counts sum to 132 (doxycycline) and 121 (prednisolone), column sums equal 80, 99, and 74 (total 253), and all six percentages match at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-effectiveness` (`contingency`): Treatment success counts 92/101 (91.09% -> 91%) and 83/112 (74.11% -> 74%) and per-protocol counts 84/91 (92.31% -> 92%) and 58/78 (74.36% -> 74%) reproduce exactly. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-primary-safety` (`contingency`): On the 2x2 raw safety matrix [[41, 72], [22, 99]], row totals equal 113 and 121 (total 234), percentages 36.28% (36%) and 18.18% (18%) match, and recomputed p-values (uncorrected chi2 p=0.00181; two-sided Fisher exact p=0.00200) match the printed unadjusted p=0.002. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 1 categorical partitions (Sex: 63+69=132, 57+64=121; Age categories: 8+38+51+35=132, 14+33+45+29=121; Karnofsky categories: 3+32+21+45+31=132, 1+26+24+38+32=121; Work ability: 16+55+61=132, 11+51+59=121; Ethnicity: sum 132 and 121) were verified and sum exactly to the arm totals. In Table 2, the printed unadjusted risk differences (92/101 - 83/112 = 16.98% -> 17.0%; 84/91 - 58/78 = 17.95% -> 17.9%; 30/31 - 28/37 = 21.10% -> 21.1%; 41/42 - 36/46 = 19.36% -> 19.4%; 21/28 - 19/29 = 9.48% -> 9.5%) and in Table 3 (41/113 - 22/121 = 18.10% -> 18.1%) also reproduce cleanly from raw proportions.

## Falsification Checks & Alternative Explanations

In Table 1 Ethnicity, `Asian other` in the Doxycycline group reports `2 (1.5%)` whereas all other rows round to 0 decimals (`2/132 = 1.515%`, which rounds to 2% at 0 decimals or 1.5% at 1 decimal). This represents a single-cell precision choice rather than an arithmetic error. No missingness or margin anomalies were found across Tables 1, 2, or 3.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the Table 1 baseline balance and categorical sums, Table 2 primary effectiveness counts and unadjusted proportions, and Table 3 primary safety counts and unadjusted p-value. It does not re-execute the adjusted binomial identity-link regressions, multiple imputation models, or appendix survival and quality-of-life tables, nor does it audit the external ISRCTN record (`ISRCTN13704604`).

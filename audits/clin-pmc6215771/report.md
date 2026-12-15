# Audit Report: Awareness of fetal movements and care package to reduce fetal mortality (AFFIRM): a stepped wedge, cluster-randomised trial

- Work ID: `clin-pmc6215771`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31543-5`
- PMCID: `PMC6215771`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the AFFIRM stepped-wedge, cluster-randomised trial conducted across 33 UK and Ireland maternity hospitals evaluating a reduced fetal movement awareness and management care package, published in The Lancet (DOI 10.1016/s0140-6736(18)31543-5). Canonical sources are the JATS XML full text (`pmc_pmc6215771`) and ClinicalTrials.gov record NCT01777022 (`ctgov_nct01777022`), SHA-256 verified in `source_snapshot.json`.

A total of 409 175 pregnancies were recorded between Jan 1, 2014, and Dec 31, 2016: 157 692 in the control period, 23 623 in the 2-month washout period, and 227 860 in the intervention period. The primary outcome was incidence of stillbirth at 24 weeks' gestation or later, analysed by intention to treat using generalised linear mixed-model logistic regression adjusted for maternal age, number of babies, study time period, and cluster.

## Audited Claims & Verbatim Quotes

Audited items cover Table 1 singleton and multiple pregnancy counts across study periods (`1: 224 066 (98·3%)`, `>1: 3794 (1·7%)` in intervention), the primary stillbirth adjusted OR (`0·90 (0·75–1·07)`, `p=0·232`) and perinatal mortality adjusted OR (`0·98 (0·83–1·17)`, `p=0·861`) in Table 2, the caesarean section adjusted OR (`1·09 (1·06–1·12)`) in Table 3, the adjusted mean difference in estimated gestation (`−0·05 (−0·08 to −0·02)`, `p=0·0003`) in Table 4, and prospective registration with NCT01777022.

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-t1-births-by-period` (contingency). Singleton and multiple pregnancy counts across intervention (224 066 and 3794), control (155 117 and 2575), and washout (23 244 and 379) sum exactly to 227 860, 157 692, and 23 623, with column totals 402 427 and 6748 and grand total 409 175. All six percentages reproduce at one decimal. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-primary-stillbirth-24w` (table_ratio_and_subgroup). Primary stillbirth at >=24 weeks aOR 0.90 (95% CI 0.75 to 1.07, p = 0.232) has geometric midpoint 0.8958, inside rounding bounds of 0.90. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-perinatal-mortality` (table_ratio_and_subgroup). Perinatal mortality aOR 0.98 (95% CI 0.83 to 1.17, p = 0.861) has geometric midpoint 0.9854, inside rounding bounds of 0.98. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-caesarean-section` (table_ratio_and_subgroup). Caesarean section aOR 1.09 (95% CI 1.06 to 1.12) has geometric midpoint 1.0896, matching 1.09 at two decimals. Verdict: REPRODUCED_CLEAN.
5. `chk-t4-gestation-md` (regression_consistency). Adjusted mean difference in gestation of -0.05 weeks is centered in 95% CI [-0.08, -0.02] and consistent with p = 0.0003. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct01777022` (registry_diff). NCT01777022 was submitted on 2013-01-15 before the 2014-01-01 start date, registers Rates of stillbirth as primary outcome, and records ACTUAL enrollment 430 830 versus 409 175 analysed pregnancies (ratio 0.9497). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six checks operate solely on printed contingency margins, adjusted odds ratios with 95% confidence bounds, linear mixed-model mean differences, and registry metadata. Exhaustive screening of all nine Table 2 stillbirth/perinatal ORs, all twelve Table 3 secondary ORs, and all three Table 4 mean differences showed zero log-midpoint or interval-containment discrepancies.

## Falsification Checks & Alternative Explanations

In Table 1, variables with missing values (such as mode of delivery with 97 missing records across 409 175 pregnancies) have footnotes reporting exact missing counts, confirming that observed sums (`227 803 + 157 654 + 23 621 = 409 078`, `409 175 - 409 078 = 97`) reconcile exactly. The 5.0% difference between NCT01777022 ACTUAL enrollment (430 830) and analysed pregnancies (409 175) reflects four initially enrolled hospitals withdrawing before the study control period plus routine-data exclusions noted in the Results.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the six verified checks and does not re-estimate the cluster-adjusted generalised linear mixed models from individual patient maternity records or re-evaluate the on-treatment sensitivity analyses in the appendix. No discrepancies were identified.

# Audit Report: Sodium-glucose cotransporter 2 (SGLT2) inhibitor initiation and hepatocellular carcinoma prognosis.

- Work ID: `nutr-pmc9467321`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0274519`
- PMCID: `PMC9467321`
- Journal: PloS one

**Correction (2026-12-23):** this audit was first published as reproducing cleanly; four Table 1 discrepancies that had been described only in prose are now sealed as confirmed findings. The six reproduced checks are unchanged.

## Target Work & Canonical Source Anchors

The target is a 2022 retrospective cohort in PLoS One by Hendryx, Dong, Ndeke and Luo. It uses SEER-Medicare linked data to compare mortality among 3,185 patients aged 66 or older with hepatocellular carcinoma and pre-existing type 2 diabetes. Of these, 137 had SGLT2 inhibitor use recorded in the Part D file and 3,048 did not. The canonical source is the PMC JATS XML anchored in `source_snapshot.json`. The numbers used here come from Tables 1 to 3 as printed in that XML.

## Audited Claims & Verbatim Quotes

Three groups of numbers were audited: Table 1 counts and percentages, Table 1 chi-square p values, and hazard ratios with their intervals in Tables 2 and 3. The Methods state: "Chi-square tests were used to evaluate differences for categorical covariates". The Table 1 header gives the denominators: "Total (3185) No (3048) Yes (137)". The Table 1 footnote reads: "*—Numbers shown by—have been suppressed to protect confidentiality because of small cell counts."

The four rows with discrepancies are printed as follows (total, non-users, users):

- "Asian or Pacific Islander 518 (16.26) 488 (16.01) 59 (11.11) Hispanic/Latino 684 (21.48) 656 (21.52) 52 (9.79)"
- "No 1004 (32.72) 1004 (32.94) 38 (27.74)"
- "Regional 824 (25.87) 797 (25.98) 32 (23.36)"
- "Chronic kidney disease (yes, %) 1395 (43.80) 1323 (43.41) 72 (52.95) 0.03"

## Deterministic Forensic Verification

Four checks confirm a discrepancy.

1. Race and ethnicity (`chk-t1-race-user-cells`). For Asian or Pacific Islander patients, 488 non-users and 59 users sum to 547, against a printed total of 518. For Hispanic/Latino patients, 656 and 52 sum to 708, against 684. The printed percentages, 11.11 and 9.79, also differ from 59/137 (43.07) and 52/137 (37.96).
2. Marital status "No" (`chk-t1-marital-no-total`). 1004 non-users and 38 users sum to 1042, against a printed total of 1004. The printed 32.72 percent equals 1042/3185, while 1004/3185 is 31.52.
3. Regional stage (`chk-t1-regional-stage-nonusers`). 797 non-users and 32 users sum to 829, against a printed total of 824. The printed 25.98 percent equals 792/3048, while 797/3048 is 26.15.
4. Chronic kidney disease among users (`chk-t1-ckd-user-percentage`). 72 of 137 is 52.55 percent, against the printed 52.95.

Six checks reproduce. The surgery, sex and chronic kidney disease p values (0.0007, 0.93 and 0.03) follow from the printed counts with an uncorrected chi-square test. The Table 2 hazard ratios 0.68 (0.54 to 0.86) and 0.60 (0.41 to 0.88), and the Table 3 hazard ratio 0.52 (0.37 to 0.75), agree with the log-scale midpoints of their intervals within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed Table 1 cells compared with the values implied by their own rows](diagrams/mechanism.svg)

Each discrepancy can be compared with the value implied by the other cells in the same row. Total minus non-users gives 30 Asian or Pacific Islander users and 28 Hispanic/Latino users. With the 69 Non-Hispanic White users, that makes 127 and leaves 10 users for the two suppressed rows. The printed cells instead sum to 180 (69 + 59 + 52), which exceeds the 137 users in the study. A total of 1042 for marital status "No" makes the three marital rows sum to 3,185. A Regional count of 792 satisfies the row total and the printed percentage.

These implied values are derived by the audit. They are the simplest reconciliation of the printed cells, and only the authors can confirm them.

## Falsification Checks & Alternative Explanations

The footnote says that small cells are suppressed and shown as dashes. It does not cover the cells tested here, which are printed. Missing data would lower a row sum and cannot make non-users plus users exceed the total. A different percentage denominator was considered for the race rows. The printed 11.11 and 9.79 would match 59 and 52 out of 531, but the paper gives no group of 531, and that denominator would not repair the row sums. For kidney disease, no integer count out of 137 gives 52.95 percent.

Two other items were examined and carry no verdict. The diabetes duration p value (0.19) is compatible with the rounded means. The cause-specific hazard ratio 0.58 (0.42 to 0.89) sits off the interval midpoint of 0.611, but by less than the verifier's threshold.

## Limitations & Scope of Verdict

The findings concern descriptive cells in Table 1. They do not alter the printed hazard ratios, which are the paper's main result, and the hazard ratios checked here are internally consistent. The audit had no access to patient-level SEER-Medicare data, so it cannot refit the adjusted Cox models or determine whether any Table 1 slip also exists in the analysis file. The figures were not digitized, so the subgroup range of 14 to 60 percent was not checked. No supplement was available.

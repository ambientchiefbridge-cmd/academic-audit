# Audit Report: Nivolumab plus radiotherapy with or without temozolomide in newly diagnosed glioblastoma (CheckMate 143 phase 1 cohorts 1c and 1d)

- Work ID: `clin-pmc8989388`
- Track: `clinical-trials`
- DOI: `10.1093/noajnl/vdac025`
- PMCID: `PMC8989388`
- Journal: Neuro-oncology advances

## Target Work & Canonical Source Anchors

The audited paper is the JATS XML record `pmc_pmc8989388` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8989388&retmode=xml`, SHA-256 `a75376ad4ac9472fa86d9d6c2281d7b5114c77e56842d8c8fb7866ebf1c75187`). The paper reports the safety lead-in (Part A) and expansion (Part B) phases of exploratory phase 1 cohorts 1c (nivolumab with radiotherapy and temozolomide) and 1d (nivolumab with radiotherapy) of CheckMate 143, with a data cutoff of August 8, 2019. Three ClinicalTrials.gov records were cached for the audit: `ctgov_nct02017717` (the umbrella CheckMate 143 record cited by the paper), `ctgov_nct02617589` and `ctgov_nct02667587`. Only `ctgov_nct02017717` was used in a check. The paper contains three tables and three figures. Table 1 gives baseline characteristics and Table 2 gives treatment-related adverse events (TRAEs) of at least 10 percent in any cohort. Table 3 gives immune-mediated adverse events.

## Audited Claims & Verbatim Quotes

The abstract states that grade 3/4 treatment-related adverse events occurred in 51.6 percent (NIVO+RT+TMZ) and 30.0 percent (NIVO+RT) of patients in Part A, and in 46.4 percent (NIVO+RT+TMZ) and 28.6 percent (NIVO+RT) in Part B. The verbatim source is: "grade 3/4 treatment-related adverse events occurred in 51.6% (NIVO+RT+TMZ) and 30.0% (NIVO+RT) of patients in part A and 46.4% (NIVO+RT+TMZ) and 28.6%". The Part B TRAE discontinuation sentence reads: "In part B, 5 of 28 NIVO+RT+TMZ-treated patients (17.9%) and 4 of 28 NIVO+RT-treated patients (14.3%) discontinued treatment due to TRAEs". The Methods state that the primary endpoint was "safety and tolerability" and that the analysis was "summarized using descriptive statistics". The Table 2 row for any-grade and grade 3/4 TRAEs begins with "Any TRAE a , b 14 (93.3) 7 (46.7) 15 (93.8) 9 (56.3)" and continues across the six arm columns. The Table 1 sex row reads "Sex Male 9 (60.0) 11 (68.8) 20 (64.5) 22 (73.3) 19 (67.9) 21 (75.0)".

The enrollment sentence in the abstract and Methods reads: "In total, 136 patients were enrolled. In part A (safety lead-in), 31 patients ( n = 15, methylated/unknown MGMT promoter; n = 16, unmethylated MGMT promoter) received nivolumab and RT+TMZ". It continues: "patients with unmethylated MGMT promoter were randomized to NIVO+RT+TMZ ( n = 29) or NIVO+RT ( n = 30)".

## Deterministic Forensic Verification

Four checks were run, all of type `contingency` or `registry_diff`, and each reproduced with no anomaly.

1. `chk_tab2_partA_grade34_contingency` (contingency). The table is 16 of 31 versus 9 of 30 grade 3/4 events, with row totals 31 and 30 and stated subject N of 61. The recomputed percentages are 51.6 and 30.0, matching the printed values. The uncorrected chi-square P is 0.0862 and the two-sided Fisher exact P is 0.1196. No P value is printed for this comparison.
2. `chk_tab2_partB_grade34_contingency` (contingency). The table is 13 of 28 versus 8 of 28 grade 3/4 events, with row totals 28 and 28 and stated subject N of 56. The recomputed percentages are 46.4 and 28.6, matching the printed values. The uncorrected chi-square P is 0.1675 and the Fisher exact P is 0.2695. No P value is printed.
3. `chk_tab1_partA_sex_contingency` (contingency). The table is 20 male and 11 female in the combined NIVO+RT+TMZ Part A group (n = 31), and 22 male and 8 female in the NIVO+RT Part A group (n = 30). The recomputed male percentages are 64.5 and 73.3, matching Table 1. The uncorrected chi-square P is 0.4572 and the Fisher exact P is 0.5824.
4. `chk_registry_nct02017717` (registry_diff). The published primary endpoint wording, "Safety/tolerability reported as percentage of participants with treatment-related adverse events by worst grade", was compared with the registry primary measures. The token overlap is 0.4545, and no primary outcome switch or timeframe divergence was flagged. The registration was submitted on 2013-12-17, which is 52 days before the study start date of 2014-02-07, so no retrospective registration flag was raised.

The values in the list above are printed in the paper, derived by the verifier from printed counts, or read from the registry record. The registered enrollment of 529 is printed in `ctgov_nct02017717`. It was not used in the enrollment comparison because it counts the full multicohort study rather than cohorts 1c and 1d, so no enrollment divergence is tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed denominators next to the printed counts. The Part A denominators of 31 and 30 and the Part B table denominators of 28 and 28 reproduce every printed grade 3/4 and sex percentage in Tables 1 and 2 and in the abstract.

The Part B enrollment sentence gives denominators of 29 and 30, which differ from the table denominators. Using the same counts with 29 and 30 would give 13/29 = 44.8 percent and 8/30 = 26.7 percent, compared with the printed 46.4 and 28.6 percent. Among denominators from 13 to 59, only 28 reproduces 46.4 percent for a count of 13. The Part B discontinuation sentence in the Results uses 28 patients per arm, and the Results mortality sentence gives 56 patients in Part B, which is 28 plus 28.

The paper's enrollment total is 136. The sum of the arm sizes stated in the enrollment sentence is 31 + 30 + 29 + 30 = 120. The sum of the table-based denominators is 31 + 30 + 28 + 28 = 117. These totals are not reconciled in the paper. The rounding interval for each printed one-decimal percentage is half of 0.1 on either side. For example, 16/31 is 51.61 percent, inside the printed interval [51.55, 51.65), and 13/28 is 46.43 percent, inside [46.35, 46.45). Every printed percentage checked lies inside its rounding interval for the table denominator.

Overall survival medians are printed with slightly different lower confidence limits in the abstract (10.01 months) and the Results (10.02 months) for Part B NIVO+RT+TMZ. These values are printed, not derived, and the difference is recorded without further analysis.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Part B mismatch is that the table columns describe a subset of randomized patients, such as those with evaluable safety data, while the enrollment sentence describes randomized patients. The Results discontinuation and mortality sentences use 28 per arm, which is consistent with the table denominators and does not identify which population the text sentence describes. The paper does not state this explicitly, so the explanation is not confirmed.

A second alternative is that the grade 3/4 percentages were computed from a different denominator than the counts shown. Under that reading, the printed percentages would not follow from the printed counts. The check shows that the printed counts and percentages agree with each other for the 28 denominator and do not agree for 29 or 30.

Every check in this report passed its methods falsification field. The methods quote for the contingency checks states that safety was "summarized using descriptive statistics", which means that no inferential model was specified for the TRAE comparison. The registry check's methods quote states that "The primary endpoint was safety and tolerability". The paper's primary endpoint wording is interpreted as the adverse-event measures listed in the registry, and this is a paraphrase rather than a verbatim registry match.

## Limitations & Scope of Verdict

The audit covers the Part A and Part B grade 3/4 TRAE percentages, the male sex proportions in Tables 1 and 2, and the primary endpoint wording compared against registry record NCT02017717. The verdict is REPRODUCED_CLEAN because the four checks passed with no arithmetic or registry anomaly. It does not assert that the Part B population definition is wrong. The 29/30 versus 28/28 difference is reported as a discrepancy and is not counted as a finding. The audit did not recompute overall survival or progression-free survival estimates, since those depend on individual-level records that were not available. Figure-based survival estimates were not read off the image. Table 3 immune-mediated adverse events were not checked. The registry comparison uses the primary outcome wording as a paraphrase, so its verdict is limited to the outcome wording supplied in the check and does not establish that registry measures match the paper's text word for word. The enrollment comparison was not tested because the registry count covers the full multicohort study.

# Audit Report: Tucatinib plus trastuzumab for chemotherapy-refractory, HER2 + , RAS wild-type metastatic colorectal cancer (MOUNTAINEER): final analysis.

- Work ID: `clin-pmc12852713`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-025-67824-z`
- PMCID: `PMC12852713`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

This bundle audits the final analysis of the phase 2 MOUNTAINEER trial of tucatinib plus trastuzumab in HER2-positive, RAS wild-type metastatic colorectal cancer. The three anchored sources are the PMC JATS full text (`pmc_pmc12852713`), the ClinicalTrials.gov record for NCT03043313 (`ctgov_nct03043313`), and the ClinicalTrials.gov record for the follow-on phase 3 trial NCT05253651 (`ctgov_nct05253651`). The NCT05253651 record was anchored for context only; no check in this bundle depends on it.

The printed enrollment is 117 patients screened and enrolled between August 8, 2017 and September 22, 2021, with 116 receiving at least one dose. The efficacy population for Cohorts A and B is 84 patients. The ClinicalTrials.gov record lists an actual enrollment of 117 and a registered start date of 2017-06-23.

## Audited Claims & Verbatim Quotes

The audited claims are the printed safety percentages in Table 1 (Cohorts A + B, n = 86), the printed response counts and confirmed objective response rates (cORR) in Table 2 by central HER2 testing method, and the registered primary endpoint compared with the printed enrollment.

Verbatim anchors used by the checks:

- Table 2 header: "Positive (IHC3+ or IHC2+/FISH+)", with the testing-method column groups IHC/FISH, tissue-based NGS, and blood-based NGS.
- Enrollment sentence: "of whom 117 were enrolled".
- Methods sentence: "Two-sided 95% CIs were calculated using the Clopper-Pearson exact method".
- Endpoint sentence: "The primary endpoint of this study was cORR".

The text states 70 tumor tissue specimens for IHC/FISH, 50 of which also had tissue-based NGS results, and 75 blood specimens for ctDNA NGS. These counts match the Table 2 column totals (60 + 10 = 70; 44 + 6 = 50; 59 + 16 = 75).

## Deterministic Forensic Verification

Four checks were run.

1. `chk-t2-ihc-fish-response` (contingency, Table 2 IHC/FISH columns, column totals 60 and 10). Nine printed percentages reproduce at one decimal, including 25 of 60 (41.7%) and 1 of 10 (10.0%).
2. `chk-t2-tissue-ngs-response` (contingency, Table 2 tissue-based NGS columns, totals 44 and 6, NA row omitted because both of its cells are zero). Eight printed percentages reproduce, including 22 of 44 (50.0%).
3. `chk-t2-blood-ngs-response` (contingency, Table 2 blood-based NGS columns, totals 59 and 16). Seven printed percentages reproduce, including 25 of 59 (42.4%) and 4 of 16 (25.0%).
4. `chk-registry-nct03043313` (registry comparison, primary outcome and enrollment). The registered primary outcome matches the printed endpoint, and the registry actual enrollment of 117 matches the printed count of 117 enrolled.

Printed values: all Table 1 and Table 2 counts and percentages, the cORR figures, the 117 and 116 enrollment figures, the 84 efficacy population, and the 70, 50, and 75 specimen counts.

Derived values: the Table 1 percentages were recomputed from the printed counts over n = 86, and every printed Table 1 percentage matched at one decimal. The grade-level counts for each common adverse event sum to the printed total for that event. The 82 patients with any TEAE equal the sum of the grade 1 to grade 4 counts (12 + 35 + 29 + 6). The low-grade share stated in the text, 54.7%, equals 47 of 86 (grade 1 plus grade 2).

Derived values, Clopper-Pearson 95% intervals: I computed exact binomial intervals for each printed response rate in Table 2 and for the rates quoted in the text. Every printed interval reproduced to one decimal, including 25 of 60 (29.1 to 55.1), 22 of 44 (34.6 to 65.4), 25 of 59 (29.6 to 55.9), 33 of 84 (28.8 to 50.5), and 27 of 65 (29.4 to 54.4). The text's subgroup intervals for ERBB2 copy number and ERBB2:CEN17 ratio also reproduced. No figure image was read for any value in this report.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is direct: each printed percentage is a printed count divided by a printed column total, rounded to one decimal. Changing one count by one moves its percentage by the following amounts in the Table 2 columns: about 1.7 points in the 60-patient IHC/FISH positive column, 10.0 points in the 10-patient IHC/FISH negative column, 6.3 points in the 16-patient blood-based not-detected column, and 16.7 points in the 6-patient tissue-based not-detected column. Each single-cell change in these columns would therefore be visible at one decimal.

Rounding bounds: for a printed value at one decimal, the admissible interval is the printed value plus or minus 0.05. The three cells whose percentages sit exactly on a rounding midpoint (1 of 16 at 6.25, 3 of 16 at 18.75, and 7 of 16 at 43.75) were excluded from the blood-based check because their printed values (6.3, 18.8, 43.8) depend on a round-half-up convention. The printed values are consistent with round-half-up, and the omission does not change any verdict.

Sensitivity of the registry check: the paper's cORR analysis uses 84 patients, while 117 is the enrolled count. The check compares the registry actual enrollment with the printed enrolled count, which is the figure the paper prints. The comparison does not depend on the 84-patient denominator.

## Falsification Checks & Alternative Explanations

The contingency checks used the printed column headers as the denominators (60, 10, 44, 6, 59, 16). No alternative denominator was tested against the printed percentages.

Three discrepancies were seen but not counted:

- The text describes 45 patients with evaluable tissue-based NGS results in the subset with at least one positive central HER2 assay, with 22 responders (48.9%). Table 2 reports 44 tissue-based NGS detected patients with 22 responders (50.0%). The two figures can both be correct if the text subset includes one patient who was IHC/FISH positive but tissue NGS not detected, since the not-detected column has no responders. This explanation cannot be confirmed from the paper, so the difference was not counted.
- The agreement percentages between testing methods (93.8%, 83.9%, and 81.0%) and their 95% intervals reproduce, within denominators from 20 to 80, only at pair counts of 45 of 48, 52 of 62, and 34 of 42 respectively. Those pair counts would appear in Supplementary Table 4, which was not available to this bundle, so they are derived and unconfirmed.
- The precheck lead on NCT03043313 notes a last post-completion update 974 days after primary completion. A late update is a registry timing fact, not an endpoint or enrollment difference, and was not counted.

Other items were not recomputable: the median duration of response and progression-free survival values, the Cohort C crossover cORR of 28.6% (the crossover denominator is not printed), and the Supplementary Table 3 safety figures. These were left out of the checks.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 counts, the printed percentages and response rates, the registry enrollment and primary outcome, and the derived Clopper-Pearson intervals. It does not cover the time-to-event estimates, the supplementary tables, or the biomarker analyses, none of which contain a counted or recomputable test statistic in the main text. No p-value or test statistic was found in the main text on the search performed, so no nhst check was run.

The verdict is REPRODUCED_CLEAN for the four checks listed. It is not a statement about the trial's clinical conclusions, which fall outside the scope of arithmetic reproduction. Supplementary Tables 1 through 7 were not available to this bundle, and the derived pair counts for testing-method agreement could not be confirmed against them. The registry check uses the enrolled count as the paper's stated population, which is a narrower comparison than the 84-patient efficacy population.

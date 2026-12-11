# Audit Report: Clinical outcomes among unresectable, locally advanced, and metastatic cutaneous squamous cell carcinoma patients treated with systemic therapy

- Work ID: `appl-pmc7571823`
- Track: `applied-econ`
- Journal: Cancer Medicine (2020)
- PMCID: `PMC7571823`

## Target Work & Canonical Source Anchors

The audited article is a retrospective observational study of 82 adults with advanced cutaneous squamous cell carcinoma (17 locally advanced, 65 metastatic) who started first-line systemic therapy in The US Oncology Network between 2008 and 2015. The canonical source is the PubMed Central JATS XML for PMC7571823, retrieved as recorded in the source snapshot. All quantities below are read from that XML: four tables (Table 1 demographics, Table 2 first-line regimens, Table 3 Kaplan-Meier overall survival, Table 4 prior-study efficacy) and the Results text. The one figure is a Kaplan-Meier curve and was not read for numbers.

## Audited Claims & Verbatim Quotes

The audit covered three printed claims. First, the Table 1 age block (22, 19 and 41 patients overall, split 15/17/33 metastatic and 7/2/8 locally advanced). Second, the Table 2 first-line regimen counts (seven rows, column totals 65 and 17). Third, the Results sentence on second-line therapy, quoted here verbatim from the Results section:

> "Only 29% (20 out of 82 patients overall) received second-line (2L) therapy: 31% in the mCSCC cohort and 24% in the laCSCC cohort."

The Table 1 footnote, used as the missing-data footnote for the falsification record, reads: "Abbreviations: ECOG, Eastern Cooperative Oncology Group; laCSCC, locally advanced CSCC; mCSCC, metastatic CSCC." The Table 1 rows labelled "Not documented" (race, 8 overall) and "Not reported" (ECOG, 2 overall) are counted inside the printed totals and do not change the denominator of 82.

## Deterministic Forensic Verification

Two checks were run with the `contingency` kernel, on Table 2 and on the Table 1 age block. Both reconcile exactly: the printed overall row totals equal the sums of the metastatic and locally advanced columns, and the column totals sum to 65 and 17 (grand total 82). The kernel reported REPRODUCED_CLEAN for both. The uncorrected chi-square statistics computed on these tables are 15.5871 (Table 2, p = 0.01615) and 2.8867 (Table 1 age, p = 0.2361). These p-values are derived by the audit; the paper prints no p-values for these tables.

The second-line sentence was also recomputed, outside the counted checks. The derived value 20/82 = 24.39% does not round to the printed 29%, so the printed count and the printed percentage cannot both be correct under standard rounding. Values in this section are printed unless labelled derived. The 24.39% figure is derived from the printed count and denominator. The reasons this sentence is reported as a discrepancy and not as a finding are set out below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three checks and the single point of disagreement. The rounding bounds for the printed 29% are derived: an exact percentage in [28.5, 29.5) corresponds to a count in [23.37, 24.19) out of 82, and the only integer in that range is 24 (24/82 = 29.27%). The printed count of 20 lies outside this range.

The printed subgroup percentages agree with the value 24 rather than 20. Derived from the printed percentages, 31% of 65 requires a count in [19.8, 20.5), which gives 20 only. Likewise 24% of 17 requires a count in [4.0, 4.2), which gives 4 only. Their sum is 24, which matches the 29% figure. The count of 20 printed in the sentence is the value that is inconsistent with the rest of the printed numbers. The audit cannot determine from the publication whether the count or the percentage was intended. The counterfactual is therefore stated only as a statement about printed values: a count of 24 would reproduce 29% and the subgroup split, while the printed count of 20 reproduces neither the printed percentage nor the subgroup arithmetic.

Two other numbers were recomputed and matched their printed roundings: 52 deaths of 82 gives 63.4% (printed 63.4), and 15 responders of 82 gives 18.3% (printed 18.3). These are arithmetic checks by the audit and were not run as separate kernel checks.

## Falsification Checks & Alternative Explanations

The second-line discrepancy was reviewed as a candidate finding and was not counted. The table footnotes were checked for Tables 1 to 3. None of them states a missing-data adjustment that would change the 2L denominator, and the Table 1 "Not documented" rows are already included in the printed totals of 82. However, the printed subgroup percentages (31% of 65 and 24% of 17) both reproduce from integer counts (20 and 4) whose sum, 24, reproduces the printed 29% of 82. The printed count of 20 also equals the metastatic subgroup count. The internal evidence therefore points to a transcription slip in a single number, which is a benign explanation under the audit rules, so the sentence is not scored as a defect.

Alternative explanations considered: (a) the 2L denominator might be a subset of the 82 patients, such as patients eligible for second-line therapy. The text states "20 out of 82 patients overall", so the denominator is printed as 82 and this explanation does not reconcile the printed 29%. (b) The count and percentage could both be correct with a different, unprinted denominator. A denominator d would need 20/d to round to 29%, giving d in roughly 66 to 70, but no such denominator is printed. (c) A transcription error in the count. This is the explanation the printed numbers are most consistent with, because the subgroup percentages support 24. The audit does not assert which of these occurred.

Table 4 contains prior-study response rates whose printed percentages cannot be produced from the printed sample sizes as integer counts. Examples are 16% with n = 40 (the nearest integer counts give 15.0% or 17.5%) and 26% with n = 32 (25.0% or 28.1%). These rows describe other studies and may use evaluable subsets as denominators, so they are not counted as findings.

## Limitations & Scope of Verdict

The audit covers the printed tables and the Results text of the article. It does not cover the Kaplan-Meier curve in Figure 1, the underlying patient-level data, or the original prior-study publications in Table 4. Overall survival and duration-of-therapy statistics cannot be recomputed from printed summaries, so they were not verified. Table 3 prints identical 24-month and 36-month survival values for the locally advanced cohort (32.6%, 95% CI 11.1 to 56.4); this is plausible if no events occurred in that interval and was not counted.

The verdict is REPRODUCED_CLEAN and rests on the two counted contingency checks of Table 1 and Table 2. The second-line count-versus-percentage sentence and the Table 4 prior-study percentages are recorded as discrepancies and are not counted. The audit does not establish which second-line value the authors intended, and it does not assess the clinical conclusions of the study.
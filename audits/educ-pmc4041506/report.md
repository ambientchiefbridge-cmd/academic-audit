# Audit Report: Paper PMC4041506 (educ-pmc4041506)

- Work ID: `educ-pmc4041506`
- PMCID: `PMC4041506`
- Track: educ

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc4041506` (`jats_xml`), listed in the source snapshot. The paper describes a part-time specialized STEM school hosted on a university campus, with a sequential four-year research curriculum and an admission process that selects twenty-six students per grade from eighth-grade applicants. The audit uses the printed tables only. Table 2 reports applications, admissions, graduation or enrollment, and demographic counts for the graduating classes of 2011 through 2017. Table 3 reports the sex and ethnicity counts for the SSMV group (92 students) and the comparison group (417 students). The figures and the supplementary material were not used as inputs.

## Audited Claims & Verbatim Quotes

Table 2 totals row, as extracted by `desk.py quote`: "Totals 917 191/161 88:103 95 27 17 52 28". The footnote to Table 2 reads: "Student selection was based on achievement test scores, class grades, essays, teacher recommendations, and in-person interviews."

Table 3 gender and ethnicity rows, as extracted: "Gender Male 38 (41.3) 253 (60.7) Female 54 (58.7) 164 (39.3) Ethnicity White 45 (48.9) 304 (72.9) Black 12 (13.0) 47 (11.3)". The footnote to Table 3 reads: "The comparison group was selected based on seventh-grade math and science scores on the TCAP."

The audited claims are the printed admitted totals, the printed sex and race column totals, the printed group totals of 92 and 417, and the printed percentages in Table 3.

## Deterministic Forensic Verification

Four `REPRODUCED_CLEAN` checks were sealed, all with the `contingency` check type.

- chk-1: the Table 2 race counts (White, Black, Hispanic, Asian) for each of the seven graduating classes, as a seven-row by four-column table. The derived row sums are 26, 27, 27, 30, 28, 27, and 26, which equal the printed admitted counts for each class. The derived column sums are 95, 27, 17, and 52, which equal the printed totals row.
- chk-2: the Table 2 male and female counts for each class. The derived row sums equal the same printed admitted counts. The derived column sums are 88 and 103, which equal the printed totals row.
- chk-3: the Table 3 gender counts for the SSMV group (38 male, 54 female) and the comparison group (253 male, 164 female). The derived column totals are 92 and 417. The four printed percentages reproduce at one decimal.
- chk-4: the Table 3 ethnicity counts for both groups. The derived column totals are 92 (45 + 12 + 10 + 25 + 0) and 417 (304 + 47 + 11 + 53 + 2). The nine printed percentages reproduce at one decimal.

Values labelled printed are read from the table text. Values labelled derived were computed from those printed counts. The derived application total is 917, the derived admitted total is 191, and the derived graduated or enrolled total is 161, each matching the printed totals row. The derived retention ratio is 161 divided by 191, which is 84.29 percent. The printed retention figure in the footnote is 84 percent, which agrees at zero decimals.

Derived percentages for Table 3, with the absolute difference from the printed value: SSMV male 41.3043 (0.0043), SSMV female 58.6957 (0.0043), comparison male 60.6715 (0.0285), comparison female 39.3285 (0.0285), White SSMV 48.9130 (0.0130), White comparison 72.9017 (0.0017), Black SSMV 13.0435 (0.0435), Black comparison 11.2710 (0.0290), Hispanic SSMV 10.8696 (0.0304), Hispanic comparison 2.6379 (0.0379), Asian SSMV 27.1739 (0.0261), Asian comparison 12.7098 (0.0098), Other comparison 0.4796 (0.0204). The rounding bound for a one-decimal percentage is plus or minus 0.05. Every difference is inside that bound.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A one-student change in any race or sex cell of Table 2 would break the printed admitted count for that class, so the row reconciliation is sensitive to single-cell edits. For the percentages, a printed value is flagged only when the derived and printed values differ by more than 2 x 0.05 = 0.10 percentage points. No printed percentage in Table 3 meets that threshold, and the largest difference is 0.0435. No counterfactual count is needed, because each checked total reproduces as printed.

## Falsification Checks & Alternative Explanations

Each sealed check cites a footnote as its `methods_quote`. For chk-1 and chk-2 the quote is the Table 2 footnote on selection criteria. For chk-3 and chk-4 it is the Table 3 footnote on comparison-group selection.

Alternative readings were considered. The Table 2 rows for the 2011 and 2013 classes contain one more numeric token than the nine column headings. The extra token is unlabelled. The checks use only the four race columns and the sex columns, and the first nine values in those rows reconcile to the printed totals. The unlabelled token does not enter any check. The race values in the table sum to the admitted counts for every class, so the tenth token does not change the reconciliation.

The printed Table 2 totals row has no entry for the high-school count column. No check depends on that column.

## Limitations & Scope of Verdict

The verdict covers only the count reconciliations in Tables 2 and 3, and the printed percentages in Table 3. Table 7 reports score means with standard errors, sample sizes, and p values. Those p values were not sealed as checks. The table does not state the model or degrees of freedom for the reported p values beyond naming SPSS GLM UNIANOVA, so the p values cannot be recomputed deterministically from the printed information. No mismatch in Table 7 was counted. Table 4 and Table 6 report survey means and standard deviations on Likert items. Their respondent counts were not mapped to the class sizes in Table 2, so they were not used as checks. The footnote claim that scores did not differ between the groups in Table 3 was not tested. The verdict does not evaluate the study design, the quasi-experimental comparison, the survey instruments, or the conclusions about program outcomes.

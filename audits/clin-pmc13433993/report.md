# Audit Report: Whole blood epigenomic and transcriptomic characterization identifies vulnerable molecular subtypes of chronic coronary disease

- Work ID: `clin-pmc13433993`
- Track: `clinical`
- DOI: `10.1038/s41467-026-73815-5`
- PMCID: `PMC13433993`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

The target paper analyses whole-blood RNA-seq and DNA methylation profiles from participants in the ISCHEMIA and ISCHEMIA-CKD trial biorepository (1,064 enrolled, printed). The analysed cohort is 779 participants with RNA-seq or methylation data (printed), of whom 646 have RNA-seq, 732 have methylation data, and 599 have both (printed). The paper reports molecular subtypes, their enrichment, and their association with cardiovascular events and incident myocardial infarction in external cohorts. The clinical trial registration is NCT01471522 (printed).

The canonical source anchor is the PMC JATS XML, `pmc_pmc13433993`, retrieved from the NCBI eutils efetch endpoint with SHA-256 `a8e7f6ea350eabf4314e4f9ab89e018663db473caa42987fdea4b3aa49808849`, as recorded in `source_snapshot.json`. A second anchor, `ctgov_nct01471522`, is the ClinicalTrials.gov record for NCT01471522; it was cached but not compared with the paper's text in this audit. The XML contains one main table (Table 1, `table-wrap id="Tab1"`) and seven figures. Precheck recorded two funding groups, two GitHub repositories, and nine supplement references.

The figure images were not read for any value in this report. Every number below is printed (taken from Table 1 or the text), derived (computed in this audit from printed counts, percentages, or hazard ratios with confidence intervals), or read from a figure image (none). Derived values are labelled as derived.

Derived arithmetic that reproduces the printed cohort sizes: the RNA and methylation sets overlap in 599 participants, so the union is 646 + 732 − 599 = 779 (derived), matching the printed 779. The degree-of-ischemia categories sum to 779 in the all-participant column (302 + 354 + 72 + 51, derived). The five vessel-related rows sum to 779 (251 + 64 + 174 + 290, derived), where 64 and 174 are the printed nonobstructive and non-evaluable counts that the Results combine into the printed 238 row.

## Audited Claims & Verbatim Quotes

Four claims were audited. Each quote was extracted with the desk quote tool from the cached JATS XML.

1. Table 1, degree of ischemia, Mild / None row. Printed: "Mild / None, N (%) 72 (9.3) 65 (10.0) 62 (8.5) 55 (9.1)". This claim is the subject of chk-1.
2. Table 1, number of diseased vessels, 0 v or Not Evaluable row. Printed: "0 v or Not Evaluable, N (%) 238 (30.5) 212 (32.8) 226 (30.8) 200 (33.4)". This claim is the subject of chk-2.
3. Results, vessel distribution among evaluable participants. Printed: "Of the 290 participants with a CCTA performed and evaluable for number of diseased vessels, 139 (48%) had 1-vessel coronary artery disease". This claim is the subject of chk-3.
4. Results, unadjusted hazard ratio for MS3 and incident myocardial infarction. Printed: "MS3 demonstrated significantly higher risk compared to MS1 and MS2 subtypes (HR = 4.71 [0.98-22.66], p = 0.05". This claim is the subject of chk-4.

A wording discrepancy was recorded but is not a numerical check. The same sentence calls the unadjusted result "significantly higher risk", while its 95 percent interval (0.98 to 22.66) includes 1.0 and the printed p is 0.05. The adjusted hazard ratio for the same comparison is printed as "nominally significant (HR = 4.48 [0.90-22.23], p = 0.07)". The discrepancy is recorded as printed and is not counted.

## Deterministic Forensic Verification

Four checks were run with the kernel check types contingency and table_ratio_and_subgroup.

chk-1 (contingency, claimed CONTINGENCY_MARGIN_IMPOSSIBILITY). The Mild / None row was tested against the printed group totals of 779 (all), 646 (RNA), 732 (methylation) and 599 (both). The methylation cell (62, printed 8.5) reproduces (derived exact 8.47). Three cells do not. Derived: 72 divided by 779 is 9.2426 percent, printed 9.3. Derived: 65 divided by 646 is 10.0619 percent, printed 10.0. Derived: 55 divided by 599 is 9.1820 percent, printed 9.1. Integer-style rounding to one decimal requires the exact value to lie in [printed minus 0.05, printed plus 0.05). The three exact values fall outside those intervals by 0.0074, 0.0119 and 0.0320 percentage points respectively. The tool recorded a contingency margin impossibility for this row. The result is provisional for the reasons in the falsification section.

chk-2 (contingency, claimed CONTINGENCY_MARGIN_IMPOSSIBILITY). The 0 v or Not Evaluable row was tested in the same way. The RNA cell (212, printed 32.8; derived exact 32.82) and the Both cell (200, printed 33.4; derived exact 33.39) reproduce. The all-participant cell (238, printed 30.5) and the methylation cell (226, printed 30.8) do not. Derived: 238 divided by 779 is 30.5519 percent, outside [30.45, 30.55) by 0.0019 points. Derived: 226 divided by 732 is 30.8743 percent, outside [30.75, 30.85) by 0.0243 points. The tool recorded the same verdict as chk-1.

chk-3 (contingency, REPRODUCED_CLEAN). The three printed vessel categories among the 290 evaluable participants (139, 88 and 63) sum to the printed 290 (derived). Their integer percentages reproduce: derived exact values 47.93 (printed 48), 30.34 (printed 30) and 21.72 (printed 22). The tool found no anomaly.

chk-4 (table_ratio_and_subgroup, log-scale midpoint, REPRODUCED_CLEAN). For the unadjusted MS3 hazard ratio, the derived log-scale midpoint of the printed interval is 4.712, consistent with the printed 4.71. The implied Wald p from the interval is 0.0531 (derived), which rounds to the printed 0.05 at two decimals. The tool found the record feasible within rounding. The wording discrepancy is noted above.

Additional derived checks. The adjusted hazard ratio (4.48, interval 0.90 to 22.23) has a derived log-scale midpoint of 4.473 and an implied Wald p of 0.0668 (derived), consistent with the printed p of 0.07. The ethnicity rows sum to 769 (730 plus 39, derived), so 10 participants are not in either printed ethnicity category. That gap is recorded and not counted.

Overall verdict: FINDING_CONFIRMED, provisional, based on chk-1 and chk-2. Chk-3 and chk-4 are REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed counts and denominators to the recomputed percentages, and shows where the Mild / None cells fall outside their rounding intervals.

For chk-1, a printed value of 9.3 for the all-participant cell requires an exact value in [9.25, 9.35). The exact value 72/779 is 9.2426 (derived), which lies just below that interval. For the RNA cell, a printed 10.0 requires [9.95, 10.05), and 65/646 gives 10.0619 (derived), just above it. For the Both cell, a printed 9.1 requires [9.05, 9.15), and 55/599 gives 9.1820 (derived), above it. A common change of one or two units in any of these counts would move the exact percentage into its printed interval, so the result depends on the printed counts being exact.

For chk-2, a printed 30.5 for the all-participant cell requires [30.45, 30.55), and 238/779 gives 30.5519 (derived), outside by 0.0019 points. For the methylation cell, a printed 30.8 requires [30.75, 30.85), and 226/732 gives 30.8743 (derived), outside by 0.0243 points.

For chk-4, the counterfactual is the rounding allowance on the printed interval. Varying each printed CI bound by 0.005 gives the feasible range for the log-scale midpoint. The printed 4.71 lies inside the range (derived). The implied Wald p of 0.0531 is the value the interval alone supports; a printed p of 0.05 requires the two-decimal rounding to hold.

Sensitivity of the verdict. The FINDING verdict depends on the printed counts and the printed one-decimal percentages. Each gap in chk-1 and chk-2 is at most 0.032 points (derived), so the verdict is provisional. The vessel check and the hazard ratio check do not depend on those rows.

## Falsification Checks & Alternative Explanations

Alternative explanations for chk-1 and chk-2 were considered. First, a different denominator from a subset. No single printed count or total reproduces every mismatched cell. For the Mild / None row, a denominator between 771 and 778 would fit the all-participant cell (derived), but no printed or derived subgroup size falls in that range. Second, a different rounding convention. Ceiling rounding reproduces the Mild / None all-participant cell (9.24 to 9.3) but gives 10.1 for the RNA cell rather than the printed 10.0 (derived). Truncation to one decimal gives 9.2 for the all-participant cell (derived), which also does not match. No single convention reproduces the row. Third, a missing-data footnote. The Table 1 footnote lists abbreviations only, and the degree-of-ischemia categories sum to 779 in the all-participant column (derived), so the row has no unlisted category. Falsification fields table_footnotes_checked and missing_data_footnote_quote are recorded accordingly. Fourth, a transcription difference between counts and percentages. The source does not show which value was entered first, and this audit cannot distinguish a count difference from a percentage difference.

For chk-3, the methods quote records how the CCTA vessel grading was done: "Atherosclerosis severity was assessed by CCTA and graded by stenosis severity (<50%, 50-69%, >=70%) and number of vessels involved." The check tests internal arithmetic of the printed vessel counts only.

For chk-4, the methods quote records that unadjusted Cox proportional hazards regression models were used for the incident MI comparison. The check tests whether the printed hazard ratio, interval and p value agree with one another. It does not reproduce the model, which requires individual-level follow-up data not in the cached source. The paper's own adjusted estimate (4.48, interval 0.90 to 22.23, p 0.07) is internally consistent (derived), and it is described in the text as nominally significant, while the unadjusted estimate is described as significant with an interval that includes 1.0. That wording difference is recorded as a discrepancy.

The ethnicity gap of 10 participants is a second possible explanation, a missing-category convention. The source does not define it, so the explanation is not ruled out.

## Limitations & Scope of Verdict

The audit covers arithmetic consistency among printed counts, printed percentages, printed group totals, and printed hazard ratios with their intervals and p values. It does not test the molecular analysis, the subtype definitions, the clustering method, the external validation cohorts, or the causal framing of the paper. Individual-level ISCHEMIA omics data are not in the cached source, so no hazard model, subtype assignment, or AUC could be recomputed. The AUC values printed for the subtype model were not checked.

The figure images were not read, so no value taken from a figure is used. The 9 supplement references and the 2 GitHub repositories were recorded by precheck but not parsed. The ClinicalTrials.gov record was cached and not compared with the text.

The FINDING verdict is provisional. The gaps in chk-1 and chk-2 are between 0.002 and 0.032 percentage points beyond one-decimal rounding (derived). Those gaps are small, and a source-side rounding or typesetting convention not printed in the paper could account for them. The wording discrepancy about significance and the 10-participant ethnicity gap are recorded and not counted.

The verdict describes the printed values only. It does not assess whether the biological conclusions follow from the data.

![Mechanism diagram](diagrams/mechanism.svg)

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The five Table 1 cells that miss their rounding bands by 0.002 to 0.032 points were moved out of the verdict. Each is off by one unit in the last printed decimal, and the table mixes rounding and truncation across cells. That is a typo-level or rounding-convention difference, not a deterministic defect. The verdict now rests on the vessel-count percentages and the hazard-ratio interval.

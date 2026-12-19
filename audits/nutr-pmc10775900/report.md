# Audit Report: Association between gut microbiome-related metabolites and symptomatic hand osteoarthritis in two independent cohorts.

- Work ID: `nutr-pmc10775900`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ebiom.2023.104892`
- PMCID: `PMC10775900`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

This audit covers the two baseline characteristic tables of the paper: Table 1 (discovery cohort) and Table 2 (validation cohort). The canonical sources are the PMC JATS full text (`pmc_pmc10775900`, SHA-256 in the anchor list above) and the ClinicalTrials.gov record for the discovery cohort (`ctgov_nct04033757`). The discovery cohort contains 1359 participants: 70 with symptomatic hand osteoarthritis (SHOA) and 1289 controls (printed). The validation cohort contains 142 participants: 71 SHOA cases and 71 matched controls (printed). The design is cross-sectional. No values were read from figure images.

Each number in this report is labelled as printed (stated in the paper), derived (summed or divided by the audit from printed counts), or kernel-computed (returned by `tools/forensics` on those inputs).

## Audited Claims & Verbatim Quotes

The audited claims are the printed p-values beside the categorical rows of both baseline tables, and the printed percentages beside each count. Examples of the printed rows are "Sex, n (%) 0.0026" in Table 1 and "Alcohol consumption, n (%) 0.0005" in Table 2. The paper does not name the test used for these p-values. Its only general statistical statement is that "All statistical analyses were performed with SAS version 9.4." The sample-size statement "1359 participants (70 participants with SHOA)" is printed in the Results text and was used for the N reconciliation.

The continuous rows (median and IQR, mean and SD) and the ordinal p-values for Table 1 age and BMI were not tested, because no test is named and no raw data are printed.

## Deterministic Forensic Verification

Rows run and sealed. Five contingency checks were run, one for each printed categorical p-value in Tables 1 and 2 that has a test that could be computed from the printed counts. All five were sealed as `REPRODUCED_CLEAN` (chk-1 to chk-5). Each uses the uncorrected Pearson chi-square (`test_method: chi2_uncorrected`), with the printed decimals as the tolerance. The sealed inputs are the printed cell counts and the printed p-value. For Table 1 sex, the printed group totals and printed percentages are also sealed. The denominators for the other four tables (category sums) are not printed, so their row totals and percentages were recomputed by script for this report and were not sealed as kernel inputs.

| Table | Variable | Printed p | Kernel-computed p | Result |
|---|---|---|---|---|
| Table 1 | Sex | 0.0026 | 0.002582 | reproduces |
| Table 1 | Alcohol consumption | 0.388 | 0.388156 | reproduces |
| Table 1 | Smoking status | 0.101 | 0.100507 | reproduces |
| Table 2 | Alcohol consumption | 0.0005 | 0.000456 | reproduces |
| Table 2 | Smoking status | 0.124 | 0.124409 | reproduces |

The Table 2 sex p-value (1.000) was not run, because the cohort is matched on sex and the paper does not name a test.

Count reconciliation (derived). The category counts were summed and compared with the printed group totals.
- Table 1 sex: SHOA 17 + 53 = 70; control 548 + 741 = 1289. Both match the printed N.
- Table 1 alcohol: SHOA 37 + 9 + 22 = 68 (2 missing, derived); control 616 + 145 + 523 = 1284 (5 missing, derived). The two derived gaps total 7, which equals the footnote total of seven missing alcohol values.
- Table 1 smoking: SHOA 50 + 5 + 13 = 68 (2 missing, derived); control 804 + 76 + 403 = 1283 (6 missing, derived). The gaps total 8, which equals the footnote total of eight.
- Table 2 sex: SHOA 29 + 42 = 71; control 29 + 42 = 71. Both match.
- Table 2 alcohol: SHOA 32 + 0 + 37 = 69 (2 missing, derived); control 47 + 6 + 18 = 71. The footnote reports two missing values, which matches the SHOA gap.
- Table 2 smoking: SHOA 44 + 7 + 18 = 69 (2 missing, derived); control 52 + 10 + 9 = 71.

Printed percentages. Thirty printed percentages were recomputed by script, outside the kernel, as count divided by derived denominator and then rounded to one decimal. Twenty-nine reproduce. The thirtieth is the Table 2 control row "Current 18 (25.3)": 18/71 = 25.352, and the half-unit rounding interval for the printed value is [25.25, 25.35). The printed value is therefore 0.002 point below the interval's top edge, a truncation-type pattern. This row was not counted and was left out of chk-4's percentage list.

Sibling rule. Every categorical variable in both tables was run (sex, alcohol and smoking in Tables 1 and 2). No sibling split failed a p-value or a count reconciliation. The single percentage above is the only row that does not reproduce.

Substantive checks. The five sealed checks each re-express a different printed p-value. None of them is a CI-containment-only or GRIM-type row. Counts: five substantive checks sealed, zero failed.

Not counted. Eleven printed odds ratios with 95% confidence intervals in the text were checked for midpoint containment only, which is not substantive. Ten midpoints fall inside the range implied by their printed interval ends. The eleventh is the 5-HIAA odds ratio of 1.25 (95% CI 1.09 to 1.42): its geometric midpoint is 1.2441 and the range implied by the two printed ends is [1.2391, 1.2491]. The printed 1.25 is itself rounded to two decimals, so its exact value can lie anywhere in [1.245, 1.255), which overlaps the implied range between 1.245 and 1.2491. The row is therefore consistent once the rounding of the printed ratio is taken into account.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the recomputation path. Printed counts give derived category sums, derived denominators give the printed percentages, and the same counts give the chi-square p-value. For Table 1 sex, the kernel-computed uncorrected Pearson statistic is 9.0818 on 1 degree of freedom (p = 0.002582), which rounds to the printed 0.0026. The rounding half-unit at four decimals is 0.00005, so the printed value is 0.00002 from the midpoint of its range.

Sensitivity to the test. The same table gives a Yates-corrected p of 0.003863 (which would print as 0.0039) and a Fisher exact p of 0.002612 (which prints as 0.0026). The printed value therefore matches the uncorrected Pearson test and the Fisher test, but not the Yates-corrected test. For the other four tables the kernel only reports the uncorrected variant for 2 by 3 tables, so no alternative was tested for them beyond that.

Closeness to the rounding edge. The Table 1 smoking value is the closest to its range edge: kernel-computed 0.100507 against printed 0.101, a difference of 0.000493 against a half-unit of 0.0005. It still reproduces. The other four differences are 0.000156 (Table 1 alcohol), 0.000044 (Table 2 alcohol, half-unit 0.00005) and 0.000409 (Table 2 smoking).

Counterfactual for the one non-reproducing percentage. No integer count over the denominator 71 prints as 25.3 under standard one-decimal rounding: 17/71 gives 23.9 and 18/71 gives 25.4. The printed 25.3 matches truncation of 25.352, not rounding, which is why the row is recorded as a discrepancy rather than as a finding.

## Falsification Checks & Alternative Explanations

Alternative denominators. The reproductions use category sums as denominators for the alcohol and smoking rows. Denominators equal to the printed N (70, 1289, 71) were not used, because the footnotes declare missing values and the printed percentages reproduce on the category sums. A reproduction on the printed N was not attempted.

Alternative tests. The paper does not name the test. The five matches are specific to the uncorrected Pearson chi-square and, for Table 1 sex, to Fisher's exact test as well. The Yates-corrected version does not match Table 1 sex. The matched design in Table 2 (age, sex and BMI matched) may mean the paper used a different analysis for those variables, but no such analysis is printed, so no alternative was tested.

Whole-row duplication. No row of either table duplicates another row's counts, so the cloned-tuple exclusion does not apply.

Non-counted discrepancies. (1) The Table 2 control percentage 18/71 printed as 25.3, which misses by 0.002 point, as above. (2) The 5-HIAA odds ratio midpoint, which sits outside the range implied by the printed interval ends only if the printed 1.25 is read as exact; allowing for its two-decimal rounding, it is consistent, as above. Neither item changes a significance decision, because no p-value is attached to the midpoint check.

Cohort-flow arithmetic. The Methods list 2611 starting participants and exclusions of 86, 567, 19 and 580, giving 1359. The arithmetic reconciles (2611 - 86 - 567 - 19 - 580 = 1359), and the sub-cohorts also reconcile (1271 + 1340 = 2611). The text does not state whether the exclusion categories overlap, so this reconciliation was not counted as a check.

Benign reasons. Missing values in the baseline tables are declared in the footnotes, which accounts for the category-sum gaps. The chi-square results are consistent with the printed footnote totals.

## Limitations & Scope of Verdict

The verdict covers the five printed categorical p-values in the two baseline tables and the reconciliation of their counts and percentages. It does not test the regression odds ratios, the PERMANOVA p-values, the Q values, the MaAsLin2 coefficients, or the multi-omics correlations, because the paper does not print the model inputs and the raw stool and plasma data are not in the paper. The paper states that additional data are available from the corresponding authors on request.

No figure images were read. Figure 2, Figure 3 and Figure 4 were not used in any count or value.

The test behind the printed p-values is not named in the paper. The match relies on the uncorrected Pearson chi-square and, for one table, on Fisher's exact test. A different test named by the authors could change the reproduction result.

The paper describes its design as cross-sectional and exploratory. This audit makes no claim about causation, biological mechanism or clinical relevance. The verdict is limited to the numerical consistency of the printed baseline tables.

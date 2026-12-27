# Audit Report: Large-Scale Multi-omic Analysis of COVID-19 Severity.

- Work ID: `ml-pmc7543711`
- Track: `ml-compbio`
- DOI: `10.1016/j.cels.2020.10.003`
- PMCID: `PMC7543711`
- Journal: Cell systems

## Target Work & Canonical Source Anchors

The article reports RNA sequencing and mass spectrometry on blood samples from adults admitted with respiratory illness to one center between April and May 2020. Its Results text and Table 1 describe 102 COVID-19 patients and 26 non-COVID-19 patients, 128 in total, split further into Non-ICU and ICU columns. The audited source is the PMC JATS XML of the article (`pmc_pmc7543711`, SHA-256 `0b418c89e35340197704064839953ac09e3256370545e68363d14a9180d1384f`), read from the cached copy in the source snapshot.

The four ClinicalTrials.gov records cited in the Discussion (NCT03466073, NCT04324021, NCT04326790, NCT04358406) are listed in the source snapshot. They were not compared against any statement in this bundle, and no registry check is sealed. The supplementary tables (Table S1 to S6), the figure images and the MassIVE and GEO deposits were not retrieved, so no check depends on them.

Table 1 has three count blocks (Sex, Ethnicity and Treatment), each printed as a count with a percentage. Within each block the Non-ICU and ICU columns sum to the Total column for the Sex and Ethnicity blocks, which is how the column denominators were used. Table 1 also has two mean rows, Age and BMI, each printed with an interquartile range. The remaining rows print a central value with an interquartile range but do not state whether the central value is a median or a mean, so they were not tested as means.

## Audited Claims & Verbatim Quotes

Table 1 count and percentage rows, quoted from `tbl1`:

- "Asian 2 (1.9%) 0 (0%) 2 (3.9%) 0 (0%) 0 (0%) 0 (0%)"
- "Antiviral 1 (0.98%) 0 (0%) 1 (1.9%) 0 (0%) 0 (0%) 0 (0%)"
- "IL6- antagoinist 4 (3.9%) 1 (1.9%) 2 (3.9%) 0 (0%) 0 (0%) 0 (0%)"

Table 1 mean rows, quoted from `tbl1`:

- "Age-year Mean (IQR) 61.3 (50.0-74.3) 59.7 (49.0-80.0) 62.9 (55.0-73.0)"
- "BMI, kg/m 2 mean (IQR) 30.39 (25.30-32.24) 29.84 (26.09-32.37) 30.92 (24.50-32.05)"

Results text (section Sample Cohort and Experimental Design), which the bundle checks against Table 1:

- "The average age of patients was similar—61.3 and 63.1 years in the COVID-19 group (females and males, respectively; p value = 0.56)"
- "(59.5 and 67.0 years, respectively; p value = 0.25)"
- "with white individuals comprising only 46% of the total (versus 80% of the non-COVID-19 control group)"

The text also states that females were 37.3% and 50.0% of the COVID-19 and non-COVID-19 groups, that 85% of COVID-19 patients received hydroxychloroquine, and gives 53.1% versus 44.7% for the ICU-requiring COVID-19 group by sex. These agree with Table 1 (38 of 102 females and 13 of 26 non-COVID-19 females; 87 of 102 hydroxychloroquine, 85.3%; 34 of 64 males and 17 of 38 females in the ICU). They were not sealed as matched checks, because the text and table do not state the same exposure window or population description for them.

## Deterministic Forensic Verification

Seventeen checks are sealed in `proof.json`: nine contingency checks on Table 1 counts and percentages, six subgroup weighted-mean checks on the mean rows, and two claim-to-table matched comparisons. Ten checks reproduce and seven do not. The contingency checks ran 30 count rows and 90 printed percentages. Each count was tested against its column denominator (Non-ICU 51, ICU 51, COVID total 102; non-COVID Non-ICU 10, ICU 16, total 26), against its row total where the row is a partition of the two columns, and against its printed percentage, with both half-up and half-even rounding accepted.

![Audit mechanism diagram](diagrams/mechanism.svg)

The contingency checks that reproduce are the COVID sex block (chk-1), the COVID ethnicity block without the Asian row (chk-2), the COVID treatment block (chk-4), the non-COVID sex block (chk-7), the non-COVID ethnicity block (chk-8) and the non-COVID treatment block with its three all-zero rows (chk-9). The contingency checks that do not reproduce are the Asian row of the COVID Total column (chk-3), the antiviral row (chk-5) and the IL-6 antagonist row (chk-6). In chk-3 the Total cell prints 2 (1.9%), but 2 of 102 is 1.96%, which rounds to 2.0%. In chk-5 the ICU cell prints 1 (1.9%), but 1 of 51 is 1.96%, which rounds to 2.0%. In chk-6 the Non-ICU cell prints 1 (1.9%), which is the same 1.96% miss, and the row does not sum: 1 + 2 = 3 against a printed Total of 4.

The weighted-mean checks use only the raw Age and BMI rows, which state that they are means. The ICU-split checks reproduce. For COVID-19 age, (51 × 59.7 + 51 × 62.9) / 102 = 61.30 against a printed 61.3 (chk-10). For non-COVID-19 age, (10 × 60.4 + 16 × 66) / 26 = 63.85 against a printed 63.8, a gap of 0.05 inside the 0.10 tolerance (chk-12). For COVID-19 BMI, (51 × 29.84 + 51 × 30.92) / 102 = 30.38 against a printed 30.39, inside the 0.02 tolerance (chk-16). For non-COVID-19 BMI, (10 × 27.20 + 16 × 32.34) / 26 = 30.36 against a printed 30.36 (chk-17). The sex-specific mean ages stated in the text do not reproduce. For COVID-19, (38 × 61.3 + 64 × 63.1) / 102 = 62.43 against a printed total of 61.3, a gap of 1.13 years (chk-11). For non-COVID-19, (13 × 59.5 + 13 × 67.0) / 26 = 63.25 against a printed total of 63.8, a gap of 0.55 years (chk-13).

The two matched claim comparisons also fail. The text gives white patients as 46% of the COVID-19 group, while Table 1 prints 45.1% for that cell (46 of 102); the gap of 0.9 exceeds the 0.55 tolerance for a whole-number value and a one-decimal value (chk-14). The text gives 80% for white non-COVID-19 patients, while Table 1 prints 80.8% (21 of 26); the gap of 0.8 exceeds the same 0.55 tolerance (chk-15).

Rows that sit near a rounding boundary and pass only under one convention are listed here so that the reader can check them. 13 of 16 is exactly 81.25%, which prints as 81.2 under half-even rounding and 81.3 under half-up (the non-COVID ICU White cell prints 81.2; the non-COVID ICU antibiotic cell prints 81.3). 1 of 16 is exactly 6.25%, printed as 6.3 (half-up). 3 of 16 is 18.75%, printed as 18.8 (half-up). 7 of 16 is 43.75%, printed as 43.8 (half-up). These passed under the rule the kernel allows. No other row lies within 0.02 percentage points of a boundary.

Rows not sealed: the central values of the interquartile-range rows, the Positive-end expiratory pressure interval in the non-COVID ICU column, and the regression statistics in the Results text. Each is listed with its reason under Limitations & Scope of Verdict.

## Counterfactual Mechanism & Sensitivity Analysis

The three percentage findings (chk-3, chk-5, chk-6) reproduce only at other denominators. For a count of 2, the printed 1.9% is reproduced at denominators 103 to 108; for a count of 1, at 52 to 54. Table 1 prints 102 for the COVID-19 total and 51 for each COVID-19 column, and the sex and ethnicity blocks sum exactly to those printed values (64 + 38 = 102; 46 + 11 + 2 + 21 + 22 = 102; 30 + 21 = 51; 34 + 17 = 51; 28 + 5 + 0 + 7 + 11 = 51; 18 + 6 + 2 + 14 + 11 = 51). The alternative denominators are therefore excluded by the paper's own printed totals. No printed count out of 102 or 51 gives 1.9% by any rounding convention other than the one tested.

For chk-6, the printed row total of 4 and the ICU cell of 2 imply a Non-ICU count of 2. A count of 2 out of 51 is 3.92%, which prints as 3.9%, the same figure as the ICU cell. The printed Non-ICU cell of 1 (1.9%) is therefore the only single-cell change that makes the count sum and the percentage agree. A missing-setting explanation (a patient with no ICU or Non-ICU status) is ruled out, because the Non-ICU and ICU columns of the COVID-19 group already sum to the printed total of 102.

For chk-11, the printed female and male counts are 38 and 64. Within the printed total of 102, the implied mean lies within 0.10 years of 61.3 only when at most five patients are male (97 to 101 females, or all 102), which contradicts the printed 64 males. For chk-13, 11 females and 15 males would give an implied mean of 63.83, inside the tolerance. Table 1 prints 13 females and 13 males (50% each), and no missing sex or age data is stated for the non-COVID-19 group. This alternative is recorded but does not clear the check, because it contradicts the printed counts.

For chk-14 and chk-15, the sentences could reflect a unit slip, with the count printed where a percentage was intended. For chk-15, no integer denominator gives 80% from a count of 21 within the half-unit tolerance (21 of 26 is 80.8%; no integer n gives 79.5% to 80.5%). The gap does not depend on the choice of denominator, because both sides of the comparison are the printed White share of the same group.

The sensitivity thresholds follow from the printed precision of each figure. A one-decimal mean carries a half-unit of 0.05, so a weighted mean has a tolerance of 0.10 years. A one-decimal percentage has a half-unit of 0.05 points. A matched comparison adds the two half-units: 0.55 when one side is a whole number and the other has one decimal. The findings exceed these tolerances by 1.03 years (chk-11), 0.45 years (chk-13), 0.35 points (chk-14), 0.25 points (chk-15), and 0.011 points (chk-3, 1.961% against the 1.95% boundary).

## Falsification Checks & Alternative Explanations

Each failing check carries the falsification fields required by its verdict. For the three percentage checks (CONTINGENCY_MARGIN_IMPOSSIBILITY) the fields record that Table 1 prints no footnotes and that the paper states no missing-data rule for Table 1. The only exclusion sentence in the paper refers to the machine-learning subset of 100 COVID-19 patients, so it does not apply to the Table 1 denominators. For the two text-to-table weighted-mean checks (RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY) the fields record that the sex counts sum to the printed totals and that the rounding tolerance is 0.10 years. For the two matched comparisons (CLAIM_CONSISTENCY_MISMATCH) the fields record that both sides describe the White share of the same group at the same time, with no adjustment, and they name the alternative explanation of a count printed as a percentage.

The rounding alternative was checked for every failing percentage. Both half-up and half-even rounding give 2.0 for 1.961%, so the finding does not depend on the rounding convention. The subgroup alternatives are listed under the counterfactual section. Every alternative that reproduces a printed value does so only with a count or a denominator that the paper's printed totals rule out.

Sibling variables were run for each split. The ICU split was tested for age and BMI in both COVID-19 and non-COVID-19 groups; all four runs reproduce (chk-10, chk-12, chk-16, chk-17). The sex split was tested for the text's age means in both groups; both fail (chk-11, chk-13). The Table 1 sex and ethnicity blocks were tested against both their Non-ICU and ICU columns, and the failures in those blocks are the three percentage rows listed above (chk-3, chk-5, chk-6). In total, 30 count rows and 90 printed percentages were run. 87 percentages reproduce and 3 do not: the Asian Total cell (chk-3), the antiviral ICU cell (chk-5) and the IL-6 Non-ICU cell (chk-6). The chk-6 row also fails its count sum, and the two text-to-table mean splits and the two matched comparisons fail as separate checks.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, limited to the demographic and baseline statements in Table 1 and the Results text that summarise it. The omic association analysis (EB-seq, linear regression, elastic net, and the web tool) was not recomputed, because its data are in supplementary tables and the MassIVE and GEO deposits, which were not retrieved. The Table 1 findings concern printed values only; they do not show how the underlying samples were processed.

Statements that could not be tested deterministically, and the reason for each:

- Table 1 rows labelled "(IQR)" with no stated central statistic: the central value is a median or a mean according to the source, but the source does not say which. Several central values lie outside the printed interval: D-dimer for COVID-19 Non-ICU 2.3 (0.6–1.73), non-COVID-19 total 5.3 (0.5–4.6) and non-COVID-19 Non-ICU 5.2 (0.4–1.9); procalcitonin for COVID-19 total 3.2 (0.2–1.8), non-COVID-19 total 2.1 (0.2–0.7) and non-COVID-19 ICU 2.1 (0.3–1.21). A median cannot lie outside its interquartile range, and a mean can, so these rows were not sealed.
- The Positive-end expiratory pressure interval in the non-COVID-19 ICU column (6.6 with interval 73–184) is identical to the interval printed for the PaO2/FiO2 row, so it cannot be bound to its own row. Listed as unsealed.
- The Results text gives R² and p values for the CRTAC1 linear regressions (n = 125, 100 and 25). Recomputed by hand from R² and n, the p values are 1.72 × 10⁻⁵, 0.00462 and 0.126. Within the rounding of the printed R², the printed values fall in the ranges 1.18 × 10⁻⁵ to 2.5 × 10⁻⁵ (printed 1.704 × 10⁻⁵), 0.00448 to 0.00475 (printed 0.00449) and 0.125 to 0.127 (printed 0.1254). These agree. An R² with no standard error or t statistic is not a substantive check, so none was sealed.
- The text reports R² = 0.267 and p = 4.53 × 10⁻⁵ for plasma gelsolin against SOFA in the ICU subgroup, without a stated n. With n = 51 (the COVID-19 ICU count in Table 1) the same R² gives p ≈ 1.04 × 10⁻⁴. The printed p implies n ≈ 56. The subgroup and n are not stated, so this was not sealed.
- The text cites 128 enrolled patients, 125 samples in the principal component analysis, 127 samples in the correlation analysis, and 100 COVID-19 patients with complete profiles in the machine-learning section. The machine-learning exclusion is stated in the text ("Patients were filtered to include only those with all four omic datasets, resulting in a total of 100 COVID-19 patients"). The 125 and 127 counts are not explained in the text read for this bundle, so they were not sealed.
- Azithromycin (80% of COVID-19 patients; 8% of non-COVID-19 patients) has no row in Table 1, which prints antibiotics as one row. Not testable from the printed tables.
- Mechanical ventilation (46.9% and 34.2%) has no row in Table 1. Not testable.
- Age p values (0.56 and 0.25), the hospital-free-day means (32.3 and 22.0) and the group-level standard deviations are not printed. Not testable.
- Machine-learning metrics (AUROC 0.93, average precision 0.96, and two incorrect predictions among 20 test patients) have no printed confusion matrix or prediction table. Not testable.

The sealed bundle uses the printed JATS table and text only. Figures were not used as numeric sources, and the summary statistics read from figures were not recomputed. Table text was flattened by the source parser, and the minus sign in "IL6−" is normalised to a hyphen in the quotes, which does not affect any number. No value in this report was taken from a figure image.

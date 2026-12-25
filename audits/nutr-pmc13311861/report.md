# Audit Report: Impact of Sex on In-Hospital Mortality and Discharge Disposition among Renal Failure Patients Undergoing Mechanical Thrombectomy for Acute Ischemic Stroke.

- Work ID: `nutr-pmc13311861`
- Track: `nutrition-epi`
- DOI: `10.5469/neuroint.2026.00367`
- PMCID: `PMC13311861`
- Journal: Neurointervention

## Target Work & Canonical Source Anchors

- `pmc_pmc13311861` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13311861&retmode=xml` (SHA-256: `8e61c6a3c282afd2f61f184463677a88ef2c1f0fce07b6a5b8e9e779819c97db`)

The target is a 2026 retrospective cohort in Neurointervention. It uses the 2019-2022 National Inpatient Sample (NIS) to study patients with renal failure (ICD-10-CM N17, N18, N19) who had mechanical thrombectomy for acute ischemic stroke, stratified by sex. The abstract reports 3,280 unweighted hospitalizations (1,675 males; 1,605 females). Table 1 is labelled "cases weighted". Tables 2 and 3 are multivariable logistic regressions of non-routine discharge and in-hospital mortality. Figures 1 and 2 are trend and disposition plots. Their image files were not downloaded, and no value in this report is read from them. No supplement is listed in the source record.

The audit uses the JATS full text cached from the PMC record. Every quotation below was taken from that cached text with the verification tool, and every printed number comes from the three tables or the text.

![Mechanism diagram of the sex comparisons and the sex-count conflict](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four groups of claims were checked.

1. Abstract and Results, primary sex comparisons. The abstract gives female sex with non-routine discharge as "adjusted odds ratio [OR] 1.536, 95% confidence interval [CI] 1.391–1.696; P<0.001" and with in-hospital mortality as "adjusted OR 0.953, 95% CI 0.874–1.038; P=0.266". Table 2 and Table 3 print the same values in their female rows.
2. Cohort counts, abstract and Results. The abstract reads: "The study included 3,280 unweighted hospitalizations (1,675 males; 1,605 females)." The Results read: "a total of 3,280 unweighted hospitalizations involving patients with renal failure undergoing MT for AIS were identified (1,990 males; 2,057 females)."
3. Table 1, printed counts with row percentages in parentheses. Examples are "White 5,935 (47.3) 6,620 (52.7)" and "Native American 65 (76.5) 20 (23.5)". The table footnote reads "Weighted values based on n=1,990 unweighted patients."
4. Text statements about Table 1 and Table 2. The Results state that "Among patients discharged routinely, 63.8% were male and 36.2% were female", which matches the printed Routine row. The Results also state that self-pay status was associated with lower odds of non-routine discharge "(P<0.001)", while Table 2 prints 0.003 for that row.

## Deterministic Forensic Verification

Eleven checks are sealed in this bundle: six `contingency` checks on Table 1, two `table_ratio_and_subgroup` checks on the female rows of Tables 2 and 3, and three `claim_consistency` checks on the cohort counts. Eight checks pass and three record discrepancies.

Table 1 has 62 rows and 124 printed percentages in nine blocks. The checks compare each printed percentage with its count divided by the row total (male plus female), rounded half-up to one decimal. The sum operation that binds each row total cannot parse a count that carries a thousands separator, so only rows whose two counts are written without a separator could be bound. Of the 62 rows, 30 rows (60 percentages) were bound and tested, in the race, comorbidity, payer, location, disposition and bed size blocks. All 60 reproduce at one decimal. The largest absolute gap between an exact value and its printed value is 0.0483 percentage points, for Valvular (33.9 printed; 33.9483 derived), which is inside the 0.05 half-unit. Two other bound rows sit near the threshold: Psychosis (0.0444 derived) and Metastatic cancer (0.0438 derived). No block prints a total, so no column sum was tested.

Tables 2 and 3, female rows: the `log_ratio_ci_midpoint` mode checks the printed OR against its 95% CI and the printed P-value. For non-routine discharge (OR 1.536, CI 1.391–1.696), the implied two-sided Wald P is below 0.001 and the log midpoint of the CI matches the log OR to 0.0001 (derived). For mortality (OR 0.953, CI 0.874–1.038), the centre-value Wald P is 0.2725 (derived). Allowing each printed number to vary by half a unit of its last digit, the implied P range is 0.2644 to 0.2807 (derived), which contains the printed 0.266. This row is consistent within rounding and is recorded because its centre value sits 0.0065 above the printed P.

Cohort counts: three `claim_consistency` checks. Two use the matched mode, one for males and one for females. The abstract gives 1,675 males and 1,605 females and the Results give 1,990 and 2,057, with the same unweighted total of 3,280. The gaps are 315 and 452 (derived), against a tolerance of 1.0 for integer counts. The third check adds the two Results counts: 1,990 + 2,057 = 4,047 (derived), which is 767 more than the 3,280 in the same sentence. All three are recorded as discrepancies.

Table 1 shows where the abstract figures come from. Its death row prints 1,675 (51.1) and 1,605 (48.9), which are weighted counts of deaths and add to 3,280. The abstract uses the same numbers for the whole unweighted cohort. The four region rows add to 9,950 men and 10,285 women (derived), exactly 5 times 1,990 and 5 times 2,057, and 5 is the usual size of a National Inpatient Sample discharge weight. With those group sizes, Pearson chi-squared reproduces all 29 printed P-values in the comorbidity and death rows (derived by hand, not sealed because the group sizes are not printed). The table therefore fits a cohort of 4,047.

Items not sealed, with reasons:

- Table 1 region block (4 rows), ZIP income quartile block (4 rows), and death row (1 row) are not tested. Every count in these rows carries a thousands separator, so no row denominator can be bound.
- Within the bound blocks, 23 rows with thousands-separated counts are not tested for the same reason: race (White, Black); comorbidity (CHF, Arrhythmia, Pulmonary HTN, HTN complicated, Paralysis, COPD, Hypothyroidism, Diabetes, Obesity, Fluid and electrolyte disorders, Dementia, Depression); payer (Medicare, Private insurance); location (Urban teaching); disposition (Routine, Another type of facility, Home health care, Died); and bed size (Medium, Large). The 32 untested rows in total cover 64 printed percentages.
- Table 1 footnote "n=1,990 unweighted patients" is not sealed. It has no sex label, and 1,990 is also the Results male figure, so the footnote cannot be tied to the 3,280 total.
- Results statement "self-pay ... (P<0.001)" against Table 2 value 0.003 is not sealed. The statement is an upper bound, and the matched mode has no inequality qualifier, so the kernel cannot bind it.
- Results statement that male in-hospital mortality before adjustment was "51.1% vs. 48.9%; P=0.018" is not sealed. The 51.1% and 48.9% are shares of all deaths, not mortality rates. With the derived group sizes the rates are 16.8% and 15.6% (derived), and chi-squared gives 0.018, matching the printed P. The group sizes are not printed, so no check was sealed.
- The remaining 78 odds ratios in Tables 2 and 3 (the non-primary rows) were recomputed by hand. Each CI-implied P falls inside its rounding box. They are not sealed as separate kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

If the Results counts of 1,990 and 2,057 are right, the cohort is 4,047 (derived) and the total of 3,280 in both the abstract and the Results is wrong. If the abstract counts were right, the unweighted sex counts would equal the weighted death counts by coincidence, and the Table 1 totals and P-values would not fit. The printed tables support the first reading.

The percentage checks use a narrow tolerance. At one decimal the kernel accepts a difference of 0.05 percentage points. Every bound Table 1 percentage lies inside that band, and the nearest row (Valvular) is 0.0017 points inside it (derived). Half-up and half-even rounding give the same result for every bound cell, because none of the exact values lies exactly on a rounding midpoint (derived).

For the mortality odds ratio, the sensitivity analysis is the rounding box. Varying OR, CI lower and CI upper by half a unit of their third decimal moves the implied P between 0.2644 and 0.2807 (derived). The printed 0.266 is inside that range. Across the whole box, the association is not significant at the 0.05 level, so the printed P does not change the decision; it sits at the lower end of the admissible range.

The headline finding is the sex difference in non-routine discharge. Its checks are consistent at the printed precision. The sex-count conflict is in the text and not in the regression tables, and Table 1 fits the larger cohort, so the odds ratios in Tables 2 and 3 are not shown to change. The headline impact is marked as not affected.

## Falsification Checks & Alternative Explanations

Alternative explanations considered for each discrepancy:

- Cohort counts. The paper labels both the 3,280 total and the sex counts as unweighted, so a weighting explanation is excluded by the paper's own labels. The paper does not state a missing-data or complete-case step, so that explanation can be neither confirmed nor excluded from the text.
- Table 1 footnote. The footnote n of 1,990 may refer to the male column only. That reading agrees with the Results male figure but not with the 3,280 total, so the footnote was not used as a check.
- Mortality P value. The printed 0.266 could come from a different standard error or covariate set. The check uses only the printed OR, CI and P, and the result is inside rounding.
- Table 1 percentages. Each bound percentage reproduces from its own counts, so no alternative denominator is needed to explain them.

Every number in this report was computed from printed values or taken from the cached text. None was read from a figure image.

## Limitations & Scope of Verdict

The verdict covers only the eleven sealed checks. It does not assess whether NIS coding of renal failure, stroke or thrombectomy is accurate, and it does not assess the adjustment set. The regression tables were not refit; only printed values were tested for internal consistency. Figures 1 and 2 were not downloaded. No raw NIS data were retrieved, and no value from the NIS was checked against source data. Half of Table 1 (32 of 62 rows) is untested because of the thousands separators described above.

The verdict is FINDING_CONFIRMED, with no effect shown on the headline odds ratios. The sealed checks cover the internal consistency of the printed tables and the sex-count conflict in the text. The printed tables favour the Results counts, but the raw data were not retrieved to confirm them, and the checks do not support any conclusion about the underlying patients.

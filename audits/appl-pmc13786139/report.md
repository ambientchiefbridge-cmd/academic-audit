# Audit Report: Trends in ACE inhibitor and angiotensin receptor blocker prescribing during the COVID-19 pandemic among US Medicare beneficiaries: a retrospective cohort study.

- Work ID: `appl-pmc13786139`
- Track: `applied-econ`
- DOI: `10.1136/bmjopen-2026-122638`
- PMCID: `PMC13786139`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

- `pmc_pmc13786139` (`jats_xml`): PMC JATS full text for PMC13786139, cached from the efetch endpoint. The precheck found one table (Table 1, clinician and eligible beneficiary characteristics), four figure images, two supplement files (the Crossref record lists a supplement DOI ending in supp1), and one funding group (AHRQ, grant 1R01HS029460). No registration number and no linked code repository were found.

The target is a 2026 BMJ Open retrospective cohort study of ACE inhibitor and angiotensin receptor blocker (ACEi/ARB) prescribing among clinicians caring for US Medicare fee-for-service beneficiaries, from Q1 2019 through Q4 2022. Its sample is 1,078,318 clinicians contributing 13,303,288 clinician-quarters. The methods use negative binomial regression for prescribing counts, and the printed headline trend estimates are incidence rate ratios with 95% confidence intervals. Table 1 is the only table in the bundle. It prints counts, percentages and means for the full sample and by calendar year, which makes it the only place where a deterministic recomputation is possible from printed values.

## Audited Claims & Verbatim Quotes

The methods sentence used in the falsification fields is verbatim from the JATS XML: "Our variables of interest were the clinician characteristics: sex, practice type (solo, group), clinician type (PCP, APP and SCP) and years of practice." The results text states that clinicians are 80% group practice, 39% specialty care physicians, 33% advanced practice providers and 28% primary care physicians. Each of these is consistent with the printed full-sample percentages in Table 1 (group 80.3%, specialty 38.9%, APP 32.7%, PCP 28.4%). The results text also states that the percentage of clinician-quarters with at least one ACEi/ARB fill declined from 30.0% in 2019 to 28.5% in 2022. The printed cells are 30.0% for 2019 (994,475 of 3,311,574) and 28.5% for 2022 (959,101 of 3,369,670), and both reproduce from those counts.

The three checks in this bundle anchor each check's source locator on the Table 1 block returned by `desk.py quote`. The practice type quote anchors the 2019 to 2022 solo and group counts. The clinician type quote anchors the primary care and advanced practice provider counts. The sex quote anchors the male and female counts for 2019 to 2022.

## Deterministic Forensic Verification

Rows run: 3 contingency checks (count-sum reconciliations of Table 1 by calendar year). Rows sealed as counted checks: 3 (practice type by year, clinician type by year, sex by year). Each check takes the printed year counts as a table, the printed year totals as column totals, the printed full-sample totals as row totals, and the printed percentage in each cell as a percentage check at one decimal place. The percentages were computed as count divided by the year total and rounded half-up.

Results. The practice type table (2 by 4) has row totals 10,685,216 (group) and 2,618,072 (solo), which equal the sums of the four year columns. The column totals 3,311,574, 3,334,637, 3,287,407 and 3,369,670 equal the sum of each year's group and solo counts. All eight printed cell percentages reproduce. The clinician type table (3 by 4) has row totals 3,770,819 (PCP), 4,352,887 (APP) and 5,179,582 (specialty care physician). Its column totals match the year totals, and all twelve printed cell percentages reproduce. The sex table (2 by 4) has row totals 6,661,381 (male) and 6,641,907 (female). Its column totals match, and all eight printed cell percentages reproduce. The change-column percentage-point values for these categories (for example PCP minus 2.4, APP plus 5.0, male minus 3.2) also reproduce from the printed 2019 and 2022 percentages.

Values in this section are printed (counts, percentages, totals), or derived (column sums, row sums, recomputed percentages, percentage-point changes). No figure image was read for any number.

Not run. The negative binomial incidence rate ratios and their 95% confidence intervals, the quarter-level adjusted prescribing series, and the subgroup interaction estimates require the model output or the claims data, and cannot be recomputed from the printed text. The Q1 2020 incidence rate ratio of 1.056 (95% CI 1.049 to 1.062) sits on a narrow interval, so a midpoint check on it would be containment-only and it is not counted. The two supplement files were not examined. The years-of-practice rows were not included in any counted check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value is asserted. The three counted tables reproduce every printed count-sum and every year-level percentage within the one-decimal rounding interval of the printed counts, so no rounding bound was needed to reproduce a printed figure.

One printed full-sample percentage does not reproduce. Primary care physicians are printed as 28.4% of the full sample (3,770,819 of 13,303,288). The exact value is 28.345%, which rounds to 28.3%. The printed value misses the one-decimal rounding interval by 0.005 percentage points, which is less than the 0.2 point tolerance in the bundle rules, so it is reported here and not counted. The year-level PCP percentages in the same table all reproduce, and the full-sample cell is not part of any counted check.

Standardised differences. The change column for the mean (SD) rows is labelled as a standardised mean difference (Cohen's d). Using the printed 2019 and 2022 means and standard deviations, with the pooled standard deviation of those two years, several rows reproduce. The mean age row gives 0.149 (printed 0.15), the visits row 0.020 (printed 0.02), and the statins row 0.001 (printed 0.00). Other rows do not reproduce at the printed precision. The ACEi/ARB scripts row gives -0.032 (printed -0.07), the covered patients row gives -0.017 (printed -0.05), the percent female row gives -0.039 (printed -0.02), and the metformin row gives -0.012 (printed -0.04). These are not counted. The paper does not state how the standard deviation is pooled or which population the difference uses, so a different definition may account for the gap, and the bundle rules do not count a mismatch that depends on an undisclosed denominator.

## Falsification Checks & Alternative Explanations

Alternative explanations were considered for each counted table. The counts could in principle be drawn from a different denominator, for example a practice-level denominator rather than clinician-quarters. Every counted percentage reproduces using the clinician-quarter denominator printed in the table, and the same denominator reconciles all year and category totals, so the printed table is internally consistent under that reading. No denominator change between years is visible in the printed counts.

Whole-row duplication check. No row in the three counted tables duplicates another row's values across years. The male and female rows differ in every year. The primary care, advanced practice provider and specialty rows differ in every year, so no cloned-tuple finding was considered.

Discrepancies seen but not counted: the full-sample PCP percentage (28.4% against 28.345%) and the standardised differences in the change column for the ACEi/ARB scripts, covered patients, percent female and metformin rows, as described above. None is counted, for the reasons given there.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the internal arithmetic of Table 1: the year-by-category counts, their totals, and the year-level percentages printed in the table. It does not cover the regression estimates, the confidence intervals, the quarter-level trends, or the claims data, none of which can be recomputed from the printed material. The two supplement files were not opened. The verdict does not assess the study design, the choice of comparison drugs, the handling of Medicare Part D data, or the interpretation of the trends. It is a statement about whether the printed descriptive counts and percentages are arithmetically consistent with each other, and nothing more.

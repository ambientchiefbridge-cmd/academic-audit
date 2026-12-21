# Audit Report: Estimating physical activity trends among blacks in the United States through examination of four national surveys.

- Work ID: `appl-pmc6079057`
- Track: `applied-econ`
- DOI: `10.3934/publichealth.2018.2.144`
- PMCID: `PMC6079057`
- Journal: AIMS public health

## Target Work & Canonical Source Anchors

- `pmc_pmc6079057` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6079057&retmode=xml` (SHA-256: `f97a87c524bf6fbfb4d6f4bf6e8a23549b05d36ad4c59f3dbc61a7bf9f610929`)

The target is a descriptive secondary analysis by Williams, Yore and Whitt-Glover (AIMS Public Health, published 29 May 2018). It estimates the share of Black youth and adults who meet the 2008 federal physical activity guidelines, using four national surveys: the 2015 Youth Risk Behavior Survey (YRBS, sample of Black students 1,667), the 2015 Behavioral Risk Factor Surveillance System (BRFSS, Black adults 34,346), the 2011 to 2014 National Health and Nutrition Examination Survey (NHANES, Black adults 2,809) and the 2014 National Health Interview Survey (NHIS, Black adults 5,057). The canonical source is the PMC JATS XML, which the scaffold cached. The paper has three tables (Table 1 survey overview, Table 2 YRBS youth estimates, Table 3 adult estimates across the three adult surveys) and no figures. Table 3 carries the printed sample sizes used for this audit.

## Audited Claims & Verbatim Quotes

The audit tested the denominators printed in Table 3. The sample-size row reads "Sample size N 34,346 2,809 5,057", which gives the BRFSS, NHANES and NHIS totals. Each subgroup block in Table 3 then gives a count with a printed percentage of that total, for example "Age 18-24 2,164 (6.3%) 457 (16.3%) 472 (9.3%)". Those counts are unweighted sample sizes. The percentage and confidence-interval estimates in Table 3 are survey-weighted, so they were not recomputed.

The Results text describes the NHANES age pattern for men and women. It reads "the percentage of physical activity in men ages 25–44 was 66% and declined to 22% by age ≥ 65". Table 3 does not match the first figure: the NHANES men 25 to 44 estimate is printed as 54.8 (49.0–60.6), while 66.4 is the men 18 to 24 estimate. This text-to-table mismatch was not counted (see the Falsification section).

Table 2 (YRBS, youth) prints grade counts "424", "424", "423" and "387", which sum to 1,658 against a stated N of 1,667. The sex counts 837 and 821 also sum to 1,658. These youth rows were examined and recorded in the report but not run as sealed checks, because the YRBS estimates are weighted.

## Deterministic Forensic Verification

The kernel check used was `supplement_conservation` in `denominator_conservation` mode. The partition of each block was confirmed from its labels (for example the four age bands 18 to 24, 25 to 44, 45 to 64 and 65 and over, or the four census regions). Each check sets `declared_missing_or_excluded` to 0, because the paper declares no missing or excluded respondents. No declared count was inferred from a sum.

Rows run: 18 Table 3 count rows (age, education, income, employment, marital status and body mass index, by source column, plus the NHIS region block). Rows sealed as substantive, reproducing exactly: 5.

The five sealed checks are these. chk-1 is NHANES age, where 457 + 795 + 1,011 + 546 = 2,809, equal to the printed N. chk-2 is NHIS age, where 472 + 1,714 + 1,838 + 1,033 = 5,057. chk-3 is BRFSS employment, where 15,638 + 18,708 = 34,346. chk-4 is NHIS employment, where 3,013 + 2,044 = 5,057. chk-5 is NHIS region, where 680 + 864 + 3,092 + 421 = 5,057. All five verdicts are REPRODUCED_CLEAN. The values 2,809, 5,057 and 34,346 are printed; the subgroup sums and differences are derived by the kernel.

Sibling rows that fail the same conservation test were run and are listed here as required. Each row's printed subgroup counts sum below the stated N, by the gap shown:

- Age, BRFSS: 33,872 against 34,346, gap 474.
- Education, BRFSS: 34,202 against 34,346, gap 144.
- Education, NHANES: 2,625 against 2,809, gap 184.
- Income, BRFSS: 28,083 against 34,346, gap 6,263.
- Income, NHANES: 2,585 against 2,809, gap 224.
- Income, NHIS: 4,371 against 5,057, gap 686.
- Employment, NHANES: 2,807 against 2,809, gap 2.
- Marital status, BRFSS: 34,114 against 34,346, gap 232.
- Marital status, NHANES: 2,630 against 2,809, gap 179.
- Marital status, NHIS: 5,036 against 5,057, gap 21.
- Body mass index, BRFSS: 31,238 against 34,346, gap 3,108.
- Body mass index, NHANES: 2,686 against 2,809, gap 123.
- Body mass index, NHIS: 4,881 against 5,057, gap 176.

These 13 rows are not counted. Every printed percentage in these rows still reproduces against the stated N, so the printed percentages use the full N as the denominator and the unlisted respondents are present in the sample but absent from the printed categories.

Printed percentages: all 61 percentages printed beside counts in the 18 rows were recomputed as count divided by the stated N, multiplied by 100, and compared at one decimal. The largest absolute deviation was 0.0497 points, which is inside the half-unit of 0.05. No percentage row would flag under the kernel rule of more than 2 times the half-unit (0.1 point).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path the conservation test follows: the printed subgroup counts are summed, the sum is compared with the printed sample total, and the difference is either zero (sealed) or a positive or negative gap (not counted). For the five sealed rows the difference is zero, so no counterfactual value is needed to reproduce them.

For the 13 failing rows, the gap is the value that would have to be attributed to respondents outside the printed categories to make the row conserve exactly. The sizes of these gaps (2 to 6,263 respondents) are derived from the printed counts, not from any stated exclusion, and they are not used as a declared count. Whether any of them reflects a real reporting problem cannot be decided from the paper alone.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the 13 failing rows is that the surveys contain respondents who are missing, refused or answered "don't know" on the variable and who were left out of the printed categories without being shown. This would produce exactly the pattern observed, in which each printed percentage uses the full N as denominator while the category counts sum to less. The paper's methods do not state this explicitly. The methods do say that estimates were calculated "overall and within population subgroups" with 95% confidence intervals, and that weighted analysis was used.

Each sealed check cites the methods sentence "physical activity prevalence estimates and 95% confidence intervals were calculated" as its methods quote, which is the descriptive-estimates framing for Table 3.

Text-to-table discrepancies found but not counted, because they concern a stated value in prose rather than a conservation test:

- The NHANES men 25 to 44 figure in the Results text (66%) does not match Table 3 (54.8). The table value 66.4 is for men 18 to 24.
- The NHANES women 25 to 44 figure in the Results text (34%) does not match Table 3 (29.9). The value 34.3 is for women 18 to 24.
- The Results text says BRFSS and NHIS women who are married reported 42%, against 24% to 28% for women no longer married or never married. Table 3 prints BRFSS and NHIS comparators of 37.8, 41.8, 38.4 and 37.3, and the 23.9 and 29.4 values belong to NHANES.

Youth rows (Table 2): the grade counts sum to 1,658 against N 1,667, and the sex counts also sum to 1,658, a gap of 9. Grade 9 reports 47.5% with n = 424. The unweighted proportions nearest to that value are 47.4% (201 of 424) and 47.6% (202 of 424). The YRBS estimates are weighted, so GRIM is not applicable and the row was not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five denominator checks listed above. It is limited to whether the printed unweighted counts and their printed percentages conserve the stated sample sizes. It does not establish that the weighted prevalence estimates or their confidence intervals are correct: the survey design effects and replicate weights are not printed, so the confidence intervals could not be recomputed. The survey raw data were not accessed. The 13 failing rows and the text-to-table mismatches are recorded as discrepancies, not as findings, and a reviewer may decide that any of them should be counted. The Table 2 youth rows were examined but not sealed.

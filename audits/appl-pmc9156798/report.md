# Audit Report: Substantial but Misunderstood Human Sexual Dimorphism Results Mainly From Sexual Selection on Males and Natural Selection on Females.

- Work ID: `appl-pmc9156798`
- Track: `applied-econ`
- DOI: `10.3389/fpsyg.2022.859931`
- PMCID: `PMC9156798`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The article is a narrative review with new analyses. It compiles body-composition data sets (Table 1, from the Wells 2012 compilations, Pontzer et al. 2021, a new compilation of 191 samples, and NHANES 1999-2006 DEXA data), reports regression results from NHANES 1999-2006 (Table 2), and reports waist-hip and skinfold summaries from national samples (Table 3). The canonical source is the PMC JATS XML for PMC9156798, retrieved from the NCBI E-utilities endpoint, with SHA-256 `3335263890c449d91f3fd8c4469ecf1e3b9eeae5b132f704e2404195f8e6ccd8`. The cached article contains three tables and two figures. Figure images were not used for any value. The supplementary tables (Supplementary Table 1 to 3) and the supplementary figures were not retrieved. The 2013 US natality file, the NHANES III triad file, the Wells 2012 and Pontzer et al. 2021 source data, and the NHANES 1999-2006 public-use files were not retrieved, so no value that depends on individual records was recomputed.

The precheck reported no retraction, no expression of concern and no prior public scrutiny. The leads screen returned one item, an estimate printed outside its own confidence interval in Table 2, which is sealed below.

## Audited Claims & Verbatim Quotes

The audit covered every printed number in Tables 1 to 3, every number in the Results paragraphs that repeats a table value, and the count statements in the Methods section. The three sealed findings are quoted below from the cached source.

Table 2 row for total lean mass, as printed: "Total lean, kg -9.81 (-9.67, -8.92)". The Table 2 caption states a 95% confidence interval from linear regression controlling for age, race, ethnicity, height and weight, NHANES 1999-2006.

Methods sentence for the waist-hip sample: "Data for 3,878 males and 4,565 females aged 15-39 from NHANES III were used to determine sex differences in waist/hip ratio."

Table 3 row for the same measure: "*NHANES III | US | 8,080 | 15-39 | WHR". The asterisk marks new analyses.

Methods sentence for the DEXA sample: DEXA data were used for lean tissue, percent body fat, "and the ratio of leg fat to trunk fat for 5,273 males and 5,271 females aged 15-49". Table 3 row for the same measure: "*NHANES 99-06 | US DEXA | 9,359 | 15-49 | Leg/trunk".

The Results text repeats the Table 2 values as "9.8 kg more lean mass", "2.3 kg more arm muscle", "2.7 kg more leg muscle" and "4.2 kg more lean trunk mass". Each rounds to its printed table value.

## Deterministic Forensic Verification

Rows run: 9 Table 2 confidence intervals; 116 lean and fat ratio cells in Table 1 (29 rows, two sexes each, male-to-female and female-to-male); 8 WHR ratios and 14 standardized differences in Table 3; 12 subgroup conservation tests (four variables each for Wells 2012a, Pontzer et al. 2021 and NHANES 1999-2006); 2 count flows, on the NHANES III WHR sample and the NHANES 1999-2006 DEXA sample. Sealed as FINDING_CONFIRMED: 3 checks.

Sealed check 1, `chk-table2-total-lean-ci-excludes-estimate`, kernel verdict REGRESSION_CI_STAT_IMPOSSIBILITY. The printed estimate -9.81 lies outside its printed interval (-9.67, -8.92). The kernel tests containment only, because the table prints no standard error or t statistic. The other eight rows of Table 2 contain their estimates. Severity tier 2.

Sealed check 2, `chk-table3-nhanes3-whr-count-flow`, kernel verdict CLAIM_CONSISTENCY_MISMATCH. The Methods counts 3,878 and 4,565 sum to 8,443. Table 3 prints 8,080 for the same sample and measure. The gap is 363 records. Severity tier 2.

Sealed check 3, `chk-table3-nhanes-dexa-count-flow`, kernel verdict CLAIM_CONSISTENCY_MISMATCH. The Methods counts 5,273 and 5,271 sum to 10,544. Table 3 prints 9,359 for the same survey, method, age range and measure. The gap is 1,185 records. Severity tier 2.

Results within tolerance: all 58 lean ratio cells reproduce from the printed means within half-unit rounding bounds. Of 58 fat ratio cells, 44 reproduce. All 8 WHR ratios in Table 3 reproduce. The printed Table 2 intervals for the other eight rows contain their estimates. The age-band and regional count sums reproduce exactly (NHANES 3,149 + 784 + 541 + 488 + 472 = 5,434; Wells six regions = 260). These count sums are not substantive checks.

Not sealed, with reasons. Fourteen fat ratio cells in Table 1 differ from the ratio of the printed means beyond rounding: This paper (f/m 1.60 against 1.52), Foragers (m/f 0.63 against 0.66; f/m 1.64 against 1.51), Horticulturalists (m/f 0.53 against 0.54; f/m 1.95 against 1.85), Non-WEIRD (5) (f/m 1.77 against 1.75), India (f/m 1.47 against 1.45), Japan (m/f 0.64 against 0.65; f/m 1.62 against 1.54), Canada (m/f 0.65 against 0.66; f/m 1.57 against 1.52), United States (f/m 1.56 against 1.48), Europe (12) (f/m 1.58 against 1.52) and Oceana (f/m 1.47 against 1.42). No kernel mode tests a ratio of two printed means, and the paper does not state how the ratio columns were computed, so these are unsealed. The lean ratio columns for the same rows all reproduce.

The printed overall values in Table 1 for Wells 2012a, Pontzer et al. 2021 and NHANES 1999-2006 equal the unweighted mean of their subgroup rows in all 12 variables. For example, the unweighted mean of the five NHANES age bands is 56.64 for lean male and 39.80 for lean female, and the printed values are 56.6 and 39.8. Sample-weighted means of the same rows differ (for example 55.1 for lean male). The averaging rule is not stated, so the subgroup conservation tests are not sealed.

Standardized differences in Table 3 that do not reproduce. The Subscapular row prints 1.19, which equals the printed ratio in the same row. The printed means and standard deviations give 0.41 (difference 3.6, pooled standard deviation 8.69). No kernel mode tests standardized differences, so this row is unsealed. The NHANES 99-06 leg-to-trunk row prints 0.63; equal-weight pooling gives 0.69, and a pooled value of 0.63 requires about 81 to 95% weight on the female standard deviation, which the paper does not state. This row is also unsealed.

Text values that do not reproduce from the tables, not sealed. The text states that the overall lean-mass averages are 55.2 kg (male) and 40.6 kg (female). The average of the four main rows is 56.4 and 41.4, and the paper does not state which rows are averaged. The text states that Wells 2012b males are 29% heavier in lean mass, with means of 50.8 and 38.7, which give 31%. The 29% figure may be a mean of per-sample percentages, which the paper does not state. The text states that women have 9% lower waist-hip ratio across the samples. The eight printed female-to-male WHR ratios average 0.916, which is 8.4% lower. The text describes Pontzer et al. (2021) as a sample of 6,421 persons from 29 countries and, elsewhere, as a sample from 129 nations, while Table 1 prints 129 as the number of samples; the unit of the table count is not stated. Table 1 prints 5,434 for the same DEXA survey, but its age bands stop at 39, so that count is not compared with the 15-49 total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For check 1, the printed interval has a midpoint of -9.295 and a half-width of 0.375. Dividing the half-width by 1.96 gives an implied standard error of 0.191. A 95% interval centred on the printed estimate, with that standard error, would run from -10.185 to -9.435. A 99% interval around the printed midpoint, with the same standard error, runs from -9.788 to -8.802 and still excludes -9.81. The estimate is 0.515 kg from the printed midpoint, so a change of confidence level does not resolve the discrepancy. These values are derived from printed numbers. None was read from a figure.

For check 2, the Methods counts sum to 8,443. The printed Table 3 count is 8,080, which is 95.7% of the Methods total. The difference is 363 records, 4.3% of the Methods total. The Table 3 WHR means and ratios are per-row values and are not recomputed from these counts. If an exclusion of records with missing waist or hip values explains the gap, the paper would need to state it, and the stated counts would then describe the records used for the means rather than the records drawn.

For check 3, the Methods counts sum to 10,544 and Table 3 prints 9,359, which is 88.8% of the Methods total. Missing leg or trunk values could explain the 1,185 records, but the paper does not state this. The printed leg-to-trunk means are not recomputed from the counts.

## Falsification Checks & Alternative Explanations

For check 1, the alternatives tested were a 99% interval, which still excludes the estimate, and a centred interval, which shows the printed bounds are offset from the estimate by 0.515 kg. A normal reference distribution gives the same conclusion, because the residual degrees of freedom are about 22,000. A mislabelled coefficient cannot be tested, because the text quotes the same 9.8 kg estimate, which agrees with the table. The text and table agree on the estimate, and only the interval disagrees with it.

For checks 2 and 3, the alternatives are a missing-value exclusion, a different analytic subset and a separate denominator for the table row. None is stated in the text or the table note. The gap is reported as printed. The sign and size of the sex differences are not recomputed from these counts.

Several other discrepancies are reported in the list above and were not sealed, because each depends on a calculation method, population or unit that the paper does not state. These include the averaging rule behind the overall values, the ratio method behind the Table 1 fat columns, and the aggregation behind the 9% and 29% statements. A standardized difference that cannot be recomputed from printed summaries is listed with its printed and computed values rather than sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the in-text numbers that repeat them, as they appear in the cached JATS XML. The supplementary tables, the NHANES and natality source files, and the Wells and Pontzer data were not retrieved, so no value that depends on those records was recomputed, and the logistic regression results for emergency cesarean section and cephalopelvic disproportion are untested. The three sealed findings are provisional until independent review of the printed values. No finding changes the signs of the reported sex differences. The audit does not evaluate the article's theoretical argument, its literature review or its interpretation of the printed differences.

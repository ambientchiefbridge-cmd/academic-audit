# Audit Report: Relation of glycemic status with unrecognized MI and the subsequent risk of mortality: The Jackson Heart Study.

- Work ID: `nutr-pmc9119819`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2022.100348`
- PMCID: `PMC9119819`
- Journal: American journal of preventive cardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc9119819` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9119819&retmode=xml` (SHA-256: `6b937ad1822369f8689dbfb9d939e42a04b1bdf1e96c3281bb05b2291ec08ad0`)

The target is a 2022 cohort report from the Jackson Heart Study on fasting glucose groups, unrecognized myocardial infarction (UMI) on a baseline electrocardiogram, and all-cause mortality in African-American adults. The Abstract reports 5,073 participants with an electrocardiogram and fasting glucose at baseline, split into 3,233 normal fasting glucose (NFG), 533 impaired fasting glucose (IFG) and 1,039 diabetes mellitus (DM). The Results state that after excluding participants with missing data the analysed population was 4,805, and Table 1 prints the same three group sizes. The source audited is the JATS XML retrieved from PubMed Central. The publisher PDF was not retrieved, and the cached source contains no supplement files, so no supplementary table was available. The two Kaplan-Meier figures were not read numerically. Four tables are present and were checked in full.

## Audited Claims & Verbatim Quotes

The claims checked are the percentages printed beside counts in Table 1 and in the Abstract, the death percentage in the Results, the group percentages of UMI in the Results, the crude and adjusted odds ratios in Table 2, the hazard ratios in Table 4, and the mean age in Table 1 against the Abstract. Representative quotes, each extracted from the cached source:

- Table 1: "Women (%) 2094 (64%) 305 (60%) 697 (66%)"
- Table 1: "Hypertension, n (%) 1434 (46%) 371 (71%)* 837 (81%)*"
- Table 1: "Current smoker (%) 414 (13%) 69 (13%) 107 (11%)"
- Table 1: "Left Ventricular Hypertrophy (%) 270 (9%) 60 (11%) 145 (15%)*"
- Abstract: "106(2.1%) had a UMI, and 268(4.2%) had a recognized MI"
- Abstract: "1,039 (20.4%) with DM"
- Results: "During follow-up, 795 participants (15%) died."
- Table 4: "NFG Cohort UMI vs No MI 4.69 (2.85-7.25) < 0.001 2.80 (1.70-2.96) < 0.001"
- Table 4: "IFG Cohort UMI vs No MI 1.92 (0.31-6.10) 0.410 1.74 (0.28-5.63) 0.482 1.39 (0.21-5.00) 0.676"

## Deterministic Forensic Verification

The bundle holds 16 checks. Eight fail their printed value and are sealed as FINDING_CONFIRMED. Eight pass and are sealed as REPRODUCED_CLEAN. Every percentage was recomputed as count divided by denominator and rounded to the printed decimals, with half-up and half-even variants accepted. Every ratio interval was run through the log-scale midpoint test. Printed values are the counts, denominators, percentages, ratios and limits. Derived values are the exact percentages, geometric midpoints, implied count ranges, the summed group size of 4,805 and the women total of 3,096. No value was read from a figure image.

Rows run and counted from the kernel output after the final seal:

- Percentage cells run: 21 (Table 1, 12 cells; Abstract, 5 cells; Results death percentage, 1 cell; Results UMI group percentages, 3 cells). Passed: 10. Failed: 11.
- Ratio rows run through the log-midpoint test: 36 (Table 2, 12 rows; Table 4, 24 rows). Passed: 32. Failed: 1. Explained by an unstated interval method: 3.
- Subgroup weighted-mean checks run: 1 (Table 1 age row against the Abstract mean of 55.3). Passed.

Failed checks, with the printed value and the exact recomputed value:

- `chk_t1_women_pct`: NFG 2,094 of 3,233 is 64.77% (printed 64%); IFG 305 of 533 is 57.22% (printed 60%); DM 697 of 1,039 is 67.08% (printed 66%). Three of three cells fail.
- `chk_t1_hypertension_pct`: NFG 1,434 of 3,233 is 44.36% (printed 46%); IFG 371 of 533 is 69.61% (printed 71%). DM 837 of 1,039 is 80.56% (printed 81%) and passes.
- `chk_t1_smoker_pct`: DM 107 of 1,039 is 10.30% (printed 11%). NFG 13% and IFG 13% pass.
- `chk_t1_lvh_pct`: NFG 270 of 3,233 is 8.35% (printed 9%); DM 145 of 1,039 is 13.96% (printed 15%). IFG 11% passes.
- `chk_abs_group_pct`: DM 1,039 of 5,073 is 20.48% (printed 20.4%). NFG 63.7% and IFG 10.5% pass.
- `chk_abs_umi_rmi_pct`: recognized MI 268 of 5,073 is 5.28% (printed 4.2%). UMI 106 of 5,073 is 2.09% (printed 2.1%) and passes.
- `chk_results_death_pct`: 795 of 4,805 is 16.55% (printed 15%). Over the 5,073 base the value is 15.67%, which also rounds to 16%.
- `chk_t4_nfg_umi_m1`: 2.80 (1.70 to 2.96). The geometric midpoint of the limits is 2.243, and the log-scale asymmetry statistic is 1.57 (the kernel flags values from 0.35 when the intervals do not overlap). The row below it, prior MI in Model 1, prints the same upper limit, 2.96.

Passed checks: the Results UMI group percentages (1.5%, 1.5% and 4.72% from 49, 8 and 49 cases); the Table 2 ratios for IFG crude UMI (1.00), DM crude UMI (3.22), DM Model 1 UMI (2.34) and DM Model 2 UMI (2.30); the Table 4 overall UMI Model 2 ratio (2.00) and overall prior-MI Model 2 ratio (1.70); and the Table 1 age weighted mean. The age check reproduces the printed Abstract mean of 55.3 from the three group means and sizes (implied 55.297) and places the printed total SD of 12.9 inside the feasible range of 12.79 to 12.91.

The other Table 2 and Table 4 ratio rows (including the IFG Model 1 and Model 2 UMI rows and every recognized-MI row) also pass the midpoint test. They are counted in the run totals above and are not each sealed as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing percentage, the printed percentage implies a range of counts with the printed denominator. The printed count lies outside that range in every case:

- Women, NFG: 64% of 3,233 implies 2,053 to 2,085; printed 2,094.
- Women, IFG: 60% of 533 implies 318 to 322; printed 305.
- Women, DM: 66% of 1,039 implies 681 to 690; printed 697.
- Hypertension, NFG: 46% of 3,233 implies 1,472 to 1,503; printed 1,434.
- Hypertension, IFG: 71% of 533 implies 376 to 381; printed 371.
- Current smoker, DM: 11% of 1,039 implies 110 to 119; printed 107.
- LVH, NFG: 9% of 3,233 implies 275 to 307; printed 270.
- LVH, DM: 15% of 1,039 implies 151 to 161; printed 145.
- Abstract, DM: 20.4% of 5,073 implies 1,033 to 1,037; printed 1,039.
- Abstract, recognized MI: 4.2% of 5,073 implies 211 to 215; printed 268.
- Results, deaths: 15% of 4,805 implies 697 to 744; printed 795.

The sensitivity of the percentages to the denominator was tested. Using the overall analysed population of 4,805 instead of a group size, or the Abstract population of 5,073, does not reproduce any failing Table 1 cell. For the Abstract values, the 5,073 base reproduces the UMI, NFG and IFG percentages but not the recognized-MI, DM or death values. The printed count and printed denominator are the relevant pair for each failing cell, so a mismatch is a statement about that pair. No failing cell is reproduced by the printed n or by the alternative bases above.

Three more Table 4 rows are off-centre on the log scale and are not sealed: the IFG cohort UMI ratios 1.92 (0.31 to 6.10), 1.74 (0.28 to 5.63) and 1.39 (0.21 to 5.00), with geometric midpoints 1.375, 1.256 and 1.025. Only 8 IFG participants had a UMI. Profile-likelihood limits, a common option for Cox models, are off-centre in this way when events are few. For a group with d deaths, such limits are close to the ratio multiplied by the two solutions u of ln(u) - u + 1 = -1.92/d. With d = 2 this gives 0.32 to 6.0 for the crude ratio, close to the printed limits. Solving the lower and upper crude limits separately gives about 1.9 deaths each. The other Table 4 rows fit the same pattern, and the implied deaths for the overall UMI row (about 42) match the sum of the three cohorts (18, 2 and 21). The interval method is unstated and this one explains the rows, so they are not deterministic failures.

The sealed NFG row does not fit that pattern. Its lower limit implies about 18 deaths, and its upper limit would imply more than 1,000. Neither a log-scale, a linear nor a profile-likelihood interval gives 1.70 to 2.96 around 2.80.

The descriptive, Abstract and Results defects do not change the headline inferences the Abstract reports. The overall adjusted hazard ratios (2.00 and 1.70) and the crude and adjusted diabetes odds ratios (3.22 and 2.30) reproduce from their printed limits, and each keeps its printed direction and significance. The failing NFG interval (2.80, 1.70 to 2.96) lies above 1.0 whichever number is wrong, so its significance decision is unchanged.

## Falsification Checks & Alternative Explanations

The missing-data explanation was tested first. The Results state that "After excluding those with missing data, the study population consisted of 4805 participants." The three group sizes in Table 1 sum to 4,805, so the percentages in Table 1 should use those group sizes. They do not reproduce with them, so the stated exclusion does not account for the Table 1 failures. Smaller bases for single rows, such as about 3,117 for hypertension in the NFG group, would reproduce some cells, but the paper reports no item-level missing values. The NFG and DM women rows would need a base larger than the group itself.

The Abstract's group sizes sum to 4,805 while the Abstract states 5,073 participants. The difference is 268. The Results sentence above gives the missing-data exclusion as the reason for the 4,805 analysed participants, so the gap is explained by a stated exclusion and is not sealed as a finding. The number 268 also equals the recognized-MI count. The paper does not connect the two figures, and nothing in the source shows that the recognized-MI participants were excluded.

The Abstract states that "The sample was 65% female". Table 1 women counts sum to 3,096, which is 64.4% of 4,805 and 61.0% of 5,073. Neither value rounds to 65%, but the Abstract does not state the denominator, so the check is not deterministic and is listed as inconclusive rather than sealed.

The Discussion gives the UMI prevalence as 2.2%. That figure matches 106 of 4,805 (2.21%). The Abstract gives 2.1%, which matches 106 of 5,073 (2.09%). The two values use different populations, so they are reported as two values and are not treated as a contradiction.

Not tested: the p values in Table 2 and Table 4, and the "p <0.001" group comparison in the Results. The source prints no test statistic, degrees of freedom or standard error for these rows, so no kernel recomputation of the p values was possible. The other Table 1 rows (height, weight, BMI, total cholesterol, HDL cholesterol and glomerular filtration rate) print no overall value, so the weighted-mean check cannot be run on them.

The Results give the age of the overall cohort as 55 ± 12 years, while the Abstract gives 55.3 ± 12.9 and the Table 1 groups imply an SD of 12.8 to 12.9. That row is unsealed because the whole-number SD is inside the kernel tolerance.

Unsealed items, listed with their numbers: the three IFG intervals (unstated interval method); the Results SD of 12 (inside tolerance); the Abstract's 65% female (inconclusive, 64.4% of 4,805 and 61.0% of 5,073); the Abstract's 4,805 to 5,073 gap of 268 (explained by the stated exclusion); the Discussion's 2.2% (two populations, 2.21% of 4,805 and 2.09% of 5,073).

## Limitations & Scope of Verdict

The verdict covers the printed tables, text and Abstract in the cached JATS source. It does not cover the publisher PDF, the figures or any supplement, none of which were available in the cached source. The audit recomputes printed percentages and ratio intervals from printed values. It does not refit the Cox or logistic models, because no individual-level data were available in the cached source. Failing checks are stated as non-reproduction of printed values. They do not establish which value the authors intended, and they do not test the underlying data.

The kernel tests rely on the printed rounding. A percentage is treated as failing only when the exact value lies outside the printed rounding interval for every denominator the paper could state. The log-scale test uses the printed two-decimal limits. The Table 4 interval defect is reported as printed.

Nothing in this report asserts intent. The verdict is a set of reproducible arithmetic results against the printed source, and each sealed check carries its quoted source location and its recomputed value.

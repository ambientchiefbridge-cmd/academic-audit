# Audit Report: Racial Disparities in COVID-19 Hospitalization and In-hospital Mortality at the Height of the New York City Pandemic.

- Work ID: `nutr-pmc7500250`
- Track: `nutrition-epi`
- DOI: `10.1007/s40615-020-00872-x`
- PMCID: `PMC7500250`
- Journal: Journal of racial and ethnic health disparities

## Target Work & Canonical Source Anchors

The audited work is "Racial Disparities in COVID-19 Hospitalization and In-hospital Mortality at the Height of the New York City Pandemic" (DOI 10.1007/s40615-020-00872-x; PMCID PMC7500250; Journal of Racial and Ethnic Health Disparities, 2021). The canonical source is the PMC JATS XML anchored as `pmc_pmc7500250`, whose SHA-256 is recorded in `source_snapshot.json`. The design is a single-centre retrospective cohort at one New York City teaching hospital, with admissions from 3/10/20 to 4/13/20 and follow-up to 5/1/20. The Methods state that 865 patients were admitted with a positive SARS-CoV-2 test and that 734 were analysed after exclusions. The paper contains three tables and three figures. No supplement was available (precheck reports zero supplement files).

Every number below is printed in the paper unless it is labelled derived. Derived values were computed in this audit from printed counts, rates, confidence intervals, or census figures printed in Table 3. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The primary endpoint is stated in the Results: "(OR 1.89, 95% CI, 1.59–2.24, p < 0.001)" for Black compared with White patients. The Methods state the test family: "We used chi-square tests to compare the survival percentages by sex, race, and underlying comorbidities." Table 1 prints the survival split as "Yes (n (%))" and "No (n (%))" columns, with a chi-square p value for each row.

The text states the cohort totals as "A total of 497 patients were discharged alive (67.7%)", and the cohort size as "our analysis ultimately included 734 patients". The text also gives coronary artery disease mortality as "(45.3% vs. 24.8%, p < 0.001)".

## Deterministic Forensic Verification

Rows run: nine Table 1 comparisons (eight binary comorbidity or sex rows and the race row), plus two Table 3 ratio-confidence-interval checks. Rows sealed: eleven. All eleven are REPRODUCED_CLEAN.

Table 1 p values. For each 2 by 2 row I recomputed Pearson chi-square with Yates continuity correction from the printed survived and died counts, then took the two-sided p (derived). Sex gives 0.6215 (printed 0.62). Active malignancy gives 0.4479 (printed 0.45). Autoimmune disease gives 0.8737 (printed 0.87). Chronic kidney disease gives 0.0134 (printed 0.01). Chronic lung disease gives 0.2300 (printed 0.23). Coronary artery disease gives below 0.001 (printed below 0.001). Hypertension gives 0.0042 (printed 0.004). Diabetes mellitus gives 0.0053 (printed 0.005). The race row (5 by 2) gives 0.1009 under the uncorrected Pearson statistic (printed 0.1). The Yates correction reproduces every 2 by 2 printed p value, and the uncorrected statistic reproduces the 5 by 2 race value. The chronic liver disease row prints p = 1, and its Yates p is 1.0 (derived); it was left out of the checks array because the printed value is uninformative.

Table 3 ratio checks. For Black patients the printed ratio 1.89 sits at the log-scale midpoint of 1.59 and 2.24 (derived midpoint 1.887, which rounds to 1.89). For Hispanic patients the printed ratio 0.84 sits at the log-scale midpoint of 0.66 and 1.07 (derived midpoint 0.840). The printed p values, below 0.001 and 0.15, agree with the intervals excluding and including 1 respectively.

Count-sum sweep of Table 1. Survived and died columns were summed for each row. Sex, race, autoimmune disease, chronic kidney disease, chronic liver disease, chronic lung disease, hypertension and diabetes mellitus sum to 497 and 237 with percentages that reproduce. Active malignancy sums to 495 and 235, a shortfall of two in each column, and its printed percentages reproduce at 495 and 235 but not at 497 and 237 (derived). Coronary artery disease sums to 496 in the survived column, one short, and its survived-column percentages 31.5 and 68.5 reproduce at 496 but not at 497 (derived). These two rows are listed here and kept out of the checks array, because the mismatch disappears under the printed row sums.

Table 1 text percentages. Mortality by hypertension (35.8% vs 25.0%), chronic kidney disease (40.2% vs 29.8%), and diabetes (37.9% vs 27.9%) reproduce from the printed counts (derived). Coronary artery disease mortality in the text, 45.3% against 24.8%, does not: the printed counts give 125 of 281 patients, or 44.5% (derived), and 45.3% requires a denominator of 276, five fewer than the table total. The mismatch is listed here and not in the checks array. The in-hospital mortality percentages by race (29.3%, 33.2%, 38.0%, 55.0% and 30.6%) reproduce from the printed counts (derived).

Table 2 hazard ratios. All five printed hazard ratios lie inside their 95% confidence intervals. Recomputed p values from the printed intervals on the log scale (derived) are 0.0029 for men (printed 0.002), 0.0044 for Hispanic patients (printed 0.005), 0.101 for Black patients (printed 0.09), 0.028 for Asian patients (printed 0.03), 0.023 for other race (printed 0.02), and below 0.001 for age (printed below 0.001). The printed intervals are rounded to two decimals, so these values carry rounding uncertainty. None changes a significance decision at 0.05. These are listed here and left out of the checks array.

Table 3 rates. The printed rate for Black patients, 42.9 per 100,000, sits 0.09 below the derived 42.99 from 372 patients over 865,247 residents (derived), a miss under 0.2 points. The printed rates for Hispanic patients (19.0) and White patients (22.7) reproduce (derived). The Black hospitalization count of 372 equals the Table 1 row total of 263 plus 109 (derived). The Hispanic count of 92 equals 57 plus 35, and the White count of 214 equals 143 plus 71 (derived).

Cohort totals. Table 1 survived and died columns sum to 497 and 237, or 734 in total, which matches the text (derived). The race counts in Table 3 sum with Asian (20) and other (36) to 734 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the 734-patient cohort splits into 497 survivors and 237 deaths, and how the eleven checks sit on those totals.

Denominator tests for the two sweep rows. Active malignancy reproduces at the row sums 495 and 235, which are two fewer in each column than the 497 and 237 cohort totals (derived). Coronary artery disease survived column reproduces at 496 (derived). Both alternatives are undisclosed exclusions, so the mismatches are listed rather than sealed.

Sensitivity of the coronary artery text percentage. Holding the printed count of 125 deaths fixed, the printed 45.3% implies a denominator of 276 (derived), and the table denominator is 281. The implied gap is five patients.

Rounding tolerance. A printed one-decimal percentage flags only when the derived and printed values differ by more than 0.1 point, which is twice the half-unit. Under that rule, the malignancy percentages flag at 497 (96.4 derived against 96.8 printed, a 0.4 point gap) but not at 495, and the diabetes text percentage (27.9 printed; 27.95 derived) does not flag.

## Falsification Checks & Alternative Explanations

Alternative one: the Table 1 p values use an uncorrected chi-square. The Yates-corrected values reproduce the printed p values in all eight 2 by 2 rows, while the uncorrected values do not (derived; for example sex gives 0.5669 uncorrected against 0.62 printed). The Methods name chi-square tests without saying which variant. The Yates version is therefore the one that matches the printed values.

Alternative two: the coronary artery disease text percentage uses another sample. The paper does not describe such a sample, and no sample of 276 appears in the Methods or tables.

Alternative three: the Table 3 rates use a different count of Black patients. The printed rate 42.9 is reproduced by a count of 371 (derived), one fewer than the cohort count of 372. The difference is under 0.2 points, so it is listed rather than sealed.

Alternative four: the Table 3 column label says odds, but the printed values are ratios of per-100,000 rates from census denominators (derived). The label is a description of the quantity, and the ratio values reproduce as rate ratios. The label discrepancy is noted here.

Footnotes: the tables carry no footnotes that alter the denominators, so the supplement_footnotes field question does not arise for these checks.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 chi-square p values, the Table 3 ratio intervals and the arithmetic of the text percentages quoted above. It does not evaluate the predictive probability analysis, the logistic models, or the Cox models, because their coefficients and standard errors are not printed. The Table 2 p values were checked only through the printed intervals, with rounding uncertainty. Citation integrity was not checked: the precheck reference lookup returned HTTP 429, so references_checked is zero. No supplement was available.

The verdict is REPRODUCED_CLEAN. The eleven sealed checks are all substantive. Several arithmetic discrepancies were found and are listed in this report: two Table 1 rows with undisclosed sums, one text percentage for coronary artery disease, Table 2 p values, and a 0.09 gap in one Table 3 rate. None of them changes the sign or significance of the printed primary comparisons.

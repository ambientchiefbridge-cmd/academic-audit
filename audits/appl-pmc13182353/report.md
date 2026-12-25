# Audit Report: Travel Time, Access Changes and COVID-19 Testing Decisions in Vermont (BMJ Public Health, 2026)

## Target Work & Canonical Source Anchors

The target is a 2026 BMJ Public Health original research article on individual, community and structural determinants of COVID-19 testing in Vermont. It links all-payer claims to test results, county characteristics and time-varying travel times to testing sites. The source used is the PubMed Central JATS full text, DOI 10.1136/bmjph-2025-004380. The article has four tables: Table 1 gives baseline characteristics for the overall, no-test and tested columns; Table 2 gives mean travel times; Table 3 gives logit marginal effects; Table 4 gives the distribution of travel-time changes. The supplemental material was not retrieved.

![Mechanism diagram for the audit of this work](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The Table 1 header reads "Overall (n=530 108) No test (n=202 607) At least one test (n=327 501)". The age row reads "Mean (SD) 53.1 (24.89) 48.3 (25.63) 53.1 (24.24)". The travel row reads "Travel (minutes) Mean (SD) 76.9 (27.44) 77.2 (27.26) 76.7 (27.54)". The Results text reads "those who did get tested, were on average older (53.1 years vs 48.3 years)" and "those who did get a test during this 11-month period on average had a slightly shorter travel time (76.7 min vs 77.2)". The Table 3 caption reads "Coefficients represent the marginal effects; SE in parentheses". The Results text after Table 3 states that "with a 1-minute increase in travel time, the probability a person would get tested decreased by 0.000009".

The Table 3 row for counties with more than 50% Trump votes prints "-0.00085 (0.00045) (p<0.01)", "-0.00048 (0.00041) (p=0.04)" and "-0.00048 (0.00045) (p<0.01)" for the three models. The Discussion states that people in those counties "were significantly less likely to get testing".

## Deterministic Forensic Verification

Eight checks were sealed. Four are clean and four are discrepancies.

**Overall mean age (chk-3).** Table 1 splits 530 108 people into 202 607 with no test and 327 501 with at least one test. The printed mean ages are 48.3 and 53.1 years, so the overall mean must be 51.27 years. The printed overall mean is 53.1, which equals the tested-group value. The gap is 1.83 years against a maximum rounding gap of 0.1. The printed overall SD of 24.89 does reproduce from the two group means and SDs (24.89).

**County vote share above 50 percent (chk-6, chk-7, chk-8).** Table 3 prints a marginal effect, a standard error and a p value in each cell. The printed effect divided by its standard error gives z of 1.89, 1.17 and 1.07 in absolute value. The two-sided p values are 0.059, 0.242 and 0.286. With both numbers moved to the most favorable end of their rounding intervals, the p values are still at least 0.055, 0.231 and 0.276. The printed values are p<0.01, p=0.04 and p<0.01.

**Clean checks.** The overall means and SDs of the 10-minute and 30-minute bin changes reproduce from the group values (chk-4 and chk-5). The tested-group mean age (53.1) and mean travel time (76.7) match between Table 1 and the Results text (chk-1 and chk-2).

The Table 1 counts and percentages were reproduced by hand against the three column totals. They are not sealed, because the audit tool cannot bind counts printed with thousands spaces, such as 282 070. All other Table 3 cells with a nonzero standard error and a valid printed p value were recomputed by hand, and all 45 agree with print.

## Counterfactual Mechanism & Sensitivity Analysis

For the overall mean age to be 53.1 years, the no-test group mean would have to be about 53.1 as well. The Results text repeats 48.3 for that group, and the overall SD fits 48.3. The overall entry is therefore the value that disagrees with the rest of the row. An overall mean of 51.3 would reconcile it.

For the vote-share row, a p value below 0.01 needs a standard error of about 0.00033 or less for the effect of -0.00085, and about 0.00019 or less for the effect of -0.00048. The adjacent vote-share rows print standard errors of 0.00014 and 0.00015. The paper does not show whether the effect, the standard error or the p value is the misprinted number. If the effects and standard errors are correct, the vote-share result above 50 percent is not significant at the 5 percent level in any of the three models.

The travel-time result is the headline, and no sealed discrepancy reaches it. The coefficient of -0.000009 per minute gives 0.00027 for 30 minutes, which matches the text statement that the probability rises from 0.7 to 0.727 percent. Its standard error is printed as 0.00000, so its p value cannot be tested.

## Falsification Checks & Alternative Explanations

Missing data do not explain the age mean, because age is missing for only 12 people. The two groups are exhaustive and sum to the printed total.

A different test could in principle explain the vote-share p values. The Methods describe marginal effects from the Stata margins command, and the Table 3 note defines the parentheses as standard errors. The same z calculation agrees with the other 45 testable cells, so a table-wide difference in method does not explain one row.

Several other items were examined and are unsealed:

- Table 3 prints "p=42" for the 251 to 500 case category. The effect and standard error give about 0.40, which is consistent with 0.42 and a missing decimal point. The kernel does not accept a probability above 1.
- Table 1 and Table 2 print different mean numbers of travel-time changes (305.1 and 305.78 for the tested group in 10-minute bins). The text ties Table 2 to the day of the test, so the populations may differ.
- The Results text says areas with fewer cumulative cases and deaths had more testing. Table 1 prints higher mean county cases (16 583.7 against 15 404.9) and deaths (84.2 against 78.5) for the tested group.
- The Results text says a 10-minute increase in travel time would increase the probability of a test by 0.00009, while the printed coefficient is negative.
- The text gives the comorbidity effect as 0.0026 percentage points; as a probability, 0.0026 is 0.26 percentage points.

The text statement that White people were more likely to be tested is supported. By row, 53.8 percent of White and 46.3 percent of non-White people had a test, although race is missing for 90.66 percent of the sample.

## Limitations & Scope of Verdict

The verdict covers the eight sealed checks. It does not establish which printed number in each discrepancy is wrong. Seven Table 3 cells, including the travel-time and 30-minute-change coefficients, have a standard error printed as 0.00000 and could not be tested. The Table 1 p values were not recomputed, because no test statistics are printed. The number of person-days in each model is not printed; with a sample of this size the normal and t references give the same p values at two decimals. The supplemental material was not retrieved.

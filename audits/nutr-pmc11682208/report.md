# Audit Report: Prostate-specific antigen testing in the United States during 2008-2022 in relation to the US preventive services task force recommendations.

- Work ID: `nutr-pmc11682208`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-024-82821-w`
- PMCID: `PMC11682208`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc11682208` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11682208&retmode=xml` (SHA-256: `b5d4212529812fdbdde0759672ee63ce0e84494bd63287b2ac1d6fae28ab35e5`)

The paper uses Behavioral Risk Factor Surveillance System (BRFSS) data. Prevalence of PSA testing in the past year is reported for even survey years 2008 through 2020 (Table 1 regressions and Figure 1), and 2022 is excluded from the trend analysis because only four states asked the question. Table 2 and Table 3 are cross-sectional tables for men aged 40 and older in 2020. The Methods state that prevalence estimates used the survey stratum and sampling weights, and that the adjusted logistic models included age, marital status, race/ethnicity, education, household income, health care coverage and difficulty concentrating.

The integer "No." and PSA-count columns in Table 2 sum to 125,805 men and 33,027 PSA tests in every one of the six variable splits (age, race/ethnicity, marital status, education, income, coverage). These integers are treated here as unweighted counts; the paper does not state this in the table. The printed percentages are weighted and are not reproduced from those counts.

Table 3 reports the main reason for the test as odds ratios by the same variables. Figure 1 and Figure 2 were not read as numeric data for this audit.

## Audited Claims & Verbatim Quotes

Three printed adjusted odds ratios from Table 2 and Table 3 were audited, one per row below. The printed values are the odds ratio and 95% confidence limits.

- Table 2, age 55-69 (printed OR 4.4, 95% CI 4.0 to 4.8): "55-69 51,592 38 15,731 32 4.4 4.0 4.8".
- Table 2, age 70 and older (printed OR 6.5, 95% CI 5.8 to 7.2): "≥70 37,013 22 13,894 41 6.5 5.8 7.2".
- Table 3, age 70 and older, prostate problem/cancer reason (printed OR 40.2, 95% CI 31.6 to 51.2): "≥70 9.4 8.5 10.3 40.2 31.6 51.2 3.2 2.5 4.0".

Text claims that bear on the printed tables were also read:

- Results: "For example, for each two-year period over the study years PSA testing fell 8.8% (65% overall) for men aged 40–54 years."
- Results: "The decrease in PSA testing over the study years was significantly greater in those men who were never married, had less than a high school education, had less than $50,000 annual household income, and did not have health care coverage."
- Results: "Non-Hispanic Blacks and then NH Whites were most likely to take the PSA test as part of a routine exam or because of a prostate problem/cancer."

## Deterministic Forensic Verification

Rows run: 3 log-ratio midpoint checks (Table 2 age 55-69, Table 2 age 70 and older, Table 3 age 70 and older prostate problem/cancer). Rows sealed: 3. All three are REPRODUCED_CLEAN. Each is substantive because the printed intervals are wide (log-scale width above 0.05).

Computed values:

- Table 2 age 55-69: geometric midpoint of 4.0 and 4.8 is 4.38. Over half-unit rounding of all three printed values the midpoint ranges from 4.33 to 4.43, which overlaps the printed 4.4 interval.
- Table 2 age 70 and older: geometric midpoint of 5.8 and 7.2 is 6.46. Rounding range 6.41 to 6.51, overlapping the printed 6.5 interval.
- Table 3 age 70 and older, prostate: geometric midpoint of 31.6 and 51.2 is 40.22. Rounding range 40.17 to 40.28, overlapping the printed 40.2 interval.

Containment-only checks, not counted as substantive: for all 25 rows of Table 1 (APC by level), the printed "% Decrease 2008 to 2020" value lies inside the range of decline implied by the printed APC and its confidence limits, when each printed APC limit and each printed decrease is allowed its half-unit of rounding. Without that rounding allowance, several rows fall outside (for example, the health care coverage "Yes" row, APC -5 with limits -6 and -5, implies 46.0% to 52.4% against a printed 45%). Because the decrease column is not stated to be model-implied, this containment is reported only.

Overall trend (derived): from 46% in 2008 to 25% in 2020, the relative decline is 45.65%, which rounds to the printed 46%. The endpoint-implied annual rate over 12 years is -4.95%, consistent with the printed APC of -5% per year. The printed t = -14.23 and p < 0.0001 were not recomputed because degrees of freedom are not printed, and the printed CI of -5.9% to -4.5% implies a t critical value near 1.97, which is not identifiable from the methods.

Reconciliations not counted: the Table 2 count sums (125,805 and 33,027) reconcile in all six splits, but the printed weighted percentages do not reproduce from the counts. For example, 15,731 of 51,592 is 30.5%, while the printed value is 32. These reconciliations are not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the single test applied to each printed odds ratio. A log-scale Wald interval is symmetric around the log odds ratio, so the geometric midpoint of the printed limits should equal the printed odds ratio up to rounding. This check does not test the regression adjustment, the weights or the p-value, so a pass says only that the printed interval is arithmetically consistent with the printed point estimate.

Sensitivity to rounding, computed from the printed decimals: a row would be flagged only when the derived and printed values differ by more than 2 times the half-unit of the printed decimal. For the three sealed rows that tolerance is 0.1 on the 4.4 scale, 0.1 on the 6.5 scale and 0.1 on the 40.2 scale. The derived midpoints differ from the printed values by 0.02, 0.04 and 0.02 respectively, so none is flagged.

Values that would reproduce the printed odds ratio exactly for the 55-69 row would need the geometric midpoint to be 4.40. Because the limits are printed to one decimal, a midpoint of 4.40 is inside the rounding range computed above, so no counterfactual value outside rounding is required.

## Falsification Checks & Alternative Explanations

Alternative explanation for the symmetry result: the paper does not state the interval method. If the intervals were profile-likelihood intervals, they would not be exactly symmetric on the log scale, and the midpoint check would be less informative. The three sealed rows nonetheless pass symmetry, so this alternative does not change the verdict on them.

Adjustment and weighting: the printed odds ratios are weighted and adjusted for all other variables in the table. The check uses only the printed intervals, so adjustment and weighting are not tested.

Near-threshold rows not sealed: Table 2 Asian odds ratio 0.7 (95% CI 0.4 to 1.0) has a log-scale midpoint of 0.63, with a rounding range of about 0.58 to 0.69; the printed 0.7 is reachable only where the rounded midpoint lies between 0.65 and 0.69. Table 2 previously married odds ratio 0.8 (95% CI 0.7 to 0.8) has a midpoint of 0.75, with a rounding range of about 0.70 to 0.80; the printed 0.8 is reachable only between 0.75 and 0.80. Table 2 coverage "Yes" odds ratio 2.8 (95% CI 2.2 to 3.4) has a midpoint of 2.74, with a rounding range of about 2.68 to 2.79; the printed 2.8 is reachable only between 2.75 and 2.79. None of these is counted as a finding; each is feasible within rounding, and each sits at the edge of its rounding window.

Discrepancies between text and printed tables, not counted:

1. The Results describe the 8.8% decline as "for each two-year period." The overall APC of -5% per year reproduces the 46% endpoint decline only when read as an annual rate. If 8.8% is applied per two-year period across six periods, the implied decline is 42.5%, not the printed 65%. If applied per year across 12 years, it is 66.9%. The unit is not consistent between the text and the overall APC.

2. The Results state the decline was significantly greater for income below $50,000. The printed interaction F p-value for annual household income is 0.1469 (Table 1), and the level-specific difference test is not printed. The printed p-value tests the variable as a whole, so the text claim cannot be recomputed.

3. The Results state that PSA testing in the past year was greatest in non-Hispanic Blacks. The crude printed percentages are 28% for NH White and 23% for NH Black, and the adjusted odds ratio for NH Black is 1.1 against the NH White reference of 1.0. The text likely refers to adjusted odds, but the sentence does not say so.

4. The Results state that taking the test for family history was not significantly associated with marital status. Table 3 reports the unknown marital status category at OR 0.1 with 95% CI 0.1 to 0.4, which excludes 1.

5. The Table 1 "% Decrease 2008 to 2020" column is not described as model-implied. For age 40-54, APC -9 with 12 annual periods implies a decline of 67.8%, with a rounding range of 65.6% to 69.8%; the printed 65 lies just below that range. The overall row is consistent with its endpoints, so endpoint-based values may explain the gap, but this was not checked.

6. Text values for the 2008 to 2020 interval (16% from 2010 to 2012, 18% from 2016 to 2018, average 6% with range 4% to 7% for the other intervals) come from Figure 1. The figure was not read as numeric data, so these were not checked. The product of the stated values is consistent with the 46% endpoint decline within the stated ranges.

7. The COVID-19 adjustment in the Results (44% versus 46%, using an assumed 60% share) depends on 2018 and 2022 values that are not printed in the text, so it was not recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the three sealed odds-ratio checks. The runbook requires at least two substantive checks for this verdict; three were sealed, and all rest on printed intervals only.

Not audited: the adjusted odds ratios themselves, the Rao-Scott p-values, the F-test p-values in Table 1 and Table 2, the t and p-values in the Results, and the Figure 1 and Figure 2 values. The methods do not print degrees of freedom or the weighting scheme, so the sample-based tests cannot be recomputed deterministically. The No. column is treated as unweighted counts by assumption.

No supplementary files, registration records or retractions were found by precheck. No kernel-failing arithmetic was found in the audited rows. The discrepancies listed above are text-to-table descriptions and unit statements, reported for the reader and not counted as findings.

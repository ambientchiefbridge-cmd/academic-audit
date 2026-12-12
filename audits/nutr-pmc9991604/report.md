# Audit Report: Investigating the racial gap in prostate cancer screening with prostate-specific antigen among younger men from 2012 to 2020

- Work ID: `nutr-pmc9991604`
- Track: `nutrition-epi`
- DOI: `10.1093/jncics/pkad003`
- PMCID: `PMC9991604`
- Journal: JNCI Cancer Spectrum

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC9991604, cached at `.desk/cache/nutr-pmc9991604/` and recorded as source `pmc_pmc9991604` (`jats_xml`). The study is a cross-sectional analysis of non-Hispanic Black and White men aged 40 to 54 years from the Behavioral Risk Factor Surveillance System, using the even-numbered survey years 2012, 2014, 2016, 2018, and 2020. The reported analytic sample is 142,892 men. The article has four tables and one figure, and the precheck found no supplement files. The published date recorded in the metadata is 2023-01-27.

Table 1 gives unweighted counts in parentheses and survey-weighted percentages, which the table header labels as "% (No.)". The age-distribution rows of Table 1 are the only printed counts in the paper that this audit recomputed. Table 2 reports the adjusted odds ratios for the full model, Table 3 reports the race-specific odds ratios by year with between-group P values, and Table 4 reports the Black-versus-White odds ratio within each year. The Figure 1 image was not used for any value in this report.

## Audited Claims & Verbatim Quotes

The Table 1 age rows for 2012 are printed as 27.38 (9062), 32.05 (10 609), and 40.57 (13 426). The 2020 rows are printed as 30.70 (7229), 31.92 (7518), and 37.38 (8803). The 2012 and 2020 column totals are printed as N = 33 097 and N = 23 550. The adjusted race odds ratio for Black versus White men is printed as 2.11 (1.79-2.47) in Table 2. The race-specific year odds ratios in Table 3 include Black men at 2014 0.77 (0.62 to 0.96), 2016 0.51 (0.41 to 0.63), 2018 0.33 (0.27 to 0.42), and 2020 0.25 (0.18 to 0.32). The pooled Black-versus-White odds ratio in Table 4 is printed as 1.83 (1.69 to 1.98).

Each quote was extracted with `desk.py quote` and recorded verbatim in `proof.json`. The methods sentence "Weighted and unweighted baseline characteristics of study cohort stratified by survey year were shown in Table 1." is the methods quote for the two count checks. The methods sentence on the multivariable logistic regression with complex survey design is the methods quote for the four odds-ratio checks.

## Deterministic Forensic Verification

Two `contingency` checks were run on the 2012 and 2020 age distributions of Table 1, with the printed counts as the table, the printed column totals as the denominators, and the printed percentages at two decimals. The 2012 exact percentages are 27.3801, 32.0543, and 40.5656, which round to the printed 27.38, 32.05, and 40.57. The 2020 exact percentages are 30.6964, 31.9236, and 37.38, which round to the printed 30.70, 31.92, and 37.38. The counts sum to the column totals (33,097 and 23,550), and both checks returned REPRODUCED_CLEAN with no anomalies.

Four `table_ratio_and_subgroup` checks in the log-ratio CI midpoint mode were run on the race odds ratio in Table 2 and the Black-group year ratios in Table 3, plus the pooled ratio in Table 4. The check tests whether the reported point estimate sits at the geometric midpoint of the printed interval, within the rounding half-step of two decimals. The computed asymmetry values were 0.0423 for 2.11, 0.1796 for 0.33 (2018), 0.2781 for 0.25 (2020), and 0.0100 for the pooled value of 1.83, and no anomaly was raised for any of them. All four checks returned REPRODUCED_CLEAN.

The derived identity below uses the odds ratios from Tables 2 and 3 and was computed by hand. It is not one of the kernel checks in `proof.json`. If Tables 3 and 4 come from the same model, the Black-versus-White odds ratio in year t equals the 2012 race odds ratio of 2.11 multiplied by the ratio of the Black year odds ratio to the White year odds ratio. Using the printed values, the derived centers are 2.006 for 2014, 1.631 for 2016, 1.698 for 2018, and 1.465 for 2020. Propagating the half-unit rounding of each printed value gives 1.976 to 2.036 for 2014, 1.599 to 1.663 for 2016, 1.649 to 1.749 for 2018, and 1.413 to 1.519 for 2020. The printed Table 4 values of 2.01, 1.61, 1.73, and 1.46 fall inside those bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is whether the year-specific race contrasts in Table 4 can be generated from the year-specific trend contrasts in Table 3 and the race main effect in Table 2. For 2014, the derived center is 2.11 multiplied by 0.77 divided by 0.81, which is 2.006, and the printed 2.01 falls inside the propagated rounding band of 1.976 to 2.036. For 2016, the derived center is 1.631. Moving the Black 2016 trend to its lower bound of 0.505 gives 1.615, and moving it to its upper bound of 0.515 gives 1.646. The printed 1.61 falls inside the band of 1.599 to 1.663 in both cases, so the 2016 agreement is not an artifact of the choice of point within the rounding interval.

For the percentages, the exact values differ from the printed values by at most 0.0044 percentage points in the 2012 row and by at most 0.0036 in the 2020 row. These differences are fully explained by rounding to two decimals. No count in the checked rows needed adjustment to reproduce the printed percentage.

The total column of Table 1 gives 142,892 for the 40-44, 45-49, and 50-54 counts (39,519 plus 45,808 plus 57,565), which matches the printed N. The derived odds-ratio centers above are arithmetic on printed Table 2 to Table 4 values. Neither depends on the Figure 1 image.

## Falsification Checks & Alternative Explanations

A benign explanation for any mismatch between Table 3 and Table 4 would be a different reference category or a non-saturated interaction structure. The methods describe a two-way interaction between race and survey year, which is the structure the derived identity requires, so this explanation was not supported by the printed values.

The between-group P values in Table 3 (.680, .024, .018, and .012) are the one set of printed values this audit could not recompute. The P values are model-based Wald tests whose covariance between the Black and White year estimates is not printed. Treating the Black and White estimates as independent gives P values of 0.6644, 0.0265, 0.0730, and 0.0170 for 2014, 2016, 2018, and 2020. Taking the correlation between the two estimates across its full range from minus one to one gives P value ranges of 0.5110 to 0.7287, 0.0003 to 0.0821, 0.0015 to 0.1666, and 0.0005 to 0.0542. Each printed P value falls inside its range, but the ranges are wide, and the 2018 range in particular spans well past the printed value. These P values were therefore not counted in either direction.

The text states that the Black-versus-White comparisons in 2016, 2018, and 2020 are "all P < .05." The printed P values for those years are .024, .018, and .012, so the statement agrees with Table 3.

## Limitations & Scope of Verdict

The analysis is limited to what the printed text and tables allow. The survey weights and design variables were not available, so no weighted quantity was recomputed from microdata, and the percentages were checked only against the printed unweighted counts. The "Est population in millions" columns of Table 1 are weighted and were not recomputed. The four odds-ratio checks use the Table 2 race row, two Table 3 Black-group rows, and the Table 4 pooled row. These rows were selected because they are the printed point estimates with intervals that the verifier accepts as a single ratio.

The verdict is REPRODUCED_CLEAN on six checks: two contingency checks on printed Table 1 counts and four log-ratio checks on printed odds ratios. The checks confirm internal arithmetic and symmetry under rounding. They do not evaluate the regression specification, the selection of the covariates, the survey design adjustment, or the interpretation of the trends. The Table 3 P values were left out of the verdict as described above.

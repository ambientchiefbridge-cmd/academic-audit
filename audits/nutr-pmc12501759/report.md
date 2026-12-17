# Audit Report: The Associative Impact of Recreational Cannabis Use on Sinonasal Diseases.

- Work ID: `nutr-pmc12501759`
- Track: `nutrition-epi`
- DOI: `10.1002/lio2.70261`
- PMCID: `PMC12501759`
- Journal: Laryngoscope Investigative Otolaryngology (2025)

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC12501759, retrieved from the NCBI efetch endpoint and hashed in `source_snapshot.json` (SHA-256 `b613134552e2d3a2ef94165247d2e87d9927360c923ed10cd0c6676563c7a37f`). The study is a retrospective analysis of deidentified cross-sectional survey data from the NIH All of Us Research Program, with 138,582 adults who enrolled between May 2017 and July 2024 and completed the lifestyle questionnaire. Of these, 25,164 reported cannabis use in the past three months (11,910 once or twice, 2,889 monthly, 3,842 weekly, 6,523 daily) and 113,418 were lifetime never users. A second survey (COPE) contributed 7,006 respondents who described their route of use (4,535 smokers and 2,471 non-smokers).

The verifiable content is three printed tables and the Results text. Table 1 gives baseline counts and percentages by cannabis frequency. Table 2 gives adjusted odds ratios with 95% confidence intervals for chronic rhinosinusitis (CRS), allergic rhinitis (AR) and chronic rhinitis (CR). Table 3 gives counts and percentages by route of use with chi-square p values. The paper also reports a Cox hazard ratio for smokers against non-smokers (HR 0.64, 95% CI 0.27 to 1.5) that cannot be recomputed without microdata. The paper lists supplementary material; it was not analyzed. No figure values were read.

## Audited Claims & Verbatim Quotes

The headline claim is that every frequency band of use has lower odds than never use. The Results state the CRS odds ratios as "daily users 0.64 (95% CI 0.53–0.78), weekly users 0.61 (95% CI 0.48–0.77), and monthly users 0.80", the AR odds ratios as "0.64 (95% CI 0.58–0.71) for daily users" and the CR odds ratios as "0.61 (95% CI 0.47–0.79) for daily users". The matching Table 2 cells reproduce these values. The AR monthly lower bound appears as 0.58 in the Results and 0.59 in Table 2; both values are consistent with the printed odds ratio of 0.69 under rounding, so the difference is listed below as a text-to-table discrepancy.

The Results also state that "Users demonstrated significantly lower odds of AR, CRS, and CR than never users." The CRS monthly interval in Table 2 (0.62 to 1.04) includes 1.00, so the monthly CRS estimate is not significant on the printed interval. This is a statement about interpretation and is recorded below.

The Results state that 25,164 users "were matched with 113,418 never users", while the Table 2 note describes 1:3 propensity score matching. A 1:3 match would imply 75,492 controls (3 times 25,164), and Table 1 is labeled as the baseline before matching while reporting the same 113,418 never users. These are design-level statements and are recorded below.

## Deterministic Forensic Verification

I ran 98 deterministic checks and sealed 97. Of these, 92 carry a REPRODUCED_CLEAN verdict and 5 are findings. The checks cover 84 Table 2 odds-ratio cells: 81 sealed as passing, 1 sealed as a finding, 1 run but not sealed (the age 60 or older CRS cell, which fails only under a Wald-interval assumption the paper does not state), and 1 degenerate cell with interval 0.00 to infinity that has no testable midpoint. Table 1 contributes six count-and-percentage blocks for the Never, Monthly, Weekly and Daily columns (sex uses Never, Monthly and Weekly; visits uses Never, Monthly and Daily), all sealed as passing, plus three single cells sealed as findings. Table 3 contributes five blocks for non-smokers and smokers, all sealed as passing, plus one single cell sealed as a finding. The printed p values in Table 1 and Table 3 were also recomputed and reproduce (three Table 1 rows under uncorrected chi-square, and eight Table 3 rows under the continuity-corrected chi-square), but they are not sealed as kernel checks, because the kernel cannot bind the derived complement cells of a two-by-two table to cohort totals printed with thousands separators.

The five sealed findings and the one unsealed Table 2 cell are the following. All numbers below are printed or derived from printed values.

- F1, Table 1, Daily column, female count 3,876 (58.0%). The Daily sex column sums to 6,613 against a printed total of 6,523 (difference 90). The printed 58.0% implies a count between 3,781 and 3,786 (derived, rounding interval), and the column total fixes the value at 3,786, which also reproduces 58.0% (58.04%). Under the column total, the count is 3,786 and the male and other counts are unchanged.
- F2, Table 1, Once-or-twice column, COPD count 5,030 (printed 4.2%). 5,030 divided by 11,910 is 42.2%. The printed 4.2% implies a count between 495 and 506, and 503 reproduces it (4.22%).
- F3, Table 3, smokers column, female count 4,535 (printed 62.8%). The smokers' sex counts sum to 6,222 against a printed total of 4,535. The printed 62.8% implies a count between 2,846 and 2,850, and the column total with the printed male (1,685) and other (2) counts fixes the value at 2,848, which reproduces 62.8%.
- F4, Table 1, Weekly column, visits 24 or more, count 94 (printed 2.5%). The weekly visit counts sum to 3,841 against a printed total of 3,842. The printed 2.5% implies a count between 95 and 97, and 95 is the only value in that range that restores the column total. 94 divided by 3,842 is 2.45%, which rounds to 2.4.
- F5, Table 2, CR, depression, 1.19 (1.97 to 1.45). The printed lower bound (1.97) exceeds the printed upper bound (1.45), so the interval does not contain the point estimate. The geometric midpoint of the printed bounds is 1.69 (derived). If the upper bound 1.45 is correct, the lower bound that reproduces 1.19 is 0.98 (derived).
- Not sealed (formerly F7), Table 2, CRS, age 60 or older, 1.44 (1.10 to 2.34). The geometric midpoint of the printed bounds is 1.60 (derived, range 1.600 to 1.613). The lower bound that reproduces 1.44 with the printed upper bound is 0.89 (derived).

For the Table 1 and Table 3 blocks that pass, the printed percentages reproduce from the printed counts and denominators at one decimal place. The Table 1 p values for the three rows tested (sex "Other" 0.508, race "Other" 0.275, visits 24 or more 0.001) reproduce from uncorrected chi-square tests of Never against Daily. The eight Table 3 p values that reproduce do so under the continuity-corrected chi-square (for example age 40 to 60 gives 0.825 and multiracial gives 1.000). The 81 passing Table 2 cells satisfy the kernel's log-scale midpoint check at two decimal places. One of them, the CRS cell for ages 40 to 60, is not within the rounding bounds of a strict Wald midpoint (see below), but it passes the kernel's asymmetry tolerance.

Rows that sit near a rounding threshold but pass: Table 1 Daily visits 24 or more, 212 of 6,523, is 3.25004%, which rounds to 3.3; Table 1 Monthly visits 24 or more, 68 of 2,889, is 2.35%, which rounds to 2.4. Both are reported as sealed passes at the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification path](diagrams/mechanism.svg)

The diagram shows how the printed cohorts feed the three tables and which checks produced findings. For F1 through F4 the column or row totals are the most sensitive constraint. For F1 and F3 the column total is decisive: the only count that both reproduces the printed percentage within rounding and restores the printed column total is 3,786 and 2,848 respectively. For F4 the column total fixes the count at 95. For F2 no column total applies (COPD is a comorbidity indicator, not a partition), so the printed percentage alone gives a range of 495 to 506, and 503 lies inside it. None of the finding values changes the cohort sizes printed in the Results.

For Table 2, the log-scale midpoint of a Wald interval equals the printed odds ratio. The rounding half-unit at two decimals is 0.005 on each bound and on the odds ratio. Under that tolerance the depression CR interval and the age 60 or older CRS interval are not reproduced by any admissible bound values. The depression CR interval fails under any interval method, because its lower bound exceeds its upper bound. The age 60 or older CRS interval fails only if the interval is Wald-type and log-symmetric. The 81 passing cells reproduce, but the CRS cell for ages 40 to 60 is itself outside strict Wald rounding bounds, so the table does not establish one symmetric interval method for every cell.

None of the five findings touches the headline odds ratios. The CRS, AR and CR daily, weekly and monthly estimates in the Results match Table 2 except for the AR monthly lower bound discussed above. The findings sit in covariate rows, in descriptive Table 1 and Table 3 counts, or in a single Table 2 interval that is not cited in the text.

## Falsification Checks & Alternative Explanations

Each finding was rerun under the benign alternatives that the paper leaves open. For F1 through F4, no other plausible denominator reproduces the printed percentages. Using the Daily column total of 6,613 gives 58.6% for the female count, and no printed total produces 58.0% for 3,876. For F2 the Once column has an unresolved denominator, discussed below, but 5,030 is about ten times the largest value (506) that reproduces 4.2%, so the discrepancy does not depend on that denominator. For the Table 2 intervals, the paper does not state its interval method. A profile-likelihood or other non-Wald interval is asymmetric on the log scale and could contain a printed point estimate away from the geometric midpoint. F5 fails containment under any method, so it stands; a lower bound of 0.97 or 0.98 with the printed 1.45 reproduces 1.19. The age 60 or older CRS cell fails only under the Wald assumption, which the paper does not state, so it was removed from the sealed checks at review and is recorded here as an uncounted discrepancy. The CRS cell for ages 40 to 60 (1.41, 95% CI 1.22 to 1.71) has a geometric midpoint of 1.44, but the kernel's asymmetry test accepts it because the difference is about 0.28 of the standard error implied by the printed interval, so the kernel does not flag the cell.

The following discrepancies were observed and were not counted as checks. They are recorded here with the numbers that show them.

First, the Once-or-twice column does not have one consistent denominator. Its age rows sum to 11,910, but its sex, race, ethnicity, insurance and visit rows sum to 11,892 (18 fewer). The printed percentages in the non-age rows reproduce against 11,892 and not against 11,910; for example, female 7,222 printed at 60.7% gives 60.73% of 11,892 and 60.64% of 11,910. The age rows reproduce against 11,892 as well (4,599 gives 38.67% against 38.61% of 11,910). The 18 excluded people are not disclosed. Because the percentages reproduce under 11,892, this is recorded as an undisclosed denominator and not as a sealed finding.

Second, the Table 3 comorbidity percentages do not reproduce against the printed group sizes. For all 14 non-smoker comorbidity rows, the printed percentage reproduces at one decimal against a denominator of 2,576 (derived), not 2,471. For the smoker column, all 14 rows reproduce at one decimal against a denominator of 4,698 or 4,699 (derived), and 10 of the 14 also reproduce against 4,705. The paper does not state a denominator for these rows. The comorbidity rows in Table 3 are therefore not reproducible from the printed group sizes.

Third, the Table 3 p values for those comorbidity rows do not reproduce exactly. For example, hypertension prints p = 0.756 and the continuity-corrected chi-square against 2,471 and 4,535 gives 0.850. Obesity prints 0.757 against 0.834, and type 2 diabetes prints 0.500 against 0.545. The significance decision at alpha 0.05 matches the printed value for all 11 comorbidity rows under the continuity-corrected test. The female row prints p = 0.285, while the continuity-corrected chi-square using the 2,848 implied count gives 0.185; the male row reproduces at 0.198. The female and male rows of a binary variable should share the same test once the other category is counted, so the female value is not explained by the printed counts.

Fourth, the AR monthly lower confidence bound is 0.58 in the Results and 0.59 in Table 2. The printed odds ratio 0.69 is consistent with either value under rounding, so this is a text-to-table difference of 0.01.

Fifth, the Results describe the CRS monthly odds ratio of 0.80 without a confidence interval, while the printed Table 2 interval includes 1.00. The sentence describing lower odds of AR, CRS and CR for all users therefore covers a CRS monthly estimate whose printed interval does not exclude 1.

Sixth, the design counts do not fit the stated matching. A 1:3 match implies 75,492 controls, while the paper reports 113,418 matched never users. Table 1 is labeled as the cohort before matching and reports the same 113,418.

Seventh, the Cox hazard ratio for smokers against non-smokers cannot be recomputed from printed quantities, and the Wald tests for dose-response differences are described without printed results.

Eighth, the Table 2 age row labels "18-40" for the reference category, while Table 1 uses "18-39." Two Table 2 intervals use a comma in place of the separating dash, and the "Other" sex row in the CR column reads 0.00 (0.00 to infinity), which is degenerate.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS XML only. The paper's supplementary tables were not analyzed, so any value that the supplement may define is outside scope. No microdata are available, so the Cox hazard ratio, the propensity-score model, and the dose-response Wald tests were not recomputed. Four of the five findings concern single printed cells that are inconsistent with their printed totals or percentages, and in each case the printed percentage and the surrounding cells imply one different count (3,786, about 503, 2,848 and 95). They do not change any headline odds ratio. F5 is an inverted interval that fails under any interval method. The age 60 or older CRS interval is not counted, because its mismatch depends on an interval method the paper does not state. The overall verdict is FINDING_CONFIRMED with the findings marked as not affecting the headline. The precheck output listed no retracted references and no prior-scrutiny notice, and no prior_scrutiny entry was added.

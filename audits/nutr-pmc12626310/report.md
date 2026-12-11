# Audit Report: Association between cigarette smoking status, intensity, and cessation duration with long-term incidence of nine cardiovascular and mortality outcomes: The Cross-Cohort Collaboration (CCC).

- Work ID: `nutr-pmc12626310`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1004561`
- PMCID: `PMC12626310`
- Journal: PLoS medicine (2025)

## Target Work & Canonical Source Anchors

The target is a pooled cohort analysis of cigarette smoking status, intensity and cessation duration with nine cardiovascular and mortality outcomes, drawn from 22 cohorts in the Cross-Cohort Collaboration tobacco dataset. The canonical source is the PMC JATS XML record `pmc_pmc12626310`, cached as `PMC12626310_fullText.xml`, pinned by SHA-256 in `source_snapshot.json`. Table 1 reports baseline characteristics by conventional cigarette status with column totals of 158,688 never, 119,049 former and 46,125 current smokers, which sum to 323,862. The Results text states a total analytic sample of 323,826 and gives status counts that do not match Table 1 (discussed below). Tables 2 and 3 report events, age-adjusted rates and hazard ratios for men and women, Table 4 reports cigarettes-per-day categories, and Table 5 reports hazard ratios by enrollment year.

This audit recomputes only quantities the paper prints. It does not recompute the age-adjusted incidence rates (person-years are not printed), the Cox models, the pack-year per-10 estimates in the supporting tables, or any figure. No value in this report was read off a figure image; the six figures were not used.

Every number below is printed in the paper (printed), derived by the audit from printed counts or statistics (derived), or produced by a deterministic verifier in `tools/forensics/` (computed).

## Audited Claims & Verbatim Quotes

Table 1 claims the categorical counts and percentages for each status column, the age mean and SD for each status, and the female counts. The printed female row reads "Female N (%) 131,291 (82.74) 88,896 (74.67) 25,791 (55.92)." The Results text claims an overall mean age of 59.7 (SD 11.9) and that 76% were women. The Results sentence states "The total analytic sample size was 323,826" and "A total of 46,125 (14.08%) individuals reported current smoking, 119,049 (36.4%) were never smokers, and 158,652 (49%) were former smokers." The Table 1 footnote reads that continuous variables are presented as means (standard deviations) and categorical variables as percentages, which is the methods anchor for the Table 1 checks.

The hazard-ratio claims are the model-2 estimates for current smoking that the Results text repeats from Table 2 (men, MI: "1.70 (95% CI [1.58,1.82])"), Table 3 (women, heart failure: "2.09 (95% CI [1.97,2.22])"), and Table 4 (all-cause mortality, 16 to 20 cigarettes per day: "2.75 (2.67, 2.83)"). The statistical-analysis sentence "Baseline variables were utilized to conduct adjusted Cox proportional hazards models" is the anchor for the hazard-ratio checks.

## Deterministic Forensic Verification

Six checks were run and all six returned REPRODUCED_CLEAN.

Check one pools the three Table 1 age subgroups (n = 158,688, 59.81 (12.44); n = 119,049, 62.05 (10.01); n = 46,125, 53.19 (12.1)). The implied weighted mean is 59.69 (printed 59.7), and the pooled SD range is 11.84 to 11.96, which contains the printed 11.9. The verifier reports no anomaly when the Table 1 subgroup total of 323,862 is used.

Check two is a contingency test of female counts by status, with the male counts derived by subtraction. The printed percentages reproduce exactly: 131,291 of 158,688 is 82.735% (printed 82.74), 88,896 of 119,049 is 74.672% (printed 74.67), and 25,791 of 46,125 is 55.915% (printed 55.92). The three counts sum with the male counts to 323,862, and the verifier reports the margins as consistent.

Check three is a percentage-feasibility test across all 17 categorical rows of Table 1 and all three status columns, 51 printed percentages in total. Each printed value is reproduced to two decimals as the printed count divided by the printed column N. The race and education rows do not sum to their column N; the residuals are 281, 174 and 61 for race and 2,262, 1,232 and 1,179 for education across Never, Former and Current. The check tests each percentage against its own count, so these residuals do not affect the result.

Checks four to six are log-scale confidence-interval midpoint tests, one for each of three hazard ratios. For the model-2 men MI estimate (1.70; 1.58 to 1.82), the geometric midpoint is 1.696, which prints as 1.70. For the model-2 women heart-failure estimate (2.09; 1.97 to 2.22), the midpoint is 2.091. For the Table 4 all-cause 16 to 20 cigarettes-per-day estimate (2.75; 2.67 to 2.83), the midpoint is 2.751. Each of the three was included as a separate check. A sweep of all 405 printed hazard-ratio cells in Tables 2 to 5 found none whose log-scale midpoint falls outside its rounding bounds. That sweep is a computed observation and is not counted as a separate check.

Several items were observed but not counted toward the verdict.

First, the Results text states a total analytic sample of 323,826. The Table 1 subgroup sum is 323,862, a difference of 36. The verifier reports a subgroup N-sum mismatch when the text total is used.

Second, the Results sentence gives "119,049 (36.4%) were never smokers, and 158,652 (49%) were former smokers." Table 1 prints Never N = 158,688 (49%) and Former N = 119,049 (37%). The text therefore assigns the Table 1 former count to never smokers and uses a never count 36 below Table 1. The text's 36.4% does not match 119,049 divided by either 323,826 (36.76%) or 323,862 (36.75%). The current-smoker share in the text, 14.08%, does not match 46,125 divided by either total (14.24%).

Third, the Table 1 triglyceride cells print a median equal to one IQR bound in three of three columns (106 (106-153), 118 (84-118), 122 (122-179)). Ties could produce this, so it was not counted.

Fourth, the Table 4 per-category counts sum to 43,476 (1,423 + 4,864 + 8,552 + 2,779 + 14,032 + 11,826), against a Table 1 current-smoker total of 46,125. The 2,649 difference may reflect missing cigarettes-per-day data, but no footnote states this, so it was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each percentage in Table 1 pins its count tightly at these column sizes, so the percentage check is sensitive to any single-count change. The age pooling is sensitive to the total sample: the Table 1 subgroups reproduce 59.7 (11.9) only with the Table 1 total of 323,862, and the 36-person gap in the Results total is the only input that breaks the pooling check. The hazard-ratio midpoint checks are sensitive to rounding only at the third decimal, and the printed midpoints are within 0.01 of the printed ratios.

## Falsification Checks & Alternative Explanations

The falsification anchor is the Table 1 footnote for the Table 1 checks and the Cox-model sentence for the hazard-ratio checks. The main alternative explanation for the Results-text discrepancies is a transcription error between the text and Table 1, or a data cut that differs by 36 participants between the text and the table. The Table 1 percentages and the age pooling both agree with the 323,862 total, so the table is internally consistent while the text is not. The label swap between never and former counts is not explained by rounding, and the 36.4% figure matches neither total, so the simple rounding alternative does not account for the text values.

A second alternative is that the Table 1 race and education rows are non-exhaustive and the text counts include an unlisted category. The residuals are computed above; they do not account for the 36-person gap, because the gap is in the status totals, not within a row.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on six checks. It states that the printed Table 1 counts and percentages, the pooled age summary, and three hazard-ratio intervals are arithmetically consistent. It does not verify the Cox models, the age-adjusted rates, the pack-year and cessation-duration analyses, the supplementary tables, or the figures. Person-years were not printed, so incidence rates could not be recomputed. The supplementary files were not available in the cached bundle.

The Results-text discrepancies (the 323,826 total, the never and former label swap, and the 36.4% and 14.08% shares) are reported above and were not counted. They are the reason this paper should go to human review rather than straight to submission. This report does not infer why the text and table differ and does not characterise the authors' intent.

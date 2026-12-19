# Audit Report: Identifying Predictors of Psychological Distress During COVID-19: A Machine Learning Approach.

- Work ID: `psyc-pmc7682196`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2020.586202`
- PMCID: `PMC7682196`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited work is "Identifying Predictors of Psychological Distress During COVID-19: A Machine Learning Approach" (DOI 10.3389/fpsyg.2020.586202; PMCID PMC7682196; Frontiers in Psychology, published 2020-11-05). The canonical source is the PMC JATS XML anchored as `pmc_pmc7682196`, whose SHA-256 is recorded in `source_snapshot.json`. The Methods describe a cross-sectional online Qualtrics survey with data collected between March 25 and April 22, 2020. Consent was given by 3,192 people, and the analysed sample is the 2,787 who proceeded beyond the demographic section (Methods). The paper contains four tables and six figures. Only the printed tables were used for arithmetic in this audit. No value was read off a figure image, and no supplementary file was available (precheck reports zero supplement files).

Every number below is printed in the paper unless it is labelled derived. Derived values were computed from printed counts, means, standard deviations, or sample sizes using the stated formulas. Percentages were recomputed against the stated sample of 2,787 unless another denominator is named.

## Audited Claims & Verbatim Quotes

The main claim checked here is the internal arithmetic of the demographic and group tables. The stated sample is given in the Methods as follows: "Only those participants who proceeded beyond the demographic portion of the survey ( N = 2,787) were included in this study."

Table 1 prints the socioeconomic class distribution as: "Socioeconomic class Lower class 247 (7.7) Lower middle class 631 (19.8) Middle class 1,374(43.0) Upper middle class 258 (23.7) Upper class 104 (3.4)".

The Methods define the three groups used for the socioeconomic analysis: "Group 1 consisted of 'lower class' and 'lower middle class' combined; Group 2 included 'middle class' as its own category; and Group 3 was 'upper middle class' and 'upper class' combined."

The only missing-data exclusion the Methods describe is: "responses from 551 individuals were removed because they had more than 10% missing data in the remainder of the survey. ... The subsequent results are based on responses from the remaining 2,236 participants."

Table 2 prints the symptom categories as: "No significant symptoms 1458 (52.3) Anxiety symptoms only 129 (4.6) Depression symptoms only 195 (7.0) PTSS only 120 (4.3) ... Anxiety + depression + PTSS 525 (18.8)".

## Deterministic Forensic Verification

Rows run: nine count-sum partitions drawn from Table 1 and Table 2 (the Table 1 Race block was excluded from this test, see below). Rows sealed: four. One is a finding (chk-1) and three are clean (chk-2 to chk-4).

Finding chk-1, Table 1 socioeconomic class, kernel `supplement_conservation` (denominator_conservation). Main-text N 2,787; subgroup counts 247, 631, 1,374, 258 and 104; declared missing or excluded 0. The counts sum to 2,614, which is 173 short of 2,787 (derived). The printed percentages sum to 97.6 (derived). Recomputed at 2,787, the percentages are 8.9, 22.6, 49.3, 9.3 and 3.7 (derived), against printed values of 7.7, 19.8, 43.0, 23.7 and 3.4. All five rows miss their printed value by more than the 0.1-point flag width (derived), and the upper middle class row misses by 14.4 points (derived).

Clean checks, all Table 1 or Table 2 partitions whose printed percentages reproduce at 2,787:
- chk-2, Table 2 symptom categories: eight counts sum to 2,787; all printed percentages reproduce at one decimal (derived).
- chk-3, Table 1 "Know someone diagnosed with COVID-19": 927 + 1,860 = 2,787; 33.3 and 66.7 reproduce (derived).
- chk-4, Table 1 "Know someone who has died of COVID-19": 199 + 2,588 = 2,787; 7.1 and 92.9 reproduce (derived).

Sibling sweep of Table 1, run on every partition variable as the brief requires. Each failure is listed here and is not in the checks array.
- Socioeconomic class: fails (sealed as chk-1).
- Gender: counts 2,268 + 470 + 48 = 2,786, one short of 2,787. All three percentages reproduce at both 2,787 and 2,786 (derived), so the one-respondent gap cannot be resolved from the printed percentages.
- Education: counts sum to 2,786, one short of 2,787. All seven percentages reproduce at 2,786 and at 2,787 (derived).
- Marital status: counts sum to 2,786, one short of 2,787. All four percentages reproduce at 2,786 and at 2,787 (derived).
- Age: counts sum to 2,787. The 233 count prints 8.3 but recomputes to 8.36, a miss of 0.06 points (derived), which is inside the 0.2-point band.
- Country: counts sum to 2,787 including a Missing row of 14. The 1,931 count prints 69.2 against a derived 69.28, and the 66 count prints 2.3 against a derived 2.37. Both misses are under 0.1 points (derived).
- Race/ethnicity: the block is multi-select and its counts sum to 2,781, so it is not a partition and was excluded from the conservation test.

Table 2 has no printed total row. Its eight categories were checked against the stated 2,787 and sum exactly to it.

Table 3 (means, SDs, N by gender) and Table 4 (post hoc comparisons) print Cohen's d values. No kernel mode in this repository recomputes d from means and SDs, so these values are listed here and not sealed. Using pooled-SD Cohen's d from the printed M, SD and N (derived), the recomputed Table 4 values are anxiety G1 vs G2 0.318 (printed 0.08), anxiety G1 vs G3 0.441 (printed 0.11), depression G1 vs G2 0.390 (printed 0.10), depression G1 vs G3 0.568 (printed 0.14), and PTSS G1 vs G2 0.245 (printed 0.06). For Table 3, male vs female depression recomputes to -0.317 (printed -0.08) and male vs female anxiety to +0.221 (printed -0.09), so the printed sign also differs for anxiety. The Table 4 group sizes sum to 2,063 (anxiety), 2,722 (depression) and 2,586 (PTSS), which match the denominators implied by the reported ANOVA degrees of freedom F(2, 2060), F(2, 2719) and F(2, 2583) (derived).

Cross-table check, listed only. Table 1 gives 258 + 104 = 362 people in Group 3. Table 4 gives Group 3 sizes of 600 (anxiety), 771 (depression) and 731 (PTSS). A subgroup analysed in Table 4 cannot exceed the Table 1 count for the same group, so the two tables cannot both describe the same Group 3 population as printed (derived comparison). No kernel mode in this repository tests a subset against a total, so this stays in the report.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the socioeconomic class counts summing to 2,614 against the stated 2,787 and the printed percentages sitting beside the counts they do not reproduce.

Benign denominators tested for chk-1. The stated N of 2,787 fails (above). The sum of printed counts, 2,614, also fails: 247 / 2,614 gives 9.5 against a printed 7.7, and the other rows fail similarly (derived). The post-exclusion N of 2,236 from the Methods also fails, since 247 / 2,236 gives 11.0 (derived). An exhaustive search of integer denominators from 2,000 to 3,499 found none that reproduces four or more of the five printed percentages (derived). The check therefore fails under every plausible denominator tested.

Rounding bounds (derived). A printed one-decimal percentage p is consistent with a true share in [p - 0.05, p + 0.05). At 2,787 those shares imply counts of 214 to 215 (lower class), 551 to 553 (lower middle), 1,198 to 1,199 (middle), 660 to 661 (upper middle) and 94 to 96 (upper class). The five implied counts sum to between 2,717 and 2,724, which is still short of 2,787. The printed percentages therefore do not point to one consistent set of counts. The printed counts do not match the implied counts in any row. The upper middle class row is the largest gap, with 258 printed against 660 to 661 implied.

Group sizes in Table 4 lie closer to the percentages than to the printed counts. Group 1 is 878 by printed count against 754 in Table 4 (depression) and about 766 by percentage (derived). Group 3 is 362 by printed count against 771 in Table 4 (depression) and about 755 by percentage (derived). These are descriptive comparisons and do not establish which number is correct.

Sensitivity threshold. Applying the kernel tolerance of two half-units, a one-decimal percentage flags only when derived and printed values differ by more than 0.1 point (derived). Under that rule the socioeconomic class rows flag and the Age, Country and Table 2 percentages do not.

## Falsification Checks & Alternative Explanations

Alternative 1: undisclosed missing answers to the socioeconomic item. This would produce a gap of 173 respondents (derived). The only exclusion the Methods disclose is the 551 respondents removed for more than 10% missing data, and that removal is described as applying to the subsequent results, leaving 2,236. Neither 551 nor 2,236 matches the 173 gap or the 2,614 row total (derived). The Table 1 socioeconomic row has no missing category, unlike the Country row, which prints a Missing row of 14.

Alternative 2: a different denominator. The denominator tests above do not reproduce the printed percentages, so this explanation does not account for the printed percentages.

Alternative 3: the Table 1 counts are correct and the percentages were computed on a different sample. The printed percentages for the lower, lower middle and middle classes are consistent with a total of about 3,190 (derived), a sample the Methods do not describe. The paper states no such sample.

Footnotes: Table 1 has no table footnote. The footnote for Table 4 describes the group definitions only. The supplement_footnotes_checked field is therefore set to true for the absence of any footnote explaining the gap.

Other falsification observations that did not enter the checks array. The Table 3 significance footnote states p < 0.001 for all gender differences. The test is named as one-way ANOVA in the text, but the F statistics for gender are not printed, so that statement could not be tested. The precheck reference-level citation check returned HTTP 429, so no citation integrity result is reported here.

## Limitations & Scope of Verdict

This verdict covers only the internal arithmetic of the four printed tables and the Methods sentences quoted above. It does not evaluate the survey instrument, the random forest model, the sampling method, or the discussion. Figures were not used for any number. No supplement was available, and no PubPeer or retraction record was found by precheck.

The verdict is FINDING_CONFIRMED with headline_finding_impact set to unclear and severity tier tier2_table_arithmetic. The impact is unclear rather than does-not-affect because Table 4 reports socioeconomic group comparisons whose group sizes cannot be reconciled with Table 1 as printed. Whether the socioeconomic results change depends on which group sizes are correct, which the paper does not resolve.

Four checks were sealed, one of them a finding. Several discrepancies were noted but not sealed: the Cohen's d values in Tables 3 and 4, the one-respondent gaps in the Gender, Education and Marital status rows, and the Table 4 Group 3 subset that exceeds its Table 1 total. None of those has a kernel mode in this repository.

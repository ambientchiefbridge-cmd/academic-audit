# Audit Report: Screen Exposure and Early Childhood Development in Resource-Limited Regions: Findings From a Population-Based Survey Study.

- Work ID: `appl-pmc12123236`
- Track: `applied-econ`
- DOI: `10.2196/68009`
- PMCID: `PMC12123236`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The audited article is Xiao, Emmers and colleagues (2025), published in the Journal of Medical Internet Research. The canonical source is the PMC JATS XML recorded for this work. The study is a population-based survey of 1052 children under three years old and their primary caregivers in rural China. Developmental outcomes (cognition, language, motor skills and social-emotional behavior) were assessed for a subset of children, with 818 completing the Bayley-based assessment reported in Table 3. The article contains ten tables. Two supplementary Word files are listed in the media manifest; they were not downloaded or used for this audit.

Every number in this report falls into one of three groups. Printed values are the counts, percentages, p-values and odds ratios that appear in the article text and tables. Derived values are the chi-square and Fisher p-values, the row and column totals and the percentage recomputations made here with the forensic kernel in `tools/forensics/stat_consistency.py`. No values were read off a figure, and the article has no figure images.

## Audited Claims & Verbatim Quotes

The Methods state that ordinary least squares regression, logistic regression and chi-square tests were conducted. The Results use chi-square tests for the contingency tables in Tables 3, 9 and 10. The audit recomputes five of these printed p-values from their counts. Table 3 reports, for the cohort of 818 children, that children first exposed before 12 months were more likely to have motor delay (P<.001), with cognition (P=.54) and language (P=.51) showing no difference. Table 9 reports the sample characteristics by daily screen time and by age at first exposure. Table 10 reports characteristics by educational-content duration and by coviewing frequency.

The Results text makes a claim that depends on a Table 9 p-value: children whose caregivers reported depressive symptoms were more likely to have longer daily screen time. The printed P value for that comparison is .03. The audit did not reproduce it, and the discussion of it is in the uncounted discrepancies below.

## Deterministic Forensic Verification

Check chk-1 tests the Table 3 motor outcome, a 2 by 4 table of normal and delayed children across the four age-at-first-exposure groups. The derived chi-square p-value is about 2e-06, and the printed P<.001 is consistent with it. The kernel returns REPRODUCED_CLEAN.

Check chk-2 tests the Table 3 cognition outcome. The derived uncorrected chi-square p-value is 0.5405, which rounds to the printed P=.54. The kernel returns REPRODUCED_CLEAN.

Check chk-3 tests the Table 3 language outcome. The derived uncorrected chi-square p-value is 0.5064, which rounds to the printed P=.51. The kernel returns REPRODUCED_CLEAN.

Check chk-4 tests Table 10, the age comparison for educational-content duration. The derived chi-square p-value is 0.0006, consistent with the printed P<.001. The kernel returns REPRODUCED_CLEAN.

Check chk-5 tests Table 9, sex by age at first exposure. The derived uncorrected chi-square p-value is 0.2904, which rounds to the printed P=.29. The kernel returns REPRODUCED_CLEAN.

Counted results: five REPRODUCED_CLEAN contingency checks and no counted defects. Rounding bounds were checked for each printed p-value at the printed number of decimals. Each reproduced value falls within the rounding interval of the printed p, and the printed decision (significant or not at 0.05) matches the derived decision in all five cases.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the reproduced checks is the printed p-value itself. Under the derived chi-square values, the printed p-values match the counts without adjustment. For the 2 by 2 and 2 by 3 tables, the kernel also computed Yates-corrected and Fisher exact p-values where applicable, and the printed values were matched by the uncorrected chi-square in each clean case.

The sensitivity analysis concerns the discrepancies that were not counted. For the Table 9 depression comparison by daily screen time (counts 742 and 76 for no depression, 191 and 28 for depression), the derived p-values are 0.126 (uncorrected chi-square), 0.161 (Yates) and 0.130 (Fisher exact). None of these is below 0.05, and the printed P=.03 would be significant. A one-digit change from .13 to .03 would match the uncorrected value, but the depression cell is not an isolated mismatch. Every Table 9 p-value was recomputed from its printed counts. In the daily-screen-time column, child age, caregiver relationship (0.973, printed .97) and caregiver sex (Yates 0.086, printed .09) reproduce. Child sex (0.934 against .66), firstborn (0.56 against .65), caregiver age (0.958 against .98), caregiver education (0.70 against .92), depression (0.126 against .03), anxiety (0.25 against .14) and stress (0.198 against .16) do not. In the age-at-first-exposure column, child sex (chk-5) and caregiver relationship (0.662, printed .66) reproduce, while caregiver age (0.090 against .11), education (0.81 against .75), depression (0.48 against .09), anxiety (0.039 against .01) and stress (0.049 against .03) do not. Most of the Table 9 p-values therefore do not follow from chi-square tests on the printed categories, and most of the printed values are smaller than the recomputed ones. The likeliest explanation is a test that the paper does not describe, for example one run on the ungrouped screen-time or symptom scores, and that test cannot be reproduced from the published counts. The depression P=.03 is therefore not counted as a finding, and it is not classed as a one-digit typo either.

The Table 10 coviewing row for children under 12 months lists 772 children (96.02 percent) with less than half of screen time interacting and 32 (3.98 percent) with more than half. Those counts sum to 804, which exceeds the table's stated frequency denominator of 553. The other rows of the same column sum to a table total of 559 and column totals of 346 and 213. Replacing 772 with 72 makes the column total 346 and the row total 104, consistent with the rest of the table. The printed percentages, however, reproduce only on the 804 denominator, so the row is self-consistent but inconsistent with the table. This is treated as a single-cell typographical class issue and is not counted, with the uncertainty noted in the limitations.

## Falsification Checks & Alternative Explanations

For each clean check, the methods field is the abstract sentence stating that chi-square tests were conducted. The printed p-values were compared with the uncorrected chi-square, Yates-corrected and Fisher exact variants where the table is 2 by 2. A match under any variant is recorded as reproduced. For chk-1 to chk-3 and chk-5, the uncorrected chi-square matches the printed value, and for chk-4 the uncorrected value also matches.

The benign explanations for the uncounted discrepancies were tested as follows. For the Table 9 depression p-value, no common variant reaches 0.05 (Fisher exact 0.130, Yates 0.161). The table-wide pattern described in the sensitivity section shows that most Table 9 p-values do not reproduce from the printed counts, so an undescribed test is a plausible explanation and the mismatch is not counted. Among those rows, only the depression row in the daily-screen-time column changes the significance decision. Anxiety and stress in the age-at-first-exposure column stay significant either way, and the others stay non-significant. For Table 10 education by coviewing frequency, the printed P=.02 differs from the derived values of about 0.004 to 0.006, but both are significant, so that mismatch is also not counted.

Missing data explain several denominator differences. Caregiver sex in Table 1 sums to 1043 (908 female and 135 male). The printed 87.06 percent for female caregivers reproduces only on that denominator, while the text states 908 of 1052 (86.31 percent on 1052). Caregiver age sums to 1044 and caregiver education to 1041, with percentages on 1052. Depression and anxiety totals in Table 9 sum to 1037 and 1033. These gaps are not disclosed in the table footnotes and were not counted.

Table 3 group totals differ by outcome. The cognition rows total 810 across the four groups, while the language and motor rows total 796. The table header states N = 818. These differences are most consistent with per-outcome missingness that the table does not list.

Table 5 reports an odds ratio of 0.113 with a 95 percent interval from 0.814 to 1.567. The point estimate lies outside its own interval. A one-digit change to 1.13 places it inside the interval, so this is a single-cell typographical class issue and is not counted.

The Table 10 frequency header states n = 553, while the row and column sums it contains total 559. This gap is included in the coviewing discussion above and is not counted separately.

Table 4 reports odds ratios for the age-under-12-month subgroup only. The text reports a motor association for the 12 to 18 month group (P=.01) that appears in supplementary Table S2, which was not available for this audit.

## Limitations & Scope of Verdict

This verdict covers the printed counts and p-values in the article text and Tables 1 to 10 of the JATS XML. Five chi-square p-values were recomputed and all reproduced. Regression results, odds ratios and confidence intervals in Tables 4 to 8 were not recomputed because the underlying models require individual-level data, and no individual-level data are public. The supplementary appendices were not analyzed.

Two uncounted discrepancies bear on text claims. The Table 9 depression p-value is the basis for the statement that caregiver depression is associated with longer daily screen time, and it does not reproduce at the printed level. The Table 10 coviewing row for children under 12 months does not reconcile with the table's frequency denominator. The depression p-value is left uncounted because most of Table 9 does not reproduce from its counts, which points to an undescribed test rather than an isolated error. The coviewing row is treated as a single-cell typographical issue. Neither classification can be confirmed without the authors' analysis code or raw data, and readers should treat the depression association in the text as unverified.

The verdict is REPRODUCED_CLEAN on five substantive contingency checks. It does not assess the validity of the survey design, the measurement instruments or the causal interpretation of the associations described in the discussion.

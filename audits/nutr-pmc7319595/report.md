# Audit Report: Online Health Information-Seeking Among Older Women With Chronic Illness: Analysis of the Women's Health Initiative.

- Work ID: `nutr-pmc7319595`
- Track: `nutrition-epi`
- DOI: `10.2196/15906`
- PMCID: `PMC7319595`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The target paper is a cross-sectional analysis of 72,806 women aged 65 years and older who were enrolled in the Women's Health Initiative and completed a 2014 supplemental questionnaire on internet use for health information. The Results compare 42,887 users with 29,919 nonusers (printed). The canonical source anchor is the PMC JATS XML, `pmc_pmc7319595`, retrieved from the NCBI eutils efetch endpoint with SHA-256 `56a08dc7a1f646819a36fc9b889bff692bfeeb7ee2e8a860bc6b1b9aaa19d58a`, as recorded in `source_snapshot.json`. The XML contains one table (Table 1, `table-wrap id="table1"`) and one figure (Figure 1, odds ratios by chronic condition). Precheck recorded no retraction flag, no trial registry identifier, no linked code repository, and one supplement reference (Multimedia Appendix 1, which lists survey items).

The Figure 1 image was not read for any value in this report. Every number below is one of three kinds: printed (copied from the Results text, the Abstract, or Table 1), derived (computed in this audit from printed counts or from printed odds ratios and confidence intervals), or read from a figure image (none). Derived values are labelled as derived. The overall share of users is 42,887/72,806 = 58.9 percent (derived), which rounds to the printed 59 percent.

## Audited Claims & Verbatim Quotes

Four claims were audited. Each quote was extracted with the desk quote tool from the cached JATS XML.

1. Table 1, income row, nonuser percentages. Printed: "<20,000 2228 (5) 4324 (15) 20,000-50,000 15,260 (36) 13,898 (47) >50,000 23,410 (55) 9991 (33)". This claim is the subject of chk-1.
2. Table 1, education row. Printed: "High school or less 5103 (12) 7357 (25) More than high school 37,493 (87) 22,377 (75)". This claim is the subject of chk-2.
3. Alzheimer disease odds ratio. Printed in the Results: "Alzheimer disease (OR 0.41, 95% CI 0.38-0.43)". This claim is the subject of chk-3.
4. Recent cancer odds ratio. Printed in the Abstract: "(OR 1.23, 95% CI 1.11-1.36)". This claim is the subject of chk-4.

A text discrepancy was recorded but not counted as a check. The Results cite the denominator 42,997 in two places, one for non-smokers ("94% [40,203/42,997]") and one for living alone ("34% [14,415/42,997]"). Table 1 and the rest of the Results use 42,887 for the user group. Both printed percentages reproduce under either denominator (derived: 40,203 divided by 42,997 is 93.50 percent and by 42,887 is 93.74 percent; 14,415 divided by 42,997 is 33.53 percent and by 42,887 is 33.61 percent). The discrepancy is therefore confined to the denominator string and does not change any printed percentage.

A methods discrepancy was also recorded but not counted. The Methods name the Wilcoxon signed-rank test for continuous variables ("the Wilcoxon signed-rank test for continuous variables"). That test is designed for paired samples, while the comparison described is between two independent groups of users and nonusers. The manuscript does not say which test was run, so this audit records the naming only.

## Deterministic Forensic Verification

Four checks were run with the kernel check types contingency and table_ratio_and_subgroup.

chk-1 (contingency, claimed CONTINGENCY_MARGIN_IMPOSSIBILITY). The six printed income percentages were tested against the printed group totals of 42,887 (users) and 29,919 (nonusers). The three user cells reproduce at integer rounding (derived: 5.19 to 5, 35.58 to 36, 54.59 to 55). The nonuser cells do not. Derived: 4,324 divided by 29,919 is 14.45 percent, printed 15. Derived: 13,898 divided by 29,919 is 46.45 percent, printed 47. Integer rounding to 15 requires an exact value in [14.5, 15.5), so 14.45 falls short by 0.0476 percentage points. Integer rounding to 47 requires [46.5, 47.5), so 46.45 falls short by 0.0479 points. The tool recorded this as a contingency margin impossibility. The result is provisional for the reasons given in the falsification section.

chk-2 (contingency, REPRODUCED_CLEAN). The education 2x2 table was tested with the printed percentages 12, 87, 25 and 75. All four reproduce at integer rounding (derived exact values 11.90, 87.42, 24.59 and 74.79). The printed p-value of less than .001 agrees with every variant computed from the table (uncorrected chi-square, Yates-corrected chi-square, and two-sided Fisher exact), all of which are below 1e-8 (derived). The education rows sum to 42,596 for users and 29,734 for nonusers (derived), which is 291 and 185 below the group totals. No missing-data footnote exists, so the gap is recorded and not counted as a discrepancy.

chk-3 (table_ratio_and_subgroup, log-scale midpoint, REPRODUCED_CLEAN). The printed Alzheimer odds ratio is 0.41 with interval 0.38 to 0.43. The derived log-scale midpoint of the interval is 0.4042. Allowing each printed CI bound to vary by 0.005 gives a feasible midpoint range of 0.3992 to 0.4092 (derived). The rounding interval of the printed point, [0.405, 0.415), overlaps that feasible range only on [0.405, 0.4092]. The tool accepted the record as feasible, so no impossibility is recorded.

chk-4 (table_ratio_and_subgroup, log-scale midpoint, REPRODUCED_CLEAN). The printed recent-cancer odds ratio is 1.23 with interval 1.11 to 1.36. The derived midpoint is 1.2287, with a feasible range of 1.2236 to 1.2337 under the same rounding allowance (derived). The printed 1.23 is consistent.

Additional derived arithmetic. The age-group rows sum to 42,887 and 29,919, matching the printed group totals. The income rows sum to 40,898 for users and 28,213 for nonusers (derived), so 1,989 and 1,706 respondents are not in any printed income category. The nonuser age cell 8,825 divided by 29,919 is 29.496 percent (derived), printed 30. The gap to the rounding boundary is 0.0037 points. The tool did not flag this cell and it is not counted.

Overall verdict. FINDING_CONFIRMED, provisional, based on chk-1. Chk-2, chk-3 and chk-4 are REPRODUCED_CLEAN. The provisional status rests on the size of the gap, which is under 0.05 percentage points beyond integer rounding in each of the two nonuser cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed counts and denominator to the printed percentage, and shows where the nonuser income cells fall outside their rounding interval.

For chk-1, the two nonuser income cells would both reproduce at integer rounding only if a single denominator lay between 29,259 and 29,820 inclusive (derived from the intersection of the bounds [14.5, 15.5) and [46.5, 47.5)). The printed nonuser total of 29,919 lies outside that range, as does the income-reported nonuser subtotal of 28,213 (derived). Under 28,213, the first cell gives 15.33 percent (derived, printed 15) but the second gives 49.26 percent (derived, printed 47), so that denominator reproduces only one of the two cells. Under the printed total of 29,919, the integer outputs would be 14 and 46 (derived), one below each printed value.

For chk-3 and chk-4, the counterfactual is the rounding interval of the printed point estimate. A printed 0.41 requires a true point in [0.405, 0.415). The derived CI midpoint of 0.4042 lies just below that interval, and the feasible midpoint range from the rounding of the CI bounds reaches 0.4092 (derived). The printed point is therefore consistent only in the upper part of that feasible range. On the log scale the printed point lies 0.45 standard errors above the midpoint (derived; standard error 0.0315, computed from the printed CI width). The cancer ratio sits close to its midpoint, with z of about 0.02 (derived).

Sensitivity of the verdict. The chk-1 result depends on the printed integer counts and the printed group totals. Changing either nonuser total by a few units moves the derived percentages and can bring them into rounding bounds, which is why the result is provisional. No other printed cell in Table 1 produces a comparable gap except the age cell at 29.496 percent, which is borderline and is not counted.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested for chk-1.

First, a different denominator from a subset of respondents. The income-reported nonuser subtotal of 28,213 reproduces the first nonuser cell (15.33 percent, printed 15) but not the second (49.26 percent, printed 47). A single denominator between 29,259 and 29,820 would fit both cells, but no printed count or total falls in that range (derived).

Second, a different rounding convention. Truncation gives 14 and 46 for the two nonuser cells, not 15 and 47 (derived). Ceiling rounding gives 15 and 47 for those cells, but it fails elsewhere in the same table. Derived: 9,991 divided by 29,919 is 33.39 percent, which ceils to 34 against the printed 33, and 21,034 divided by 42,887 is 49.05 percent, which ceils to 50 against the printed 49. A single convention therefore does not reproduce Table 1.

Third, a missing-data footnote. The Table 1 XML contains no table-wrap-foot element and no fn element, and the Methods do not state a missing-data rule. Falsification field table_footnotes_checked is recorded as true, and missing_data_footnote_quote records that no such footnote exists.

Fourth, a transcription difference between the counts and the percentages. The source does not show which value was entered first, and this audit cannot distinguish a count difference from a percentage difference. This explanation is not ruled out.

For chk-2, the methods quote records that chi-square tests were used for categorical variables. The paper also names the Wilcoxon signed-rank test for continuous variables, which is the paired-sample discrepancy described above. The percentage and p-value check does not depend on that test.

For chk-3 and chk-4, the methods quote records that multivariate logistic regression was used to estimate odds ratios and 95 percent CIs. The check tests internal consistency between the printed ratio and its interval. It does not test whether the printed ratios come from the adjusted model. Figure 1's caption states that all factors were adjusted for age group, race, income and education. That statement is printed and was not verified here.

The 42,997 denominator in the Results is an alternative typographic explanation. Both printed percentages reproduce under either denominator (derived), so the discrepancy has no effect on any printed percentage.

## Limitations & Scope of Verdict

The audit covers arithmetic consistency among printed counts, printed percentages, printed group totals, and printed odds ratios with their confidence intervals. It does not test the study design, the choice of covariates, the model specification, or whether the logistic regression was run as described. Individual-level WHI data are not in the cached source, so no regression output beyond the printed odds ratios could be recomputed. No standard errors, t statistics, or p values for the odds ratios are printed, so no regression_consistency check was run.

Figure 1 was not read, so no value taken from its image is used. The supplement (Multimedia Appendix 1) was not parsed beyond the statement in the text that it lists survey items. The citation-integrity lookup in precheck returned HTTP 400, so the 15 reference DOIs extracted by precheck were not checked against retraction records in this audit.

The FINDING verdict is provisional. The gaps in the two nonuser income cells are 0.0476 and 0.0479 percentage points beyond integer rounding (derived). A source-side convention not printed in the paper could account for them. The age-group cell at 29.496 percent is borderline and is not counted. The 42,997 denominator and the Wilcoxon signed-rank naming are recorded as discrepancies, not as checks.

The verdict describes the printed values only. It does not assess whether the study conclusions follow from the data.

![Mechanism diagram](diagrams/mechanism.svg)

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The two nonuser income cells were moved out of the verdict. The exact values 14.452 and 46.453 round to 14.5 and 46.5 at one decimal, and rounding those to integers gives the printed 15 and 47. Every other income and education cell in the row prints the same under this double rounding. This is a benign rounding explanation, not a deterministic defect.

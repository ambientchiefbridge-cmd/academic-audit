# Audit Report: Factors Associated With Mental Health Outcomes Among Health Care Workers Exposed to Coronavirus Disease 2019.

- Work ID: `nutr-pmc7090843`
- Track: `nutrition-epi`
- DOI: `10.1001/jamanetworkopen.2020.3976`
- PMCID: `PMC7090843`
- Journal: JAMA Network Open

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML, `pmc_pmc7090843`, retrieved from the NCBI efetch endpoint. Its SHA-256 is `1e6afea36667f68c5ffbdf82930e3cfb33635702fe049fdc7da785e253ff9d93`, as recorded in the source snapshot. The article reports a cross-sectional survey of 1257 health care workers in 34 hospitals, fielded from 29 January to 3 February 2020, that measured depression (PHQ-9), anxiety (GAD-7), insomnia (ISI) and distress (IES-R). The editorial metadata in the cache gives a publication date of 2020-03-23, and precheck found no retraction, expression of concern or published correction for the target DOI.

The article has five tables. Table 1 gives demographic and occupational counts with percentages. Table 2 gives severity-category counts with percentages and P values. Table 3 gives medians and interquartile ranges. Table 4 gives frontline medians by hospital type. Table 5 gives case counts with percentages and adjusted odds ratios from multivariable logistic regression. The supplement is listed as a PDF in the media manifest. It was not read in this pass, so nothing in the supplement is tested here.

## Audited Claims & Verbatim Quotes

Five groups of printed numbers were tested. The first is every count-and-percentage cell in Tables 1, 2 and 5, which gives 341 printed percentage items. The second is the Table 5 adjusted odds ratios, each with its 95% confidence interval and P value. The third is the Table 5 case counts for depression, insomnia and distress compared with the moderate-plus-severe counts in Table 2 for the same groups. The fourth is a summary sentence in the article text that reports symptom prevalence: "Overall, 50.4%, 44.6%, 34.0%, and 71.5% of all participants reported symptoms". Those four values are derived by this audit as 100 minus the normal count divided by 1257, which gives 50.44, 44.55, 33.97 and 71.52. All four reproduce under standard rounding to one decimal. The fifth group is the Results text that restates Table 5 odds ratios, for example the adjusted odds ratio for women in the depression model. Those restated values match the Table 5 entries.

Not tested: the Table 2 P values, the Table 3 medians and P values, the Table 4 values, and the Results medians. The Methods name Mann-Whitney U and Kruskal-Wallis tests for the severity comparisons, but the tie correction and the asymptotic or exact form are not stated, so the Table 2 P values cannot be reproduced deterministically from the grouped counts. The Table 3 and 4 values need individual-level data, which is not printed.

## Deterministic Forensic Verification

This audit sealed 81 kernel checks. Of these, 59 returned REPRODUCED_CLEAN and 22 returned a contingency flag. Of the 59 clean checks, 44 are substantive: 13 Table 1 contingency checks, 3 Table 2 contingency checks, 11 Table 5 percentage checks and 17 odds-ratio checks. The 15 clean cross-table count checks are count-only, so they do not count toward the substantive minimum. The kernel recorded no row-total or column-total mismatch in any table. Every flagged item is a percentage mismatch.

Table 1 (16 checks, 3 flagged, one per block and per occupation or location split). Age by occupation has 1 miss: the 246 respondents aged over 40, printed 19.5 percent, exact 19.57. Technical title by occupation has 1 miss: 153 senior physicians out of 493, printed 31.1 percent, exact 31.03. Technical title by location has 2 misses: 31 senior respondents in Hubei outside Wuhan out of 261, printed 11.8, exact 11.88, and 91 senior respondents outside Hubei out of 236, printed 38.5, exact 38.56. The other 13 Table 1 checks reproduce.

Table 2 (20 checks, 17 flagged, 79 misses out of 192 cells). Depression (PHQ-9): sex 6 of 8 cells miss, working position 3 of 8, hospital type 3 of 8, location 8 of 12, occupation clean. Anxiety (GAD-7): sex 2 of 8, working position 5 of 8, hospital type 3 of 8, location 6 of 12, occupation clean. Insomnia (ISI): occupation 1 of 12, sex 4 of 8, working position 4 of 8, hospital type 4 of 8, location 9 of 12. Distress (IES-R): sex 3 of 8, working position 5 of 8, hospital type 6 of 8, location 7 of 12, occupation clean. Of the 79 misses, 77 match truncation instead of rounding. The other 2 match neither convention: the PHQ-9 normal count in Wuhan, 335 of 760, printed 40.0, exact 44.08; and the IES-R mild count outside Hubei, 81 of 236, printed 34.2, exact 34.32.

Table 5 percentages (13 checks, 2 flagged). Depression by working position: 92 second-line respondents out of 735, printed 12.9, exact 12.52. This count equals the Table 2 moderate-plus-severe count for second-line workers (49 plus 43), so the printed percentage disagrees with its own count. Distress by location: 79 respondents in Hubei outside Wuhan out of 261, printed 30.2, exact 30.27, which matches truncation. The other 11 checks reproduce.

Table 5 odds ratios (17 checks, all clean). For each odds ratio, the printed value lies inside its confidence interval, the interval is symmetric on the log scale within rounding, and the printed P value agrees with the interval in direction. No flag was raised. None of these intervals is narrow, so no containment-only rule was applied.

Cross-table comparison (15 checks, all clean). The Methods state: "The cutoff score for detecting symptoms of major depression, anxiety, insomnia, and distress were 10, 7, 15, and 26, respectively." For depression, insomnia and distress, the cutoff is the lower edge of the moderate category, so the Table 5 case counts should equal the moderate-plus-severe counts in Table 2. All 15 comparisons match exactly: 6 for depression, 2 for insomnia and 7 for distress.

GAD-7 case counts. The anxiety cutoff of 7 falls inside the mild category (5 to 9), so the Table 5 anxiety counts cannot be derived from the Table 2 categories. They can only be bounded. Each count should lie between the moderate-plus-severe count and the mild-plus-moderate-plus-severe count, and all six do: 66 men (33 to 104), 299 women (121 to 456), 255 tertiary (109 to 400), 110 secondary (45 to 160), 184 second-line (70 to 291) and 181 frontline (84 to 269). The bounds are computed from Table 2.

Rounding pattern. Of the 341 printed percentage items, 256 match standard rounding and 165 of those also match truncation. Another 91 match rounding only. Eighty-one items match truncation only, and 4 match neither. A single convention cannot reproduce the table. Rerunning the percentage checks with truncation in place of rounding would clear the 81 truncation-only items, but the 91 rounding-only items would become misses, for 95 misses in total instead of 85. The 4 neither items miss under both conventions.

Severity assignment. Two flagged checks are assigned tier 2 (table arithmetic): the depression-by-location check in Table 2 and the depression-by-working-position check in Table 5. Twenty flagged checks are assigned tier 3 (minor rounding): 3 Table 1 checks, 16 Table 2 checks and 1 Table 5 check. The overall verdict is FINDING_CONFIRMED. The flagged items are descriptive percentages, and the four overall prevalences and all 17 odds-ratio checks reproduce, so the headline impact is recorded as does not affect headline.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets out the three steps of the audit: the canonical source, the 81 kernel checks, and the sealed verdict. The arithmetic evidence is as follows. The printed counts in Tables 1 and 2 sum to their printed totals, so the 85 flagged percentage items are internal to the printed percentages and do not come from count errors that break a total. The Results text repeats some of the truncated values, for example 53 [5.6%] for severe depression in tertiary hospitals, where 53/933 is 5.68 percent (computed).

Sensitivity. A printed percentage at one decimal is consistent with its count within half a unit, or 0.05 points, when it equals standard rounding of the exact value. The four cells that match neither convention differ from the exact value by 4.08 points (PHQ-9 normal in Wuhan), 0.12 points (IES-R mild outside Hubei), 0.07 points (senior physicians) and 0.38 points (PHQ-9 second-line). The 81 truncation-only cells each sit between 0 and 0.1 points below the exact value, by construction of truncation. The percentages are descriptive cells. The regression inputs are not printed, so the audit cannot establish whether any odds ratio depends on them, and no odds-ratio conclusion is drawn from these differences.

Alternative denominators. For the Wuhan normal count, a count of 304 would give 40.0 percent of 760, but the printed column totals imply 335, which gives 44.1. For the second-line depression percentage, a count of 95 would give 12.9 percent of 735, but Table 2 implies 92. For senior physicians, no integer count out of 493 gives 31.1 percent; 153 out of 492 would, but the occupation column sums to 493. For IES-R mild outside Hubei, no integer count out of 236 gives 34.2 percent. Under these alternatives none of the flagged checks is cleared, because none of the alternatives is a listed non-finding.

## Falsification Checks & Alternative Explanations

Rounding explanation. Standard rounding fails for 85 cells, and truncation fails for 95. Neither convention accounts for the whole table, so the misses are not a single consistent rounding rule. The four cells that match neither convention are outside the half-unit tolerance under either rule.

Denominator explanation. The alternative denominators listed above were checked for each single-count question. None of them reproduces the printed percentage together with the printed counts and totals.

Case definition. The Methods cutoffs explain why the Table 5 anxiety counts are larger than the moderate-plus-severe counts in Table 2, so that difference is not a discrepancy. The Methods describe cases as scores "greater than the cutoff threshold", while the depression, insomnia and distress counts match scores at or above the cutoff. This is a wording point and does not change any printed number.

Items not tested. The Table 2 P values, the Table 3 and 4 medians and P values, and the supplement were not tested. The Results medians were not tested because they need the raw data.

## Limitations & Scope of Verdict

This verdict covers the arithmetic consistency of the printed tables and the printed odds-ratio intervals. It does not assess the validity of the survey, the sampling, the instruments, or the regression model. The odds ratios were checked only for interval symmetry and agreement between each interval and its P value. They were not recomputed from individual-level data, which is not available. The supplement was not read, and the Table 2 P values were not reproduced because the test variant is not stated. The tier 2 and tier 3 assignments describe the size of each arithmetic discrepancy and do not judge the paper's conclusions. The GAD-7 case counts were checked only against bounds, because the score distribution is not printed.

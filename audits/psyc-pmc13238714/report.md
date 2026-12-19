# Audit Report: Momentary emotion-related distress, negative emotions, and suicidal ideation: Findings from an RCT among adults in inpatient psychiatric care

- Work ID: `psyc-pmc13238714`
- Track: `psych-behavior`
- DOI: `10.1016/j.jad.2026.121628`
- PMCID: `PMC13238714`
- Journal: Journal of affective disorders

## Target Work & Canonical Source Anchors

The canonical source for this audit is the PMC full-text JATS record for PMC13238714 (source id `pmc_pmc13238714`), cached locally at fetch time. The paper reports findings from a randomized controlled trial (RCT) of an ecological momentary intervention (EMI) that teaches three cognitive behavioral emotion-management skills to adults receiving inpatient psychiatric care. The trial ran at two sites, BWFH and Rutgers UBHC, and the text links the two trial registrations NCT05848089 and NCT06555094.

The sample flow appears in the Results section. A total of 104 individuals consented, were enrolled and were randomized. Forty of them completed zero or one ecological momentary assessment (EMA) survey and were excluded from analyses. The remaining 64 participants were analyzed. Table 1 (N = 64) gives site, condition, demographic and clinical characteristics. Table 2 gives suicidal ideation (SI) endorsement counts by condition, together with percentages of all EMA surveys. The precheck output lists no supplement, no retraction and no expression of concern for this record.

## Audited Claims & Verbatim Quotes

Claims were checked against the following printed text. Each quote is copied from the source.

- Enrollment flow: "a total of 104 individuals consented to participate in the study" and "forty completed zero or one EMA surveys (38.5%)".
- Table 1 site: "Rutgers UBHC 26 (40.6%)" next to "BWFH 38 (59.4%)".
- Table 1 condition: "Treatment 34 (53.1%) Control 30 (46.9%)".
- Table 1 gender: "Men 28 (43.8%) Women 27 (42.2%)" and "Another gender identity 9 (14.1%)".
- Table 1 race: "White 38 (59.4%) Black 9 (14.1%) Multiracial 4 (6.3%) Another racial identity 13 (20.3%)".
- Table 1 ethnicity: "Hispanic 16 (25.0%) Non-Hispanic 48 (75.0%)".
- Table 1 clinical: "Past week suicidal ideation 51 (80.0%)". The Results text repeats this value as "80.0% of participants reported past week SI (51/64)".

Table 2 printed values were recomputed in the next section. The survey totals printed there are "Total surveys 2009" for the treatment column and "1627" for the control column.

## Deterministic Forensic Verification

Rows run: 16. Sealed kernel checks: 6 (the enrollment flow and five Table 1 partitions). Not sealed: the Table 1 past-week cell (an uncounted discrepancy, below), the Table 1 lifetime cell (hand check) and the eight Table 2 survey percentages. The survey numerators are not printed, so those eight cells cannot be entered as kernel checks.

Kernel results, with derived values computed by the verifier:

- Enrollment flow (claim_consistency, mode flow): 40 + 64 = 104, equal to the printed total. Derived shares are 40/104 = 38.46% (printed 38.5%) and 64/104 = 61.54% (printed 61.5%). Verdict REPRODUCED_CLEAN.
- Table 1 site (contingency): 38 + 26 = 64. Derived 59.375% and 40.625% print as 59.4 and 40.6. Verdict REPRODUCED_CLEAN.
- Table 1 condition: 34 + 30 = 64. Derived 53.125% and 46.875% print as 53.1 and 46.9. Verdict REPRODUCED_CLEAN.
- Table 1 gender: 28 + 27 + 9 = 64. Derived 43.75%, 42.19% and 14.06% print as 43.8, 42.2 and 14.1. Verdict REPRODUCED_CLEAN.
- Table 1 race: 38 + 9 + 4 + 13 = 64. Derived 59.38%, 14.06%, 6.25% and 20.31% print as 59.4, 14.1, 6.3 and 20.3. Verdict REPRODUCED_CLEAN.
- Table 1 ethnicity: 16 + 48 = 64. Derived 25.0% and 75.0% match. Verdict REPRODUCED_CLEAN.
- Table 1 past-week SI: 51 of 64 is derived as 79.69%. At the one-decimal convention used across Table 1, this prints as 79.7, so the printed 80.0 does not reproduce. The kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY at one decimal. At whole-percent rounding the derived value prints as 80. Because the printed value carries one decimal, a pass under whole-percent rounding is not counted: this cell is not sealed and is recorded as an uncounted discrepancy (0.26 point below its one-decimal rounding bound, with whole-percent rounding as a possible benign explanation that the paper does not state). Denominator alternatives do not change the outcome at one decimal: 51/63 is 80.95% and 51/65 is 78.46%. A count of 52 over 64 would be 81.25%.
- Table 1 lifetime SI, 58 of 64 (printed 90.6%): derived 90.625%, which prints as 90.6. Hand check only, not sealed.

Sibling variables of Table 1 were all run. Site, condition, gender, race and ethnicity pass at one decimal. Age (32.7, SD 12.0) and the baseline anxiety and depression scores are means with no split, so no conservation check applied. The single failure among the sibling rows is the past-week percentage, which matches only at whole-percent rounding and is not counted.

Table 2 survey percentages (hand recomputation, not sealed). Treatment column, total surveys 2009: printed 44.10% and 43.90% are reproduced exactly by 886 and 882 surveys. Printed 35.30% is 0.009 points from 35.29% (709 of 2009). Printed 17.10% is 0.027 points from 17.07% (343 of 2009). Control column, total surveys 1627: printed 41.20% is 0.020 points from 41.18% (670 of 1627). Printed 40.40% is 0.019 points from 40.38% (657 of 1627). Printed 31.60% is 0.008 points from 31.59% (514 of 1627). Printed 19.60% is 0.007 points from 19.61% (319 of 1627). Every miss is under the 0.2-point threshold, so these cells are listed as discrepancies below the finding threshold. The treatment and control participant counts (34 and 30) match Table 1. The printed participant counts for each SI type (for example 27, 27, 20 and 14 in the treatment column) carry no percentages and were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. Each Table 1 category is a count out of the printed N of 64, and the enrollment flow is a count out of 104. Every sealed partition reconciles exactly to its printed denominator. The one cell that does not reproduce at one decimal is the past-week SI percentage. For that cell, the printed one-decimal value 80.0 has a rounding bound of 79.95 to 80.05. The derived value 51/64 = 79.6875 lies 0.26 points below the lower bound. Under whole-percent rounding the bound is 79.5 to 80.5, and 79.6875 falls inside it.

The enrollment-flow check is sensitive to either part. Changing the excluded count from 40 to 41 would make the stages sum to 105 rather than 104, so the flow would no longer reconcile. The survey-level misses are small: the largest is 0.027 points (treatment 17.10% against 17.07%), and none approaches the 0.2-point threshold.

Values are classed as follows. Printed values are the counts, the totals (104, 64, 2009, 1627) and the percentages as printed. Derived values are the shares, sums and rounding bounds computed by the verifier. No value in this report was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanation for the past-week cell: whole-percent rounding reproduces 80. The paper's other Table 1 cells use one decimal, so this explanation requires that this one value was rounded to a whole percent before being printed with a decimal. The Results text repeats "80.0% of participants reported past week SI (51/64)", so the text and the table agree with each other but not with the counts at one decimal. The text does not say how the percentage was rounded.

Other denominators for the past-week cell: 63 and 65 do not reproduce 80.0 at one decimal (80.95% and 78.46%). A count of 52 over 64 does not reproduce it either (81.25%).

Missing-data exclusion: the text says 40 participants were excluded "due to a large amount of missing data". That exclusion is the stated reason for N = 64, so no alternative denominator for Table 1 is supported by the paper.

Survey denominators: the Table 2 survey totals (2009 and 1627) are printed. Round alternatives such as 2000 would reproduce all four treatment cells, but no source in the paper states that denominator, so no alternative is adopted for the survey rows. Under the printed totals, every control cell misses by less than 0.03 points.

Whole-row duplication: the rows of Table 1 and Table 2 are not duplicated. No cloned value tuples were found.

Partition assumption: race and gender categories are treated as exhaustive because the printed counts sum exactly to 64. If the categories were multi-select, the counts would be expected to exceed 64. They do not.

Registrations: the text cites NCT05848089 and NCT06555094. Their registry records were not compared with the outcomes in this paper, so this report makes no statement about registered endpoints.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the enrollment flow and the Table 1 site, condition, gender, race and ethnicity counts and percentages. The past-week percentage is not part of the verdict; it is recorded above as an uncounted discrepancy. The paper's EMA analyses (multilevel models, three-way interactions, Johnson-Neyman probes and the composite SI measure) print no coefficients or test statistics in the text available to this audit. Those analyses are outside the verdict. The Table 2 survey percentages are reported above but are not sealed, because their numerators are not printed.

The verdict makes no statement about the paper's headline conclusions on emotion-related distress or suicidal ideation, which depend on model estimates the tables do not print. No supplement was found in the source record. No retraction, expression of concern or public scrutiny notice was flagged by precheck.

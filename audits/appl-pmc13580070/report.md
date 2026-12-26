# Audit Report: Utilization of whole-body computed tomography in trauma: The role of trauma center level and ACS verification.

- Work ID: `appl-pmc13580070`
- Track: `applied-econ`
- DOI: `10.1016/j.sopen.2026.08.003`
- PMCID: `PMC13580070`
- Journal: Surgery open science

## Target Work & Canonical Source Anchors

- `pmc_pmc13580070` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13580070&retmode=xml` (SHA-256: `ca36e20f6384639f27fd9b0704339637408263768c440bc0a494d8786116c75b`)

The article is a retrospective cohort of adults aged 18 to 65 with blunt motor vehicle collision who were hemodynamically and neurologically stable and received a CT scan, drawn from the 2018 to 2021 Trauma Quality Improvement Program participant use files. Among 465,977 subjects meeting inclusion criteria, 288,264 received CT, of whom 78,796 had whole-body CT and 209,468 selective CT. Table 2 splits 465,977 subjects into non-verified (125,498) and ACS-COT verified (340,479) centers. The audited scope is the printed counts and percentages in the results text, Tables 1 to 3 as printed, and the odds ratios and p values of Table 3.

## Audited Claims & Verbatim Quotes

The results paragraph states that "Among 288,264 stable MVC patients receiving CT, 78,796 (27.3%) underwent WBCT, and 209,468 (72.7%) SCT." The cohort paragraph states that "Among 465,977 subjects meeting inclusion criteria, 78,796 (16.9%) received WBCT, 209,468 (45.0%) SCT, and 177,713 (38.1%) did not receive a CT scan." Two contingency checks test these statements: one on the 288,264 CT recipients and one on the full 465,977 cohort, where the three groups form a partition.

Table 3 prints adjusted odds ratios with 95% confidence intervals and p values. Each non-reference row is tested on the log scale: the printed odds ratio is compared with the midpoint of its interval, and the printed p value is compared with the z statistic implied by the interval width. The abstract states "AOR 1.96, 95% CI 1.92–2.00" for ACS verification and "AOR 0.55, 95% CI 0.54–0.57" for non-profit or government ownership; both match the Table 3 rows exactly. The Methods state that "Pearson's χ2 was used to compare categorical variables while the adjusted Wald test was used to analyze continuous variables," and that logistic models control for "age, sex, race, insurance coverage, injury severity score, and initial heart rate."

The Results text also states that "Other factors associated with increased odds of receiving a WBCT are displayed in Table 3 and included" a list of odds ratios, followed by the factors with decreased odds. Two of the values do not match the table. Black race is 1.21 (1.18 to 1.24) in the text and 1.19 (1.16 to 1.22) in Table 3. Medicaid is 0.95 (0.92 to 0.97) in the text and 0.93 (0.90 to 0.95) in Table 3.

Table 1 and Table 2 print percentages with arm sizes in the column headers (209,468 and 78,796 in Table 1; 125,498 and 340,479 in Table 2) and no counts. Their percentages are therefore not testable with the contingency check, which needs integer counts. They were examined as described below.

## Deterministic Forensic Verification

Twenty-four checks were sealed: twenty-two reproduce and two do not. The two that do not are comparisons of the text with Table 3, for Black race (1.21 against 1.19) and Medicaid (0.95 against 0.93). Each gap is 0.02, and two values printed to two decimals can differ by at most 0.01 through rounding. Of the checks that reproduce, two are contingency checks on the text counts. The other twenty are log-scale odds-ratio checks on Table 3, one per non-reference row with a printed interval wide enough to test. The two checks on the text counts are: a one-row contingency on 78,796 and 209,468 with denominator 288,264, which gives 27.34% (printed 27.3) and 72.66% (printed 72.7); and a one-row contingency on 78,796, 209,468 and 177,713 with denominator 465,977, which gives 16.91% (printed 16.9), 44.95% (printed 45.0) and 38.14% (printed 38.1). The three counts sum to 465,977 exactly, and 78,796 plus 209,468 sums to 288,264. The 44.952% value is 0.048 points below the printed 45.0; it sits near the half-unit limit and is inside tolerance.

Of the twenty odds-ratio checks, the p values are below 0.001 for every row whose printed p is "<0.001" (absolute z statistics between 4.0 and 64.6 across these rows). Five rows have printed p values that are not below 0.001 and were checked against the rounding bounds of the odds ratio and both interval limits, each varied by 0.005, over all combinations. Medicare, 0.98 (0.93–1.02), printed p 0.35: the central value is 0.39 and the rounding range is 0.23 to 0.56. Severe abdomen injury, 0.97 (0.93–1.02), printed p 0.27: central 0.20, range 0.09 to 0.33. Severe spinal injury, 0.93 (0.88–0.99), printed p 0.02: central 0.016, range 0.004 to 0.040. Severe extremity injury, 1.04 (0.99–1.10), printed p 0.10: central 0.14, range 0.07 to 0.24. Injury severity score above 24, 1.08 (1.02–1.13), printed p 0.004: central 0.003, range 0.0006 to 0.011. Each printed p lies inside its range, so these rows are consistent.

Table 1 p values were approximated with a two-proportion z-test over the rounding bounds of each percentage, using the arm sizes in the column headers. This is an approximation, because the Methods name the Pearson chi-square test and the counts are not printed. Every printed p value lies inside its range. Examples: State Level I trauma center, 57.3% vs 57.0%, printed p 0.24, central 0.15, range 0.05 to 0.33; alcoholism, 4.5% vs 4.3%, printed 0.01, central 0.02, range 0.0005 to 0.24; diabetes, 7.6% vs 7.4%, printed 0.17, central 0.07, range 0.007 to 0.36. The printed standardized mean differences also reproduce within rounding: female 0.03 (calculated 0.025, rounding range 0.023 to 0.028), transfer to operating room 0.02 (calculated 0.027), and ACS verification 0.24 (calculated 0.238).

The Table 2 scan-type percentages sum to 100.0 in each arm. The implied counts for no scan, selective and whole-body CT, taken as the arm size times each percentage over its rounding bounds, reconcile with the cohort totals in the text: for example, the no-scan counts from the two arms give 177,517 to 177,983, which contains 177,713.

Two Table 2 observations are listed without a check because no counts are printed. Illegal drug use is 16.2 percent against 19.0 percent with a printed p of 0.01. On the printed arm sizes the z statistic is about 22 in absolute value, which implies a p value far below 0.001. The insurance percentages in the non-verified column sum to 99.0, and no note on missing insurance data is printed.

Four interval limits differ by 0.01 between the text and Table 3 (Hispanic ethnicity upper limit, Asian/Pacific Islander lower limit, uninsured lower limit, and injury severity score 9 to 14 upper limit). These are within the rounding allowance.

Two rows of Table 3 have no check: age (0.99, interval 0.99 to 0.99) and trauma volume (0.99, interval 0.99 to 0.99), because the interval is too narrow to test a p value.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the two text-to-table mismatches, agreement requires the text to print 1.19 and 0.93, or the table to print 1.21 and 0.95. In both cases the interval limits are shifted by the same 0.02 as the estimate, so the whole result differs and not only one digit. The direction and the significance of both associations are the same in either version.

For a one-row contingency check, the counterfactual is the count that would reproduce each printed percentage on its denominator. For the 288,264 CT recipients, a printed 27.3% requires a count from 78,552 to 78,839 (27.25% to 27.35% of 288,264), and the printed 78,796 falls inside that range. For the 465,977 cohort, a printed 45.0% requires a count from 209,457 to 209,921 (44.95% to 45.05%). The printed 209,468 gives 44.952%, close to the lower edge of that interval; it passes only because 44.952% rounds to 45.0. The sensitivity of this check is therefore a boundary case, and the report states it as such.

For the odds-ratio checks, the sensitivity to rounding is the spread of the p value over the rounding box. The widest spread is for Medicare (0.23 to 0.56 around a printed 0.35), which means the printed p value is not sensitive to rounding in any way that would produce a conflict. The rows with very small p values are insensitive to rounding because their z statistics are above 3.

## Falsification Checks & Alternative Explanations

For the Black race and Medicaid mismatches, the main alternative is that the text and Table 3 come from two versions of the model. The text also gives odds ratios for seatbelt use and airbag deployment, which Table 3 does not print. The paper describes no second model for these factors and introduces the list by citing Table 3, so the printed article does not settle which values are current.

The principal alternative explanation for a mismatch in Table 1 would be a different test or a different denominator. The Methods name the Pearson chi-square test, so a p value that does not reproduce from the z approximation could be a chi-square with counts that are not printed, and this audit cannot exclude that. The z approximation is consistent with every printed p value in Table 1. A second alternative is that the Table 1 percentages use the arm size as denominator. This is the printed header value, and the rounding bounds of the percentages are consistent with it.

A third alternative for the cohort counts is that 465,977 includes subjects who are not in the 288,264 CT group by design. The text states that the 288,264 patients who underwent CT are the subset of the 465,977 for whom comparisons are restricted, and the three counts in the cohort sentence sum exactly to 465,977, so this alternative does not explain a mismatch.

Two observations are not sealed as kernel checks. The Methods list initial heart rate as a model covariate, but Table 3 prints no heart-rate row, and the article does not say whether the term was omitted from the printed table. The injury severity score categories in Table 3 run 1 to 8, 9 to 14, 16 to 24 and above 24, so category 15 is not printed. No count is printed for either, so no kernel check can test them.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in the results text, the three tables as printed, and the odds ratios, intervals and p values of Table 3. The abstract's year-by-year trend percentages (for example 31.9 to 30.2% at ACS-verified centers) and the nonparametric trend test (Cuzick's test, reported as nptrend below 0.001) are not printed in any table and were not recomputed; they are untested. The supplementary material was not read in this audit. Median age and interquartile ranges in Table 1 and Table 2 were not recomputed, and the Table 1 and Table 2 percentages were not tested against counts because none are printed.

The verdict is FINDING_CONFIRMED because two odds ratios quoted in the text differ from Table 3. Neither affects the headline results on ACS verification and hospital ownership, whose abstract values match Table 3. No printed count or odds ratio conflicts with its own denominator or interval. The reproduced checks are limited to the counts, the odds ratios and the p values listed above. A reader should not take this as a verification of the trend claims or of the adjusted model specification, which were not testable from the published article.

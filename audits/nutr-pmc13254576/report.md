# Audit Report: Beyond contextual smoking norms: The importance of family-level nicotine use risk factors among rural and nonrural youth living in Arkansas.

- Work ID: `nutr-pmc13254576`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pmedr.2026.103520`
- PMCID: `PMC13254576`
- Journal: Preventive Medicine Reports (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13254576` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13254576&retmode=xml` (cached as `PMC13254576_fullText.xml`; the sealed `source_snapshot.json` records its digest)

The paper analyses the 2021 Arkansas Prevention Needs Assessment, a school-based survey of students in grades 6 to 12. It relates county adult smoking rates and home-based nicotine risk factors (sibling use, permissive home and car smoking rules, and parental approval) to lifetime and past-month use of nicotine products, and compares rural and nonrural schools. The main text prints two tables: Table 1 (descriptive statistics by school rurality) and Table 2 (odds ratios from multivariable mixed models). The supplement (Supplementary Tables 1 to 3 and Figures 1 to 3) is not in the cache, and it was not retrieved for this audit. The media manifest lists the figure images; they were not fetched.

Table 1 was the substantive source. Its body is text in the JATS XML, so I parsed every row and checked it with the `contingency` kernel. Table 2 gives odds ratios with confidence intervals and P values, but the paper does not print model sample sizes, so the model-level consistency test cannot run. Those values were checked by hand, as described below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts, the sample sizes stated in the Methods and the Results, the chi-square P value for sex by school rurality, the subsample Ns stated in the Results, and the rural-versus-nonrural percentage comparisons in the first Results paragraph. The Methods sentence used as the falsification anchor reads "This paper included students with complete data on all variables of interest ( N = 41,707)", and it was verified verbatim with `desk quote`. The missing-data rate sentence reads "The rates of missing data for all variables ranged from 0% to 13.35%", which is also verbatim. Table 1's notes state that "The percentages exclude missing data." The Results give the subsample sizes as 18,756 students with complete data in rural schools and 22,951 in nonrural schools.

Crossref lists two erratum entries, dated 2026-11-03 and 2026-12-01. Both point to one corrigendum (DOI 10.1016/j.pmedr.2026.103695), which was read on the publisher's page. It completes the citation for one reference, a rural profile of Arkansas. It does not change any count, percentage or sample size, so every discrepancy below still stands.

## Deterministic Forensic Verification

I sealed 16 `contingency` checks. Eleven pass and five fail.

The first five checks confirm that, for each Table 1 block (sex, race/ethnicity, home and car smoking rules, parental perspectives, and sibling nicotine use), each category's overall count equals its rural count plus its nonrural count. All five reconcile exactly. The next five checks add the printed missing count to each block's categories and test whether the total equals 55,449, the valid-data N stated in the Methods. Four reconcile exactly. The sibling block fails: its five categories sum to 47,990, and 47,990 plus the printed missing count of 7,401 gives 55,391, which is 58 short of 55,449. The missing-data rate sentence (13.35%) equals 7,401 divided by 55,449, so the missing count is consistent with 55,449. The discrepancy sits in the category counts. The kernel recorded the column-total mismatch as `col_total_mismatch` (reported 55,449, actual 55,391).

The eleventh check reproduces the sex chi-square: the 2 by 2 table of sex by rurality gives an uncorrected chi-square of 0.04 with P = 0.84, matching the printed "0.04 (1) 0.84" row.

Checks 12 to 14 test the stated sample sizes, which are also printed in the Table 1 column headings. The sex counts sum to 51,711 across the whole sample, which is 10,004 more than the stated analysed N of 41,707 from the Methods. The rural sex counts sum to 22,598, which exceeds the stated rural N of 18,756 by 3,842. The nonrural sex counts sum to 29,113, which exceeds the stated nonrural N of 22,951 by 6,162. The kernel flags each case as `pseudoreplicated_table_exceeds_subject_n`. The counts and the column headings above them therefore do not describe the same students. All five Table 1 blocks carry a missing count, and four of them plus that count reach 55,449 exactly, so the counts fit the full valid-data sample, while the headings give the complete-case sizes stated in the Methods.

The last two checks cover the nicotine-use rows. In seven of the eight rows the overall count equals rural plus nonrural; computed by hand, each overall percentage in those rows also reproduces on 55,449 minus the printed missing count. The eighth, past-month use of nicotine vapes, fails. Its overall count is printed as 4490, but 2689 rural plus 2251 nonrural is 4,940. The printed 9.6% fits 4,940 of 51,477 (9.60%), not 4,490 (8.72%), so exchanging two digits of the printed count would close both gaps.

Hand checks and rows not sealed. I recomputed every printed category percentage in Table 1 against column-sum denominators. Five cells do not reproduce: Black overall 13.8 (7536 of 54,826 is 13.745, rounds to 13.7); Hispanic rural 12.4 (computed 12.73); home rules "allowed some places or times" nonrural 7.9 (computed 7.849, rounds to 7.8); home rules "no rules" rural 5.3 (computed 5.248, rounds to 5.2); and sibling cigarettes and vapes nonrural 10.9 (computed 10.847, rounds to 10.8). The largest gap is Hispanic rural, 0.33 points. All five gaps exceed the 0.05 half-unit. Their denominators are not printed: four are sums of four to seven printed counts, and a source binding accepts only two; the fifth is 55,449 minus 623, and the gate cannot read the comma-formatted 55,449 as an operand. They cannot be bound, so they are reported here and not sealed. The race, home-rules, parental and sibling chi-square statistics (1932.59, 216.94, 160.97 and 208.91) all reproduce from the printed counts, so the counts behind these cells are consistent and the printed percentages are the values that do not fit.

Table 2 odds ratios were checked by hand. Only nine of the printed P values are numeric; the rest read "<0.01" or "<0.001" and cannot be tested. The nine numeric cells are each feasible under a symmetric log-scale Wald interval: the odds ratio, its interval and its P value can all be reproduced within rounding. The model N is not printed, so the model-level consistency test cannot be run, and the Table 2 odds ratios are not sealed.

The text claim that rural youth had "43% higher lifetime" use (23.4% vs 16.4%) reproduces as 23.4 divided by 16.4 = 1.43. The "51% higher past-month" claim (12.8% vs 8.5%) reproduces as 12.8 divided by 8.5 = 1.51. Both are arithmetic from printed percentages, so they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the Table 1 counts, the stated Ns from the Methods and Results, the chi-square P value, and the Table 2 odds ratios. Derived values are the recomputed column sums, the missing-plus-categories totals, the recomputed percentages and the Wald intervals.

Sensitivity to the sample denominator is the main issue. The Table 1 sex counts exceed the 41,707 in the column heading by 10,004. Read as the full valid sample of 55,449, the same counts reconcile with their missing count, so the heading, not the counts, is the part that does not fit. The sibling block separately fails by 58 students, which is small against 55,449 but not zero. Neither figure can be tied to the Table 2 associations, because those models are not reported with their Ns. A consistent sample of 41,707 would imply that the Table 2 models used that complete-case sample, but the paper does not say so for the models.

## Falsification Checks & Alternative Explanations

For the sibling reconciliation failure I considered benign explanations. The missing count could be a transcription error of its own, but its implied rate (13.35%) matches the 55,449 denominator in the Methods, which points to the category counts instead. For the block total to reach 55,449 with the printed categories, the missing count would need to be 7,459, not the printed 7,401, so no single printed value reconciles the block. Rounding cannot close a 58-student gap in counts.

For the sample-size failures, the explanation that fits the printed values is that Table 1 counts all valid responses, while the column headings give the complete-case sizes used for the analysis. The Results sentence that 18,756 is 77.8% of the rural sample and 22,951 is 73.3% of the nonrural sample supports this: it implies about 24,100 rural and 31,300 nonrural students. The table note says only that percentages exclude missing data; it does not say that the counts come from a larger sample than the headings state. The mismatch is therefore one of labelling between headings and counts, and it is not evidence that the models used the wrong students.

For the vaping row, no missing-data rule can make an overall count smaller than the sum of its two exhaustive subgroups. For the Black percentage, the base of 54,826 is given both by 55,449 minus 623 and by the sum of the seven categories, so no other printed base applies.

The chi-square P value reproduces, and the other checks that passed confirm the internal consistency of the rural and nonrural columns. The Table 2 analysis could not be tested, so no alternative explanation for its results is ruled out here.

## Limitations & Scope of Verdict

The verdict covers the 16 sealed `contingency` checks on Table 1 counts, the stated sample sizes and the sex chi-square P value. It does not cover the five Table 1 percentages that could not be bound to printed denominators, the Table 2 odds ratios, the model Ns (not printed), the 63 inequality P values in Table 2, the supplement, or the figures. The published corrigendum concerns one reference only. The findings concern printed counts and percentages only; they say nothing about how the survey was carried out or how the tables were compiled.

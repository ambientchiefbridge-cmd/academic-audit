# Audit Report: Modifiable risk factors and long term risk of type 2 diabetes among individuals with a history of gestational diabetes mellitus: prospective cohort study.

- Work ID: `nutr-pmc9490550`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj-2022-070312`
- PMCID: `PMC9490550`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc9490550` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9490550&retmode=xml` (SHA-256: `0fdb09ee9a4fe8ccd1dc15c20a61ae0fd7ce9165d3e86cd0b5f391db0aa87a51`)

The target is a prospective cohort analysis in the Nurses' Health Study II of 4,275 women with a history of gestational diabetes mellitus, followed from 1991 to 2019, with 924 incident cases of type 2 diabetes. The paper reports five modifiable factors and their combined association with incident type 2 diabetes. The analysed material is the four printed tables of the article (Table 1 baseline characteristics; Table 2 combined factors; Table 3 stratified by body mass index; Table 4 stratified by family history and genetic risk score). The supplementary material was not downloaded, so no supplementary table was tested.

## Audited Claims & Verbatim Quotes

Six percentage blocks in Table 1 were tested as contingency checks: smoking status, total duration of breastfeeding, oral contraceptive use, menopausal status, white participants and family history of diabetes. Each block was quoted from the cached article XML with the quoting tool, and the table footnote "Data are number (%) of participants unless stated otherwise" is the methods quote recorded for each check. The column sizes (n = 83, 810, 1,470, 1,284, 546 and 82) are printed in the Table 1 header.

Other printed values were compared with the tables by hand. The abstract's hazard ratios for one to five optimal factors (0.94, 0.61, 0.32, 0.15 and 0.08) equal the Model 2 column of Table 2 exactly. The abstract's 924 cases and 89 340 person-years equal the sums of the Table 2 rows (924 cases; 89,339.9 person-years). The Results sentence on the genetic risk score analysis (300 cases after 31,234.2 person-years) equals the sums of the Table 4 rows (300 cases; 31,234.3 person-years, a difference within the 0.1 rounding of ten cells). The sentence reporting zero cases in 677.4 person-years matches the Table 4 cell for five optimal factors.

## Deterministic Forensic Verification

Six contingency checks (chk-1 to chk-6) were sealed. They cover 82 printed percentages and the printed counts in each block. Every percentage was recomputed as count divided by column size and rounded half-up to one decimal place. All 82 reproduce. The column counts of the smoking, breastfeeding, oral contraceptive and menopausal blocks add to the printed column sizes in every column, so those four blocks are complete partitions. The two single-row blocks (white participants and family history) are not partitions and were checked against their column sizes only.

Recomputed by hand and not sealed, because no kernel mode checks rates or ratios: all 36 nonzero absolute risks per 1000 person-years in Tables 2 to 4 reproduce at one decimal (Table 2: 6 rates; Table 3: 10 rates; Table 4: 20 rates). The two zero rates are consistent with zero cases.

Table 4 splits reconcile to Table 2 by hand. With and without family history, the case counts add to the Table 2 counts for each number of optimal factors: 13 + 14 = 27; 182 + 128 = 310; 198 + 163 = 361; 112 + 63 = 175; 28 + 18 = 46; and 4 + 1 = 5. The family-history split totals 537 cases and the no-family-history split totals 387, which add to 924. The person-years agree within 0.1 at each level.

Hazard ratio intervals were checked by taking the geometric midpoint of each printed interval, which is the log-scale midpoint. The ten Table 2 ratios (Models 1 and 2, five optimal-factor levels each) were checked this way, and each lies within rounding of its interval. The Table 3 and Table 4 ratios were not checked this way. The Model 2 ratio for two optimal factors (0.61, interval 0.38 to 0.96) has a geometric midpoint of 0.604. That is consistent with rounding: the interval bounds are each known only to 0.005, and the midpoint would reach 0.605 if the lower bound were at least 0.379 and the upper bound at most 0.965. It is recorded as within tolerance and not sealed.

Table 3 was checked in part. The two body mass index strata have 1,985 and 2,227 women, which add to the stated n of 4,212 (the printed label reads "n=1 985 196 type 2 diabetes events", which reads as 1,985 women and 196 events). The stratum event counts are 196 and 728, which add to 924.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

This article is an epidemiological cohort study, so the counterfactual question is which printed values would change if the table arithmetic were different. For Table 1, a single altered count would change the percentage in its own cell and in no other, so the checked blocks would have shown a mismatch at the cell level. None did.

One discrepancy was found and is not sealed. Table 3 is stated to exclude 63 women with a baseline body mass index below 18.5, which lowers the sample from 4,275 to 4,212. The stratum event counts in Table 3 sum to 924, which equals the Table 2 total. The Table 2 person-years are 89,339.9 and the Table 3 person-years sum to 87,821.0, a difference of 1,518.9. If the excluded women had any events, the Table 3 total would be lower than the Table 2 total; the printed figures therefore imply that the 63 excluded women had no events, and person-years that the paper does not report. The paper does not state the events or person-years of the excluded women, so the implication cannot be tested from the article. The comparison is recorded as inconclusive.

The printed Table 2 rates imply the following sensitivity: changing one case count by one changes the printed rate by about 0.7 per 1000 person-years in the 27-case group and by less than 0.1 in the 310-case group. These values are derived from the printed person-years, not from the analysis code.

## Falsification Checks & Alternative Explanations

The percentage checks rely on the printed column sizes as denominators. The alternative explanation is that a percentage uses a different denominator, such as only respondents with a non-missing answer. For Table 1, every printed percentage reproduces with the printed column size, so no alternative denominator is needed to explain the printed values. The table footnote states that data are number (%) of participants, which supports the denominator used.

For Table 3, the alternative explanations are that the excluded women were counted differently in the event totals, or that the event totals were taken before the exclusion. The article does not state which applies, so the comparison is inconclusive and no finding is asserted.

For the hazard ratio interval check, the alternative explanation is that the printed ratios come from a model with a different scale or a different centering of the interval. The article states that Cox proportional hazards models were used, and no alternative scale was reported, so the check was restricted to rounding consistency.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic in the cached article XML. It is limited to six contingency checks on Table 1 and to hand recomputation of the rates, the case and person-year totals, and the Table 4 splits. The Cox model hazard ratios, their p values and the trend tests were not recomputed, because the underlying person-level data are not available to this audit. The supplementary tables, including the imputed-data analysis and the change-in-factor analysis, were not downloaded and are not tested. Figure 1 was not examined. Mean and standard deviation rows in Table 1 were not tested, because no kernel mode applies to them.

The verdict is REPRODUCED_CLEAN for the six sealed checks. It does not cover the Table 3 comparison recorded as inconclusive, and it does not assert anything about the causal interpretation of the associations, which the audit did not assess.

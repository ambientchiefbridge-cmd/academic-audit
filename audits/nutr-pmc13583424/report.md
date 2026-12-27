# Audit Report: Factors associated with clinical research participation among Medicare beneficiaries with prostate cancer in the United States

- Work ID: `nutr-pmc13583424`
- Track: `academic-audit` (clinical epidemiology, claims-based cohort)
- Journal: Frontiers in Oncology
- PMCID: `PMC13583424`

## Target Work & Canonical Source Anchors

- `pmc_pmc13583424` (`jats_xml`): the article XML for PMC13583424, retrieved from NCBI E-utilities. The cached source contains the article text, Table 1 (descriptive characteristics by documented research participation) and Table 2 (adjusted odds ratios from successive logistic models). The cached source contains no supplementary file.

The study is a retrospective claims analysis of the Medicare 5% Standard Analytical Files. It identifies men aged 65 and older with a prostate cancer encounter between 2016 and 2021 and compares 4,361 beneficiaries with at least one claim for ICD-10-CM code Z00.6 against 102,889 without (107,250 in total). County characteristics come from the AHRQ SDOH database. The paper reports that participation is uncommon (4.07 percent) and is associated with younger age, White race, higher comorbidity, metastatic disease, metropolitan residence and several county socioeconomic measures.

## Audited Claims & Verbatim Quotes

The Results text states "A total of 107,250 Medicare FFS beneficiaries with prostate cancer were identified in the database" and "Among these, 4,361 (4.07%) beneficiaries had at least one claim containing ICD-10-CM diagnosis code Z00.6 (Table 1)". Table 1 prints the group headers "No documented clinical research participation(n=102,889)" and "Documented clinical research participation(n=4,361)". The categorical rows print paired counts and percentages, for example "Metastatic disease, n (%)" with "18,605 (18.1%)" and "1,395 (32.0%)". The income-quintile rows print "Q4: $85,081-$114,110 | 14,557 (14.2%)" for the no-participation column and "702 (16.1%)" for the participation column. The Table 1 footnote reads "results with <11 outcomes were suppressed to ensure confidentiality", and the quintile cells Q1 and Q5 of the participation column are marked with an asterisk.

## Deterministic Forensic Verification

Four contingency checks were sealed. One fails and three reproduce.

The contingency check on the no-participation Q4 cell fails. The printed count 14,557 over the column N of 102,889 gives 14.148 percent, which rounds to 14.1, not the printed 14.2 (derived). The kernel reports a percentage mismatch. The same column's five quintile counts sum exactly to 102,889, and the other four printed percentages reproduce on that N, so the discrepancy is confined to the printed percentage.

The participation-column quintile block is unsealed. The printed counts 670, 2,859 and 702 sum to 4,231 against a column N of 4,361, a gap of 130 (derived). Q1 and Q5 are printed as suppressed. The footnote names cells under 11, so two such cells could hold at most 20 people (derived). A larger Q5 cell may have been hidden only to stop Q1 being worked out by subtraction, a common confidentiality step that the paper does not mention. The hidden values are not printed, so the paper gives no full set of counts to sum.

Three checks reproduce. The first covers ten binary rows over both columns (metastatic disease, the three race rows, urbanicity, the two home-value rows and the two distance-to-ED rows, 20 percentages in all); each printed percentage equals the exact count over its column N rounded to one decimal. The second covers the four no-participation quintile cells other than Q4 (Q1, Q2, Q3 and Q5, all reproducing). The third covers the three printed participation quintile cells (Q2, Q3 and Q4).

The one failing cell is the Q4 no-participation percentage (14.148 against the printed 14.2).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Q4 cell, a printed 14.2 percent over N = 102,889 requires a count between 14,559 and 14,661 (derived). The printed count of 14,557 is two below that band, and any count inside the band would break the column's exact sum of 102,889 (derived). The printed percentage is therefore the value that does not agree with the rest of the table. Replacing 14.2 with 14.1 closes the rounding miss and the five printed percentages then sum to 100.0 (derived), against 100.1 as printed.

For the participation quintile block, the printed percentages reproduce on 4,361 (derived), so the two hidden cells together hold 130 people. The no-participation column has 0.4 percent in Q1 and 2.6 percent in Q5, and the same shares of 4,361 would be about 17 and 113 people (derived). A Q5 cell of that size fits the gap. It does not fit the footnote's wording, which gives only the under-11 rule.

The region block of Table 1 does not reach the kernel as a finding. The no-participation regions sum to 102,495 against 102,889 (gap 394, derived), and the participation regions sum to 4,359 against 4,361 (gap 2, derived). Each printed region percentage reproduces on its own block sum (for example 22,198 of 102,495 gives 21.7, derived), not on the column N. The paper prints no missing-region count and no total for the block, so under the repository rule this shortfall is listed as unsealed.

## Falsification Checks & Alternative Explanations

Each contingency check was run with the printed column N values (102,889 and 4,361) as denominators. The table footnote and methods were read for alternative explanations. The footnote on suppression was checked against the quintile block. Read literally it accounts for at most 20 of the 130 people in the participation column, but suppression to protect a neighbouring cell would account for the rest, so the block is unsealed. The methods state that county measures were linked from the 2020 AHRQ SDOH database, and some table notes describe county values as percentages of county residents; neither changes a count in the table.

The alternative for the Q4 cell that the paper's own counts support is the printed count. A printed count of 14,568 or 14,600 would print 14.2 but would break the exact column sum, so it is not an alternative the paper supports (derived).

The adjusted odds ratios in Table 2 were checked by hand, not sealed. For each printed aOR with its 95 percent CI, the log-scale midpoint reproduces the aOR within rounding. Seven rows print a numeric p value, and each lies inside the range derived from the rounding of its estimate and bounds (derived; the other rows print p below 0.001). The narrowest interval checked is the post-high-school education row (1.005, 0.999 to 1.010) with printed p = 0.054; its rounding range is 0.031 to 0.141 (derived), so 0.054 is consistent. The distance-to-ED row with p = 0.003 and the South region row with p = 0.039 also fall inside their derived ranges. A kernel check would be containment-only for most of these narrow intervals, which is why none was sealed.

The continuous rows of Table 1 (means and SDs) were not sealed. No overall column is printed for them, so the weighted-mean conservation rule does not apply, and GRIM at one decimal on n above 10 is not substantive.

## Limitations & Scope of Verdict

The audit covers the article XML as cached: Table 1 categorical rows, the Table 1 income-quintile block, the region block (as an unsealed observation), and the Table 2 odds ratios and p values checked by hand. It does not cover the claims database, the county linkage, or the model specifications behind Table 2, which the paper describes only in outline. The supplementary Table 1 listing metastatic disease codes was not retrieved. The verdict is FINDING_CONFIRMED on the basis of one sealed kernel failure, a descriptive percentage in Table 1 that misses by 0.05 points. It does not feed the adjusted models, and the headline associations in Table 2 are unaffected by it on the evidence available here. No check was adjusted to pass.

# Audit Report: Development and upgrading of public primary healthcare facilities with essential surgical services infrastructure: a strategy towards achieving universal health coverage in Tanzania

- Work ID: `appl-pmc7076948`
- Track: `applied-econ`
- DOI: `10.1186/s12913-020-5057-2`
- PMCID: `PMC7076948`
- Journal: BMC Health Services Research

## Target Work & Canonical Source Anchors

The target is a documentation study of public primary health facilities in Tanzania. It counts dispensaries and health centres constructed, renovated or assessed through December 2015 and August 2019. The audited source is the PMC JATS XML record `pmc_pmc7076948` (SHA-256 `abbc541d50c444378b720c4c1d23ac9f58c343ea24b044df9c793a493c943f68`), cached as `PMC7076948_fullText.xml`. The precheck found no supplementary file and no retraction notice.

The scope of this audit is Table 5, the rural and urban breakdown of N = 5072 facilities up to December 2015. Table 2 was read for context: the Table 5 totals of 4554 dispensaries and 518 health centres match the government-owned counts printed in Table 2. Figures were not used. The methods section states that inferential statistics are chi-square tests in a bivariate analysis.

## Audited Claims & Verbatim Quotes

The table caption reads: "Table 5 Descriptive results of public primary health facilities by settings (urban and rural) ( N = 5072) up to December 2015". The methods statement reads: "Bivariate analysis using chi-square test". The results text states that distance to facilities is associated with location: "We also found that distance to the Public primary health facilities to be significantly associated with location of facilities ( P < 0.0001)". The text also reports a training association at P < 0001, which is read here as P < 0.0001. Those two associations are the claims that depend on Table 5 rows. The text gives rural and urban totals of 4566 and 506 facilities. Neither total matches the Table 5 cells, which sum to 4542 or 4563 rural and 507 or 530 urban depending on the row.

## Deterministic Forensic Verification

Twelve blocks of Table 5 were examined: HF level, distance, years of operation, training status, CEMONC functionality of health centres, phone availability, water, electrical power, incinerator, placenta pit, waste bin, and physical status A-B against C-G. Nine of those blocks produced sealed checks after review (two Total-column blocks were withdrawn, as explained below); the placenta pit block reconciles on counts, and its single percentage problem is listed below as not counted. Two printed chi-square p-values were also recomputed (HF level and years of operation); they are described below and, after review, are not sealed. Nine checks were sealed in total.

Results by verdict. Two checks were REPRODUCED_CLEAN: the CEMONC functionality row (70, 45, 381, 22 with totals 115 and 403) and the HF-level counts (4091, 463, 451, 67 with totals 4554 and 518). Both reconcile exactly on counts and row totals. The printed percentages in those two rows were also recomputed by hand and reproduce at the printed precision. The paper does not print the column denominators behind those percentages, so the kernel binds only the counts and totals, and the percentage reproduction is reported here rather than sealed. Seven were CONTINGENCY_MARGIN_IMPOSSIBILITY, listed below. Substantive clean checks counted: 2 (count reconciliations).

Total-column reconciliation failures. The Total column is compared with the sum of the rural and urban cells. Nine blocks were compared; seven are sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY. In each sealed block at least one printed total is smaller than the rural plus urban sum of the same row, which no missing or unclassified facility can explain, because a total cannot contain fewer facilities than its own parts. For distance, phone, water, electrical power and incinerator, the Total column and the cell sums also add to the same block count (5070), so the Total column distributes the same facilities differently from the cells. The training-status and waste-bin blocks were withdrawn at review: in both, every printed total exceeds its cell sum, which is what facilities missing from the location split would produce, so they are not arithmetic impossibilities.

| Row (Total column) | Printed totals | Rural + urban sums | Difference |
| --- | --- | --- | --- |
| Distance < 5 / 5-10 / 11-20 / > 20 km | 1369 / 2159 / 857 / 685 | 1460 / 2302 / 882 / 426 | -91 / -143 / -25 / +259 |
| Years of operation < 5 / 5-10 / > 10 | 507 / 811 / 3752 | 587 / 917 / 3567 | -80 / -106 / +185 |
| Training status < 50% / 50%+ (withdrawn) | 2282 / 2790 | 1782 / 1827 | +500 / +963 |
| Phone availability yes / no | 1775 / 3295 | 258 / 4812 | +1517 / -1517 |
| Water available yes / no | 1673 / 3397 | 1631 / 3439 | +42 / -42 |
| Electrical power yes / no | 2129 / 2941 | 2136 / 2934 | -7 / +7 |
| Incinerator yes / no | 1034 / 4036 | 1037 / 4033 | -3 / +3 |
| Physical status A-B / C-G | 4005 / 1065 | 3990 / 1081 | +15 / -16 |
| Waste bin yes / no (withdrawn) | 127 / 4943 | 119 / 4838 | +8 / +105 |

P-value rows whose recomputed decision differs from the printed one (not sealed). The HF-level chi-square reports 5.39 with P = 0.015. Recomputed from the printed cells, the uncorrected chi-square is 3.81 (P = 0.051), the Yates-corrected value is 3.52 (P = 0.061), and Fisher's exact P is 0.058. None of these reproduces 0.015 and all three fall above 0.05, so the significance decision changes. The years-of-operation row reports 2.39 with P = 0.124. Recomputed from the printed 3 by 2 cells, the chi-square is 8.38 on 2 degrees of freedom with P = 0.015, so the decision also changes. These two rows were not sealed at review. The printed HF-level chi-square of 5.39 itself gives P = 0.020, so the printed statistic and the printed P are both below 0.05 while the cells are not. More generally, the printed chi-square column does not reproduce from the printed cells in any of the eleven blocks (see the next paragraph), which shows that the tests were computed on counts that differ from the printed cells. Because the table's own cells are inconsistent with its Total column and its test statistics, it cannot be established which printed values the tests used, and these two decision changes are recorded as unresolved rather than as deterministic p-value errors.

Discrepancies seen but not counted. For these rows the recomputed p-value falls on the same side of 0.05 as the printed one, so the decision does not change and the rows were left out of the checks. Printed chi-square values were compared with recomputed uncorrected values: distance 242.63 printed against 519.8 recomputed (P below 0.0001 in both); training 72.23 against 74.23; phone 45.41 against 59.46; incinerator 9.53 (P 0.002) against 12.37 (P 0.0004); placenta pit 10.41 (P 0.001) against 13.71 (P 0.0002); waste bin 8.14 (P 0.007) against 8.59 (P 0.0034); physical status 0.514 (P 0.278) against 2.235 (P 0.135); water 0.983 (P 0.161) against 1.422 (P 0.233); electrical power 1.943 (P 0.09) against 2.477 (P 0.116). Single-cell percentage problems were also not counted: the urban placenta pit yes percentage prints 33.4 but 132 out of 507 is 26.0 percent, and the placenta row totals (1693 and 3377) do reconcile with the cells. Percentages within 0.2 point of their rounding bound were not counted either, for example the distance total 2159 printed as 42.5 percent against 42.6 computed. In Table 2 the district hospital total prints 108 (94.6%), but 108 out of 184 is 58.7 percent. Rows run: 12 Table 5 blocks plus 2 p-values. Rows sealed: 9. Rows that missed or sat near a threshold: all nine margin blocks (seven sealed), both p-value rows, and the placenta urban percentage.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation that fails. The printed rural and urban cells are summed row by row and compared with the printed Total column. For the incinerator row (and the withdrawn training row) the printed total percentages reproduce against the printed base of 5072 facilities, so the Total column agrees with its own percentages but not with the cells beside it. For the phone row, the printed total of 1775 would require 1517 facilities that the rural and urban cells do not contain. The printed total percentages of 55 and 65 also sum to 120 percent, so no single corrected count reproduces both. Those values are printed, the 258 and 4812 sums are derived, and the 1517 difference is derived.

For the HF-level p-value, the printed chi-square of 5.39 gives P = 0.020 with one degree of freedom, and a P of 0.015 would require a chi-square of about 5.92. The recomputed statistic is 3.81. For the years row, the printed 2.39 gives P = 0.122 on one degree of freedom and P = 0.303 on two, so neither reproduces the printed 0.124. The recomputed 8.38 needs to be read on two degrees of freedom, which is the correct df for a 3 by 2 table. The printed values therefore cannot be reproduced under either df.

Sensitivity to the denominator: the percentages in the water, electrical, phone and distance rows imply a rural base of 4563 and an urban base of 507, while the HF-level row implies a rural base of 4542 and an urban base of 530. The years urban column sums to 508 although its percentages use 507. These base differences are printed inconsistencies and are not used as a source of recomputed counts.

## Falsification Checks & Alternative Explanations

Tests considered as alternatives for the p-value rows: the uncorrected chi-square, the Yates-corrected chi-square, Fisher's exact test (2 by 2 only), and the alternative degrees of freedom for the 3 by 2 table. The uncorrected values are 0.051 for HF level and 0.015 for years. None of the variants reproduces the printed 0.015 or 0.124 with the printed decision. The printed text names only the chi-square test, so no other test was substituted.

Alternative explanation for the margin rows: an undisclosed exclusion or a different denominator could in principle explain a Total column that differs from the cells. The margin test compares counts only and does not depend on a denominator, so no base choice removes the discrepancy. The table footnote defines the physical status codes A to F and does not state any missing-data rule, so no declared exclusion was found. No exclusion was assumed in the sealed checks.

Falsification fields: for each CONTINGENCY_MARGIN_IMPOSSIBILITY check, the table footnote was read and the footnote quote recorded. For the two p-value rows, the leading alternative is that the chi-square tests were run on an analysis sample whose counts differ from the printed cells; the chi-square column as a whole supports that reading, and it cannot be rerun without facility-level data, so those rows are not sealed. For the two REPRODUCED_CLEAN checks, the methods sentence is the same.

Alternative explanations for the text: the text reports 4566 rural and 506 urban facilities and gives 695 health centres (15.7 percent) with 513 government-owned, whereas Table 2 prints 701 (15.8 percent) and 518. These text-to-table differences were noted but are not kernel checks and were not counted. The text also attributes 1693 facilities to physical status B, but 1693 is the printed placenta pit total in Table 5, so the text and table attribute that number differently. This was not counted.

## Limitations & Scope of Verdict

The verdict covers arithmetic and test-statistic consistency of the printed Table 5 and the printed national totals in Table 2. No facility-level data were available, so the cell counts cannot be checked against source records and the audit does not establish which cell or total is correct. The FINDING_CONFIRMED verdict states that the printed numbers do not reconcile, not what the true counts are.

Table 4 was not sealed. Its 2019 row has missing cells in the cached source, so the annual rate column cannot be recomputed. Figures were not used, and the 3 figures were not read for values. The reported rates in Table 4 were not verified.

Neither the authors' intent nor the policy conclusions are assessed. This audit does not assess the paper's headline conclusions beyond the Table 5 and Table 2 numbers it checked. The two chi-square rows whose recomputed decisions differ from the printed ones are not sealed, because the printed tests evidently used counts other than the printed cells. The sealed defects concern the Total column, and headline impact is recorded as unclear.

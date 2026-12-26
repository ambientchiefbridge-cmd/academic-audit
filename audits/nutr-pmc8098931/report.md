# Audit Report: Prognostic significance of myeloid immune cells and their spatial distribution in the colorectal cancer microenvironment.

- Work ID: `nutr-pmc8098931`
- Track: `nutrition-epi`
- DOI: `10.1136/jitc-2020-002297`
- PMCID: `PMC8098931`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc8098931` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8098931&retmode=xml` (SHA-256: `4342dd172708dbd3a53a39e057fa4139abf35b2352372ea92524c1bb2ce0397e`)

The paper reports a multiplex immunofluorescence study of CD14+ monocytic and CD15+ granulocytic cells in 913 colorectal carcinomas drawn from two US prospective cohort studies. It describes 4465 incident colorectal cancer cases in those cohorts, uses inverse probability weighting for tissue availability, and fits Cox models for colorectal cancer-specific mortality. The audit used the cached JATS XML. Tables 1, 2 and 3 are XML tables and were read in full. Figures 1 to 3 are images, and the online supplement (tables S1 to S11 and figures S1 to S13) was not retrieved, so no value from them was tested.

## Audited Claims & Verbatim Quotes

Table 1 is the baseline table for the 913 cases, stratified by quartiles of CD14+ and CD15+ density. Its footnote reads: "Percentage indicates the proportion of patients with a specific clinical, pathologic or molecular characteristic among all patients or in strata of myeloid cell density." The Methods state that characteristics were compared using the χ2 test and Spearman rank correlation, as appropriate. The Results report, for intraepithelial CD14+HLA-DR− cells, a fourth-quartile hazard ratio of 1.78 (95% CI 1.25 to 2.55) with P trend 0.0003. That value is printed identically in Table 3. The Results hazard ratios for the stromal CD14+ (0.47, 0.31 to 0.69) and stromal CD15+ (0.61, 0.42 to 0.89) fourth quartiles are identical to Table 2.

## Deterministic Forensic Verification

Table 1 has 31 printed rows in 12 blocks, each with 9 columns (all cases, four CD14 quartiles, four CD15 quartiles). That gives 279 printed percentage cells. Each cell was recomputed from its printed count, and rounding was tested under both half-up and half-even rules. Two denominators were available for each cell: the printed header N (913 for all cases, 228 or 229 for each quartile), and, in two-row blocks only, the sum of the two printed counts in the same column. A block with four printed rows has a block sum that cannot be bound to printed tokens, so a cell that reproduces only on that sum is left unsealed.

Of the 279 cells, 201 were sealed as contingency-kernel cells. 120 use the printed header N and 81 use a two-row sum. Of the sealed cells, 199 reproduce and 2 do not. The remaining 78 cells are unsealed: 36 in the AJCC stage block and 36 in the neoantigen block, which reproduce on their four-row block sums (851 and 412 patients), and 6 in the tumor-location block (Cecum quartile columns 1 and 4, ascending colon columns 4 and 7, rectum columns 0 and 5), which reproduce on the four-row block sum of 907. These cells are not claimed as passing checks.

Fourteen checks were sealed: twelve contingency checks and two conservation checks. Ten contingency checks reproduce: sex, year of diagnosis, family history, tumor location (sealed cells only), tumor differentiation (well-to-moderate row), MSI, CIMP, KRAS, BRAF (mutant row) and PIK3CA. Two are single-row checks with one failing cell each: chk-6 (tumor differentiation, poor row, all-cases cell 88 printed as 9.7) and chk-11 (BRAF mutation, wild-type row, CD14 Q2 cell 196 printed as 87). Both are sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY findings at tier 3, with no effect on any reported significance decision.

The two conservation checks (chk-13 and chk-14) test the Rectum row. Table 1 prints 178 rectal cases overall. The CD14 quartiles hold 45, 53, 41 and 41, and the CD15 quartiles hold 42, 52, 44 and 42. Both sets sum to 180 (derived), 2 more than the printed total. The quartile sizes (228, 228, 229 and 228) sum to 913, so the quartiles cover every case. Because both markers give the same 180, the all-cases count is the value that stands apart. The printed 20 per cent fits either count on the location total (178/907 = 19.6, 180/909 = 19.8, derived). Both checks are sealed at tier 2.

An automated precheck listed nine count and percentage items. All nine were rechecked. Each reproduces on its block sum, except the all-cases poor-differentiation cell, which is chk-6. The BRAF cell in chk-11 was found on the full row check and was not on that list.

Hazard ratios in Table 2 (72 rows with a printed CI) and Table 3 (48 rows) were checked by hand on the log scale. For each row, the exponentiated midpoint of the printed CI was compared with the printed ratio, allowing half a unit of rounding on each CI limit and on the ratio. All 120 rows fall within those bounds. These midpoint checks were computed by hand and are not sealed as kernel checks, because a midpoint test does not test the P values and the per-row P values are not printed. Each quartile block in Tables 2 and 3 sums to 283 colorectal cancer-specific events and 613 all-cause events. P trend values, P interaction values and the G-cross values depend on individual-level data that are not printed and were not tested.

Sibling splits of printed means were checked by hand and not sealed. The quartile-weighted mean age is 68.87 for CD14 and 68.85 for CD15, against 68.8 printed (gaps 0.07 and 0.05). The quartile-weighted LINE-1 mean is 62.53 for CD14 and 62.55 for CD15, against 62.5 printed (gaps 0.03 and 0.05). All four gaps are within two half-units of the printed precision, and no conservation check was sealed for them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Poor differentiation, all cases. The printed 9.7 reproduces only with a denominator between 903 and 911. The well-to-moderate printed 90 reproduces only with a denominator between 911 and 920. The only denominator satisfying both is 911, which is smaller than the 912 patients that the two printed counts sum to, so it cannot be the denominator. At the printed N of 913, 88 gives 9.64 per cent, which rounds to 9.6. A count of 89 gives 9.75 per cent, which rounds to 9.7, and 824 plus 89 equals 913 exactly. The printed percentage therefore implies a count of 89 at N = 913, one unit above the printed 88. The quartile counts do not support that reading: they sum to 88 for both markers (15 + 13 + 25 + 35 and 18 + 16 + 18 + 36, derived). The count of 88 is therefore consistent within the table, and the percentage is the value that does not fit.

Rectum, all cases. The row conserves if the all-cases count is 180. The location block then sums to 909 instead of 907, still below 913, which leaves 4 cases without a recorded location. The Cecum row supports this: 159 is printed as 17 per cent, which fits 909 (17.49) and 913 (17.42) but not 907 (17.53, all derived).

BRAF wild-type, CD14 Q2 column (196 of 224). The exact value is 87.5 per cent. Half-up and half-even rounding both give 88, so the printed 87 is outside both rounding rules. The companion mutant row prints 28 (13), which is 12.5 per cent and rounds to 13 under half-up rounding only. The printed pair (87 and 13) sums to 100, but no single denominator reproduces both values: the wild-type percentage needs a denominator of 225 or 226, and the mutant percentage needs one between 208 and 224. At the header N of 228 the wild-type value would be 85.96 per cent. The counts (196 and 28) sum to the block total of 224. The discrepancy is therefore one of rounding in the printed percentages.

## Falsification Checks & Alternative Explanations

For chk-6 the benign alternatives were rerun. Denominator 912 gives 9.649 and fails. Denominator 913 gives 9.64 and fails. Denominator 907, the tumor-location block total, gives 9.70 and passes, but the same denominator gives 90.85 per cent for the well-to-moderate row, which prints as 90, so that alternative fails in the adjacent row. Denominator 911 passes both rows but cannot hold 912 printed patients. No benign alternative explains the cell.

For chk-13 and chk-14 the alternatives are missing data and overlapping groups. Missing locations would make the quartile sum smaller than or equal to the total, not larger. Quartiles are exclusive groups, and their sizes sum to 913, so no case can be counted twice. The Table 1 footnotes state no exclusion for this row.

For chk-11 the benign alternatives were also rerun. Denominator 224 gives 87.5 per cent for the wild-type row, a tie that fails under both rounding rules. Denominators 225 and 226 pass the wild-type row and fail the mutant row (28 of 225 and 28 of 226 both give 12.4 per cent, against the printed 13). Denominator 228 gives 85.96 per cent and fails. No benign alternative explains the cell. The printed pair is reproduced only if the two exact ties were rounded in opposite directions, and the paper does not state a rounding rule.

Missing-data alternative. The block totals below 913 are not explained by a footnote. The Table 1 footnote states that percentages use all patients or strata, which would make the header N the denominator. Under that reading most rows would not reproduce, while most rows reproduce on their block totals. The paper does not state the missing counts, so the block-total reading is an assumption. It does not change chk-6 or chk-11, both of which fail under the header N and under the block total.

Text against table. The Results attribute 613 all-cause deaths and 283 colorectal cancer-specific deaths to the 4465-case cohort. Each quartile block in Tables 2 and 3 sums to these same totals for the 913 cases. The paper does not state whether the event columns describe the 913 cases or the full cohort, so the two counts were not sealed as a conflict.

## Limitations & Scope of Verdict

The verdict covers the printed values of Tables 1 to 3 and the abstract and Results numbers that repeat them. It does not cover Figures 1 to 3, the G-cross values shown only in figures, the supplementary tables, or the per-row P values, which are not printed. The 78 unsealed Table 1 cells are listed above with their reasons. The 4465-case and 913-case populations are not reconciled in the paper, and that point is reported as unsealed. The text prints "6 63 854 CD14+ monocytic cells", which was read as a spaced thousands separator and was not tested. No individual-level data were available, so no conservation or regression check that needs raw data was run. Two sealed findings are tier 3 percentage discrepancies of one unit, and two are tier 2 count discrepancies of 2 cases in one row. None changes the Cox model results, the survival comparisons, or any significance decision stated in the paper.

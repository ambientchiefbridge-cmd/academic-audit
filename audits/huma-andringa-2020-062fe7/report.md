# Audit Report: Sampling Bias and the Problem of Generalizability in Applied Linguistics

- Work ID: `huma-andringa-2020-062fe7`
- Track: `humanities`
- DOI: `10.1017/s0267190520000033`
- PMCID: ``
- Journal: Annual Review of Applied Linguistics

## Target Work & Canonical Source Anchors

The target is a short position paper by Sible J. Andringa and Aline Godfroid, published online in 2020 in the Annual Review of Applied Linguistics. The canonical source is the open-access PDF recorded in `source_snapshot.json` (source `pdf_huma-andringa-2020-062fe7`, SHA-256 `6b449e4b8f09a5ba0d70c66a12b35f972a8e0aa5f54e9f05494a0144dca85ea1`). Precheck reports nine pages and about 4,293 words.

The paper is argumentative rather than empirical. Its only tabulated quantitative content is Table 1, which summarizes participant-sample composition across 17 meta-analyses of applied linguistics research published between 2014 and 2019. The text sentence that introduces the table states that the selection covers 863 studies. The PDF text layer scrambles the cells of Table 1, so the cell values were read from a rendered image of the two pages that carry the table (PDF pages 3 and 4, rendered at 2.2 times scale) and transcribed row by row. All values in the transcription are read from that image. The printed row percentages and the printed totals row were then checked against the transcribed counts, as described below.

## Audited Claims & Verbatim Quotes

Four printed statements were audited. Each is quoted from the source with the `desk.py quote` locator.

1. Page 2, pooled university share: the text states that the table shows 65% of all samples were university student samples. This is a printed value.
2. Page 2, pooled young-learner share: the text states that young learners accounted for 25% of the research database. This is a printed value.
3. Page 5, adult university share: the text states that 88% of all adult samples are university student samples. This is a printed value.
4. Page 2, sample size: the text states that the selection covers 863 studies across 17 meta-analyses. This is a printed value.

Table 1 itself is quoted through its totals row (page 4, values 863, 108, 143, 652, 49, 12, 29, 65, 25, 88). The methods sentence that introduces Table 1 (page 2) is used as the methods quote for each check.

## Deterministic Forensic Verification

Four `contingency` checks were run through the kernel. Each check is a percentage-feasibility test: it asks whether the printed integer percentage is reachable from the stated count and denominator under standard rounding to zero decimals.

Check 1 tests the pooled young-learner share. The young-learner count is the elementary plus high-school total, 108 plus 143, which is 251. The denominator is the printed grand total of 993, which is the sum of the printed totals row for elementary school, high school, university, language institute, missing, and other. The derived value is 251 divided by 993, which is 25.28 percent. The printed value 25 lies inside the rounding interval of 24.5 to 25.5, so the check reproduces. Using the sum of the cells instead of the printed totals gives 242 divided by 984, which is 24.59 percent and also rounds to 25.

Check 2 tests the university share of each of the 17 rows. The numerator is the university count for the row. The denominator is the row total including the missing-data column. All 17 printed row percentages reproduce under that denominator, and the check returned no anomalies.

Check 3 tests the young-learner share of each of the 17 rows, with the same denominator. All 17 reproduce. The Sharifi et al. row carries a footnote stating that its 45 entry combines elementary and high-school samples, and that combined figure was used as the numerator.

Check 4 tests the adult university share of each row. The denominator is the university count plus the language-institute and other counts, with the missing-data column excluded. All 17 printed values reproduce under this convention, and the row-level results are consistent only with the missing-data column excluded, because the Boulton and Cobb row reproduces its printed 100 only under that exclusion.

Every number in this section is computed from the transcription. None of the four checks returned an anomaly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the figure is a chain from counts to shares. Cell counts are summed into a denominator, a numerator is selected by category, and the ratio is rounded. For the pooled university claim, the printed 65 percent is not reproduced by rounding. The printed grand total of 993 gives 652 divided by 993, which is 65.66 percent. The rounding interval for a printed 65 is 64.5 to 65.5, so the derived value lies 0.16 percentage points above the upper bound. That gap is below the 0.2-point threshold and matches the pattern in which a value is truncated rather than rounded. The alternative denominator from the sum of the cells is 984, which gives 66.26 percent. For a rounding match to 65 with the numerator of 652, the denominator would need to lie between 996 and 1010. These values are derived and are not asserted as the paper's intended denominator.

For the pooled adult university claim, the printed 88 percent reproduces when the denominator includes the 12 missing-data entries, giving 652 divided by 742, which is 87.87 percent. Under the row-level convention used in Check 4, which excludes the missing-data column, the denominator is 730 and the value is 89.32 percent. That value lies 0.82 points above the rounding interval for 88. The printed value therefore depends on the denominator, and the derived 88 percent is reached only if the denominator is 737 to 745. This is recorded as a denominator-dependent discrepancy and not as a finding.

Two printed column totals differ from the sums of their cells. The elementary-school column total is printed as 108, while the 17 cells sum to 99. The articles column total is printed as 863, while the cells sum to 899. The footnote to Table 1 states that the number of articles and the total number of samples do not correspond exactly, which covers the articles column. The elementary-school difference of 9 is not covered by any footnote, cannot be assigned to a single cell from the transcription, and does not change any printed percentage, because the pooled young-learner share rounds to 25 under both the printed total and the cell sum.

## Falsification Checks & Alternative Explanations

The principal alternative to the reproduced checks is a transcription error. The row values were read from a rendered image rather than from the text layer, so the 17 row checks were treated as a test of the transcription as well as of the printed percentages. The row-level percentages reproduce exactly under the stated conventions, which makes a systematic transcription error unlikely, though not impossible for a single cell.

The second alternative is that the printed percentages were computed under conventions the paper does not state. The pooled 65 percent is consistent with truncation of 65.66 percent. The pooled 88 percent is consistent with a denominator that includes missing-data entries. Neither convention is stated in the paper, and both are recorded above without being counted.

The third alternative is that the column-total differences arise from composite or partially reported cells. The Sharifi et al. footnote shows that at least one cell combines two categories, and footnote 3 discloses non-correspondence between articles and samples. These explanations account for the articles column difference, and they do not account for the elementary-school difference of 9.

The methods quote used for each check is the sentence that introduces Table 1, which states that the table lists sample information coded by the meta-analyses. No further methods statement was needed to reproduce the printed row values.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of Table 1 and the three printed pooled percentages, and only the four checks listed above. It does not evaluate whether the 17 meta-analyses were selected appropriately, whether the coding of participant background in the underlying meta-analyses is accurate, or whether the broader argument about generalizability holds. The verdict also does not cover any supplementary material, which the precheck did not detect.

The table values were transcribed from a rendered page image and were not extracted from a machine-readable source. Those values are therefore read values, not printed text. The pooled and row-level percentages are derived from the transcription. The printed percentages and printed totals are the values the paper reports.

Three items are recorded as discrepancies and are excluded from the checks: the elementary-school column total, the articles column total disclosed by footnote, and the two denominator-dependent pooled shares. The verdict REPRODUCED_CLEAN is limited to the four verified checks, and it should be read with those discrepancies in view. This report makes no statement about the authors' intent.

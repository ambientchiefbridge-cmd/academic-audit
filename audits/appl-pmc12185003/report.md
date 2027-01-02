# Audit Report: Home settings are associated with less functional decline among older adults compared to community-care foster homes and skilled nursing facilities in Hawaii.

- Work ID: `appl-pmc12185003`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0326944`
- PMCID: `PMC12185003`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12185003` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12185003&retmode=xml` (SHA-256: `a24940b956d08b24f1b759ba7b7d2a759424fa2872af592b49f3e58ad176bc00`)

The article reports a longitudinal comparison of Hawaii level-of-care (LOC) scores for Medicaid recipients aged 65 or older in three settings: home, foster home and nursing home. Follow-up was at least two years with no change of setting. The unmatched sample has 5,315 people (home 2,354, foster home 1,185, nursing home 1,776). Another 3,094 people were excluded. A propensity-matched sample has 852 people, 284 per setting. The primary outputs are linear mixed-effects estimates (Table 2), and the descriptive inputs are Table 1 (baseline characteristics, three blocks of counts and percentages with chi-square and ANOVA p values) and Table 3 (matched-sample item means by setting). A further table appears in the response-to-reviewers sub-article (baseline characteristics by mental-illness diagnosis). The supplementary files and figure images were not retrieved, so the slope figure was not read.

## Audited Claims & Verbatim Quotes

The Methods state that "We first summarized baseline characteristics for the unmatched sample (n = 5,315) and the matched sample (n = 852) by setting. We then conducted Chi-square and one-way ANOVA tests to examine differences by setting." Table 1 prints the excluded-sample column header as "Excluded sample * (n = 3,094)". The sex rows of Table 1 read "Male 1,512 (28.4%) 650 (27.6%) 380 (32.1%) 482 (27.1%) 1,055 (34.1%) <0.0001" and "Female 3,803 (71.6%) 1,704 (72.4%) 805 (67.9%) 1,294 (72.9%) 2,038 (65.9%)". The footnote reads "n/r refers to no reporting of counts which are less than 11 for any Medicaid data."

The matched-sample sex and marital p values are printed as 0.783 and 0.197. The matched race p value is printed as 0.014. The age and LOC rows of Table 1 print ANOVA p values of below 0.0001 (unmatched) and 0.018 and 0.012 (matched). Table 3 prints the "All" column of matched means with its own p values, and the aggregated Cognition and ADL rows print 0.0079 and 0.1365. The Results state that the matched sample "included 852 individuals with 284 in each setting."

## Deterministic Forensic Verification

Run on the printed text and tables only; no raw data were available.

Table 1 count sums. Fifteen sums (sex, marital status and race, each over five columns: unmatched total, home, foster home, nursing home, excluded) were run. Fourteen reproduce exactly. In the excluded column, male 1,055 plus female 2,038 is 3,093 against a column n of 3,094; this is listed as unsealed, with the reason given below. The same column for marital status (339, 658, 397, 711, 989; total 3,094) and race (672, 277, 128, 516, 416, 260, 825; total 3,094) reproduces exactly (checks chk-3 and chk-4). Matched-sample sums (852 total; 284 per setting) reproduce for sex and marital status. For race, the three matched other-Pacific-Islander cells are printed as "n/r"; the printed setting totals imply 6, 6 and 3, which are below the n/r threshold of 11, and the implied total of 15 matches the printed all-setting figure.

Table 1 percentages. All 123 printed percentages (unmatched, excluded and matched blocks) were recomputed from their printed counts and denominators, and all 123 round to the printed value at one decimal. Zero misses.

Contingency tests. Unmatched sex: the four printed columns (home, foster home, nursing home, excluded) give a Pearson chi-square of 39.08 on 3 df, p = 1.7 x 10^-8, which agrees with the printed value below 0.0001. The three settings without the excluded column give 9.93 on 2 df, p = 0.0070. The P column is printed to the right of the excluded column, and the paper does not say which columns it covers, so this row is listed as unsealed. Matched sex (2 x 3): chi-square 0.490, p = 0.7826, printed 0.783 (check chk-5, passes). Matched marital status (5 x 3): chi-square 11.090 on 8 df, p = 0.1966, printed 0.197 (check chk-6, passes). Matched race (7 x 3, with the implied other-Pacific-Islander cells): chi-square 25.28 on 12 df, p = 0.0135, printed 0.014. This matches, but the cells are not printed and are not bound, so it is not sealed. The unmatched marital-status and race chi-square values (710 and 798 on 8 and 12 df for three settings; 788 and 929 on 12 and 18 df with the excluded column) give p far below 0.0001, as printed; these were computed by hand and not sealed.

Weighted-mean conservation (kernel subgroup_weighted_mean_conservation, including the pooled-SD identity). Four Table 1 rows were sealed (unmatched age, unmatched LOC, matched age, matched LOC; checks chk-7 to chk-10). All four pass. Thirteen Table 3 rows were run through the same kernel; all thirteen pass. Two of them were sealed (matched Cognition and ADL aggregates, checks chk-11 and chk-12). The Table 3 item means differ from the printed all-setting mean by at most 0.0067, inside the kernel's two-half-unit allowance of 0.01 for equal-sized subgroups.

ANOVA p values, recomputed by hand from printed n, means and SDs using one-way F tests with 2 and N-3 df. Table 1 unmatched age and LOC (below 0.0001) reproduce. Table 1 matched age gives p = 0.0203 at the printed decimals, with a grid over the half-unit rounding bounds of 0.0137 to 0.0294; the printed 0.018 lies inside. Table 1 matched LOC gives p = 0.0191, with bounds 0.0064 to 0.0480; the printed 0.012 lies inside. For the 13 Table 3 rows, a grid over the rounding bounds of every mean and SD was run. The printed values (0.0008, 0.0911, 0.291, 0.0217, 0.0003, 0.0011, 0.0079, 0.1365, 0.3139) and the below-0.0001 values all lie inside their bounds. Table 3 does not name its test; the one-way ANOVA named in the Methods was assumed.

Mixed-effects estimates (Table 2). Each of the 24 coefficient rows was checked for estimate-inside-CI, CI midpoint, and p-value consistency with the CI-implied standard error over the rounding bounds and every df from 1 to infinity. All 24 are consistent. Examples: matched nursing vs home, estimate -0.54, printed p 0.0993, admissible range 0.090 to 0.349; matched nursing vs foster, estimate -0.79, printed p 0.0156, admissible range 0.013 to 0.251; unmatched foster vs home slope, estimate -0.04, printed p 0.0886, admissible range 0.050 to 0.430. Twelve intercept and slope differences were checked as differences of printed values; each reproduces within the rounding of the operands.

Text against tables. The claims that home residents were younger (77.4 vs 82.1 and 84.1), more often married (20.8%), and had lower LOC (9.7) reproduce from Table 1. The matched home percentage married (8.1%) and means (81.9, 20.9) reproduce. The statement that sex and marital status do not differ after matching matches the printed p values 0.783 and 0.197. The statement that race and LOC differ after matching matches 0.014 and 0.012. The Table 3 statements about which setting scores highest on each item reproduce from the printed means.

Response-letter diagnosis table. The Yes rows for mental illness (191, 39, 322, 19, 11, 60) reproduce their printed percentages on the unmatched and matched denominators. The No rows are truncated in the cached text and were not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Excluded sex counts. The printed cells 1,055 and 2,038 sum to 3,093. One more person in either cell (1,056 or 2,039), or one person with no recorded sex, closes the gap to 3,094. The printed percentages of 34.1% and 65.9% reproduce on 3,094 and on 3,093, so they do not separate these readings.

Unmatched sex p value. The result depends on the columns tested. With the excluded column the p value is 1.7 x 10^-8 (4 columns, 3 df). Without it the Pearson p value is 0.00699 and the likelihood-ratio p value is 0.00757 (3 columns, 2 df). Only the first form agrees with the printed "<0.0001".

Sensitivity. The significance decision for sex is the same under every form above, because all the p values are below 0.05. Neither item feeds the mixed-effects estimates or the matched sample.

## Falsification Checks & Alternative Explanations

Alternative 1: the excluded sex counts leave out one person whose sex was not recorded. The header prints "Excluded sample * (n = 3,094)" for the whole column. The paper prints no total for the sex rows, no unknown-sex count and no statement that the data are complete. The marital-status block has its own "Unknown" row, which shows that missing characteristics occur in these records. The footnote also says that counts below 11 are not reported. One missing value therefore explains the gap, and it is not sealed as a finding.

Alternative 2: the unmatched P column covers four groups. The Methods say that baseline characteristics were summarized for the unmatched sample (n = 5,315) by setting and that tests were run "to examine differences by setting", which points to three groups. Table 1 prints the P column after the excluded column, its "All" row gives percentages over all four groups (28.0, 14.1, 21.1 and 36.8), and the text says that "excluded members showed different characteristics compared to those staying in the same settings (Table 1)", which points to four. The four-group test agrees with the printed value. Because the comparison is not stated, the row is not sealed as a finding.

Alternative 3: the Table 3 p values use a different test. The Methods name one-way ANOVA for between-setting differences. Every printed Table 3 p value lies inside the rounding bounds of one-way ANOVA, so no alternative is needed to explain them.

Alternative 4: the matched race p value depends on the suppressed cells. Using the implied cell values gives 0.0135, which rounds to the printed 0.014. The cells are not printed, so the result is not bound and is not sealed.

Alternative 5: the mixed-effects p values use an unstated df. Under every df from 1 to infinity and across the rounding bounds of each estimate and CI limit, the printed p values lie inside the admissible range, so no finding is made on them.

Text wording. The Results sentence about matched nursing homes says they had slightly lower LOC "compared to nursing home residents and residents at home." The comparison intended is with foster homes and with home; the table values are -0.79 (foster) and -0.54 (home, p = 0.0993). This is a wording error and is not sealed.

## Limitations & Scope of Verdict

This verdict covers the printed tables, the printed text and the cached JATS XML. No person-level data were available, so mixed-effects, propensity-score and random-intercept results could not be recomputed. Table 2 p values were tested only for consistency with their printed CIs. Supplementary tables and figure images were not retrieved, so the slope figure was not read and the supplement-derived counts were not checked. The response-letter diagnosis table is truncated in the cached text. The excluded sex count and the unmatched sex p value are listed above as unsealed because each depends on something the paper does not state. Run counts, counted from the sealed bundle after the final edit: 10 checks are sealed, and all ten pass (chk-3 to chk-12). Every check in the run set is listed above; rows run but not sealed include the excluded sex sum, the unmatched sex p value, the matched race p value, the unmatched marital and race p values, the thirteen Table 3 weighted-mean rows (two sealed), the four Table 1 and thirteen Table 3 ANOVA p values, the 24 mixed-effects p-value rows, and 123 percentages. All 123 percentages reproduced with no misses.

The verdict rests only on the ten sealed checks, each of which uses values the paper prints.

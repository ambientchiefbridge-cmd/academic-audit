# Audit Report: Weighting Procedures and the Cluster Forming Algorithm for Delete-k Jackknife Variance Estimation for Institutional Surveys. Research Report. ETS RR-06-15

- Work ID: `educ-ej1111395`
- Track: `education-policy`
- DOI: not listed in the source
- PMCID: not listed in the source
- Journal: ETS Research Report Series

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1111395` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1111395.pdf` (SHA-256: `0f2c2a329bdd7c1519b4c8487e0babb227e027ab2d75a01ea9d8e7e96a99cacd`)

The target is ETS Research Report RR-06-15 (June 2006) by Jiahe Qian, "Weighting Procedures and the Cluster Forming Algorithm for Delete-k Jackknife Variance Estimation for Institutional Surveys." The title and author on the first pages match the cached work record. The report is a 33-page methods document. It describes base weights, nonresponse and poststratification adjustments, a merge-dilute clustering algorithm and a delete-k jackknife variance estimator. Its worked example uses a 2004 institute sample of 800 students drawn from a base population of 9,340. The cached source is the text layer of the PDF; the source lists no supplementary file, so none was retrieved. The numbers checked are in Tables 1 to 4 and Tables C1 to C6 (pages 18 to 33).

## Audited Claims & Verbatim Quotes

The audited statements are the count and percentage tables of the worked example, the selection probabilities and nonresponse factors derived from them, and the standard errors reported in Table 4 and Table C6.

- Table C1 (page 30): "Native freshman Native RJ Transfer RJ Total No Count 4,153 2,621 1,545 8,319" and "Total 4,690 2,908 1,746 9,340."
- Table C2 (page 31): "Sampling Design for the 2004 Fall Example (n = 800)," with the cell counts "263 160 154 535" and "137 40 46 265," the percentages "65.8% 70.5% 65.5% 66.9%" and "34.3% 29.5% 34.5% 33.1%," and the totals "400 200 200 800."
- Table C3 (page 31): "103 81 184" and "32 15 47," with percentages 76.30%, 84.38%, 79.65%, 23.70%, 15.63%, 20.35%.
- Text (page 17): "The base population of interest in the study consisted of 9,340 students aged 18 and above."
- Text (page 20): "The standard error of the institute mean, estimated by the delete-k JRR approach with clusters formed by the merge-dilute algorithm, was 1.51."

## Deterministic Forensic Verification

The kernel sealed 6 checks: 1 reproduces and 5 are discrepancies. Four discrepancies are contingency checks on count tables and one is a mean check on Table C6.

- Table C1, Native RJ column total (discrepancy, `contingency`): the cell counts 2,621 and 283 sum to 2,904, but the printed column total is 2,908. The other two group column totals and both row totals match their cells. The printed grand total of 9,340 equals the sum of the row totals and the cell counts; the sum of the printed column totals is 9,344.
- Table C2, URM row totals (discrepancy, `contingency`): the printed No total of 535 and Yes total of 265 disagree with the cell sums of 577 (263 + 160 + 154) and 223 (137 + 40 + 46). The gaps are 42 in each row. The column totals 400, 200 and 200 and the grand total 800 match.
- Table C2, Native RJ percentages (discrepancy, `contingency`): the printed 70.5% (No) and 29.5% (Yes) disagree with 160 of 200 (80.0%) and 40 of 200 (20.0%).
- Table C2, Transfer RJ percentages (discrepancy, `contingency`): the printed 65.5% (No) and 34.5% (Yes) disagree with 154 of 200 (77.0%) and 46 of 200 (23.0%).
- Table C6, total mean (discrepancy, `table_ratio_and_subgroup`): the printed total of 172.75 is higher than the means of both strata, 171.28 for freshmen and 172.39 for juniors. The two strata are the whole assessed sample (135 + 96 = 231), so any weighted average with positive weights must lie between 171.28 and 172.39. The kernel uses the unweighted n and gives 171.74; the means are survey-weighted, so that value is not an estimate of the total, but the failure holds for every set of positive weights.
- Table C3, unweighted counts (reproduces, `contingency`): all margins and all six printed percentages match at two decimals with half-up rounding.

Rows run and counts: 6 kernel checks sealed (1 reproduces, 5 discrepancies). Hand recomputations that were not sealed are listed next.

- Table 1 selection probabilities: recomputed as n/N from the Table C2 cells and Table C1 counts. Freshman No 263/4,153 = 0.0633 (printed 0.063); Freshman Yes 137/537 = 0.2551 (0.255); Junior No 314/4,166 = 0.0754 (0.075); Junior Yes 86/484 = 0.1777 (0.178). All four reproduce. The junior values use the cell counts 160 + 154 and 40 + 46 rather than the printed URM totals.
- Table 2 nonresponse factors: recomputed as the invited cell count divided by the respondent count from Table C3. 263/103 = 2.553 (printed 2.553); 137/32 = 4.281 (4.281); 314/81 = 3.877 (3.877); 86/15 = 5.733 (5.733). All four reproduce.
- Table C4 and Table C5 margins: row, column and grand totals add exactly (for example, 4,134.72 + 530.73 = 4,665.45 and 8,323.10 + 1,016.90 = 9,340.00). The printed percentages reproduce. These counts are survey-weighted, so they were not sealed.
- Table C6 total standard errors: each total equals the square root of the jackknife SE squared plus the imputation error squared, recomputed for all 15 rows. Each printed total lies inside the rounding bounds of its three printed inputs.
- Table 4 and Table C6: the jackknifed SEs are identical in both tables (for example 1.51, 2.09, 2.19 and 4.52 in both).
- Text and Table 4: the text values 1.51, 2.09 and 2.19 match Table 4. The plain JRR values of 1.45, 1.99 and 2.12 appear only in the text and are not testable.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count tables contain two internal conflicts, and Table C6 contains a third. The first is a single-digit change in the Native RJ column total of Table C1: the cells sum to 2,904, and the printed total is 2,908. The printed percentages 90.3% and 9.7% reproduce on 2,904 (2,621/2,904 = 90.25%; 283/2,904 = 9.75%, printed 9.7%). On 2,908 the first would be 90.13%, which would print as 90.1%. So the percentages support the cell counts, and the total is the likely misprint. The grand total of 9,340 is consistent with the cell counts, and the printed column totals sum to 9,344.

The second conflict concerns Table C2. The printed URM totals (535 and 265) and the printed Native and Transfer RJ percentages (70.5%, 29.5%, 65.5% and 34.5%) imply different cell counts from the ones printed. The printed percentages imply 141 and 59 for Native RJ, and 131 and 69 for Transfer RJ, which sum to the printed URM totals. The printed cells 160, 40, 154 and 46 are the ones that reproduce the Table 1 probabilities and the Table 2 factors. So the worked computation uses the printed cells, while the printed margins and percentages were computed from different values. Which set the author intended cannot be determined from the text. Both possibilities are stated so a reader can decide.

The third conflict is the Table C6 total mean. With the Table C5 weighted totals (4,665.45 and 4,674.55), the printed total and junior mean would need a freshman mean of about 173.11. The freshman subgroup means of 170.21 (URM) and 173.37 (non-URM) combine to about 173.01 with the Table C5 counts, and the overall URM and non-URM means (167.31 and 173.40) combine to about 172.74. These comparisons suggest the freshman mean is the misprint. They rest on survey-weighted counts, so they are given as context and not sealed.

Values are labelled as follows. Printed values are those in the source tables and text. Derived values are the sums, percentages, ratios and square roots recomputed here from printed numbers. No value was read off a figure image, and the report contains no figures.

## Falsification Checks & Alternative Explanations

For each discrepancy, benign readings were tested. For the Native RJ total, the column total would be 2,904 if it were a typo, which the percentages support, and no reading makes the printed 2,908 consistent with the cells. For Table C2, the margins close at 535 and 265 only if the RJ cells are 272 and 128 in total, which would conflict with Tables 1 and 2. For the RJ percentages, the denominator of 200 is the printed column total and the sum of the cells, so no alternative denominator was needed. A reading in which the printed percentages are correct requires the cells 141, 59, 131 and 69, which is the same conflict.

The text says that nonresponse was the cause of the gap between the invited and assessed samples (page 18). That statement concerns assessed counts in Table C3, which reproduce. It does not explain a difference between the invited cells and the printed margins, because the invited sample is fixed at 800 by design.

Weighted versus unweighted. Tables C4 and C5 and the means in Table C6 are survey-weighted, so a weighted-mean comparison that depends on the weights was not sealed. The one sealed mean check does not depend on them. Table C3 and the cell counts of Table C2 are unweighted.

Table 3 (poststratification factors) could not be tested because the gender-by-stratum counts are not printed.

## Limitations & Scope of Verdict

The audit used the cached PDF text layer. Table layouts were read from that text, and the count tables were transcribed from it, so a transcription error in the extraction could affect a cell. Each discrepancy was checked against the printed cells of its own table and against the cells of other tables where the same value appears. The supplementary material, the replicate-level data and the software output were not retrieved.

The verdict is FINDING_CONFIRMED on five discrepancies in Tables C1, C2 and C6, each classed tier 2 and recorded with headline impact does_not_affect_headline. The headline of the report concerns the comparison between the delete-k and plain jackknife standard errors in Table 4. Those standard errors, and the cell counts that feed the worked weights, reproduce within rounding. The verdict does not evaluate the estimator's design properties, the clustering choice or the text claims that are not printed in a table.

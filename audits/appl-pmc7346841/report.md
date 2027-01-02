# How many jobs can be done at home? A check of the US totals and Table 1

## Target Work & Canonical Source Anchors

Jonathan I. Dingel and Brent Neiman report that 37% of US jobs could be done entirely at home and that these jobs account for 46% of wages. Both percentages reproduce using their released calculation. An important question remains open. The wage calculation covers 749 of the 808 occupations in the employment calculation. How much would the wage share change if it covered all 808?

This audit uses the [journal article](https://doi.org/10.1016/j.jpubeco.2020.104235), published in the Journal of Public Economics in 2020, and the [Europe PMC text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7346841/fullTextXML) identified as PMC7346841.1. The national estimates appear in [section 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#p0155). [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#t0005) reports shares of jobs by major occupation group. The [metropolitan results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#t0010) are in a different table.

The calculations use the [May 2018 BLS national estimates](https://www.bls.gov/oes/2018/May/oes_nat.htm), the authors’ [O*NET-based classification](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/onet_to_BLS_crosswalk/output/onet_teleworkable_blscodes.csv) and their [manual scores](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/occ_manual_scores/input/Teleworkable_BNJDopinion.csv). The two classifications and the scripts are pinned to the same June 20, 2020 revision. The workbook came from a [World Bank replication archive](https://reproducibility.worldbank.org/catalog/146/related-materials). The source snapshot identifies the archive member and its checksum.

## Audited Claims & Verbatim Quotes

The employment claim in [paragraph p0155](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#p0155) is “37% of US jobs”. The [abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#ab0005) describes “46% of all US wages”. The [wage paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#p0165) specifies “the same number of hours of work” across occupations. This distinction matters because a common hours factor cancels when comparing payrolls, but a missing hourly rate still leaves the weight unknown.

The script reproduces 46 published numbers. Two cover the national calculations. The other 44 cover both columns of Table 1 for each of its 22 rows. Each entry is tied to a specific occupation and column in the journal XML. The abstract repeats the two national estimates, so those repetitions do not add to the count.

A separate consistency check compares the 37% in section 3 with the figure that [footnote 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#fn0020) attributes to the main text. Both refer to BLS employment weights and agree. The footnote attributes the 41% shown for the United States in Figure 2(a) to weights from the International Labour Organization. That figure is outside the matched comparison.

## Deterministic Forensic Verification

The [national script](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/national_measures/code/headline_numbers.do#L49-L82) joins the O*NET-based scores to detailed occupation codes. For the 46 codes that lack a direct score, the script sums known score-by-employment products in the four-digit group and divides by all employment in that group. The calculation retains the unmatched jobs in this denominator. These 46 missing scores and the 59 missing hourly rates are different data issues.

For employment, multiplying the feasibility score of each occupation by its job count gives 53,028,045.92 feasible jobs out of 144,731,220. The fractional count reflects the average scores. The result is 36.638982%, which rounds to 37%.

For wages, lines 69 and 70 use the product of employment and mean hourly pay in both sums. The weighted feasible total is 1,562,243,902.15 out of 3,383,974,242.60 dollars per common hour. The result is 46.165951%, which rounds to 46%. The code gives the 59 occupations without hourly rates no weight in either wage sum. Their jobs remain in the employment total.

![The wage calculation includes 137,061,960 of the 144,731,220 jobs in the detailed employment rows.](diagrams/mechanism.svg)

For Table 1, the [comparison script](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/compare_measures/code/compare_methods.do#L38-L57) first combines detailed scores into five-digit groups. It then uses employment from the broad occupation rows to combine both those scores and the manual assignments into two-digit groups. All 44 results reproduce at the printed precision. The closest to a rounding boundary is the O*NET result for education, training and library occupations. Its value of 0.98487733 is just below 0.985 and prints as 0.98. The manual score of 0.85045098 prints as 0.85.

## Counterfactual Mechanism & Sensitivity Analysis

The omitted 59 codes account for 7,669,260 jobs, or 5.299% of employment in the detailed rows. Holding the authors’ classification fixed, 95.257% of jobs in this group are feasible at home. The corresponding share among jobs with hourly data is 33.359%. These are employment shares. They explain why the coverage question deserves attention without specifying the missing wage weights.

One sensitivity calculation retains every reported hourly rate and divides annual pay by 2,080 only for the 59 missing rates. This gives 49.159151%, an increase of 2.993199 percentage points over the unrounded baseline. The [notes to the national wage table](https://www.bls.gov/oes/2018/May/oes_nat.htm) explain why some occupations have annual pay only. The conversion assumes hours that the workbook does not establish. It illustrates how the result can change under an additional assumption.

## Falsification Checks & Alternative Explanations

Holding the sample fixed at the 745 codes with both measures gives 46.208084% with hourly wages and 46.208126% with annual wages. Using all 804 available annual observations gives 49.201468%. That comparison adds 59 occupations and drops four with hourly pay only. Changing units on the common sample accounts for very little of the difference.

The [teacher sensitivity check](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#fn0010) also depends on the definition of the group. The [authors’ code](https://github.com/jdingel/DingelNeiman-workathome/blob/122ee54754712fbec2ae5f165710d3e7b143c58e/national_measures/code/headline_numbers.do#L84-L95) uses all of SOC 25. Setting that group’s feasibility scores to zero lowers the national employment result by 5.974516 percentage points, consistent with the approximate six-point statement. This category includes librarians and other education workers.

An [earlier issue](https://github.com/jdingel/DingelNeiman-workathome/issues/1) concerned the outdoor-work classification. The [April correction](https://github.com/jdingel/DingelNeiman-workathome/commit/755ea29fc27021a7b1cc523d7612caf6de0a38c4) precedes the version used here. [Michael Wiebe’s 2025 replication](https://www.econstor.eu/bitstream/10419/318266/1/I4R-DP232.pdf#page=5) reports reproducing Tables 1 and A.1 and explores changes to survey thresholds. Here the thresholds and occupation scores stay fixed while wage coverage varies.

## Limitations & Scope of Verdict

The effect of excluding the 59 occupations on the share of all US wages remains inconclusive. The [description of the data merge](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/#p0140) does not say how to reconstruct missing hourly means. The released code determines the 749-code result. Determining the broader share would require comparable rates for the other occupations or a justified rule for estimating them. The 49.159151% illustration is conditional on a particular conversion.

The selected checks cover arithmetic on released occupational scores and national aggregates. The script starts from the published scores and does not recreate the O*NET survey or estimate actual hours. The calculations involve no fitted regressions or clustered standard errors. The verdict does not extend to other tables, figures, international mappings or observed work-from-home behavior.

Run `python -I -B repro.py` from the audit directory. The script verifies the three file hashes and computes the comparisons without reading any published target. The two national results are in percent and use a half-percentage-point tolerance. Table entries are fractions and use a tolerance of 0.005. The output also lists the affected occupations under `coverage` and the alternative calculations under `sensitivity_only`.

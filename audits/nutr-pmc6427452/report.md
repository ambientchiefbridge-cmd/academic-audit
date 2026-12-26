# Audit Report: Neighborhood Greenness Attenuates the Adverse Effect of PM 2.5 on Cardiovascular Mortality in Neighborhoods of Lower Socioeconomic Status.

- Work ID: `nutr-pmc6427452`
- Track: `nutrition-epi`
- DOI: `10.3390/ijerph16050814`
- PMCID: `PMC6427452`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The target is a 2019 article in the International Journal of Environmental Research and Public Health. It studies residence-level cardiovascular mortality in Massachusetts, 2001 to 2011, and asks whether neighborhood greenness (NDVI) and walkability modify the association between two-day average PM2.5 and cardiovascular deaths. The canonical source is the PubMed Central JATS XML record (`pmc_pmc6427452`, SHA-256 `82d166eb2b63a8e0b59bdac90732f59e2f5a1ffb51df07a4088d7e82a82ae9ab`). The audit used the main text, Table 1 and Table 2 from that XML, including the table footnotes. The figure images were not used, and no value in this report was read off a figure.

Supplementary material was not retrieved. That covers Figures S1 to S4, Table S1 and Table S2, and the sensitivity analyses that appear only there. Values that depend on those files are outside this audit.

## Audited Claims & Verbatim Quotes

The sample size is stated in the Results: "We included 179,986 persons who resided in Massachusetts and died of CVD between 2001 and 2011." Table 1 prints the same total as "N = 179,986".

The Table 1 category blocks are quoted in `proof.json`. The education block reads "Elementary 34,909 (19.7) High school 94,283 (53.1) some college 21,020 (11.8) College or more 27,348 (15.4)". The race block reads "White 169,735 (94.3) Black 6624 (3.7) Other 3627 (2.0)". The place-of-death block reads "Hospital 81,621 (45.3) Out of the hospital 98,293 (54.6) Unknown 72 ( 0.0)".

The primary estimate is stated in the Results as: "An increase of 10 µg/m3 in exposure to PM2.5 in lag days 0–1 was statistically significantly associated with a 2.54% (1.34%; 3.74%) increase in CVD mortality." The Abstract gives the same figures.

The Methods describe the data source with the sentence "The Massachusetts Department of Public Health registers mortality records with information on residential address, place of death, age at death, gender, ethnicity, education, occupation, the exact date of death, and the underlying cause of death." This sentence is the methods locator for the three checks.

## Deterministic Forensic Verification

Printed values are the header N of 179,986, the category counts and percentages in Table 1, and the Table 2 estimates and intervals. Derived values are the category sums and the recomputed percentages. Counts are exact integers, so no rounding bound is needed for the sums. Percentages were recomputed at full precision and compared with the printed one-decimal values.

Race. The three counts sum to 179,986 exactly. The recomputed percentages are 94.30, 3.68 and 2.02, which print as 94.3, 3.7 and 2.0. Check `chk-2-race-conservation` passes.

Place of death. The three counts, including the 72 Unknown, sum to 179,986 exactly. The recomputed percentages are 45.35, 54.61 and 0.04, which print as 45.3, 54.6 and 0.0. Check `chk-3-place-conservation` passes.

Education. The four counts sum to 177,560. That is 2,426 below the printed N, which is 1.35 percent of 179,986. On the header N the percentages would be 19.40, 52.38, 11.68 and 15.20. The printed values are 19.7, 53.1, 11.8 and 15.4. On the category sum they are 19.66, 53.10, 11.84 and 15.40, which reproduce. The printed percentages therefore use a denominator near 177,560, and the four printed percentages are jointly consistent with any denominator between 177,390 and 177,654. Check `chk-1-education-conservation` fails the conservation test with a gap of 2,426 and is sealed as a provisional finding.

Sibling-variable rule. The same conservation test was run on every other count block in Table 1. Race and place of death pass. The sex row prints only the male count, so it is not a partition and no test applies. The education block is the only failure.

Table 2. Each of the eight percent-change estimates lies inside its printed 95 percent interval. Each interval was also tested by hand for symmetry on the log scale, within the rounding of the three printed numbers. In every row the rounding box contains a symmetric interval, so no inconsistency is shown. The interaction p values have no printed standard error and cannot be tested.

Text against table. The Results sentence "about 94% of the decedents were white" matches 94.3. "45% were males" matches 45.5 at the printed precision. "The mean age of death was 80 years" matches the printed mean of 80.37. The Abstract and Results give the same primary estimate.

Count of checks. The audit ran three kernel checks and sealed all three: one conservation failure (education) and two passes (race and place of death). Hand checks on Table 2 and on the text-to-table agreement are recorded in the examination inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the education block to reproduce the header N, the table would need 2,426 more persons in a category not printed, or a header N of 177,560 for that block. The second option is the one the printed percentages imply. The percentages fit any common denominator between 177,390 and 177,654, which includes 177,560 and excludes 179,986. Neither a one-digit nor a two-digit change to one printed count closes a gap of this size, so the mismatch is not a transcription slip in a single cell.

Under the alternative that the 2,426 are unknown education, the percentages in that block are computed on the known cases, and the mismatch is an undisclosed exclusion rather than an arithmetic error. The check was not re-run with the 2,426 entered as a declared missing count. Doing so would make the check pass by construction, because the gap would then be set equal to the sum, so that run would test nothing. The check therefore stays sealed as provisional.

Sensitivity of the headline. The primary PM2.5 estimate is not in the Table 1 education block, so the Table 1 gap does not change it. The education-stratified models in the Results may use a different number of cases, and that number is not printed in the main text, so the headline impact is recorded as unclear rather than as unaffected.

## Falsification Checks & Alternative Explanations

The required falsification fields for the education finding were recorded. The supplement-footnote check found no footnote on Table 1 that explains the denominator. The missing-data check searched the Methods and Results for missing, unknown, excluded and complete-case wording, and found none that describes education missingness. The methods locator is quoted in `proof.json`.

Alternative explanations checked. First, unknown education, which the paper does not state. Second, a different denominator for the percentages, which the printed values fit and which is the same explanation in other words. Third, a typo in one education count. This is excluded by size, since the gap of 2,426 is too large for a digit change in one count. Fourth, a shared population across the blocks that differs by one category. The race and place blocks both sum to 179,986, so the population is the same across those blocks.

Walkability range, not sealed. The Methods state that the walkability index "ranges between −2.9 and 16". The Results state that "the mean walkability index ranged between −2.93 and 16.87". These describe different quantities, one a nationwide index and the other mean block-group values. They are not compared as a matched claim. If they were the same quantity, the upper bound of 16.87 would exceed the stated maximum of 16, so the authors should state which quantity each sentence describes.

## Limitations & Scope of Verdict

The verdict covers the main text, Table 1 and Table 2 of the canonical XML. It does not cover the supplementary figures and tables, which were not retrieved. The verdict is a finding that the education counts do not sum to the printed N, by 2,426 persons, with no stated reason. The percentages in that block reproduce on the category sum. The finding is provisional for the reasons given under falsification.

The headline impact is recorded as unclear because the models stratified by education may use a smaller number of cases that the main text does not print. This is not a test of the headline result. No model was re-estimated, and no statement is made about whether the primary association is correct.

The audit used the cached XML version of the article. Any later correction to the article or the supplementary files is outside the scope of this report.

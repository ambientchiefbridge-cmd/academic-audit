# Audit Report: Profiles of a Health Information-Seeking Population and the Current Digital Divide: Cross-Sectional Analysis of the 2015-2016 California Health Interview Survey.

- Work ID: `nutr-pmc6537507`
- Track: `nutrition-epi`
- DOI: `10.2196/11931`
- PMCID: `PMC6537507`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc6537507` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6537507&retmode=xml` (SHA-256: `fb3ac9c4493fa490ff9b20e134394fb1e77dc9196fd305bb487331817e175979`)

The target is a cross-sectional analysis of the 2015-2016 California Health Interview Survey (CHIS), published in the Journal of Medical Internet Research in 2019. The sample comprised 42,087 adults, with a weighted population of 29,236,426. Internet use was classified into three groups: never used, used but not for health information, and used for health information. Table 1 gives weighted population counts and percentages for each group. Table 2 gives multivariable-adjusted odds ratios with 95% CIs.

The precheck returned two tables, one figure, one editor entry, no supplement files, and no retraction or prior-scrutiny flag. Two ratio-interval leads were raised, and both refer to the same sentence in the Results, which is discussed below. No trial registration identifier applies to this survey analysis.


## Audited Claims & Verbatim Quotes

The following passages were extracted with `desk.py quote` and checked against the cached JATS XML.

- Methods, weighting: "Descriptive statistics on internet use and variables of interest were performed using design-adjusted or weighted frequencies."
- Table 1, age block: "<60 2,057,498 (44.7) 6,640,214 (78.4) 12,907,147 (80.5) ≥60 2,541,756 (55.3) 1,832,861 (21.6) 3,119,014 (19.5)".
- Table 1, gender block: "Male 2,137,475 (46.5) 4,845,123 (57.2) 7,223,238 (45.1) Female 2,461,779 (53.5) 3,627,952 (42.8) 8,802,923 (54.9)".
- Table 1, total row: "Reponses obtained, n (%) 4,599,254 (15.8) 8,473,075 (29.1) 16,026,161 (55.1)".
- Table 1, general health block: "Excellent 453,312 (9.8) ... Poor 500,499 (10.9)" (the five printed cells of the Never-use column are 453,312, 647,263, 1,392,301, 1,606,978 and 500,499).
- Table 2, poverty row: ">400 1.9 (1.4-2.4) 1.8 (1.4-2.4)".
- Results, poverty sentence: "have a higher socioeconomic status (>400% of Federal Poverty Guidelines; OR: 1.3, 95% CI 1.4-2.4)".
- Results, African American sentence: "OR: 0.2, 95% CI 0.2-0.4 for African Americans".
- Results, sample sentence: "Among 42,087 participants (weighted sample of 29,236,426), 19% reported Never Use of the internet, 27.9% reported Use not for health, and 53.1% reported Use for health."

The Table 2 African American cell for the Use-for-health group is printed as 0.29 (0.21-0.39), against the text value of 0.2.


## Deterministic Forensic Verification

Fourteen categorical blocks of Table 1 were summed. For each block the counts in each of the three columns were added and compared with the printed group total in the Reponses obtained row, which gives 4,599,254 (Never use), 8,473,075 (Use not for health) and 16,026,161 (Use for health). Six blocks sum exactly to all three totals and their printed percentages reproduce. Those six blocks were run through the `contingency` kernel and all six were sealed as REPRODUCED_CLEAN. They are age, gender, geographic location, insurance type, visited a physician, and language at home. Together they contain 48 printed counts and 48 printed percentages. All 48 percentages reproduce at printed precision.

Rows run and sealed: 14 blocks were summed. 6 were sealed. 8 were run and not counted, as listed below.

Blocks not counted, with derived column differences (block sum minus printed total):

- Race block (6 categories): +1, -1, +1. The paper does not state that the race and ethnicity categories are mutually exclusive, so the block was not treated as a partition. The differences are one unit each.
- Employment: 0, -1, 0 (Use not for health column).
- Federal poverty level: 0, 0, +1 (Use for health column).
- Place of birth: -1 (Never-use column).
- Education level: -1 (Never-use column).
- Usual source of care: 0, -1, 0 (Use not for health column).
- Marital status: 0, +1, -1 (Use not for health and Use for health columns).
- General health (Never-use column): the five printed counts sum to 4,600,353, which is 1,099 more than the printed Never-use total of 4,599,254. The printed percentages for the other four categories reproduce against either denominator at printed precision. Excellent is printed as 9.8 and derives to 9.856 against 4,599,254 or 9.854 against 4,600,353, a miss of 0.004 to 0.056 points beyond the half-unit band. This is within the 0.2-point tolerance and was not counted. The percentages do not identify a single cell that carries the 1,099 excess. The Excellent count is the only cell whose printed percentage sits outside its band, and the implied count range for it is [448,427, 453,027] against a printed 453,312 under the printed total. The overshoot therefore cannot be attributed to one cell from these data, and it was reported without a count.

The one-unit differences are on the scale of rounding in individually rounded weighted counts, and they were not counted.

Table 2 text checks. The Results state "OR: 1.3, 95% CI 1.4-2.4" for the 400 percent or higher poverty level. The interval excludes the printed point estimate, which is not possible for a valid interval. Table 2 prints 1.9 (1.4-2.4) for the same group in the Use not for health column and 1.8 (1.4-2.4) in the Use for health column. The text value 1.3 is therefore a single-value discrepancy contradicted by the table. It was not counted. A second Results value, OR 0.2 (95% CI 0.2-0.4) for African Americans, disagrees with the printed 0.29 (0.21-0.39) for the same group, and was also not counted.

Denominator discrepancies in the Results. The Results state 42,087 participants, and the unweighted group counts 7,959, 11,641 and 22,194 sum to 41,794. The reported percentages 19 percent, 27.9 percent and 53.1 percent reproduce against 41,794 (19.04, 27.85 and 53.10) and not against 42,087 (18.9, 27.7 and 52.7). The stated weighted sample of 29,236,426 also differs from the sum of the printed weighted group totals, 29,098,490, by 137,936. The printed weighted percentages 15.8, 29.1 and 55.1 reproduce against 29,098,490. Both differences are consistent with an unstated exclusion of respondents with missing use category. That is a non-disclosed exclusion, so these differences are recorded and not counted.


## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed block's counts are the category parts of three printed column totals, and each printed percentage is the count divided by its column total. For the six sealed blocks the printed column totals are reproduced exactly by the sums of the counts, so the percentages reproduce at printed precision. The sensitivity bound for a one-decimal percentage is a half-unit of 0.05 points, which corresponds to roughly 2,300 persons in the Never-use column and roughly 8,000 persons in the Use for health column. A miss of that size in one count would therefore be visible in both the count sum and the percentage.

For the general health block, the percentages were checked against both candidate denominators. Under the printed Never-use total, the Excellent cell lies 0.056 points outside its band. Under the block's own sum, it lies 0.004 points outside. The 1,099 excess in the block sum is therefore not resolved to a single cell, and the printed Excellent percentage would require a count in the range [448,427, 453,027] under the printed total.

For the Table 2 text pair, the value that would reproduce the stated interval is any point estimate inside 1.4 to 2.4, and the table value 1.9 is inside it. The text value 1.3 is outside it.

Printed and derived values. The column totals, counts and percentages in the sealed blocks are printed values. Every denominator, sum, and band width reported above is a derived value computed in this audit. No value was read from the figure image.


## Falsification Checks & Alternative Explanations

Each sealed block was tested against the following alternatives.

1. Other denominator. The percentages in the sealed blocks reproduce against the printed column totals exactly, and no other denominator was needed.
2. Non-partition categories. The six sealed blocks have single-response categories whose counts sum exactly to the printed totals in all three columns. The sums would be above the totals if the categories were multi-select, and none were above.
3. Whole-row duplication. Within each sealed block no two rows are identical across the three columns.
4. Weighting. The paper states that the counts are weighted population values. The checks reconcile weighted counts and percentages, not weighted means, so the weighting does not change the reconciliation.

Alternatives considered for the non-counted items. The one-unit differences in the eight non-sealed blocks are consistent with rounding of individually rounded weighted counts. The general health overshoot of 1,099 could arise from an unreported change in the printed total, from a transcription error in one of the five cells, or from a difference in the item universe. The data do not establish which. The text-table discrepancies in the poverty and African American sentences are contradicted by the printed Table 2 values and were not treated as findings. The denominator differences in the Results are consistent with an unstated exclusion. None of these items is counted, and each is listed in the examination inventory with its reason.


## Limitations & Scope of Verdict

The verdict covers six sealed categorical blocks of Table 1, all reconciled as weighted population counts. It does not assess the odds ratios of Table 2, because the table prints one-decimal odds ratios and CIs without test statistics or p-values, so no substantive deterministic recomputation was available for them. The regression model specification is not given in full in the text, so the adjusted estimates could not be re-derived.

No supplement files were found, and the one figure was not used for any numeric check. The Table 1 mean household size row is a weighted mean and was not checked under the weighted-mean rule.

REPRODUCED_CLEAN here means that the six sealed Table 1 blocks reconcile at printed precision. It is not a finding about the association between internet use and population characteristics, and it does not validate the interpretation of the odds ratios. The discrepancies listed above remain open reading questions for the reader.

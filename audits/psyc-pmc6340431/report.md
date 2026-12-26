# Audit Report: Development and validation protocol for an instrument to measure household water insecurity across cultures and ecologies: the Household Water InSecurity Experiences (HWISE) Scale.

- Work ID: `psyc-pmc6340431`
- Track: `psych-behavior`
- DOI: `10.1136/bmjopen-2018-023558`
- PMCID: `PMC6340431`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

The target is a study protocol for a 28-site survey instrument on household water insecurity, published in BMJ Open in 2019. Its analysable content is the printed text, Table 1 (planned analyses), Table 2 (site characteristics and primary drinking-water sources), and Table 3 (data-collection activities, sample sizes and female respondent percentages). The protocol reports no outcomes, so no registry comparison or outcome analysis was run. The canonical source is the PubMed Central JATS XML for PMC6340431, cached with the SHA-256 digest recorded in the source snapshot. The three ClinicalTrials.gov records cited in the Table 3 footnotes were retrieved for the snapshot only; they were not used as a source for any check. The Supplementary files 1 to 4, the Figure 1 map image and the online supplementary manuals were not retrieved, so nothing in this report depends on them.

Printed values are quoted from the source. Derived values are sums, differences, or integer counts that the report computes from printed values. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results text gives two sample totals that refer to Table 3. The first reads "Data collection with Module Version 1 began in March 2017 and is ongoing ( table 3 , currently n=4817)". The second reads "Data collection using Module Version 2 began in November 2017 and is also ongoing (currently n=3310)". Table 3 prints one sample-size value per site and states, in the Singida footnote, that the 1006 figure covers men and women in the same households and that a random individual was selected from each pair for scale analysis, giving n=564. The footnote for the two sites marked with a dagger reads "Data collection ongoing, values based on data available as of August 2018."

The Table 3 site rows carry the Module Version label in column two. Seventeen rows carry Module Version 1 and eleven carry Module Version 2. Their printed sample sizes are: Module Version 1, 229, 239, 392, 259, 1006, 302, 247, 250, 246, 176, 225, 254, 250, 196, 101, 263 and 180; Module Version 2, 300, 279, 247, 314, 292, 249, 266, 573, 306, 235 and 248.

The Results text also gives site counts by module. It states that Module Version 1 was used in "8 of 16" sites by August 2017 and that Module Version 2 is "being administered across 12 sites". Tables 2 and 3 print 17 Module Version 1 rows and 11 Module Version 2 rows, for 28 sites in total.

## Deterministic Forensic Verification

Two sample-total checks were run with the supplement-conservation kernel in denominator-conservation mode. Each compares a printed main-text total with the sum of the printed site rows that carry the same module label, with no declared missing or excluded count. For Module Version 1, the 17 site rows sum to 4815, against a printed total of 4817, a difference of 2. The figures 4815 and 4817 differ only in the last digit, so one changed digit would close the gap; it is sealed as printed. For Module Version 2, the 11 site rows sum to 3309, against a printed total of 3310, a difference of 1. Both checks fail and are sealed as findings with the tier-two table-arithmetic label and no headline impact, because the protocol's scale-development design does not use these totals.

Twenty-eight female-respondent percentages in Table 3 were tested by enumerating every whole count from zero to the printed n and comparing the rounded share with the printed value. Eighteen reproduce from the printed n. Ten do not, and each is sealed as an arithmetic check (chk-3 to chk-12):

- Lagos, Nigeria (n = 239, printed 73.5): 175/239 = 73.22% and 176/239 = 73.64%, so no whole number of women out of 239 prints as 73.5%. The largest smaller n that fits is 238 (175/238 = 73.53%).
- Kisumu, Kenya (n = 247, printed 81.3): 200/247 = 80.97% and 201/247 = 81.38%, so no whole number of women out of 247 prints as 81.3%. The largest smaller n that fits is 246 (200/246 = 81.30%).
- Upolu, Samoa (n = 176, printed 63.4): 111/176 = 63.07% and 112/176 = 63.64%, so no whole number of women out of 176 prints as 63.4%. The largest smaller n that fits is 175 (111/175 = 63.43%).
- Ceará, Brazil (n = 254, printed 70.2): 178/254 = 70.08% and 179/254 = 70.47%, so no whole number of women out of 254 prints as 70.2%. The largest smaller n that fits is 252 (177/252 = 70.24%).
- Mérida, Mexico (n = 250, printed 63.4): 158/250 = 63.20% and 159/250 = 63.60%, so no whole number of women out of 250 prints as 63.4%. The largest smaller n that fits is 246 (156/246 = 63.41%).
- Honda, Colombia (n = 196, printed 63.6): 124/196 = 63.27% and 125/196 = 63.78%, so no whole number of women out of 196 prints as 63.6%. The largest smaller n that fits is 195 (124/195 = 63.59%).
- Acatenango, Guatemala (n = 101, printed 93.0): 93/101 = 92.08% and 94/101 = 93.07%, so no whole number of women out of 101 prints as 93.0%. The largest smaller n that fits is 100 (93/100 = 93.00%).
- San Borja, Bolivia (n = 247, printed 58.6): 144/247 = 58.30% and 145/247 = 58.70%, so no whole number of women out of 247 prints as 58.6%. The largest smaller n that fits is 244 (143/244 = 58.61%).
- Beirut, Lebanon (n = 573, printed 63.8): 365/573 = 63.70% and 366/573 = 63.87%, so no whole number of women out of 573 prints as 63.8%. The largest smaller n that fits is 572 (365/572 = 63.81%).
- Punjab, Pakistan (n = 235, printed 57.5): 135/235 = 57.45% and 136/235 = 57.87%, so no whole number of women out of 235 prints as 57.5%. The largest smaller n that fits is 233 (134/233 = 57.51%).

Table 3 prints the percentage in the column beside the sample size, and neither the table nor the text states another denominator, missing sex data or weighting for it. Every one of the ten values fits an n that is one to four persons below the printed one. A few respondents without a recorded sex would therefore account for all ten, but the paper does not state this.

Table 2 primary water-source percentages were summed row by row. Twenty-seven of 28 rows sum to 100.0 within half a unit per printed value. The Punjab, Pakistan row (26.6, 23.2, 15.9, 14.2 and 10.3) sums to 90.2 and prints no residual category, while every other row with a shortfall prints an "Other" category. No kernel mode tests a partition of percentages, so this row is reported as inconclusive. The Merida, Mexico row prints "Other" twice (33.6 and 2.0); it sums to 100.0 and is noted as a labelling issue only.

The Singida footnote gives n=564 for scale analysis. The pairing rule and the number of pairs and singletons are not printed, so the reduction from 1006 cannot be tested and is marked explained.

The site counts by module were compared with Tables 2 and 3. The text's 16 and 12 differ from the table rows' 17 and 11 by one site in each module, while the totals of 28 agree. No kernel mode compares site counts, and the labels do not state a different classification, so this is reported as a discrepancy seen but not sealed.

Counts for this report: twelve checks were sealed, all failing. Rows run: two sample-total conservation checks, 28 female-percentage rows, 28 water-source rows, the Singida footnote and the two site-count statements. Rows that miss: the two sample totals and ten female-percentage rows (all sealed), and the Punjab water-source row (not sealed, because no kernel mode tests it).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a printed total that is not reproduced by the printed site rows it cites. The diagram shows the two main-text totals, the Table 3 row sums and the two resulting differences. The counterfactual for the Module Version 1 total is the value 4815, which would reproduce the site rows exactly; the printed value would then have to be a misprint or the site list would have to contain a further 2 persons. For Module Version 2 the counterfactual is 3309, one below the printed 3310.

Sensitivity to the choice of denominator was tested. Replacing the Singida value of 1006 with the scale-analysis value of 564 gives a Module Version 1 sum of 4373, which is far from both the printed total and the counterfactual, so the footnote subsample does not explain the gap. The two sites marked with a dagger carry an August 2018 date for their values. If their counts at the date of the text's "currently" figure were higher than those printed, the gap could be explained, but that date is not printed in the text and the printed counts cannot test it; this is recorded as an unresolved alternative rather than a clearance.

## Falsification Checks & Alternative Explanations

For each sample-total check, the footnotes of Table 3 were read, the Methods statement on the data-collection rule was read, and the paper was checked for any declared exclusion. The paper declares no missing or excluded count for either module, so the declared value was set to zero. The only declared adjustment is the Singida pairing rule, which is covered above. No statement about weighting, imputation or subsampling applies to the sample totals.

The female-percentage failures were checked against the alternative that the column uses a denominator other than the printed n. No such denominator is stated. The implied denominators differ from the printed n by a different small amount at each site, which is the pattern that occasional missing answers would produce, so this remains an open explanation and the rows are placed in the lowest severity tier. The Table 2 shortfall at Punjab was checked for a residual category in the table footnote and the text; none is printed.

The site-count mismatch was checked for a relabelling explanation, such as one site counted under different module labels in the text and in the table. The labels in Tables 2 and 3 agree with each other, and the text does not name the site that would move, so the cause cannot be determined from the paper.

## Limitations & Scope of Verdict

The verdict covers only the printed text and tables of this protocol. It does not cover the Supplementary files, the training manual or the registry records, none of which were used. The protocol reports no outcomes, no scale scores and no model estimates, so the audit tested sample totals, percentages and counts only.

Two of the sealed findings are counting discrepancies of 2 and 1 persons in printed totals, and ten are female percentages that no whole count out of the printed sample size can give. They do not change any statement about the planned analyses, and the headline impact is recorded as absent. The Punjab water-source row is not a finding under this verdict; it is listed because its arithmetic cannot be completed from the printed information. The Singida pairing rule and the site-count statements were likewise not resolved from the printed information.

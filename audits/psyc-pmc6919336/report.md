## Target Work & Canonical Source Anchors

The audited work is Guthold, Stevens, Riley and Bull, "Global trends in insufficient physical activity among adolescents: a pooled analysis of 298 population-based surveys with 1·6 million participants," The Lancet Child & Adolescent Health (2020), DOI 10.1016/S2352-4642(19)30323-2, PMCID PMC6919336. The canonical source is the PMC full-text JATS XML of the article. Every quotation in this bundle was taken from that XML by exact search, so the quoted text is the text as published in the XML. The supplementary appendix was not retrieved, so no value printed only in the appendix was checked.

Two tables carry the printed counts and estimates. Table 1 is titled "Distribution of data sources across income groups and regions" and prints counts, count-with-percentage pairs, and population-coverage percentages for all countries, the four World Bank income groups, and nine regions. Table 2 is titled "Estimated prevalence of insufficient physical activity among school-going adolescents aged 11–17 years by sex and overall, 2001 and 2016" and prints modelled prevalence estimates with 95% uncertainty intervals for each country and for each region.

The abstract and Results text state 298 surveys, 146 countries, territories and areas, and 1·6 million students. The 146 figure matches the Table 1 count of countries with data, and the text restates several Table 1 cells. The 298 surveys appear only in the Results text and are tested there by the survey-year checks.

## Audited Claims & Verbatim Quotes

Twelve checks were sealed. Six are one-way count-with-percentage checks, each using the printed counts, their printed denominators, and the printed whole-number percentages. Six are denominator-conservation checks on the partitions of the same totals.

The count and percentage checks cover the Table 1 row "Countries, territories, and areas with data" (income groups in check 1, regions in check 2), the row "Countries, territories, and areas with trend data" (income groups in check 3, regions in check 4), the all-country cells 146 of 231 and 73 of 231 (check 5), and the Results sentence "91 (31%) of 298 surveys from 2006 or earlier, 104 (35%) from 2007-2011, and 103 (35%) from 2012 or later" (check 6). The partition checks cover the all-country total of 231 split by income group with the 16 unclassified countries named in the Table 1 footnote (check 7), the regional split of 231 (check 8), the regional split of the 146 countries with data (check 9), the regional and income splits of the 73 trend-data countries (checks 10 and 11), and the survey-year split of 298 surveys (check 12).

The Results sentence "high-income Asia Pacific for both boys (89·0%, 62·8-92·2) and girls (95·6%, 73·7-97·9)" prints the same values as the high-income Asia Pacific regional average row of Table 2. Both printed values use the middle-dot decimal, which the kernel cannot bind to a numeric input, so this text-against-table comparison was read by hand and is not sealed. The printed values and interval bounds are identical in the two places.

The Results sentences "73 (50%) of 146 countries, territories, and areas with data" and "14 (70%) of 20 countries in central and eastern Europe" restate Table 1 cells. They were recomputed in the same way: 73/146 is 50.0 and 14/20 is 70.0, so both match. The other restated cells, 8 (26%) of 31, 56 (75%) of 75, 16 (30%) of 53, and 6 (100%) of 6, also match. These restatements repeat the same printed statistics as the table cells, so they were not counted as separate checks.

## Deterministic Forensic Verification

Every check returned REPRODUCED_CLEAN. No check returned a discrepancy, so no FINDING_CONFIRMED entry was sealed. 
Row coverage. Table 1 has 14 data columns (all countries plus 13 groups) in each of its three rows. Row one, with data, was run in full: 4 income cells in check 1 and 9 regional cells in check 2. Row two, with trend data, was run in full for income in check 3. For region, the eight cells that print a percentage were run in check 4. The South Asia trend cell, 0 with a denominator of 6, prints no percentage, so it entered only the partition in check 10. The population-coverage row prints percentages without counts or denominators and was not checked, because no count can be recomputed from it.

Recomputed values. These are derived from the printed counts and denominators. For income groups with data: 8/31 = 25.8 (printed 26%), 37/51 = 72.5 (printed 73%), 40/58 = 69.0 (printed 69%), 56/75 = 74.7 (printed 75%). For regions with data: 19/28 = 67.9 (printed 68%), 16/20 = 80.0 (printed 80%), 14/16 = 87.5 (printed 88%), 2/3 = 66.7 (printed 67%), 25/36 = 69.4 (printed 69%), 32/47 = 68.1 (printed 68%), 16/22 = 72.7 (printed 73%), 6/6 = 100.0 (printed 100%), 16/53 = 30.2 (printed 30%). For all countries: 146/231 = 63.2 (printed 63%) and 73/231 = 31.6 (printed 32%). For trend data by income: 2/31 = 6.5 (printed 6%), 12/51 = 23.5 (printed 24%), 17/58 = 29.3 (printed 29%), 42/75 = 56.0 (printed 56%). For trend data by region: 11/28 = 39.3 (printed 39%), 14/20 = 70.0 (printed 70%), 5/16 = 31.3 (printed 31%), 1/3 = 33.3 (printed 33%), 25/36 = 69.4 (printed 69%), 9/47 = 19.1 (printed 19%), 2/22 = 9.1 (printed 9%), 6/53 = 11.3 (printed 11%). For the survey years: 91/298 = 30.5 (printed 31%), 104/298 = 34.9 (printed 35%), 103/298 = 34.6 (printed 35%).

Near the rounding boundary. Three values lie close to a half-unit boundary but inside it: 37/51 = 72.55 (printed 73), 2/31 = 6.45 (printed 6), and 91/298 = 30.54 (printed 31). Each reproduces at the printed precision, so none is a finding.

Partition sums. Income groups sum to 215 (31 + 51 + 58 + 75); adding the 16 countries that the footnote states are not classified gives 231. Regions sum to 231. Regions with data sum to 146. Trend-data groups sum to 73 by income and to 73 by region. Survey years sum to 298. All sibling splits were run: the all-country total was tested against both the income split and the regional split, and the trend total was tested against both splits. Each passed.

Leads from the precheck tool. Two count-percentage leads were raised on the Results text. Each assumed a denominator of 298. The sentences print their own denominators: "73 (50%) of 146" gives 50.0 and "14 (70%) of 20" gives 70.0. Both leads are resolved, and neither is a finding. Precheck reported no estimate-against-interval lead.

Table 2 and the abstract's global figures. Table 2 contains country rows and regional averages only; no global row is printed. The abstract's global 2016 values (81.0% overall, 77.6% for boys and 84.7% for girls) therefore have no printed table row to be compared with. The overall value is a weighted combination of the sex-specific values, but no weights or sex-specific sample sizes are printed, so the weighted-mean relation cannot be tested. This is reported as inconclusive, not as a finding.

Table 2 decimals use the middle dot (for example 76·6%). The kernel cannot bind these decimals to numeric inputs, so no nhst, regression, contingency or matched check was sealed on Table 2. The two regional values from the Results text described above were compared by hand only.

Count of rows. Printed percentages run: 30 (4 in check 1, 9 in check 2, 4 in check 3, 8 in check 4, 2 in check 5, 3 in check 6). Partition totals run: 6 (checks 7 to 12). Twelve checks were sealed in total, and each sealed check is listed in the checks array of the bundle. The two text-against-table regional comparisons were read by hand and not sealed, as stated above.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism is a count-and-percentage layout. The printed percentages in Table 1 are each count over a column or row denominator, rounded to whole numbers. The sensitivity test used a different denominator for each row. If the regional with-data percentages used all 231 countries as the denominator, Sub-Saharan Africa would show 16/231 = 6.9% instead of the printed 30%, so the printed regional percentages must use the regional totals. The same test on the all-country row gives 146/231 = 63.2% and 73/231 = 31.6%, which match the printed 63% and 32%.

For the income split, the printed percentages reproduce only when the 16 unclassified countries are excluded from the income denominators. Adding those 16 to the income total gives the all-country total of 231 with zero gap. If the footnote were ignored, the income total would be 215 and the gap would be 16, which is the number the footnote explains.

For the survey years, each count over 298 reproduces its printed percentage. A denominator of 231 (countries) would give 91/231 = 39.4%, which does not match the printed 31%, so the survey-year row uses the survey total of 298.

A one-unit change in a count moves its percentage by 100 divided by the denominator. For the survey row (denominator 298) that is 0.34 points, which can leave the printed whole-number percentage unchanged, so the three survey-year checks cannot by themselves detect a one-unit change in one count. For the regional rows with small denominators (for example 3 or 6) the same change moves the percentage by 16 to 33 points and would be detected. Because all checks passed, the printed counts and percentages are mutually consistent under these tests.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the percentages use different denominators from those printed. Rejected for each row as shown above, because only the printed column denominators reproduce the printed percentages.

Alternative explanation two: the sums of the partitions close only because of a hidden exclusion. The footnote states that 16 countries are not classified into any income group, and that footnote is the only exclusion used. The regional split, which has no unclassified group, sums to the same 231, so the income-group check does not depend on the footnote being correct.

Alternative explanation three: the text restatements and the tables use different populations. Not supported: the text sentence "73 (50%) of 146 countries, territories, and areas with data" uses the same population as the Table 1 row, and the recomputed values match.

Alternative explanation four: the Results text and the Table 2 regional averages differ by a rounding amount. Not observed by hand: both places print 89·0 and 95·6, with the same 95% interval bounds.

The methods support the population used. The Methods state that 73 of the 146 countries had done at least two comparable surveys from different years between 2001 and 2016, using the same questionnaire, and that sentence is the methods quotation attached to every check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the arithmetic of the printed counts, percentages and totals in Table 1 and the survey-year counts in the Results. It is not an assessment of the modelled prevalence estimates, of the uncertainty intervals, or of the regression models described in the Methods. The estimates depend on model inputs and on the standard definition applied to the surveys, and those inputs are not printed in a form that can be recomputed from the article.

Not checked: the population-coverage percentages (no counts printed), the sex-specific and overall estimates for each country in Table 2 (middle-dot decimals that the kernel cannot bind, and no weights printed), the abstract's global 2016 values (no matching printed row), the 1·6 million student total (not printed by country), and anything printed only in the supplementary appendix, which was not retrieved.

Unsealed items. Table 2 country rows and regional averages for years other than those quoted were not sealed, because their decimals use the middle dot and their weights are not printed. Income-group counts with data sum to 141 (8 + 37 + 40 + 56). The paper does not print how many of the 146 countries with data fall in the 16 unclassified countries; the derived difference is 5. No income partition of the with-data row was sealed for that reason.

Scope summary. Twelve checks were sealed and each returned REPRODUCED_CLEAN. No check disagreed with the printed values.

![Audit mechanism diagram](diagrams/mechanism.svg)

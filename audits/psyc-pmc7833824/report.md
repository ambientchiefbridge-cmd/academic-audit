# Audit Report: Will they, or Won't they? Examining patients' vaccine intention for flu and COVID-19 using the Health Belief Model.

- Work ID: `psyc-pmc7833824`
- Track: `psych-behavior`
- DOI: `10.1016/j.sapharm.2020.12.012`
- PMCID: `PMC7833824`
- Journal: Research in social & administrative pharmacy : RSAP

## Target Work & Canonical Source Anchors

- `pmc_pmc7833824` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7833824&retmode=xml` (SHA-256: `764c8b7497382996f0ebe24aa7e45d4c767625ef143c0641761e0050811c3741`)

The target is a single-wave online survey of 525 respondents recruited from a Qualtrics panel in the United States, fielded October 23 to 29, 2020 and published in 2021. The cached JATS record gives received 2020-12-10, accepted 2020-12-23 and published 2020-12-30. The paper prints three tables: Table 1 (baseline characteristics, n = 525, with percentages), Table 2 (mean 5C and CoBQ scores by group with ANOVA marks, no group n printed) and Table 3 (factor loadings of the 30-item CoBQ-5C tool). The supplementary questionnaire appendix was not retrieved, so no item wording beyond the printed tables is used here.

## Audited Claims & Verbatim Quotes

The audit covers three groups of printed quantities.

1. Table 1 counts and percentages for all ten single-response blocks. Each printed percentage was tested against its count over the printed n of 525. Example quote from the table: "222 (42.49%)" in the COVID-19 vaccine timing block.
2. Two Discussion percentages tested against the Results text and the table counts. Discussion: "(56.1%) reporting that no one close to them had been directly impacted." Results: "Over half of the respondents (56.19%) stated that no one close to them had been directly impacted." Discussion: "would get the COVID vaccine (66.87%)." Results: "66.7% reported willingness to vaccinate."
3. Text arithmetic that was reproduced by hand and not sealed as a kernel check, such as "a 7.62% improvement" (238 to 278 out of 525) and "a 12.3% difference" (37.90% minus 25.60%).

## Deterministic Forensic Verification

Rows run and sealed. Forty-eight percentage cells were tested across ten Table 1 blocks: flu vaccine last season (3 cells), flu vaccine this season (3), close contact affected by COVID-19 (3), COVID-19 vaccine timing (4), prescriptions (4), gender (4), age (5), race (9), education (7) and household income (6). Each block sums to 525 with no remainder. Nine of the ten blocks reproduce on every cell. The COVID-19 vaccine block was split into its three passing rows (one clean check) and its failing row (one finding), as the contingency rows require. The two Discussion comparisons were sealed as matched claims. In total 13 checks were sealed: 10 clean and 3 findings.

Contingency checks use denominator 525 and report the percentages to the printed decimals. The clean checks are chk-t1_flu_last_season, chk-t1_flu_this_season, chk-t1_covid_contact, chk-t1_covid_vaccine-clean-rows, chk-t1_prescriptions, chk-t1_gender, chk-t1_age, chk-t1_race, chk-t1_education and chk-t1_income. The three findings are:

- chk-t1-covid-vaccine-222-only-few-months. The printed count 222 (42.49%) recomputes as 222/525 = 42.2857%, which rounds to 42.29%. The printed value differs by 0.20 points, which is far outside the half-unit tolerance of 0.005 at two decimals. The four printed percentages in this block sum to 100.20 as printed and to 100.00 with 42.29. Tier 2, table arithmetic. Headline impact: does not affect the headline (see the falsification section).
- chk-discussion-56-1-vs-results-56-19. The Discussion value 56.1% differs from the Results value 56.19% by 0.09 points. Table 1 prints 295 of 525, which is 56.1905%. Tier 3, minor rounding. Headline impact: does not affect the headline.
- chk-discussion-66-87-vs-results-66-7. The Discussion value 66.87% differs from the Results value 66.7% by 0.17 points. The printed counts 128 + 222 = 350 of 525 give 66.6667%, which reproduces the Results value. Tier 2, table and text arithmetic. Headline impact: does not affect the headline.

Rows near a threshold. These rows reproduce but sit close to a rounding boundary: 10.29% (54/525 = 10.2857%), 27.24% (143/525 = 27.2381%), 35.24% (185/525 = 35.2381%) and 3.05% (16/525 = 3.0476%). Each reproduces at its printed precision. The race block prints 12.00% twice (Black or African American and Hispanic or Latinx, each 63), and both reproduce.

Rows not sealed as partitions. Three multi-response blocks were not counted. The household-member item (six rows, sum 647) and the two reason lists for and against a flu shot (sums 496 and 304) allow multiple responses, so they are not partitions of the sample. Their printed percentages reproduce on the response totals, for example 188/496 = 37.90% and 62/304 = 20.39%. These checks would test response shares, not respondent counts, so they are reported here and not sealed.

Table 2 and Table 3 were not checked. Table 2 prints cell means and SDs with no group n and no overall mean, so no weighted-mean conservation check can be run, and its ANOVA marks carry no statistic. Table 3 prints loadings without the correlation matrix, so the factor solution cannot be recomputed. Cronbach alpha values (0.765, 0.636 and 0.749) cannot be recomputed from the printed summaries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the COVID-19 vaccine timing row, the printed value implies 223.07 respondents out of 525, and no integer count gives 42.49% at that denominator (223/525 = 42.48%). Denominators from 500 to 559 were tested for both 222 and 223, and none gives 42.49%. Keeping the printed count and changing the denominator does not reproduce the value. The most parsimonious reading of the printed block is a single-digit change in the percentage (42.29 becoming 42.49), since that alone makes the printed percentages sum to 100.00. This is an inference from the printed values. The bundle does not establish how the value was produced.

For the Discussion value 56.1%, rounding 295/525 to one decimal gives 56.2. Truncation gives 56.1, so the Discussion figure is consistent with truncation rather than rounding. The paper states no rounding rule. The combined half-unit tolerance for the two printed precisions is 0.05 + 0.005 = 0.055, and the gap is 0.0905, which exceeds it.

For the Discussion value 66.87%, no count from Table 1 or the text gives it. 350/525 gives 66.67% and 351/525 gives 66.86%. No integer denominator between 500 and 559 gives 66.87% from 350 or 351. The gap to the Results value 66.7% is 0.17 points, against a tolerance of 0.055.

Sensitivity to the tolerance. A two-decimal percentage is consistent with the counts only if it lies within 0.005 of the exact value. The 42.49 row lies 0.204 points away, about 40 times that bound. The 66.87 value lies 0.203 points from the exact 66.6667%.

## Falsification Checks & Alternative Explanations

Benign alternatives were tested for each finding. For the COVID-19 vaccine timing row, the only denominators available are the printed n of 525 and the block total of 525, and no integer denominator from 500 to 559 reproduces 42.49%. The footnote "*n ≠ 525" is attached to the multi-response rows, which carry an asterisk. The COVID-19 vaccine block carries no asterisk, so the denominator of 525 applies to it. For the 56.1% value: truncation is the only alternative rounding rule tested that reproduces the figure. It is not a rule the paper states, and the Results value in the same paper uses two-decimal rounding. For the 66.87% value: alternative groupings (immediate plus after a few months, immediate only, and the other categories) and denominators from 500 to 559 were tested, and none reproduces it.

Each finding is classified at the level of its own checked values. None of the three findings sits in the abstract. The abstract's claims about age, income and close contact with COVID-19 rest on Table 1 counts that reproduce, and on ANOVA results that print no test statistic, so they could not be recomputed. The COVID-19 vaccine timing row is not used in any abstract claim. The Results text reports the willingness share (66.7%) correctly. For these reasons the headline impact is recorded as does not affect the headline, with the caveat that the group comparisons were not recomputed.

Clean checks use the Methods sentence "Descriptive statistics for demographic and vaccination intention items were analyzed" as their methods quote.

Discrepancies not sealed, with reasons.

1. Perceived Benefits and Perceived Barriers. The abstract gives Perceived Benefits (-.114) and Perceived Barriers (.307). The Results give Perceived Benefits 30.7% and Perceived Barriers -11.4%. The Discussion describes Perceived Benefits as having a negative correlation with DMD. The values are attached to opposite labels across sections, and the scales differ (a coefficient in the abstract, a percentage in the Results). No regression table is printed, so no kernel check can bind them. Reported here, not sealed.
2. CoBQ item count. The Methods and the Scale reliability section describe an 18-item CoBQ. Table 3 numbers the CoBQ items 1 to 17, and the combined tool is described as 30 items, which is 17 plus 13. A gap of one integer falls within the one-unit tolerance for integer counts, so no kernel check can flag it. Reported here, not sealed.
3. The Discussion phrase "a doubling in flu vaccine uptake" is attached to counts of 2,621 and 1,770 from an external report. The ratio is 1.48. The external report was not retrieved, and no kernel check compares a verbal ratio with cited counts. Reported here, not sealed.
4. "Of the 1/3, 13.71% felt that they did not need the vaccine, while 19.62% were more concerned about the side effects." The one-third (175 of 525, or 33.3%) is consistent with the counts 72 plus 103. The two percentages, however, are shares of all 525 respondents. Within the 175-person subgroup they would be 41.1% and 58.9%. The sentence's denominator is unclear. This is a wording question, not a kernel failure. Reported here, not sealed.
5. "A 7.62% improvement" from 238 to 278 reproduces as 40/525 = 7.62 percentage points of the sample. The relative change is 16.8% (40/238). The text does not say which is meant. Reported here, not sealed.
6. ANOVA marks in Table 2 and in the Results, and the statement that race/ethnicity was not significantly related to Individual Perceptions. No test statistic or degrees of freedom is printed, so these claims are untested.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed counts and percentages, and the agreement of three printed text values with those counts. It does not assess the sampling frame, the validity of the 5C or CoBQ instruments, the factor solution, the path models or the logistic regressions, because the required statistics are not printed. The supplementary questionnaire was not retrieved. The external figures cited in the Discussion (a Gallup poll and a pharmacy report) were not retrieved. The findings describe what the printed values do and do not reproduce. They do not establish how any value was produced.

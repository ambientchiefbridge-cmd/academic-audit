# Audit Report: Public attitudes toward COVID-19 vaccination: The role of vaccine attributes, incentives, and misinformation.

- Work ID: `appl-pmc8121853`
- Track: `applied-econ`
- DOI: `10.1038/s41541-021-00335-2`
- PMCID: `PMC8121853`
- Journal: NPJ vaccines

## Target Work & Canonical Source Anchors

- `pmc_pmc8121853` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8121853&retmode=xml` (SHA-256: `70f47c9262bb9a38d03256474a5b08ac57ce7abf0a151999b519d1df2cd48433`)

This is a survey experiment reported in npj Vaccines. The sample is 1,096 adult Americans recruited through the Lucid platform. Each respondent evaluated seven hypothetical COVID-19 vaccines in a conjoint design, and the paper estimates effects on willingness to vaccinate with ordinary least squares models. Model 1 has 7,672 observations and model 2 has 7,357. The canonical source is the full-text JATS XML listed above, whose tables and text were used for every printed value in this audit.

## Audited Claims & Verbatim Quotes

The audit covers the Results and Discussion statements that reproduce from printed numbers, and the regression table that carries the paper's main estimates. The audited statements are these. The Table 1 cells are printed as "Age 18-29 240 (22%)" and the other demographic cells in the same form. The sample statement reads "1096 completed the full questionnaire." The choice share reads "in 4419 cases (58%)". The efficacy-and-policy text reads "such a decline would translate into about 23 million Americans." The Discussion reads "Our study registered increased vaccine hesitancy among Blacks." The Methods read "Each subject was asked to evaluate a series of seven hypothetical vaccines." Table 3 prints model 1 with 7,672 observations and model 2 with 7,357 observations, and its note reads "All significance tests are two-tailed." and "***p < .01." All quotations were taken from the cached full text of the article.

## Deterministic Forensic Verification

Table 1 was checked in two ways. First, each printed percentage was recomputed from its printed count over the sample of 1,096 and rounded to the printed precision. All 33 cell percentages reproduce. Second, each block's counts were summed. Age, sex, education, income and ideology each sum to exactly 1,096, and the sealed contingency checks for those blocks pass. The race/ethnicity block sums to 1,166, which is above N. The paper does not state whether the race categories are mutually exclusive, so the block is not treated as a partition and the excess is not treated as a finding. Its percentages reproduce on 1,096. The partisanship block sums to 1,014, which leaves 82 respondents unaccounted for. The paper prints no missing-data count for that block, so the shortfall is listed as unsealed. Its percentages reproduce on 1,096.

The choice share was checked against the model 1 observation count. The Methods state seven vaccines per subject, and 7 times 1,096 is 7,672, which matches the model 1 observation count. The printed 4,419 cases are 57.6% of 7,672, which rounds to the printed 58%. The text does not name a denominator for that share, so the model 1 count is the one the arithmetic supports.

Table 3 was checked against its printed stars. The coefficients and standard errors are printed to two decimals, so each coefficient and standard error was bounded by half a unit in the last printed place. The t statistic was bounded from those limits and compared with the paper's stated thresholds of 1.645, 1.96 and 2.576, using the normal approximation, because the paper prints no degrees of freedom for its clustered standard errors. Of the 36 coefficient rows, 24 have bounds that fix the star, and every one agrees with the printed star. Eleven rows have bounds that cross a threshold and cannot be decided from the printed digits: model 1 copay (printed ***, t between 1.80 and 3.67), model 2 copay (printed ***, t between 2.33 and 9.00), model 2 age (printed ***, t between 1.00 and 5.00), model 2 education (printed ***, t between 1.67 and 7.00), model 2 past flu vaccination (printed **), and the no-star rows for model 2 AstraZeneca, Moderna, Johnson and Johnson, income of $10, uninsured, and Democrat. One row, the misinformation index in model 2, prints a standard error of 0.00, so its t statistic has no finite bound. No kernel check takes stars as input, so none of these rows is sealed.

The printed R-squared values (0.04 and 0.27) have no F statistic, degrees of freedom or test beside them, so they cannot be recomputed and are not tested.

Counts for this bundle: 33 Table 1 percentages were run and 33 passed. Seven Table 1 block sums were run, of which five are partitions and pass. The race block and the partisanship block are run as percentage checks and pass on 1,096. One choice share was run and passed. Table 3 stars were bounded for 36 rows; 24 are determinate and consistent, 11 are undecided and one has no finite bound. Eight contingency checks are sealed, and all eight carry the passing verdict REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (![choice share under two denominators](diagrams/mechanism.svg)) shows the choice share under two denominators. With the model 1 count of 7,672, the share is 57.6%, which rounds to the printed 58%. With the model 2 count of 7,357, the same 4,419 cases give 60.1%, which would print as 60%. The printed 58% therefore matches the model 1 denominator and rules out model 2 for that sentence.

The partisanship percentages show the same pattern. Dividing the counts by 1,096 gives 45.7% and 46.8%, which print as 46% and 47%. Dividing by the 1,014 that the block sums to gives 49.4% and 50.6%, which do not match the printed values. The race block shows the same result: 827 over 1,096 gives 75.5%, which prints as 75%, while 827 over the block sum of 1,166 gives 70.9%, which does not. The denominator of 1,096 is therefore the one the printed percentages use.

The text's 23 million figure depends on a base the paper does not print. Dividing 23 million by the 7% EUA effect implies a base of about 329 million, which is a derived value and not a number taken from the paper.

## Falsification Checks & Alternative Explanations

Three alternatives were tested. The first is that the partisanship shortfall of 82 respondents is a denominator. The printed percentages reject a denominator of 1,014, so the shortfall is not the base for those percentages, and the block remains unsealed because the paper prints no missing-data count. The second is that the model 2 count of 7,357 explains the 58% share. The printed value rejects it. The third is that the "about 20%" efficacy sentence and the Table 3 coefficient of 0.20 describe the same quantity. They do not match on scale. The sentence says the effect is "relative to the baseline," while the coefficient is a change in the probability of choosing a vaccine, so the two are not compared as matched values. The side-effect sentence ("about 5%") agrees with the model 1 coefficient of -0.05 at the printed precision, but the text names no model, so no match is sealed.

The race/ethnicity block's excess over N is the main alternative to a finding. The sum of 1,166 exceeds N by 70. The paper does not state whether the race categories are mutually exclusive, and its percentages use 1,096 as their base, so the excess is not sealed.

The Discussion sentence on Black respondents is not sealed. Model 2 prints a Black coefficient of -0.03 with a standard error of 0.03, and the rounding bounds give a t statistic between 0.71 and 1.40, which is below every threshold in the table. Model 1 includes no race terms. The sentence is therefore not supported at the conventional levels by the model that includes race, but the check is a judgment about a claim that has no printed number to compare, so it is listed as unsealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the eight sealed contingency checks, all of which pass on printed counts and printed percentages. It does not cover the regression results in Table 3, because no kernel check takes stars, and the printed standard errors are too rounded to settle eleven of the significance stars. The verdict does not cover the R-squared values, which print no test statistic.

Supplementary Information was not retrieved. The cached source lists two supplement files and their content is not in the cache, so subgroup results and alternate specifications are outside this audit. The Results describe the sample as "a convenience sample of 1100 participants consented to begin the survey," while the Methods describe the Lucid platform as using "quota sampling." That is a description of sampling and not a number, so it is reported here and not sealed. The audit uses the article's printed values only and does not recompute the underlying survey responses.

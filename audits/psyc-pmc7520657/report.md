# Audit Report: A National Survey Assessing SARS-CoV-2 Vaccination Intentions: Implications for Future Public Health Communication Efforts.

- Work ID: `psyc-pmc7520657`
- Track: `psych-behavior`
- DOI: `10.1177/1075547020960463`
- PMCID: `PMC7520657`
- Journal: Science Communication (2020, research note)

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC7520657 (source id `pmc_pmc7520657`; SHA-256 recorded in `source_snapshot.json`; retrieved 2026-12-25 UTC). The article reports an online opt-in survey of U.S. adults fielded 4 to 11 May 2020. The analytic sample is stated as N = 3,159 after excluding respondents who reported a prior COVID-19 diagnosis. The audited material is Table 1 (sample description, counts and percentages, footnoted "N = 3,159"), Table 2 (percentage distribution of the two intent items), Table 3 (hierarchical regression), and the Results text. The precheck found no supplement attached to the article. No raw survey data and no survey instrument were retrieved.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 percentages. The note states "N = 3,159. Ref. = reference group." Each categorical block prints a count and a percentage per category, for example "Male 1497 (47.2)", "Female 1,657 (52.8)" and "Moderate 11727 (39.5)".

Claim 2, consent. The Method states: "A total of 4,042 participants opened the survey and 351 (8.6%) chose not to continue after reading the informed consent welcome page. We excluded anyone who did not answer the intention outcome measures for the current study."

Claim 3, intent change. The Results state that the majority of the sample "( n = 2,144; 67.9%) did not change their response", that "( n = 730; 23.1%) became more likely" to receive the vaccine if a provider recommended it, and that "a smaller percentage ( n = 285; 9.0%) became less likely".

## Deterministic Forensic Verification

Five checks are sealed: four findings and one that reproduces.

- `chk-pct-political-11727`: the Moderate row prints a count of 11727 in a sample of 3,159. The count is impossible as printed. Reading it as 1,172 gives a block of 2,965 people, and all three printed percentages (30.7, 39.5 and 29.7) then reproduce (derived).
- `chk-pct-sex-1497`: 1,497 men are printed as 47.2%. Against 3,159 the value is 47.39%, and against the two sex counts added (3,154) it is 47.46% (derived).
- `chk-pct-sex-1657`: 1,657 women are printed as 52.8%. The same two denominators give 52.45% and 52.54% (derived). The Results text repeats 52.8%.
- `chk-text-excluded-351-of-4042`: 351 / 4,042 = 8.684% (derived), which rounds to 8.7, not 8.6.
- `chk-text-intent-change-partition`: 2,144, 730 and 285 add to 3,159 and reproduce 67.9, 23.1 and 9.0 exactly.

Every Table 1 block was also recomputed by hand against the sum of its own counts:

| Block | People in block | Below 3,159 | Percentages that reproduce on the block sum |
|---|---|---|---|
| Region | 3,130 | 29 | 5 of 5 |
| Sex | 3,154 | 5 | 0 of 2 |
| Race/ethnicity | 3,132 | 27 | 4 of 4 |
| Relationship status | 3,133 | 26 | 2 of 2 |
| Children in home | 3,077 | 82 | 2 of 2 |
| Education | 3,119 | 40 | 4 of 4 |
| Currently employed | 3,134 | 25 | 7 of 7 |
| Work in health care | 3,089 | 70 | 3 of 3 |
| Household income | 3,075 | 84 | 4 of 4 |
| Political views | 2,965 | 194 | 3 of 3 |
| Flu vaccine, 12 months | 3,145 | 14 | 2 of 2 |
| Ever received a COVID test | 3,119 | 40 | 2 of 2 |
| Preexisting condition | 3,133 | 26 | 2 of 2 |
| Knows someone with COVID-19 | 3,131 | 28 | 3 of 3 |
| COVID-19 is a major problem | 3,121 | 38 | 2 of 2 |

The political views line uses 1,172 for Moderate. The three test-result rows (21, 175 and 29) reproduce on the 3,119 people who answered the testing question. They add to 225 against 229 who had a test, which leaves four without a reported result.

Other values were recomputed by hand and not sealed. The means implied by the Table 2 percentages are 5.233 and 5.471 (derived), with rounding ranges of 5.201 to 5.266 and 5.438 to 5.504, which contain the printed 5.24 and 5.48. The abstract prints 5.23 and 5.47; each gap is 0.01, inside the two half-units of rounding. In Table 1, each coefficient equals the difference between its group mean and the reference mean within rounding. The t statistic of -12.343 cannot be tested, because the standard deviation of the paired differences is not printed.

Three intervals are not centred on their coefficients: part-time work, -0.55 [-1.16, 0.58], in Table 1, and not looking for work, -0.39 [-1.01, -0.22] in Step 2 and -0.15 [-0.83, 0.44] in Step 3 of Table 3. Their midpoints are -0.29, -0.615 and -0.195 (derived). No kernel mode tests this without a standard error, so they are reported here and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram separates the table into the part explained by unanswered questions and the values that no denominator explains. For sex, 47.2% needs a denominator between 3,169 and 3,174, and 52.8% needs one between 3,136 and 3,141 (derived). The two ranges do not overlap, so no single number of respondents gives both percentages. The printed percentages add to 100.0, so the counts and the percentages may come from different versions of the data. The paper does not say.

For the consent figure, a denominator between 4,058 and 4,105 would give 8.6% (derived). The printed 4,042 is outside that range. The miss is 0.03 points beyond the rounding limit.

## Falsification Checks & Alternative Explanations

Unanswered questions. Fourteen of the fifteen blocks reproduce when each block's own sum is the denominator, once the Moderate count is read as 1,172. The Method removes only people who did not answer the intention questions, so gaps in other items are expected. The shortfalls from 3,159 are therefore treated as item nonresponse and are not findings. The table note does not state this, and a reader who assumes 3,159 throughout would misread the percentages.

The same explanation was tried on the four sealed findings. It does not clear the sex row, because the block sum also fails. It cannot clear a count larger than the sample. It does not apply to the consent figure, where the denominator is printed in the sentence.

Rounding convention. Half-up and half-even rounding give the same result for every sealed value, because none falls on a tie. Truncating 8.684 would give 8.6, but the other percentages in the paper are rounded.

## Limitations & Scope of Verdict

The verdict covers three Table 1 cells, one text percentage and the three-way split of intention change. It does not cover the regression results, the t statistic or the survey design. No raw data or survey instrument was retrieved, and the precheck found no supplement. The findings describe the sample and do not enter the reported vaccine-intention results, so the headline impact is marked as not affected. The checks show that the printed values conflict. They do not establish which value in each pair is correct.

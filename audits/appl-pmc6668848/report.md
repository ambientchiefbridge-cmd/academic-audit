# Audit Report: Estimating the cost of illness and burden of disease associated with the 2014-2015 chikungunya outbreak in the U.S. Virgin Islands.

- Work ID: `appl-pmc6668848`
- Track: `applied-econ`
- DOI: `10.1371/journal.pntd.0007563`
- PMCID: `PMC6668848`
- Journal: PLoS neglected tropical diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc6668848` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6668848&retmode=xml` (cached full text)

The article estimates the direct medical cost, the productivity loss from absenteeism, and the years lived with disability attributable to the 2014-2015 chikungunya outbreak in the U.S. Virgin Islands. It combines an interview of laboratory-positive cases at 1 to 2, 3 to 6 and 7 to 12 months after onset with hospital cost data and surveillance counts. The checks in this bundle cover the five tables. Table 1 percentages were tested against their printed counts and denominators. The cost tables were checked by hand for rounding, sums and products. The supplementary tables and Figure 1 were not downloaded or read. The cost model was not re-estimated from raw data, because the raw data are not in the article.

## Audited Claims & Verbatim Quotes

The audited claims are the percentages printed in Table 1, the 47% figure in the text for opioid use among prescription users, and the cost totals in Tables 2 to 4. The interview base is quoted as "One to two months after acute disease onset, 86 laboratory-positive CHIKV cases were interviewed." The Table 1 footnote on students is quoted as "Many of the students interviewed at the 1 to 2-month follow-up were on summer vacation". The text sentence on opioid use is quoted as "47% (n = 14) reported taking prescribed opioids for joint pain." Each Table 1 cell was bound to its printed text, so the count, the printed percentage and the denominator are each taken from the same printed cell or from the printed column n.

## Deterministic Forensic Verification

Twelve contingency checks were run on printed values. Across them, 19 printed percentages were tested. Six checks reproduce every printed percentage in their block, and six checks each contain one printed percentage that does not reproduce. Of the 19 percentages, 13 reproduce and 6 do not. The six are: 86% (61) for missed daily activities at 1 to 2 months, where 61 of 86 is 70.9%; 86% (135) for the same row at 3 to 6 months, where 135 of 165 is 81.8%; 25% (34) for additional healthcare visits at 7 to 12 months, where 34 of 128 is 26.6%; 24.19% (30) for prescribed medication at 7 to 12 months, where 30 of 128 is 23.4% and 30 of 124 would give the printed value; 88% (58) for missed work among employed cases at 3 to 6 months, where 58 of 67 is 86.6%; and 53% (10) for missed school among students at 1 to 2 months, where 10 of 21 is 47.6%.

Checks sealed: 12. Passing: 6. Discrepancies: 6. Percentages tested: 19 across the checks; passing 13. The text check (47%, n = 14, of 30) reproduces. Checks on the cost tables are not kernel checks and are reported in the next section.

Recomputed by hand, not sealed as checks. In Table 4 the products of count, visits and mean cost reproduce to the dollar: for example 508 x 0.5 x 600 = 152,400, 804 x 0.5 x 300 = 120,600, and 34 x 0.5 x 234 = 3,978. The 12-month products also reproduce. The outpatient total up to 12 months, 620,400, equals the sum of the six Table 4 rows (620,431) after rounding to the hundred. The direct total of 3,536,000 equals 2,915,600 plus 620,400. In Table 2 the indirect total of 1,761,000 matches the sum of the nine island values (1,760,974) after rounding to the hundred. The Table 3 outpatient product 1,295 x 1,526 equals 1,976,170, against the printed 1,976,442. The printed figure implies a mean of 1,526.2, which rounds to the printed mean, so this is consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The six failing percentages are all descriptive values in Table 1. None of them enters a cost total in Tables 2 to 4. The cost totals use hospital costs, mean visit costs, wage rates and case counts, and the employment share used in the wage calculation is taken from a separate source and is not the printed 33% in Table 1. If the failing percentages were corrected, the cost estimates would not change. The headline finding of the article is therefore not affected by these six values.

The Table 3 inpatient product reproduces once the case count is left unrounded. The paper takes 70% of 79 hospitalized cases, which is 55.3 and is printed as 55. At the printed mean of 16,983, 55.3 cases give 939,160 (derived), within 15 dollars of the printed 939,145.

## Falsification Checks & Alternative Explanations

For the 7 to 12 month prescribed-medication value, the main alternative is a smaller denominator. The text reports 24% of cases with prescription medication, which is consistent with 30 of 124 and not with 30 of 128. A denominator of 124 would mean that four of the 128 interviewed did not answer the question. The paper does not say this, and no footnote on the row explains it. The check is sealed as a discrepancy because the printed column n is 128.

For the 7 to 12 month additional-healthcare value, no footnote or alternative denominator is printed. The printed 25% would require 32 of 128 cases, or 34 of a base between 134 and 138. That base is larger than the 128 interviewed, so missing answers cannot explain it, and the check is sealed as a discrepancy.

For the 3 to 6 month employed value of 88%, the printed figure is reproduced by 58 of 66, not 58 of 67. The employed count of 67 is printed in the same block, so the difference is one case. Whether a case was excluded from the missed-work question is not stated.

For the 1 to 2 month student value of 53%, the footnote on summer vacation concerns the number of school days missed. It does not state a denominator. The printed value is reproduced by 10 of 19, not 10 of 21. Two students who were not in school may have been excluded, but the paper does not say so.

For missed daily activities, the printed 86% is reproduced by 61 of 71 at 1 to 2 months and by 135 of 157 at 3 to 6 months. Item non-response is a plausible reason, but the paper does not state it. The table title describes percentages of laboratory-positive cases, the column headers give 86 and 165, and the 7 to 12 month cell of the same row (19 of 128, 15%) does use its column n. Both cells are therefore sealed on the printed n.

## Limitations & Scope of Verdict

The verdict covers the cached full text and the five printed tables. Supplementary tables S1 to S4 and Figure 1 were not downloaded or read. The cost model and the years lived with disability were not re-estimated, since the individual-level data are not published. Sensitivity analyses reported only in the supplement were not examined. The Table 2 indirect cost entry printed as 29,72,900 has a misplaced separator, so its intended value cannot be confirmed from the text.

The six failing percentages are recorded as discrepancies and are reported as not affecting the headline. Each is a single printed value in a descriptive table that no cost total uses, and five of them would fit a smaller base that the paper does not print. The verdict is limited to the printed values checked here.

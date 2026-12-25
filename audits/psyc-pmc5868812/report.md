# Audit Report: High levels of caregiver burden in Prader-Willi syndrome.

- Work ID: `psyc-pmc5868812`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0194655`
- PMCID: `PMC5868812`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a cross-sectional online survey of 142 caregivers of individuals with Prader-Willi syndrome living in the United States. The Methods state that 194 caregivers completed the survey, 152 identified the United States as their country of residence, and 10 of those had incomplete Zarit Burden Interview (ZBI) data and were excluded, leaving 142 analysed respondents. The cached source is the PubMed Central JATS full text for PMC5868812 (`pmc_pmc5868812`, jats_xml). Its SHA-256 is recorded in `source_snapshot.json`. The primary descriptive object is Table 1, which prints counts and percentages for caregiver relationship, caregiver ethnicity, caregiver age, marital status, household income, age of the individual with PWS, and living situation. The Results text also reports subgroup ZBI means, correlations, odds ratios and t statistics. Figures were not recomputed; figure-only values are marked as such below.

## Audited Claims & Verbatim Quotes

Table 1 caption: "Sociodemographic characteristics of participating PWS caregivers and individuals with PWS living in the US." The table has seven blocks. Each block's printed counts sum to 142, the analysed N stated in the Methods. The row quotes used as source locators were taken with the routine desk quote tool from the cached XML, for example "Father 12 (8.4)", "Caucasian/ White non-Hispanic 114 (80.6)" and "31+ 12 (8.4)".

The Results text states that the overall ZBI mean (SD) was "44.4 (15.4)", and gives subgroup means "score: 34.8 ±12.5" (ages 0-4), "score: 43.1 ±17.5" (5-11), "(score: 49.2 ±14.6)" (12-18), "(score: 49.2 ±14.1)" (19-30) and "score: 38.6 ±10.5" (31 or older). The Methods state that the 10 respondents with incomplete ZBI data "were not included, resulting in a total of 142 respondent survey data used for the analyses".

## Deterministic Forensic Verification

Twelve checks were sealed. Eleven are contingency checks on Table 1, and one is a subgroup weighted-mean and pooled-SD check on the ZBI subgroup means. Each Table 1 percentage was recomputed as count divided by 142 and rounded half-up to the printed decimals. Of the 42 printed percentage rows, 38 reproduce exactly. Four do not reproduce, and each is sealed as a separate CONTINGENCY_MARGIN_IMPOSSIBILITY check:

1. Relationship block, Father, printed 12 (8.4). Exact value 8.4507, which rounds to 8.5. The printed value is 0.0507 below the exact value, which is just outside the half-unit tolerance of 0.05 (chk-2, tier 3).
2. Relationship block, Relatives, printed 11 (7.8). Exact value 7.7465, which rounds to 7.7. The printed value is 0.0535 above the exact value (chk-3, tier 3).
3. Ethnicity block, Caucasian/White non-Hispanic, printed 114 (80.6). Exact value 80.2817, which rounds to 80.3. The printed value is 0.3183 above the exact value (chk-5, tier 2). The six printed percentages in this block sum to 100.3 while the printed counts sum to 142, and changing the printed decimal from 80.6 to 80.3 would close both the difference and the sum.
4. Individuals with PWS age block, 31+, printed 12 (8.4). The same count as the Father row, with the same exact value 8.4507 (chk-10, tier 3).

The other 38 percentage rows are in seven passing checks (chk-1, chk-4, chk-6, chk-7, chk-8, chk-9 and chk-11). Each block's passing rows are grouped into one check per block, and each failing row is a separate check. The printed counts in every block sum to 142, which agrees with the stated analysed N. Those count sums are not counted as separate checks.

The subgroup check (chk-12) uses the five raw ZBI subgroup means with their printed sizes, 25, 33, 38, 34 and 12, which sum to 142. The weighted mean is 44.35 (computed as the sum of n times mean, divided by 142). The printed overall mean is 44.4, a gap of 0.049, within the 2 x 0.05 rounding allowance. The check also uses the printed subgroup SDs and the overall SD of 15.4 for the pooled-SD identity. The subgroup means are raw, unadjusted values from the Results text, so the mean comparison is substantive.

The statements in the Results and Abstract that depend on figures or on values without a printed denominator were not sealed. They are listed under the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that reproduces every passing row is a single denominator of 142 with percentages rounded to the printed precision. The four failing rows are not explained by that mechanism. Recomputing each failing row at the nearby denominators 141 and 143 gives the following values. For the Father row, 12/141 is 8.5106 (rounded 8.5) and 12/143 is 8.3916 (rounded 8.4), so the printed value would reproduce at 143. For the Relatives row, 11/141 is 7.8014 (rounded 7.8), so the printed value would reproduce at 141. For the Caucasian row, 114/141 is 80.8511 (rounded 80.9) and 114/143 is 79.7203 (rounded 79.7), so no denominator in that range reproduces 80.6. For the 31+ row, the values match the Father row.

Applying those alternative denominators to the other rows of the same blocks shows that 142 is the denominator of the tables. At 141, the Mother row gives 117/141 = 82.9787, rounded 83.0, against the printed 82.4. At 143, the same row gives 81.8182, rounded 81.8. The 0-4 age row gives 25/142 = 17.6056 and 25/143 = 17.4825, and only the first matches the printed 17.6. The printed percentages therefore identify 142 as the common denominator. The four sealed rows remain mismatches under that denominator, and the alternatives do not clear them.

For the single counts that miss, the implied values are as follows. For the printed 8.4 in the Father and 31+ rows, no whole count out of 142 rounds to 8.4 (11 gives 7.7 and 12 gives 8.5), and the only denominator between 100 and 199 that reproduces it is 143. For the printed 7.8 in the Relatives row, no count out of 142 rounds to 7.8 (11 gives 7.7), and the only denominator between 100 and 199 that reproduces it is 141. For the printed 80.6 in the Caucasian row, no count out of 142 rounds to 80.6 (114 gives 80.3 and 115 gives 81.0), and no denominator between 100 and 199 reproduces it, so the printed value cannot be produced from any whole count and denominator in that range. The printed percentage implies a count of about 114.5 at N = 142 (80.6% of 142 is 114.45).

The sensitivity of the printed values to rounding is bounded by the printed precision. For the Father and 31+ rows, the exact value lies 0.0507 above the printed value, while a half-unit tolerance at one decimal is 0.05. For the Relatives row the gap is 0.0535, and for the Caucasian row it is 0.3183.

## Falsification Checks & Alternative Explanations

The falsification fields for the four sealed rows are set as follows. The cached JATS has no table footnote element for Table 1, so no footnote could explain a denominator change. The only missing-data statement in the Methods is that 10 respondents with incomplete ZBI data were excluded, which fixes the analysed N at 142 and is the denominator used for every block. No sibling table or text statement gives a different denominator for the sealed rows.

A rounding-only explanation was tested. The Father and 31+ rows (8.4507 against 8.4) and the Relatives row (7.7465 against 7.8) fall just outside the half-unit tolerance, so they are sealed rather than treated as inside rounding. The Caucasian row is outside any rounding tolerance.

Text and figure statements that were checked but not sealed:

- "72% of them aged between 30 and 59 years" (Results, Caregivers). The three printed age counts for 30-39, 40-49 and 50-59 are 38, 35 and 39, which sum to 112. That is 78.9% of 142. The printed 72% would correspond to 102 of 142 (71.8%). No printed subtotal exists in the table, so claim_consistency matched could not be applied.
- "Most caregivers (89.8%) reported ... adverse impact on their marriage or romantic relationships" (Results). No whole count out of 142 gives 89.8% (127 gives 89.4% and 128 gives 90.1%). The correlations for the same relationship item are printed with n = 137, and 123/137 = 89.8%, so the value is consistent with 137 respondents to that item. The percentage sentence does not print its denominator. Not sealed.
- The sleep comparison (ZBI 48.9 ±14.8 against 37.3 ±13.7, t = 4.70). Group sizes are not printed. The text reports 61% of caregivers reported less sleep, which would give about 87 of 142. A pooled-variance t on an assumed split of 87 and 55 gives 4.68, and an 86 and 56 split gives 4.70. The test variant and degrees of freedom are not stated, so the result is not deterministic. Not sealed.
- The work comparison (ZBI 46.2 ±15.4 against 36.3 ±13.6, t = 2.59). Group sizes are not printed, so the t value cannot be recomputed. Not sealed.
- Figure-only percentages (anxiety, low mood, work and sleep impact, and the ZBI burden bands of 56%, 36% and 8%). These are read from Figures 1, 4 and 5 and are not recomputed here.

The Results-text Pearson correlations and odds ratios were not run through kernel checks in this pass.

## Limitations & Scope of Verdict

The verdict covers Table 1 and the ZBI subgroup means in the Results text. It does not assess the regression, correlation or t-test results, which are not all reproducible from the printed values. The four sealed discrepancies are descriptive percentages. The headline comparison of caregiver burden with life-quality measures does not depend on them, and the analysis is recorded as not affected by these findings. The source is an online, self-selected survey recruited through advocacy groups, as the paper itself notes, so the sample is not a population benchmark. Eleven checks were contingency checks and one was a subgroup mean check. The percentages that depend on figure images are read off the figures and were not verified against the image. Counts for the sleep and work groups are not printed, so the corresponding t statistics could not be reproduced.

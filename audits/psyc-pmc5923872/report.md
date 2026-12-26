# Audit Report: The Role of Knowledge and Risk Beliefs in Adolescent E-Cigarette Use: A Pilot Study

- Work ID: `psyc-pmc5923872`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph15040830`
- PMCID: `PMC5923872`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The source is the PubMed Central full-text XML of a cross-sectional pilot study of 69 adolescents, with 33 ever-users and 36 never-users of e-cigarettes, published in 2018. The study reports three printed tables: Table 1 (participant characteristics), Table 2 (knowledge and risk beliefs with p values) and Table 3 (a logistic regression on N = 68). The source record was retrieved from the PubMed Central eutils endpoint (`pmc_pmc5923872`, jats_xml). The record contains no figures and no supplementary file. The work record lists no trial registration. The printed group sizes of 33 and 36 are not single numbers in the paper; they were obtained by adding the printed rows of the e-cigarette-use block of Table 1 (12 + 21 and 28 + 8), and each such derived size is marked where it is used.

## Audited Claims & Verbatim Quotes

The audited claims come from the abstract, the results text and the three tables. The abstract and the results text both state "Nearly half (47%) of the sample reported ever using e-cigarettes". Table 1 prints "E-cigarette users (past 30 days) 12 (36%)" and "E-cigarette users (ever, not past 30 days) 21 (64%)". The primary association is the Table 3 row "Addiction 0.46 * (0.25-0.83)" for ever use. Table 1 prints the cigarette rows "Non-susceptible never-user 3 15 (46%) 24 (67%) 39 (56%)" and the maternal education row "Not reported 1 (3%) 0 (0%) 1 (2%)". Table 2 prints the knowledge items, for example "Usually contains nicotine, an addictive chemical 28 (85%) 29 (81%)". Each quote was extracted with the verification tool and bound to the printed count, denominator and percentage it supports.

## Deterministic Forensic Verification

Thirty-two checks were sealed. Twenty-six reproduce and six do not. The reproducing checks cover the Table 1 gender, year-in-school, race and Hispanic rows (ever-users and never-users), the mother's and father's education rows (ever-users and never-users), the e-cigarette-use block, the cigarette block (ever-user and never-user columns, and the total for three rows), the tobacco-product block, the twelve Table 2 percentages, the text claim of 48% (16 of 33), the Table 1 age mean and SD, and the seven Table 3 odds-ratio intervals. Each contingency check uses the printed counts with the printed percentages and denominators, and the derived group sizes of 33 and 36. Five failing checks are single printed percentages, and one covers the race rows of the total column.

The odds-ratio checks use the log-scale midpoint of each printed interval. The recomputed geometric midpoints are 2.353 (printed 2.35), 4.901 (4.90), 0.245 (0.24), 0.456 (0.46), 1.057 (1.05), 1.216 (1.21) and 1.061 (1.06). All reproduce at the printed precision.

The following printed values do not reproduce:

1. Table 1, cigarette block, ever-users, non-susceptible never-user row: 15 of 33 is 45.5%, printed 46%.
2. Table 1, cigarette block, total column, non-susceptible never-user row: 39 of 69 is 56.5% (56.52%), printed 56%.
3. Table 1, maternal education, total column, not reported row: 1 of 69 is 1.4%, printed 2%.
4. Results text and abstract: 33 of 69 is 47.8%, printed 47%.
5. Table 1, race, total column: 61 of 69 is 88.4%, printed 81%; 8 of 69 is 11.6%, printed 11%; 4 of 69 is 5.8%, printed 5%. The Results text repeats 81% as the share of participants who were White.
6. Results text: "Thirty-one percent" of the sample had ever smoked cigarettes. No whole number out of 69 gives 31% (21 gives 30.4%, 22 gives 31.9%). Table 1 lists 2 current and 19 past smokers.

For items 1 to 4, the printed percentage implies no integer count out of the printed denominator. For N = 69, the printed 56% would require a count between 38.3 and 39.0, so no integer count matches; 39 gives 56.5%. For N = 69, the printed 2% would require a count between 1.04 and 1.73, so no integer matches; 1 gives 1.4%. For 33 ever-users, no integer count gives 46%. The text figure of 47% matches 32 of 68 (47.1%), but 68 is the sample of the Table 3 regression, not the sample of Table 1 or of the text, and 32 is not printed.

The race total column reproduces on the sum of the four race rows, 75 multi-select responses (81.3%, 10.7%, 5.3%, 2.7%, 6.7%). That is a share of selections, not of participants.

Other printed values were examined and not sealed. The Table 2 p values for the six knowledge items do not match the test the Methods name, which is the chi-square test. Pearson (uncorrected) gives 0.638, 0.307, 0.543, 0.738, 0.077 and 0.171 against printed 0.76, 0.32, 0.63, 0.79, 0.09 and 0.23. Fisher's exact test gives 0.755, 0.322, 0.632, 0.789, 0.091 and 0.227, which round to the printed values. The printed values therefore appear to be Fisher p values. No item crosses 0.05 under either test. The complementary counts need a three-term derivation (group size minus printed count), which the binding format cannot express, so these rows are unsealed. The Table 2 t-test p values were not sealed because no t statistic is printed. Hand values from the printed means and SDs fall inside the rounding bounds of every printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Items 1 to 4 are each a single printed integer percentage. Each differs from the value computed from its printed count and denominator by more than half a percentage point: 46 against 45.5, 56 against 56.5, 2 against 1.4 and 47 against 47.8. The alternative denominators were tested. For 33 ever-users, no integer count gives 46% (15 gives 45.5% and 16 gives 48.5%). For N = 69, no integer count gives 56% (38 gives 55.1% and 39 gives 56.5%), and no integer count gives 2% (1 gives 1.4% and 2 gives 2.9%). For the text figure of 47%, 32 of 68 gives 47.1%, but 68 is the Table 3 analysis sample and 32 is not printed. The printed 31% for cigarette smoking equals the sum of the two rounded row percentages, 3% and 28%. For the race rows, the printed total for White participants (81%) is lower than both group values (91% and 86%), which is not possible for a share of the same participants. The failing cells are not used in any Table 3 check, so the odds-ratio results do not depend on them. The primary association is not affected by these cells.

## Falsification Checks & Alternative Explanations

Every failing check was tested against the footnotes. Footnote 1 notes that race items allowed more than one selection, which explains why the race rows sum to more than 69 but does not state that the total column uses selections as its denominator. The group columns of the same rows use participants (33 and 36), and the caption gives N = 69. The remaining notes are these: footnote 2 gives the best-friend-only susceptibility split among never-users (22 and 14), and footnote 3 states that the cigarette-block susceptibility rows use the single best-friend item. None of these footnotes gives a different denominator for the ever-user column, which is the sum of the printed past-30-day rows (12 + 21 = 33), or for the total column (N = 69). No missing-data footnote applies to the Table 1 blocks, and the Table 1 rows partition the sample for the blocks checked.

Footnote 2 gives 22 susceptible and 14 non-susceptible never-users on the best-friend item, while the cigarette block gives 7 and 24. Footnote 2 concerns e-cigarettes and the cigarette block concerns cigarettes, so these counts need not agree.

The Table 3 sample is N = 68 because one participant was excluded for missing data. The Table 3 stars are not converted to printed p values. The mother's education odds ratio (0.24, CI 0.06 to 1.00) is starred as significant while its upper limit rounds to 1.00, so the interval sits at the threshold; this was recorded, not tested.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the source record. No figures or supplementary files were retrieved, and no raw data are available, so no check beyond the printed tables and text was possible. The group sizes of 33 and 36 are derived sums, not printed numbers, and the odds-ratio checks use the midpoint of each printed interval without a printed p value. The overall verdict is limited to descriptive percentages; the headline association (Table 3) was not contradicted. Six discrepancies were sealed as findings: five are minor rounding defects, and the race column is a table-arithmetic defect. None affects the headline result. The Table 2 p values were not sealed and are listed in the examination inventory with their reasons. The verdict does not assess study design, measurement or causal interpretation.

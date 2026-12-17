# Audit Report: Antibiotic prescription practices and opinions regarding antimicrobial resistance among veterinarians in Kentucky, USA.

- Work ID: `psyc-pmc8049335`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0249653`
- PMCID: `PMC8049335`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8049335` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8049335&retmode=xml` (SHA-256: `0399d0af551e2390dd6b5977800b78c6d12ca68441918cfd4115ea6ac269a434`)

The target is a cross-sectional survey of veterinarians who were members of the Kentucky Veterinary Medical Association, administered online in 2017 with six reminder emails. It used a 30-question instrument covering demographics, veterinary education, prescribing practice, factors affecting prescribing, and opinions on prescribing and resistance. The analysed sample is 101 respondents. The denominator for each question varies because no question was mandatory, and the response rate cannot be computed because the list-serve size was not disclosed. Descriptive percentages come with 95 percent confidence intervals, and associations are tested with chi-square or Fisher tests. Two outcomes are modelled with Firth logistic regression.

The precheck counted 5 tables, 1 supplement reference and 1 editorial record, and reported no NHST, GRIM, GRIMMER, correlation-matrix or spinbot flags. No retraction, Expression of Concern or public scrutiny was recorded, so no `prior_scrutiny` entry is written. The Crossref citation lookup returned HTTP 400 and zero references were checked, so citation integrity was not assessed. The supplement was not read. The funding statement reports no specific funding.

## Audited Claims & Verbatim Quotes

The sealed checks rest on printed table rows, each returned by `desk.py quote`. The sample-size and sex sentence in the Results reads: "A total of 101 veterinarians participated in the study, 57.4% of whom were female and 42.6% were male (Table 1)."

The Methods sentence that governs the descriptive percentages reads: "The distribution of demographic variables and their 95% confidence intervals were computed."

The Abstract states the policy predictor as: "availability of prescription policy at the veterinary facility (Odds Ratio (OR) = 4.2; p<0.001)". Table 5 prints p = 0.003 for the same predictor. That difference is not counted, as explained below.

The Results text on post-graduate training reads: "significantly (p = 0.0026) more veterinarians with post-graduate training (34.8%; 8/23) than those without post-graduate training (7.1%; 7/70) indicated that efficacy of antibiotics affected their prescription decisions." This sentence is examined in the discrepancy section.

## Deterministic Forensic Verification

Rows run. Every printed percentage row in Tables 1 to 4 was recomputed as count divided by the printed question denominator (n), rounded to the printed decimals. Single-answer rows number 88, and 83 of them reproduce exactly. Multi-select rows number 20. Their denominator was taken as the total of selections in the block, because the printed percentages sum above 100 and the paper's footnote says some respondents chose more than one category. Eighteen of the 20 multi-select rows reproduce on that basis. Table 5 (the regression table) was not run through the cell scan, and the subgroup percentages in the Results text were recomputed separately: 16 values were checked and 13 reproduce.

Rows sealed. Eleven category blocks were sealed as contingency checks, and all eleven verified:

- chk-1, Table 1 sex (58 and 43 of 101). Both printed percentages reproduce. Pass.
- chk-2, Table 1 practice type (19, 23 and 58 of 100). All three reproduce. Pass.
- chk-3, Table 1 facility type (55, 16 and 29 of 100). All three reproduce. Pass.
- chk-4, Table 1 city (26, 18 and 54 of 98). All three reproduce. Pass.
- chk-5, Table 1 veterinarians per facility (82 and 15 of 97). Both reproduce. Pass.
- chk-6, Table 2 clinical-years emphasis (1, 26, 5 and 65 of 97). All four reproduce. Pass.
- chk-7, Table 2 pre-clinical emphasis (1, 21, 27 and 48 of 97). Three printed percentages reproduce and are sealed. The fourth, 21.7 for 21 of 97, is excluded; see the sibling list below. Pass on the three cells.
- chk-8, Table 2 post-graduate qualifications (25 and 72 of 97). Both reproduce. Pass.
- chk-9, Table 3 frequency of prescribing (ten categories summing to 93). All ten reproduce. Pass.
- chk-10, Table 3 prescribing without supervision (86 and 7 of 93). Both reproduce. Pass.
- chk-11, Table 4 effect of improper use on selection for resistance (10 and 71 of 81). Both reproduce at two decimals. Pass.

The category counts in each sealed block sum to the printed n, so each block is a partition with a reproduced percentage set. Each block passes on its own.

Sibling runs. Every sibling block in the same tables was run before counting. Table 1 has five single-answer blocks, and all five sum to their n. Table 2 has two single-answer emphasis blocks, which sum to 97 each, and one post-graduate block, which sums to 97. Table 2's background block is multi-select and is not a partition. Table 3 has single-answer blocks that all sum to their n, and its factors block is multi-select. Table 4 has five blocks, and all five sum to their n. The sibling failures are listed in the discrepancy section, and none of them was counted.

Rows near a rounding boundary. The following rows lie within 0.01 percentage point of a rounding boundary. Each row is shown with its exact value and printed value. Rows marked as misses are listed again under the discrepancy section.

- Table 2, pre-clinical, Light emphasis: 21 of 97 = 21.6495, printed 21.7 (miss of 0.0005).
- Table 2, clinical, Covered thoroughly in one course: 5 of 97 = 5.1546, printed 5.2.
- Table 2 background (multi-select), Don't know: 5 of 164 = 3.0488, printed 3.1 (miss of 0.0012).
- Table 2 background (multi-select), Pharmacologist: 57 of 164 = 34.7561, printed 34.8.
- Table 3 frequency, Multiple times per day: 71 of 93 = 76.3441, printed 76.3.
- Table 3 frequency, Once per week: 6 of 93 = 6.4516, printed 6.5.
- Table 3 frequency, Biannually: 2 of 93 = 2.1505, printed 2.2.
- Table 3 factors (multi-select), Cost of antibiotic: 82 of 334 = 24.5509, printed 24.6.
- Table 3 factors (multi-select), Route of administration: 89 of 334 = 26.6467, printed 26.7 (miss of 0.0033).
- Table 3 factors (multi-select), Risk of potential adverse drug reaction: 78 of 334 = 23.3533, printed 23.4.
- Table 3 laboratory results, Strongly disagree: 4 of 92 = 4.3478, printed 4.4 (miss of 0.0022).
- Table 3 laboratory results, Agree: 35 of 92 = 38.0435, printed 38.0.
- Table 3 feelings, All antibiotics appropriately prescribed: 47 of 91 = 51.6484, printed 51.7 (miss of 0.0016).
- Table 3 over-prescription, Yes: 42 of 92 = 45.6522, printed 45.7.
- Table 3 over-prescription, No: 50 of 92 = 54.3478, printed 54.4 (miss of 0.0022).
- Table 3 colleagues, Agree: 34 of 92 = 36.9565, printed 37.0.
- Table 3 compliance, Disagree: 4 of 92 = 4.3478, printed 4.4 (miss of 0.0022).
- Table 4 policies, Agree: 19 of 92 = 20.6522, printed 20.7.
- Table 4 effect, not affecting selection: 10 of 81 = 12.3457, printed 12.35 (two decimals, near boundary by 0.0007).
- Table 4 effect, affects selection: 71 of 81 = 87.6543, printed 87.65 (two decimals, near boundary by 0.0007).
- Table 4 increase in cases, Agree: 12 of 86 = 13.9535, printed 14.0.

Discrepancies seen but not counted:

1. Table 2, pre-clinical, Light emphasis. 21 of 97 is exactly 21.6495, which misses the printed 21.7 by 0.0005 points. This is below the 0.2-point threshold, so the cell is left out of chk-7. The count is kept in the partition.
2. Table 3, four cells. 54.4 (exact 54.3478), 51.7 (exact 51.6484), and 4.4 printed twice (exact 4.3478 each) each miss their rounding interval by 0.0016 to 0.0022 points. These are below the 0.2-point threshold, and the blocks are not sealed.
3. Table 2 background and Table 3 factors, multi-select. 3.1 (exact 3.0488, denominator 164 selections) and 26.7 (exact 26.6467, denominator 334 selections) each miss by 0.0012 and 0.0028 points. Both are below the threshold, and both rows are multi-select, so they are not conservation checks.
4. Table 3, client expectations. The printed estimate is 8.4 and the printed interval is 65.5 to 93.2. The interval does not contain the estimate, so this is a single-cell interval typo. The percentage 8.4 reproduces from 28 of 334, so the count is consistent.
5. Results text, post-graduate efficacy. The text gives 7.1 percent for 7 of 70. The exact value of 7 of 70 is 10.0 percent, and 5 of 70 would give 7.1 percent. The count and the percentage disagree by 2.9 points. This is a single text cell that the count contradicts. The brief excludes single-cell typos from findings, but the repository rules on kernel-failing percentages differ. This item is not sealed and is flagged for a decision.
6. Results text, cost by practice. The text gives 94 percent for 52 of 55. The exact value is 94.5 percent, which rounds to 95 at integer precision. The miss is 0.045 points, below the threshold.
7. Results text, compliance by policy. The text gives 46.1 percent for 24 of 52. The exact value is 46.15, which rounds to 46.2. The miss is 0.004 points, below the threshold.
8. Abstract and Results, practice policy p-value. The text gives p less than 0.001, and Table 5 prints p = 0.003 for the same predictor. The significance decision is unchanged, so this is not counted.
9. Table 5, Firth models. Table 5 prints odds ratios, 95 percent intervals and p-values. No standard errors or test statistics are printed, so the regression check cannot bind its inputs. Derived values on the log scale give about 0.0034 for the policy row, about 0.024 for over-prescription (printed 0.025), about 0.0028 for large animal (printed 0.004), and about 0.90 for mixed animal (printed 0.276). The significance decisions are unchanged except that the mixed-animal p cannot be reproduced from its interval, which is discussed under falsification below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is internal arithmetic. A sealed contingency check reports a mismatch only if a printed percentage lies outside the rounding interval of its printed count over its printed denominator, or if the printed counts fail to sum to the printed n. No sealed check failed, and no counterfactual value is asserted for any sealed row.

Rounding bounds. For a printed value p with d decimals, the exact value must lie in the interval from p minus half a unit to p plus half a unit. For example, 79 of 1081 equals 7.308, which lies in [7.25, 7.35). For the text cell, the computed exact values are 7 of 70 = 10.00 and 5 of 70 = 7.14. The printed 7.1 is therefore consistent with 5 of 70, not 7 of 70. The paper does not say which of the count or the percentage is in error, so this report records both computed values and does not choose.

What would have been needed. For the excluded table cell 21.7, the exact value would need to be at least 21.65, which 21 of 97 does not reach (21.6495). For the sibling cells, the gap between the printed value and the exact value from the printed count is between 0.0005 and 0.0028 points. These gaps are derived from the printed counts and are not printed values.

All exact values in this report are derived from printed counts and printed denominators. None was read from a figure image.

## Falsification Checks & Alternative Explanations

Each sealed check uses the methods sentence on descriptive percentages and confidence intervals as its methods quote, which was verified against the JATS record.

Alternative explanations considered:

- Denominator choice. Several printed questions have effective n below the sample size, because questions were not mandatory. The sealed checks use the printed n for each block, which the paper's own footnote supports. The multi-select blocks use total selections, which reproduces 18 of 20 rows. The two misses in that group are below the threshold.
- Rounding of counts before percentage. A percentage printed to one decimal may be computed from a count that was rounded earlier in a different software step. The 21.7, 54.4, 51.7 and 4.4 misses fit this explanation, because each sits within 0.0022 points of a boundary. They are not counted.
- Firth penalized likelihood. The paper fits Firth logistic models. Under penalized likelihood, intervals and p-values can come from profile or likelihood-ratio procedures rather than the Wald statistic. A Wald p derived from the printed interval is therefore not a valid test of the printed p. This is the most likely reason for the mixed-animal mismatch (printed 0.276, derived about 0.90), and it explains why the regression rows are not counted.
- Subgroup text. The 7.1 percent figure may refer to a different count from the one printed next to it. The text does not allow that to be resolved, so the item is flagged rather than sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal arithmetic of the eleven sealed category blocks and the cell scan described above. It states that the printed counts, denominators and percentages in those blocks agree to the printed precision, with the exceptions listed in the discrepancy section. It does not evaluate the survey design, the sampling frame, the non-response, the instrument, or whether the Firth models were specified correctly. It does not judge the conclusions the authors draw about prescribing practice.

Not examined: the supplementary questionnaire and data file; the Firth model coefficients, standard errors and test statistics, which are not printed; the chi-square and Fisher test statistics, which are not printed; the response-rate calculation, which the paper says cannot be made; the citation references, because the Crossref lookup failed; and the figure images, which were not used as inputs. The verdict does not cover the abstract sentences beyond the points noted above.

The discrepancy list is provided for the reader to weigh. The 7.1 percent text cell is the one item that goes beyond a rounding slip, and it is flagged for a decision rather than counted here.

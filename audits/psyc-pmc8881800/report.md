# Audit Report: Mobile phone-based interventions for mental health: A systematic meta-review of 14 meta-analyses of randomized controlled trials.

- Work ID: `psyc-pmc8881800`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pdig.0000002`
- PMCID: `PMC8881800`
- Journal: PLOS digital health

## Target Work & Canonical Source Anchors

- `pmc_pmc8881800` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8881800&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`).

The article is a systematic meta-review of 14 meta-analyses. Its abstract reports 145 randomized controlled trials and 47,940 participants, and it identifies 34 representative effect sizes, each a unique pairing of population, intervention, comparison and outcome. Table 2 lists those 34 effect sizes with their k, n, d, 95% CI, I2, publication-bias indication and evidence grade. Table 1 lists the 14 included meta-analyses. The audit used the PMC full text only. Supplementary files were not retrieved, so no supplementary table was checked.

## Audited Claims & Verbatim Quotes

The audit covered the counts and percentages in the Results text, the participant summary, the abstract grade counts, and the Table 2 columns. The quotes below are verbatim from the cached PMC XML; some spacing (for example `p < 10 -6`) follows the extraction.

1. Evidence grades (Results): "as weak for 14 effect sizes (38.2%). Eight effect sizes (26.5%) were non-significant" with the denominator "34 unique effect sizes were retained". Checked as chk-1.
2. Significance counts (Results): "Nine (26.5%) were significant at p < 10 -6 , 16 (47.1%) were significant at p < 10 -3 , and 25 (73.5%) were significant at p < .050." Checked as chk-2 for the digit-printed counts.
3. Intervention and comparison counts (Results): "15 effect sizes (44.1%) were from studies investigating smartphone" and "13 (38.2%) from comparisons with non-specific controls". Checked as chk-3.
4. Participant summary (Results): "2,707 participants (SD = 4,374, range = 246 to 19,368)", set against the Table 2 row "Scott-Sheldon (2016) 16 19,364 0.19". Checked as chk-4.
5. Heterogeneity (Results): "sixteen (47.1%) had low to moderate heterogeneity ( I 2 < 50%)". Not sealed; see the list of unsealed items below.

## Deterministic Forensic Verification

Four checks were sealed. Two are discrepancies and two reproduce.

- chk-1 (`contingency`, verdict CONTINGENCY_MARGIN_IMPOSSIBILITY): the printed count of 14 weak effect sizes with the printed 38.2%. 14/34 = 41.18%, which rounds to 41.2%. The printed 38.2% corresponds to 13/34 = 38.235%.
- chk-2 (`contingency`, reproduced): 25/34 = 73.53% (printed 73.5%) and 16/34 = 47.06% (printed 47.1%).
- chk-3 (`contingency`, reproduced): 15/34 = 44.12% (printed 44.1%) and 13/34 = 38.24% (printed 38.2%).
- chk-4 (`claim_consistency`, mode `matched`, verdict CLAIM_CONSISTENCY_MISMATCH): maximum participant count 19,368 in the Results text against 19,364 in the Table 2 row. The gap is 4, and the matched tolerance is 1.0.

Hand checks, reported as derived values (none of these is a sealed check):

- Table 2 grade tally (34 rows): highly suggestive 8, suggestive 4, weak 13, non-significant 9. This agrees with the printed 23.5%, 11.8%, 38.2% and 26.5%, which are 8/34, 4/34, 13/34 and 9/34.
- Intervention tally: smartphone 15, apps 7, meditation apps 6, text 4, ecological momentary intervention 1, mobile combination 1. Comparison tally: inactive 9, non-specific 13, active 5, specific active 5, adjunct 2. Both match the printed counts.
- Outcome tally: anxiety 11, depression 10, smoking 4, stress 3, quality of life 3, suicidal ideation 1, smoking/drinking 1, wellbeing 1. These match the printed counts and the printed percentages (32.4%, 29.4%, 11.8%, 8.8%).
- k column (34 rows): sum 338, mean 9.94, SD 8.29, range 4 to 37. All match the Results text.
- I2 column (33 printed values; one row is n/a): mean 38.24, SD 30.06, range 0 to 82.5. All match the Results text.
- n column (31 printed values; three rows are n/a): sum 83,913, mean 2,706.9 (printed 2,707). Sample SD 4,373.0 with 19,364, against the printed 4,374.
- n above 1,000: 16 of 31 printed values, which is 16/34 = 47.1% and matches the printed sentence.
- Each point estimate lies inside its printed 95% CI for all 34 rows. This is a containment check only and was not counted as substantive.
- Publication bias was indicated for 2 of 34 rows (Gee 2016 "yes"; Firth 2017b "no"). This matches the text.

Rows run: four sealed kernel checks (chk-1 to chk-4). Of the 34 Table 2 rows, the 34 grades and the 31 printed n values were tallied by hand. Five printed count and percentage pairs written as digits were run (chk-1 to chk-3); the other pairs are word-printed or derived and are listed as unsealed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mechanism for chk-1. The text prints the weak-grade count as 14 and the percentage as 38.2%. The two printed values cannot both hold for 34 effect sizes: 14/34 is 41.2%. The printed percentage is consistent with 13, the count the Table 2 Strength column gives. Rerunning under other denominators from 20 to 59 finds none that gives 38.2% for a count of 14; a count of 14 would need a denominator between 36.6 and 36.7. The discrepancy is one count and 3.0 percentage points. A one-digit change (14 to 13) closes it.

Mechanism for chk-4. The text range maximum (19,368) and the text SD (4,374) agree with each other. Substituting the Table 2 value (19,364) gives an SD of 4,372.996, which prints as 4,373. Substituting 19,368 gives 4,373.504, which prints as 4,374. That value is only 0.004 above the half-unit boundary, so the reproduction is close to the rounding limit. The mean of 2,707 is printed under either value (2,706.87 and 2,707.00). The gap is 4 participants against a tolerance of 1.0.

Derived and printed values are labelled throughout this report. Printed values come from the cached XML. Derived values come from hand tallies of Table 2 and from the arithmetic above. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

For chk-1, the benign alternatives were rerun: other denominators (20 to 59), which give no fit for a count of 14 at 38.2%. A count of 14 could also fit the printed 38.2% only if the denominator were 36.6 to 36.7, which is not an integer. The paper prints no missing-data footnote for the grades, and Table 2's footnote defines only the Strength column. The discrepancy therefore remains. The printed 26.5% for non-significant effect sizes points the same way, see the unsealed items.

For chk-4, the alternative that the table is correct and the text range is an outdated value cannot be excluded from the printed material alone. The text SD does reproduce with 19,368 and not with 19,364, which favours the text value being the one computed from the data. The paper states no note about the difference.

For chk-2 and chk-3, the printed percentages reproduce exactly. The p-value thresholds in the significance sentence (p < 10^-6, p < 10^-3, p < .05) cannot be tested, because Table 2 prints no p values. Those thresholds are therefore not counted.

Unsealed items, each with the reason it was not sealed:

- "Eight effect sizes (26.5%) were non-significant" (Results). The count is printed as a word and cannot be bound to a numeric input. The printed 26.5% corresponds to 9/34 = 26.47%. The printed 25 significant effect sizes give 34 - 25 = 9 non-significant, so the word "Eight" does not reconcile (25 + 8 = 33, not 34). The four grade counts in the text (8, 4, 14 and 8) do sum to 34, so the text counts are consistent with each other as a set, while the printed percentages and the Table 2 column both give 8, 4, 13 and 9. Reason: printed as a word, cannot be bound.
- "Eight effect sizes provided highly suggestive evidence" and "four ... suggestive" (Abstract and Results). Both are printed as words. The hand tally (8 and 4) reproduces the printed percentages 23.5% and 11.8%. Reason: printed as a word, cannot be bound.
- "sixteen (47.1%) had low to moderate heterogeneity (I2 < 50%)" (Results). The hand tally of the printed I2 column gives 18 values below 50 (of 33 printed values), which is 52.9% of 34. The printed 47.1% agrees with the printed word sixteen over 34 (16/34 = 47.06%), so the sentence is consistent within itself and differs only from the column tally. The count 18 is derived and is not printed, so no kernel check can bind it. Reason: derived count, no printed token.
- The word counts "seven", "six", "four", "one", "nine" and "five" (Results, intervention, comparison and outcome paragraphs). Each is printed as a word. The hand tallies match all of them. Reason: printed as a word, cannot be bound.

Items that reproduce by hand and were not sealed: the k, I2 and n summaries (see Deterministic Forensic Verification). The kernel has no mode for summary statistics of a column.

## Limitations & Scope of Verdict

This verdict covers the numbers printed in the PMC full text, the Table 1 and Table 2 values, and the Results and Abstract sentences that quote them. Supplementary files were not retrieved, so no supplementary table was checked. Table 2 prints no p values, so the significance thresholds in the text cannot be tested. The grade tallies, the summary statistics, and the I2 count are derived by hand from printed values. The verdict is limited to the four sealed checks. It does not assess whether the umbrella-review grading criteria were applied correctly to each effect size, and it does not assess the quality of the included meta-analyses. The discrepancies are small and do not change the paper's main conclusion, as recorded in the proof file.

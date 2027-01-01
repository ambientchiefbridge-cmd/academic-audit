# Audit Report: Motivators and barriers towards clinical research participation: A population-based survey from an Arab MENA country.

- Work ID: `psyc-pmc9231817`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0270300`
- PMCID: `PMC9231817`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2022 cross-sectional survey of the general public in Jordan on awareness of clinical research, willingness to take part, perceived motivators and barriers, and attitudes on conduct, confidentiality and harm. The canonical source is the PMC JATS full text (`pmc_pmc9231817`). The paper reports 1,165 returned questionnaires, of which 1,061 were analysed after exclusions. Every percentage in the paper is stated against that total of 1,061, and the figure captions say so directly. The audit tests the printed counts and percentages in Table 1 (sociodemographics), Table 2 (cross-tabulation with prior participation), the abstract and the results text. The supplementary raw data files were not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 prints a count and a percentage for each sociodemographic category, with 24 rows. Table 2 prints a total, a yes-column and a no-column for each response option, with 24 response rows and 72 cells. The methods sentence reads that all numerical information was reported as numbers and percentages out of the total responses, and the results text restates most figures as a percentage followed by a count, for example "Most participants (74%) reported being aware" with the count 785 in the neighbouring parenthesis. The audit recomputed every such pair. The text contains 50 percentage-with-count pairs, of which 48 are distinct wordings.

The failing findings are: Table 1, under 24 years old (566, printed 53.4); Table 1, Masters, PhD or equivalent (165, printed 15.5); Table 2, accept future participation, yes total (666, printed 62.7); Table 2, physical examinations, prior-participation yes (89, printed 8.3); Table 2, harm strongly agree, agree and disagree totals (42, 111 and 283, printed 3.9, 10.4 and 26.6); Table 2, confidentiality strongly agree, no column (129, printed 12.1); the results text, clinical trial participation (122, printed 12); the abstract, responsible and ethical conduct (323, printed 31); and the results text and Table 2 confidentiality strongly-agree row, where the printed count is 126.

## Deterministic Forensic Verification

Twenty checks were sealed: 15 contingency checks on percentages, one chi-square check and 4 count comparisons (`claim_consistency`). Sixteen of the 20 found a discrepancy. Of the 15 percentage checks, three are passing checks covering the Table 1 rows, the Table 2 cells and the text pairs that reproduce, with 133 cells in total. The remaining 12 checks are failing checks, one per discrepant cell, and together they test 12 cells. Across all checks 145 count-and-percentage cells were tested against the printed denominator of 1,061. The kernel outcome for each failing check agrees with the hand calculation from the printed count and denominator.

Two of the failing cells are count errors rather than rounding slips, and the row sum behind them is sealed as its own check. The confidentiality strongly-agree row of Table 2 prints a total of 126 (15.2 percent), but its own yes and no cells are 33 and 129, which sum to 162; 162 of 1,061 is 15.27 percent, which rounds to 15, matching the text. The same count 126 appears in the results text as "strongly agreed (15%, n = 126)", which the kernel also fails. Every other Table 2 row satisfies total equals yes plus no, so this is the only row-sum break in the table. These checks are tier 2, and the other 10 failing contingency checks are tier 3 rounding differences of between 0.05 and 0.09 percentage points in the tables, 0.50 points in the clinical trial sentence and 0.56 points in the abstract.

Three text counts differ from Table 2 for the same question, willingness to take part in future research. The text prints 672 willing, 218 not sure and 171 refused. Table 2 prints 666 Yes, 228 I do not know and 167 No. Each set of three sums to 1,061, so both describe all respondents. The gaps are 6, 10 and 4 people, and all three are sealed.

The confidentiality P value reproduces. A chi-square test on the ten printed cells gives P = 0.0109, as printed. Those cells include 33 and 129 for strongly agree, so the analysis used 162 people and the 126 is a printing error in the total. The other P values were recomputed by hand. Future participation, conduct and harm all fall below 0.0001, as printed. Contributions gives 0.2099 against the printed 0.209, which fits truncation in the last digit. That question allows several answers per person, so a standard chi-square test does not strictly apply and no check was sealed for it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing cell the base that would reproduce the printed figure was derived from the printed count. For the Table 1 age row, 566 gives 53.4 percent only at a base of 1,059 or 1,060, while the table's own rows sum to 1,061. For the harm and confidentiality rows, the printed percentages match neither the table total nor the row's cells. For the confidentiality strongly-agree count, 126 would need a base between 827 and 831 to print 15.2, which contradicts the paper's 1,061. The abstract figure of 31 percent for responsible conduct needs a base between 1,026 and 1,059 with the count of 323, while the results text prints 30 percent for the same group. No reading of the printed totals gives 31.

None of the failing cells changes a headline share. The abstract's 48 percent for agreement on confidentiality is computed from 162 plus 348 (510 of 1,061, 48.1 percent), so the count error in Table 2 does not change it. The 30 percent figure in the results text and the 31 percent figure in the abstract differ by one point, and the paper's conclusions do not depend on either.

## Falsification Checks & Alternative Explanations

The main alternative explanation for every failing cell is a different denominator. The paper states its base as the total of 1,061 responses and the table heading repeats that total. For each failing cell, the smaller bases that reproduce the printed percentage were tested against the other cells of the same table row and column, and the remaining candidate bases conflict with printed counts. The printed base of 1,061 therefore stands.

A second explanation is that the text counts describe a subgroup of the table totals. For the willingness question this is ruled out, because the text counts and the table counts each sum to the full 1,061. For the preferred contributions it remains possible. The text prints lower counts than Table 2 for all six contributions (for example 477 against 632 for questionnaires, and 90 against 99 for tissue), and the figure caption refers to contributions that participants are willing to offer. The paper does not state the base for those text counts, and the question allows several answers, so they are unsealed.

## Limitations & Scope of Verdict

This verdict covers the printed tables, figures and text of the PMC full text. The figures are images whose values are not printed beyond the percentages in the text, so the bar and pie charts were not tested. The supplementary DOCX and CSV files were not retrieved, so the raw responses could not be recounted. The survey used convenience sampling and paper questionnaires, so its percentages describe the respondents and do not generalise to the Jordanian public. The verdict rests on 12 printed percentages that do not match their counts, one row whose cells do not sum to its total, and three text counts that differ from the table. Ten of the 12 percentages are rounding-level. None of them changes the paper's headline shares.

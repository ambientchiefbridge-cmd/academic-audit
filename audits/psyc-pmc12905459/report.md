# Audit Report: Work Aspects Related to and Protective of Nurse Burnout During the Pandemic: A Cross-Sectional Study.

- Work ID: `psyc-pmc12905459`
- Track: `psych-behavior`
- DOI: `10.1155/jonm/1851095`
- PMCID: `PMC12905459`
- Journal: Journal of nursing management

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12905459, retrieved from the NCBI efetch endpoint and recorded in the source snapshot with its SHA-256 digest. The paper is a secondary analysis of the Coping with Covid survey, fielded online between April 2020 and March 2021 to health care workers at organizations affiliated with the American Medical Association and others. The Results state 58,408 respondents, of whom 11,040 were nurses. The analytic sample is 10,873 nurses at 43 organizations. The regression subsample is stated in the Table 2 footnote as 6,597 nurses at 29 organizations. The paper prints three tables. Table 1 gives demographics and work conditions, Table 2 gives adjusted odds ratios from two-level logistic regression, and Table 3 gives the coding frame for open-ended comments and contains no numbers to recompute. Supporting Tables 1 and 2 and Supporting Figures 1 to 3 are cited but were not retrieved, so nothing printed only in those files is checked here.

## Audited Claims & Verbatim Quotes

Four groups of printed numbers were tested. The first group is the percentage column of Table 1, which should reproduce from each printed count over the analytic sample. The second group is the category counts in each block of Table 1, which should add to the analytic sample size stated in the Methods. The third group is each odds ratio in Table 2 with its 95% confidence limits and p-value, which should be consistent on the log scale. The fourth group is the abstract figures for workload, anxiety and depression, fear of exposure and feeling valued, which should match Table 2.

The analytic sample is anchored by the Methods sentence "The final sample of nurses at hospitals with 10 or more nurses was n = 10,873". The regression sample is anchored by the Table 2 footnote, which reads "Number of nurses with complete data at hospitals with 10 or more nurses, 6597 with 29 organizations represented in the regressions." The Table 1 footnote a reads "Large number of missing values due to these questions not being asked of all organizations." Quotations were taken with the verification tool and are stored in the bundle with their XPath locations.

## Deterministic Forensic Verification

Table 1, percentage column. Forty-six printed percentages were recomputed over N = 10,873. Forty-two reproduce at their printed decimals. Four do not: the Missing row for Years in practice (201, printed 1.9), and the Missing rows for Anxiety/depression from work, Workload and Feeling valued (each 4, printed 0.1). Each of the four was sealed as its own contingency check. The remaining blocks were sealed as one passing contingency check per block, 13 checks in all, with every passing row run and reproducing. Rows run: 46. Rows sealed as passing: 42. Rows sealed as failing: 4.

Table 1, percentages less missing. The thirty-six values in this column were recomputed over the sum of the non-missing categories in each block. All thirty-six reproduce. They were checked by hand and not sealed, because their denominators are sums of three or more printed categories and the binding form accepts only two operands.

Table 1, count sums. Every block of Table 1 adds to 10,874 when all printed categories are summed, including the Missing rows where they are printed. The blocks are Sex, Race and ethnicity, Years in practice, Burnout, Intention to leave practice, Intention to reduce work hours, Stress, Fear of exposure, Anxiety/depression from work, Workload, Childcare stress, Feeling valued and Meaning and purpose. The Results and Methods give 10,873. Each of the 13 block sums was sealed as a denominator conservation check against 10,873 with no declared exclusion, and each fails by exactly one. Thirteen of thirteen blocks are affected, which points to the total rather than to any single cell.

Table 2, odds ratios. Twenty-two printed odds ratios were tested on the log scale, using the printed confidence limits and p-values. Hand arithmetic at the printed precision shows that nineteen rows reproduce within rounding bounds, including the four headline predictors: workload (3.71, 3.26 to 4.22), anxiety and depression (2.96, 2.59 to 3.39), fear of exposure (1.38, 1.20 to 1.59) and feeling valued (0.40, 0.35 to 0.46). These nineteen were sealed as reproduced checks. Three rows do not reproduce by hand. The kernel allows a wider tolerance and returned REPRODUCED_CLEAN on those three rows, so there is no kernel failure to seal. They are not sealed as reproduced either, and are listed as unsealed observations. Their values are given below. The Constant row has p printed as 0.01, while the interval (0.32, 0.79) implies p between 0.0024 and 0.0034 at the printed rounding. The Covid hospital rate row has p printed as 0.50, while the interval (0.989, 1.03) implies p between 0.30 and 0.48. The Meaning and purpose row has OR printed as 0.93, while the interval (0.801, 1.06) has a geometric midpoint of 0.921, and no value inside the rounding bounds of the printed limits reaches 0.925.

Text against tables. The abstract values for the four headline predictors match Table 2 exactly and were sealed as passing checks. The Results percentages (85% female, 67% White, 37% in practice more than 20 years, 56% burnout, 42% intending to leave, 36% intending to reduce hours, 20% childcare stress, 52% meaning and purpose, 40% feeling valued, 47% workload, 44% anxiety and depression, 69% fear of exposure) each reproduce from the Table 1 percentage column or from the percentages less missing. They were checked by hand and not sealed.

Table 2 footnote and Methods. The Methods say that data from the 10,873 nurses "were available for use in the regressions" and that Covid hospital rates were missing for 32 percent. The Table 2 footnote and Results give 6,597 nurses for the regressions. These statements describe the regression sample in different ways. This is a text-to-text difference about which sample was used, so it is listed here and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count-sum finding has two possible sources, and the printed values do not settle which applies. If the analytic total is 10,874, every Table 1 block conserves, but the Years in practice row for 11 to 15 years (1,506) then gives 13.85 percent, which rounds to 13.8 rather than the printed 13.9, while 1,506 over 10,873 gives 13.851 and rounds to 13.9. Rounded once, the percentage column fits 10,873 and the block counts fit 10,874. The 13.9 does not settle the question, because rounding 13.8495 first to 13.85 and then to 13.9 also gives the printed value under 10,874. Changing any single printed count by one unit would close the block sum. For example, the Sex block would close if the 9,214 in the Female row were 9,213, but the paper does not identify which cell is off by one, so no specific cell is asserted.

For the Years in practice Missing row, 201 over 10,873 is 1.8486 percent, which rounds to 1.8. The printed 1.9 requires at least 1.85 percent, which 201 over 10,873 misses by 0.0014 points. A count of 202 would print 1.9 but would raise the block sum to 10,875. The non-missing total of 10,673 gives 1.8833 and rounds to 1.9. Rounding twice (1.8486 to 1.85 to 1.9) also gives the printed value. The non-missing alternative reproduces the printed value, but the other five rows of the same column use 10,873, and no footnote states a different basis for the Missing row. The finding is therefore kept.

For the three Missing rows printed as 0.1 percent, the count of 4 over 10,873 is 0.0368 percent. Printing 0.1 would require a denominator between about 2,670 and 8,000, which no block total in the table approaches. No benign alternative denominator reproduces these values, so the four percentage findings stand.

For Table 2, the Covid hospital rate row has OR 1.01 and a Wald p of 0.34 from the printed interval. The printed p of 0.50 is outside the rounding bounds. The Constant row has a Wald p of 0.0026 against a printed 0.01. For the Meaning and purpose row, the printed lower limit of 0.801 gives a log-scale midpoint of 0.921 and a Wald p of 0.25, while the printed OR of 0.93 used in the Wald statistic gives p of 0.31 against the printed 0.29. Jointly reproducing the printed OR and p would need a lower limit of about 0.82 (0.816 gives OR 0.930 and p 0.28; 0.823 gives OR 0.934 and p 0.29), so the printed lower limit appears to differ from the values the other printed figures imply. A Mplus-style z gives 0.29 for that row, but the same formula gives 0.12 for Native American, printed 0.33, and 0.002 for Asian/Pacific Islander, printed 0.01. The Wald convention reproduces the Asian/Pacific Islander p of 0.011 and is the convention the table as a whole follows, so the Mplus-style match is treated as coincidental.

For headline sensitivity, the four headline odds ratios and their intervals reproduce at printed precision. A one-count change in any Table 1 block moves a prevalence by at most 0.01 percentage points, so the 56.2 percent burnout figure is not affected by the count-sum finding.

## Falsification Checks & Alternative Explanations

Alternative one: the text N of 10,873 is correct and one count in each block is incorrect. This would require the same single-count error in thirteen separate blocks, while a single different total would account for all thirteen. The paper does not explain the difference.

Alternative two: some respondents in the Missing category were removed from the analytic sample. The footnotes do not say so, and the Missing rows are printed inside the blocks, so the analytic total would still be 10,874 with the Missing rows included.

Alternative three: the Missing-row percentages use a different denominator. This was tested as described above. The non-missing denominator reproduces the Years in practice value, but the Anxiety, Workload and Feeling valued values of 4 nurses do not reproduce: 4 over 10,873 or over 10,673 is 0.04 percent, which cannot print as 0.1.

Alternative four: the odds ratio intervals use a method other than Wald. The paper names no alternative method. The Wald convention reproduces nineteen of the twenty-two rows at rounding precision, so the three non-reproducing rows are reported as discrepancies and not explained by method.

Other text differences were noted and not sealed. The Results exclude organizations with "10 nurses or less", while the Methods exclude hospitals with "less than 10 nurses", and the Table 2 footnote describes "10 or more nurses". Whether a site with exactly ten nurses was included cannot be determined from the text. The Nonbinary/third gender row of Table 2 prints its lower limit as "0 0.35"; this was read as 0.35, which is the only value consistent with the interval. The organization variance component (0.04, 0.01 to 0.11) carries no p-value and was not tested.

## Limitations & Scope of Verdict

This verdict is limited to deterministic checks on the printed numbers in the canonical JATS text, Table 1 and Table 2. The underlying survey data are stated to be available only on reasonable request and were not retrieved, so no row was recomputed from individual records. Supporting Tables 1 and 2 and Supporting Figures 1 to 3 were not retrieved, and every claim that depends on them is listed as untested in the examination inventory.

The overall verdict is FINDING_CONFIRMED. Seventeen checks are sealed as findings: four percentage rows in Table 1 and thirteen block-total conservation checks. All seventeen are classified as tier 3 minor rounding or count discrepancies, and none is recorded as affecting the headline. The headline finding impact is recorded as does_not_affect_headline. Thirty-two further checks are sealed as reproduced, comprising thirteen Table 1 blocks and nineteen Table 2 rows. Three Table 2 rows (Meaning and purpose, Covid hospital rate and Constant) are reported as unsealed observations with the arithmetic shown above; the kernel's REPRODUCED_CLEAN result on those rows is not relied on. The total of 49 sealed checks is taken from the verification output after the final seal.

A reader should treat the findings as one-count and rounding-level discrepancies in a cross-sectional survey, not as evidence about the direction or size of any association. The predictors and their intervals reproduce at printed precision, and the burnout and intention-to-leave prevalences do not change under the arithmetic checked here.

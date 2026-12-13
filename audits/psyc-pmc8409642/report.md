# Audit Report: Who is to blame for COVID-19? Examining politicized fear and health behavior through a mixed methods study in the United States.

- Work ID: `psyc-pmc8409642`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0256136`
- PMCID: `PMC8409642`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The target is a mixed-methods article on political affiliation, sense of national coherence, trust, anxiety, mask wearing, vaccine intent and blame for COVID-19 in the United States, drawing on 60 interviews and a national questionnaire collected in 2020 and 2021. The canonical source is the PMC JATS XML record, which the cache stores as `PMC8409642_fullText.xml`. The bundle snapshot records the source as `pmc_pmc8409642`.

The quantitative content is limited to the questionnaire. The paper prints descriptive counts in Table 1, group means and standard deviations in Table 2, blame frequencies in Table 3, and ANCOVA and chi-square statistics in the Results text. The figures were not read for numbers, and no supplementary table was used. Because the paper reports two different sample sizes for the questionnaire and several different denominators for the same question, the audit treats each printed statistic against its own printed degrees of freedom and does not assume a single analytic sample.

## Audited Claims & Verbatim Quotes

The eight recomputed statistics come from the Results text. Their locators were generated with `desk.py quote` and are stored in `proof.json`. In summary form:

- Sense of national coherence ANCOVA: F(5,627) = 17.46, p < .01.
- Anxiety ANCOVA: F(5, 635) = 3.49, p < .005.
- Mask-wearing ANCOVA: F = (5,621) = 10.34, p < .0001.
- Vaccine intent ANCOVA: F = (5,619) = 17.59, p < .0001.
- Perceived compliance of others ANCOVA: F = (5,612) = 1.90, p = 0.09.
- Blame for Trump chi-square: chi-square(5, 611) = 35.37, p < .0001.
- Women blaming Trump chi-square: chi-square(2, 612) = 12.51, p = .002.
- Men blaming China chi-square: chi-square(2, 612) = 6.44, p = .04.

## Deterministic Forensic Verification

Each check recomputed the upper-tail p-value from the printed statistic and degrees of freedom and compared it with the printed p at the printed precision.

Check `chk-1` (nhst, F with 5 and 627 degrees of freedom). The p-value is about 3.3 x 10^-16, which satisfies the printed p < .01.

Check `chk-2` (nhst, F with 5 and 635 degrees of freedom). The p-value is about 0.0040, which satisfies the printed p < .005.

Check `chk-3` (nhst, F with 5 and 621 degrees of freedom). The p-value is about 1.5 x 10^-9, which satisfies the printed p < .0001.

Check `chk-4` (nhst, F with 5 and 619 degrees of freedom). The p-value is about 2.6 x 10^-16, which satisfies the printed p < .0001.

Check `chk-5` (nhst, F with 5 and 612 degrees of freedom). The p-value is about 0.0924, which rounds to the printed 0.09.

Check `chk-6` (nhst, chi-square with 5 degrees of freedom and N = 611). The p-value is about 1.3 x 10^-6, which satisfies the printed p < .0001.

Check `chk-7` (nhst, chi-square with 2 degrees of freedom and N = 612). The p-value is about 0.0019, which rounds to the printed .002.

Check `chk-8` (nhst, chi-square with 2 degrees of freedom and N = 612). The p-value is about 0.0400, which matches the printed .04.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the F and chi-square statistics, their degrees of freedom, the printed p-values, and the printed counts and percentages. Derived values are the recomputed p-values and the group denominators inferred from Table 3. No value was read from a figure.

The Table 3 group rows fit one denominator per group. The six denominators are 22 for far right, 108 for right, 140 for center, 148 for left, 86 for far left and 107 for non-political. They sum to 611, which matches the N = 611 printed in the chi-square notation for the blame question. Table 1 instead lists group sizes of 22, 114, 154, 163, 88 and 111, which sum to 652. The text reports 637 participants for the same survey. None of the three totals is reconciled in the paper.

The Table 3 total row is not consistent with the group rows in the same table. Each printed column total is smaller than the sum of its six group cells: China 110 against 122, government 67 against 90, Trump 55 against 76, nature 23 against 29, others' behavior 28 against 41, and no one 75 against 95. The printed total percentages fit a denominator of 503, which is also the N printed for two of the chi-square tests. That pattern is consistent with an undisclosed subset of respondents in the total row. Under the audit's rules, an undisclosed subset is not counted as a finding.

If the Table 1 group sizes are substituted for the Table 3 denominators, the printed Table 3 percentages do not reproduce for the right, center, left, far-left and non-political rows. Only the far-right row matches both tables, because its size is 22 in each. The blame percentages therefore cannot be placed on the Table 1 sample without a denominator the paper does not give.

## Falsification Checks & Alternative Explanations

The following printed values disagreed with the recomputation but were recorded and excluded from `checks` under the audit rules for rounding, single-value typos, undisclosed exclusions, and p-value mismatches that do not change a significance decision.

In Table 3, the far-right "Others' behavior" cell reads 3 (13.3%). Against the group denominator of 22 the value is 13.6 percent, and the other five far-right cells fit 22, so this is treated as a single-value typo.

In Table 3, the far-left Trump cell reads 21 (22.4%). The far-left government cell reads 21 (24.4%), and both counts divided by the far-left denominator of 86 give 24.4 percent. The 22.4 value is therefore treated as a single-value typo.

The chi-square for natural forces is printed as chi-square(3, 503) = 11.03, p = .03. The computed p is about 0.012. The chi-square for "not blaming anyone" is printed as chi-square(5, 503) = 18.43, p < .0001, and the computed p is about 0.0025. Both printed p-values differ from the recomputation, but both remain below .05, so the significance decision is unchanged and neither is counted.

The Table 1 risk-group rows sum to 21 for far right, 159 for left, 86 for far left and 109 for non-political, against group totals of 22, 163, 88 and 111. The printed percentages in those rows fit the reduced sums, which suggests missing responses that the paper does not disclose. That is an undisclosed exclusion and is not counted.

The Results text describes the blame analysis as T-tests but reports chi-square statistics. The mismatch is in the description of the method, not in a printed value, and it is noted without being counted.

The asterisk on the non-political nature cell in Table 3, which reads 11 (10.3%)*, has no matching footnote in the table block.

## Limitations & Scope of Verdict

The verdict covers eight recomputed statistics: five ANCOVA F-tests and three chi-square tests, each checked against its printed degrees of freedom and printed p-value. The verdict does not evaluate the qualitative analysis, the interview coding, the sampling strategy, the reliability coefficients, or the causal and policy interpretation the authors draw.

The ANCOVA error degrees of freedom differ across outcomes (627, 635, 621, 619 and 612), which implies that the analytic sample varied by outcome. The paper does not state the missing-data handling, so no single sample size was assumed for the ANCOVA checks. The chi-square checks use the N values printed in the notation of each test. No regression or correlation coefficient was recomputed because the paper does not print the sample sizes for those analyses.

The discrepancies listed above were observed but not counted as findings. Several of them, including the 637 total, the 503 and 611 denominators, and the risk-group sums, could be resolved if the paper stated its exclusions. The audit reports them so that a reader can see where the printed sample sizes disagree.

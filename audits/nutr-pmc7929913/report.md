# Audit Report: Food Insecurity Is Associated with Depression, Anxiety, and Stress: Evidence from the Early Days of the COVID-19 Pandemic in the United States.

- Work ID: `nutr-pmc7929913`
- Track: `nutrition-epi`
- DOI: `10.1089/heq.2020.0059`
- PMCID: `PMC7929913`
- Journal: Health equity

## Target Work & Canonical Source Anchors

- `pmc_pmc7929913` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7929913&retmode=xml` (SHA-256: `07fbd392105e42106b1b617833229031ec1137432914e75fb24aa21bff0d8a5e`)

The target is a 2021 article in Health Equity by Wolfson, Garcia and Leung. The cached JATS full text contains four tables and no figure images. The paper reports a web survey fielded March 19 to 24, 2020 among low-income adults in the United States. The Methods section lists exclusions of 7 respondents who finished in under four minutes, 3 who did not live in the United States, 9 with missing food insecurity data and 2 with missing mental health outcome data, leaving an analytic sample of 1,476. Table 1 gives counts and percentages for that sample overall, and within the groups screening positive for depression (487), anxiety (579) and high perceived stress (580). Tables 2 and 3 give odds ratios with 95 percent confidence intervals. Two supplementary items (Supplementary Figures S1 and S2) are listed in the cached record but were not in the cached source, so they were not audited. The audit used the JATS tables and the Methods text only.

## Audited Claims & Verbatim Quotes

Three claims were checked. Each quote below was extracted with `desk.py quote` from the JATS source and is reproduced verbatim, with table rows flattened as in the source.

1. Table 1, food security status, overall column: the four printed counts sum to the printed total and reproduce the printed whole-number percentages. Verbatim: "Food security status High 531 (36) 71 (15) <0.001" and "Very low 400 (27) 231 (47) 249 (43) 277 (48)".
2. Table 1, age, overall column: the three printed counts sum to the printed total and reproduce the printed percentages. Verbatim: "Age 18-39 635 (43) 267 (55) <0.001" and "≥60 414 (28) 81 (17) 96 (17) 90 (16)".
3. Table 1, food security by depression: the printed positive counts, with the negative counts derived from the printed row totals, give a chi-squared test whose p value is consistent with the printed "<0.001". Methods verbatim: "using cross tabulations and chi-squared tests" and "All tests were two sided and significance was considered at p <0.05."

Table 2 and Table 3 odds ratios were not recomputed because no standard errors or test statistics are printed.

## Deterministic Forensic Verification

Rows run: the count-sum reconciliation was run on every categorical variable in Table 1 (food security status, age, sex, race/ethnicity, marital status, children under 18 in the home, income, education, employment status and student status) and on each of the four columns (overall, depression, anxiety, high perceived stress). That is 40 count-sum rows. Every printed percentage in Table 1 was also recomputed against its column denominator. Of the 40 count-sum rows, 36 reconcile exactly and 4 do not. The four mismatched rows are listed below and are not counted.

Sealed checks (three substantive checks, all REPRODUCED_CLEAN):

- `chk-t1-food-security-overall-denominator` (`supplement_conservation`, mode `denominator_conservation`). Printed counts 531, 289, 256 and 400 sum to 1,476, the printed total, with 0 declared missing or excluded. Derived percentages 35.98, 19.58, 17.34 and 27.10 round to the printed 36, 20, 17 and 27.
- `chk-t1-age-overall-denominator` (`supplement_conservation`, mode `denominator_conservation`). Printed counts 635, 427 and 414 sum to 1,476. Derived percentages 43.02, 28.93 and 28.05 round to the printed 43, 29 and 28.
- `chk-t1-food-security-by-depression-chi2` (`contingency`). Printed positive counts 71, 82, 103 and 231 in the depression column, with negative counts 460, 207, 153 and 169 derived by subtracting those positives from the printed food security row totals (531, 289, 256 and 400). The Pearson chi-squared statistic is 212.23 on 3 degrees of freedom, and the derived p value is about 9.6e-46, consistent with the printed p below 0.001. Derived column percentages 14.58, 16.84, 21.15 and 47.43 (denominator 487) round to the printed 15, 17, 21 and 47. The negative cells are not printed in the paper.

Discrepancies found by the sibling runs (recorded here, not counted as checks):

- Sex, anxiety column. Printed Male 250 (43) and Female 239 (57) against a column total of 579. The two cells sum to 489, 90 short of the total. The printed 57 percent corresponds to a count between 328 and 332 at half-unit rounding, and 579 minus 250 gives 329, which falls in that range. The printed 239 equals 41.28 percent of 579 and matches neither the printed percentage nor the column total. This is a single-cell typo pattern that the other cells contradict, so it is not counted.
- Marital status, overall column. Printed counts 564, 447, 311 and 149 sum to 1,471, 5 short of the printed total of 1,476. The printed percentages 38, 30, 21 and 10 reproduce against 1,476 (derived 38.21, 30.28, 21.07 and 10.09) and also against 1,471 (38.34, 30.39, 21.14 and 10.13), so the percentages do not identify the denominator. The Methods exclusions (7, 3, 9 and 2) do not mention marital status, and Table 1 prints no missing row. The gap disappears only under an exclusion the paper does not disclose, so it is recorded and not counted. It may merit editorial review.
- Marital status, depression column. Printed counts 193, 142, 87 and 63 sum to 485, 2 short of 487. Every printed percentage reproduces against 487. No single cell is identified: adding 2 to 193, 87 or 63 keeps the printed percentage, while adding 2 to 142 moves it from 29 to 30. Not counted.
- Marital status, anxiety column. Printed counts 211, 178, 108 and 80 sum to 577, 2 short of 579. The printed "Single, never married" count 211 (37) is 36.44 percent of 579, while printed 37 requires a count between 212 and 217. The column total minus the other three printed cells gives 213, and 213 is 36.79 percent of 579, which rounds to the printed 37. Both the printed percentage and the column total point to 213, so this is a single-count typo pattern and is not counted.

Rows that reconcile but sit near a rounding boundary: the Education "Some college" overall count 524 (36) derives to 35.501 percent, 0.001 point above the 35.5 boundary; the Marginal anxiety count 113 (20) derives to 19.516 percent; the High perceived stress count 32 (6) for Other derives to 5.517 percent; the depression count 149 (31) derives to 30.595 percent. All four reproduce at the printed precision. The NH Black anxiety count 50 (8.6) reproduces at one decimal (8.64 percent).

Tables 2 and 3 were not verified. Their odds ratios lie within their printed intervals, but containment alone is not substantive and no standard errors or test statistics are printed. Table 3 also contains formatting irregularities: one multivariable interval is printed as "1.17, 2.26" with a comma, and the multivariable row for the Economy column lacks the "Ref." entries present in other columns. These are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every value in this section was computed from the printed table values. No value was read from a figure image, because the paper's Table 1 is text.

For a printed whole-number percentage p with denominator D, a count n reproduces the printed value when p minus 0.5 is at most 100n divided by D and that quantity is below p plus 0.5. For the sex-anxiety cell the printed 57 percent of 579 admits counts 328 to 332, and the counterfactual value 329, which equals 579 minus 250, is one of them. The printed 239 is outside that range. For the marital-anxiety cell the printed 37 percent of 579 admits counts 212 to 217, and the counterfactual 213 is the only value consistent with both the printed percentage and the column total, given the other printed cells. The printed 211 is 2 below that value.

The kernel flags a percentage row only when derived and printed values differ by more than 2 times the half-unit, which is 1.0 percentage point for whole-number percentages. On that rule the marital-anxiety cell (36.44 against 37, a difference of 0.56 point) would not flag on percentage alone, and only its count-sum mismatch identifies it. The sex-anxiety cell (41.28 against 57, a difference of 15.72 points) would flag on percentage alone.

For the food security by depression chi-squared check, the sensitivity analysis varied the very-low-food-security depression count across the range that reproduces the printed 47 percent of 487, which is 227 to 231. The Pearson statistic ranged from 204.26 (at 227) to 212.23 (at 231, the printed value), and the derived p value ranged from 5.1e-44 to 9.6e-46. Every value in that range is far below the printed threshold of 0.001, so the printed decision holds across the whole range.

The marital-status denominators cannot be distinguished by the printed percentages, since 1,471 and 1,476 yield the same whole-number percentages. That ambiguity is why the marital rows are recorded and not counted.

## Falsification Checks & Alternative Explanations

- Test variant. The Methods state chi-squared tests and two-sided testing. The food security by depression table is 4 by 2, so the 2 by 2 continuity correction does not apply, and the Pearson statistic was used. A likelihood-ratio variant was not computed. Its value would need to fall above 0.001 to change the printed decision, and the Pearson statistic of 212.23 leaves a wide margin.
- Denominator. The food security and age rows each sum exactly to the overall total of 1,476, so no alternative denominator was needed for those two checks. The depression check uses the printed column total of 487.
- Derived negative counts. The paper does not print the negative counts for the depression chi-squared table. They were derived by subtraction from the printed row totals, so the check relies on the printed row totals and printed positive counts only.
- Undisclosed exclusions. The disclosed exclusions total 21 and produce the 1,476 analytic sample. None concerns marital status, so the marital-status gap has no disclosed explanation. The sex-anxiety gap cannot be attributed to any exclusion, because the printed other cell and the column total fix the value at 329.
- Whole-row duplication. No two rows of Table 1 are duplicated, so no cloned-tuple explanation applies.
- Prior scrutiny. The precheck did not find a retraction, an Expression of Concern or a PubPeer listing for the target DOI. The citation-integrity lookup returned HTTP 429 (rate limited), so the reference list was not checked against retraction records.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN is scoped to the three sealed checks: two count-sum reconciliations for food security and age, and one chi-squared decision check for food security by depression. It does not assert that the study design, measurement, or analysis is correct. The paper describes its sample as a non-probability online panel, and this audit did not evaluate sampling.

The discrepancies recorded above are real printed-value mismatches in Table 1. They were not counted under the rules for single-cell typos and mismatches that depend on an undisclosed exclusion, so readers may wish to weigh them directly. The sex-anxiety and marital-anxiety cells are the two single-count patterns; the marital overall and depression gaps are unexplained by the disclosed exclusions.

Not recomputed: Tables 2 and 3 (no standard errors or test statistics printed), the logistic and logit models, the anxiety and high perceived stress chi-squared tests in Table 1, the supplementary Figures S1 and S2 (not present in the cached source), and the reference list (the citation lookup returned HTTP 429). The audit read the JATS text only and did not read the published PDF.

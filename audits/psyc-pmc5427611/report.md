# Audit Report: Validity of the posttraumatic stress disorders (PTSD) checklist in pregnant women

- Work ID: `psyc-pmc5427611`
- Track: `psyc`
- PMCID: `PMC5427611`

## Target Work & Canonical Source Anchors

The target is a validation study of the civilian version of the PTSD Checklist (PCL-C) in pregnant women, with a two-stage design: a structured in-person interview with the PCL-C for all eligible participants, and a diagnostic interview with a clinician-administered PTSD measure for a random subset. The canonical source is the PMC JATS XML full text of PMC5427611, retrieved from the NCBI E-utilities efetch endpoint and pinned by the SHA-256 digest `52bf479a136e68d1eb23288a4fd522b15514baeb8788493b7f8761ce3f09b80c` recorded in the source snapshot.

The precheck found five tables and one figure. The five tables are Table 1 (sociodemographic and reproductive characteristics by diagnostic subgroup), Table 2 (item-total correlations and alpha if item deleted), Table 3 (sensitivity, specificity, predictive values and likelihood ratios across cut-off scores), Table 4 (exploratory factor loadings), and Table 5 (confirmatory factor analysis fit indices). The precheck found no retracted references and no registration numbers.

The sample accounting in the Methods text can be reconciled from printed numbers. Of 3775 eligible participants, 3372 (89.3%) completed the structured interview. After 83 exclusions for missing PCL-C information, 3289 remained. A random subset of 641 (19.5% of 3289) was invited to the diagnostic interview, and 8 of those 641 were excluded for missing PCL-C information, leaving 633.

## Audited Claims & Verbatim Quotes

Each quote below was extracted with the desk quote tool and matched against the JATS source.

- Table 1 header and denominators: "PCL-C screening only" under the column headed "( N = 2656)", with the total column headed "( N = 3289)" and the diagnostic column headed "( N = 633)".
- Table 1, abuse by an intimate partner: "Any lifetime sexual or physical abuse by intimate partner" with the No row 2096 / 63.7 and 442 / 69.8 and 1654 / 62.3, and the P value "<0.001".
- Table 1 footnote, test choice: "For categorical variables, p value was calculated using either Chi-square test or Fisher's exact test".
- Table 3, cut-off 20: "1.24 (1.19, 1.30)" for the positive likelihood ratio, and the abbreviation "+LR positive likelihood ratio".
- Methods sample description: "Due to cost and time constraints, a subset of participants ( N = 641, 19.5%) was randomly selected to complete a diagnostic interview".

The audit makes no claim about whether the PCL-C is a valid instrument. It checks only whether the printed counts, percentages, and interval values are arithmetically consistent with one another.

## Deterministic Forensic Verification

Denominator conservation was checked by summing the two diagnostic subgroup columns (633 and 2656) and comparing the sum with the printed total of 3289. The sum is 3289, so the subgroups conserve the total with no unexplained remainder. The sample-accounting chain from the Methods text was also checked: 3372 minus 83 gives 3289, and 641 minus 8 gives 633. Both are printed values combined by subtraction; they are derived here, and both hold.

For the abuse-by-partner row, the 2 by 2 table is 442 and 1654 (No row, diagnostic and screening columns) and 188 and 993 (Yes row). The derived Pearson chi-square p value is 0.000312, the Fisher exact p value is 0.000312, and the Yates-corrected value is 0.000372. All three are below 0.001, so the printed P < 0.001 reproduces under every test named in the footnote. The printed column percentages also reproduce against the subgroup denominators: 442 divided by 633 is 69.826 percent (printed 69.8), 1654 divided by 2656 is 62.274 percent (printed 62.3), 188 divided by 633 is 29.700 percent (printed 29.7), and 993 divided by 2656 is 37.387 percent (printed 37.4).

For the positive likelihood ratio at cut-off 20, the printed interval is 1.19 to 1.30 around the printed estimate of 1.24. On the log scale the midpoint of the interval is the geometric mean, the square root of 1.19 times 1.30, which is 1.2438. This rounds to the printed 1.24 at two decimals. The printed sensitivity and specificity at this cut-off (0.95 and 0.23) also give a ratio of 1.234 as a point value, and the printed-precision range of that ratio, from 1.219 to 1.248, contains the printed 1.24. The verdict for this check uses the interval midpoint, not the sensitivity-based ratio.

Substantive checks recorded in the proof: chk-1 (denominator conservation), chk-2 (contingency test for the abuse-by-partner row), and chk-3 (log-scale midpoint of the cut-off 20 positive likelihood ratio interval). Each reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the three checks against their source anchors. The sensitivity analysis asks which printed value would have to change for a check to fail. For the subgroup denominators, a diagnostic column of 633 or a screening column of 2656 would need to differ by at least one for the sum to stop matching 3289. For the abuse-by-partner p value, the printed P < 0.001 would fail only if the recomputed value were 0.001 or larger; the derived values are 0.000312 to 0.000372 across the three tests, so the printed bound is not close to failing. For the positive likelihood ratio, the printed bounds carry rounding of plus or minus 0.005. Taking the lower bound from 1.185 to 1.195 and the upper bound from 1.295 to 1.305, the geometric midpoint spans 1.2388 to 1.2488. That span includes the point value 1.2438 and overlaps the rounding interval [1.235, 1.245) for the printed 1.24, so the printed estimate is consistent with the interval. The midpoint at the extreme bounds lies above 1.245, so the check does not hold at every corner of the rounding box, and the verdict rests on the point value and the overlap. No counterfactual value is asserted as a finding.

## Falsification Checks & Alternative Explanations

The denominator check assumes the two diagnostic subgroups are mutually exclusive and exhaustive within the 3289 analysis sample. The Methods text describes the diagnostic subset as randomly selected after the 3289-participant analysis sample was defined, and the table headings describe the columns as the diagnostic interview group and the screening-only group. The check would not detect a case where a participant appeared in both subgroups and another was omitted from both, because that pattern would still sum to the printed total. The text does not state such a case.

The chi-square check assumes the printed counts are the complete 2 by 2 table for that row. The row counts exclude the missing responses, which the table footnote discloses. Under a different treatment of missing responses the p value would change, so the check rests on the printed counts alone.

Several other printed P values were not counted. For the childhood abuse row (P = 0.38), the Fisher exact value is 0.377, which rounds to the printed value, but the Pearson chi-square value is 0.364 and the Yates-corrected value is 0.391, which do not. The footnote names both chi-square and Fisher tests without assigning one to each row, so the match under Fisher alone is not treated as a finding. For the difficulty-paying row (P = 0.11), only the Yates-corrected value (0.107) matches; the Pearson value (0.098) and the Fisher value (0.101) do not. The same rule applies. The Nulliparous row (P = 0.04) prints only the count of nulliparous participants in each column, so the complementary counts needed for a 2 by 2 test are not printed and the row was not checked.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the three checks listed above and no others. Table 2 alpha values depend on item covariances, and Table 4 loadings depend on the full correlation matrix; neither is printed, so neither was recomputed. The Table 5 CFI values depend on a null-model chi-square that is not printed, and the sample size for the confirmatory analysis is not printed in the passages used here, so the RMSEA values were not tied to a sample size. The sensitivity and specificity intervals in Table 3 depend on the numbers of cases and non-cases, which the table does not print, so those intervals were not recomputed.

The age row of Table 1 sums to 3288 across its four categories against a total of 3289, and the screening column sums to 2655 against 2656. The footnote discloses missing data for percentages, so this is treated as the disclosed missing-data pattern and is not counted.

The check results are limited to printed precision. The audit does not assert that the unrounded inputs match the printed values, and it does not characterize the paper's conclusions about the instrument.

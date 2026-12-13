# Audit Report: Tough talks COVID-19 (TT-C) digital health intervention: multistate randomized controlled trial.

- Work ID: `clin-pmc12217844`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-025-05386-2`
- PMCID: `PMC12217844`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

This audit covers a two-arm randomized controlled trial of the Tough Talks for COVID-19 vaccine (TT-C) mobile application, published in Scientific Reports and registered as NCT05490329. The canonical anchors are the PMC JATS full text (`pmc_pmc12217844`) and the ClinicalTrials.gov record (`ctgov_nct05490329`), both recorded in the bundle's source snapshot with their SHA-256 hashes. Every check in this bundle draws on the PMC JATS text. The ClinicalTrials.gov record was not used for any recomputation.

The printed design facts are as follows. The trial randomized 360 participants (printed), 180 per arm, 1:1 with permuted blocks stratified by state. Enrollment ran from March to December 2023 (printed). The 3-month analysis set contained 326 participants (printed): 154 intervention and 172 control. The primary outcome is COVID-19 vaccine uptake during 3-month follow-up, analyzed with logistic regression adjusted for state.

Three labels are used throughout. Printed values appear verbatim in the JATS tables or text. Derived values were computed in this audit from printed values using Python with scipy. No value was read off a figure image. Figure 1, the CONSORT flowchart, was not used.

## Audited Claims & Verbatim Quotes

Four claim groups were selected because they can be recomputed from printed counts, means, and interval endpoints.

1. Vaccine uptake counts. Table 2 prints the row "Yes, n (%) 13 (8.4) 8 (4.7)" under column totals N = 154 (intervention) and N = 172 (control). The abstract prints 6.4% overall uptake.
2. Uptake odds ratio. Table 3 prints "Vaccine uptake (yes vs. no) 1.88 (0.76, 4.69)" in the unweighted column. The Methods state the model: "we used a logistic regression model, controlling for state."
3. Vaccine knowledge means. Table 2 prints "mean (SD) 3.03 (1.17) 2.54 (1.41)" for the intervention and control arms, in the row with n = 143 and n = 168. The Methods define the score as "a total score ranging from 0 to 4" built from four True/False/Don't Know items.
4. Design context. The Methods state: "We conducted a 2-arm hybrid type 1 effectiveness implementation randomized controlled trial."

Quoted strings come from `desk.py quote` output, with JATS whitespace normalized by the tool.

## Deterministic Forensic Verification

Four checks were run with the kernel functions in `tools/forensics/stat_consistency.py` (`contingency`, `grim`) and `tools/forensics/table_ratio_and_subgroup.py` (`log_ratio_ci_midpoint`). None returned an anomaly.

Check 1, `contingency`, on the 2x2 uptake table [[13, 8], [141, 164]] with printed column totals 154 and 172 and printed percentages 8.4 and 4.7. The column totals match. Derived percentages are 8.44 (13 of 154) and 4.65 (8 of 172), which round to the printed values. The 4.7 sits close to its rounding boundary; the derived 4.651 clears the lower boundary of 4.65 by 0.001. Derived pooled uptake is 21 of 326, or 6.44%, matching the printed 6.4%.

Check 2, `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, on the printed ratio 1.88 with printed interval (0.76, 4.69). The log-scale midpoint of the printed endpoints is 1.888 (derived). Allowing plus or minus 0.005 on each endpoint, the midpoint ranges from 1.881 to 1.895 (derived). The printed 1.88 needs a value in [1.875, 1.885), and the two windows overlap on [1.881, 1.885). The printed estimate is therefore consistent with its interval. The crude Table 2 odds ratio is 1.890 with Wald interval 0.762 to 4.691 (derived). The printed 1.88 is the state-adjusted estimate and cannot be recomputed from printed data.

Check 3, `grim`, on the intervention knowledge mean 3.03 with n = 143, items_per_score 1, scale 0 to 4. The total score is an integer sum. The total 433 over 143 gives 3.028 (derived), which rounds to 3.03.

Check 4, `grim`, on the control knowledge mean 2.54 with n = 168, same scale. The total 427 over 168 gives 2.542 (derived), which rounds to 2.54.

Derived values not counted as checks: the crude Welch 95% interval for the hesitancy difference from the Table 2 means is -0.347 to -0.033 with p = 0.018 (derived), close to the printed adjusted -0.34 to -0.03 with p = 0.019. The crude knowledge difference is 0.49 (derived), against the printed adjusted 0.50.

Verdict: REPRODUCED_CLEAN with four verified checks, against a minimum of two.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the arithmetic path from printed counts to derived percentages, and from printed endpoints to the implied midpoint.

For check 1, a control count one unit away from 8 would not reproduce the printed 4.7. A count of 7 gives 4.07 and a count of 9 gives 5.23 (both derived). The printed value is reproduced only by 8.

For check 2, a printed point estimate of 1.89 would have matched the derived midpoint of 1.888 directly, without relying on the rounding windows. The printed 1.88 is consistent only through the overlap window of [1.881, 1.885). The gap between the crude derived odds ratio 1.890 and the printed 1.88 is 0.010 (derived). That gap is consistent with state adjustment, but the adjusted model is not reproducible from the printed tables.

For checks 3 and 4, the printed mean 3.03 is reached by integer totals 433 (3.028) and 434 (3.035), both of which round to 3.03 (derived). The printed mean 2.54 is reached by 427 (2.542). These checks show only that the printed means are arithmetically possible for integer totals. They do not show that the totals are the ones the trial recorded.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites the Methods sentence in `methods_quote`. The following alternative explanations were considered for the values that did not reproduce.

1. State adjustment. The 1.88 odds ratio is adjusted for state, while the crude value is 1.890 (derived). The difference is expected, so the mismatch is not counted.
2. Knowledge p-value (not counted, flagged for review). The knowledge difference is printed as 0.50 with 95% CI 0.21 to 0.79. The Results text prints p = 0.008 and the abstract prints p = 0.01. The printed interval is symmetric about 0.50 and implies a standard error of 0.148 (derived) and a two-sided normal p of 0.00064 to 0.00082 (derived from endpoint rounding). The printed p is about ten times larger than the interval implies. The Methods describe a Poisson model for knowledge, and a model-based standard error or a different test could produce a different p. The model output is not printed, so the discrepancy cannot be settled from the paper. The significance decision at alpha 0.05 is the same under either value.
3. Retention percentages (not counted). The text prints 85.5% and 95.5% retention by arm and 90.5% overall. Derived values are 154/180 = 85.6%, 172/180 = 95.6%, and 326/360 = 90.6%. The printed values look truncated rather than rounded.
4. Completion percentage (not counted, flagged). The Results print "92 intervention participants (54%)" completing at least 75% of the DHI. Derived 92/180 is 51.1%, 92/178 is 51.7% (178 downloaded the app), and 92/170 is 54.1%. The denominator for 54% is not stated. The waitlist figure of 48 (37%) matches 48/129 = 37.2% (derived).
5. Education category (not counted). The text prints "some college level education (n = 131, 36.4%)", but Table 1 has no such category. Table 1 prints "More than high school" as 253 (70.9%). The arithmetic 131/360 = 36.4% is correct, but the category does not appear in the table.
6. Knowledge range (not counted). The Methods give a range of 0 to 4, while the Table 2 row header reads "range 1-4". The GRIM checks use the Methods range.
7. Table 1 gender identity (not counted). Derived column sums are 188 (control) and 186 (intervention) against 180 per arm. The rows may allow multiple selections, but the table does not say so.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN covers the four checks listed above and no others. The audit did not recompute the state-adjusted models, the Table 4 app-use estimates, the attrition-weighted sensitivity analyses, the waitlist analysis, or the appendix tables. The three supplementary files listed in precheck were not read. No individual-level data were available, so adjusted estimates cannot be reproduced from the printed summaries. Figure 1 was not read, and no value was taken from a figure image.

The discrepancies in the falsification section are reported but not counted toward the verdict. The knowledge p-value item is flagged for human review because the paper does not print the model standard error that would settle it. This audit concerns the printed arithmetic only. It does not assess trial conduct, the causal reading of the results, or the choice of outcome.

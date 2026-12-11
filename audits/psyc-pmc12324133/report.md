# Audit Report: Can packaging transparency influence consumer food waste behavior?

- Work ID: `psyc-pmc12324133`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0329151`
- Journal: PLOS ONE (publication year 2025 in the scaffold metadata)

## Target Work & Canonical Source Anchors

The target is a field experiment on deli meat packaging. Participants were assigned to three packaging conditions: the original transparent package, a package covered with white duct tape, and a package covered with clear duct tape. The outcome variables are food waste in grams, the average weekly quality-check frequency, the initial quality-check period, and the perceived quality-decline period. The canonical source is the PMC JATS XML for PMC12324133, recorded in `source_snapshot.json` with its SHA-256 digest. The XML contains three tables and four figures. The precheck reported two supplement files, which were not read.

Printed group sizes in Table 2 are 75 (original), 65 (white tape) and 63 (clear tape). Table 1 reports 203, 198 and 198 observations for its three models. Table 3 reports between 187 and 189 observations per model. Figures were not used for any value in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the printed regression coefficients and standard errors in Table 1 and Table 3, and the printed counts and percentages in Table 2. Table 1 is described in its note as regression results on food waste percentage for deli meat, and its title describes food waste in grams. The table note states: "Standard errors in parentheses." Table 1 also defines its significance marks as "***p<0.01, **p<0.05, *p<0.1."

For Table 2, the Gender row reads "Gender Female 61.33 (46) 61.54 (40) 65.08 (41)". The Composting row reads "Composting Exp. Yes/Maybe 18.67 (14) 21.54 (14) 25.40 (16)". For Table 3, the QC frequency row for opaque tape reads "Opaque duct tape 0.457 0.599 * 0.562 *". Each quote was taken with `desk.py quote` and its source locator appears in `proof.json`.

## Deterministic Forensic Verification

Four checks were run, all with claimed verdict REPRODUCED_CLEAN. Two are contingency margin checks on Table 2 (chk-1 for the female row, chk-2 for the composting row). Two are regression-consistency checks on single coefficients (chk-3 for Table 1 Model 1, clear tape; chk-4 for Table 3 QC Model 1, opaque tape).

Printed values used as inputs are the Table 2 counts (46, 40, 41 for female respondents; 14, 14, 16 for composting), the group sizes (75, 65, 63), and the Table 1 and Table 3 coefficients and standard errors. Derived values are the complementary counts (29, 25, 22 and 61, 51, 47, computed as group size minus the printed count), the t-statistics (coefficient divided by standard error), and two-tailed p-values from the t distribution. Degrees of freedom were set from the printed observation counts and the number of regressors in Model 1 (intercept plus two dummy variables). Model 2 and Model 3 degrees of freedom were not recomputed because the number of control variables is not printed.

For chk-1 and chk-2 the derived column totals equal the printed group sizes 75, 65 and 63, so the margins reproduce. For chk-3 the printed coefficient -7.385 and standard error 17.793 give t = -0.415 and two-tailed p = 0.679 at 200 degrees of freedom. For chk-4 the printed coefficient 0.457 and standard error 0.327 give t = 1.398 and two-tailed p = 0.164 at 185 degrees of freedom. Neither printed cell carries a significance mark, which is consistent with these values.

Across Table 2 I recomputed 27 printed percentages from their printed counts and group sizes, covering the gender, age, composting, consumption-frequency and purchase-frequency rows. Twenty-six reproduce at two decimal places. The exception is the original-package "Once a week" cell, printed as 13.13. Ten of 75 gives 13.33. This cell is reported in the discrepancy list below and was not counted as a defect.

Two contingency p-values were also derived for context, not printed in the paper: the chi-square test of female share across the three groups gives p = 0.883 (2 degrees of freedom), and the same test for composting gives p = 0.633. The paper does not report these tests.

Discrepancies seen but not counted. First, the Table 1 Model 1 opaque-tape coefficient -24.702 carries a single significance mark. With the printed standard error 17.509, t = -1.411 and the two-tailed p is 0.160 at 200 degrees of freedom. The one-tailed p is 0.080. The methods define a two-tailed t-test only for the power calculation, not for the regressions, so the mark can be reproduced only under a one-tailed reading. Second, the Table 1 title says food waste is in grams while its note says food waste percentage. Third, the opaque-tape QC association is described in the results as statistically significant, while the printed mark is p below 0.1 in Models 2 and 3 only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed coefficient and standard error to the t-statistic, then to the two-tailed p-value, and then to the printed mark. The only discrepancy that changes a decision is the Table 1 Model 1 mark. Two counterfactual values would reproduce the mark under the two-tailed reading at 200 degrees of freedom. The critical t for a two-tailed p below 0.10 is 1.6525. Holding the printed coefficient at -24.702, the standard error would need to be at most 14.948, against the printed 17.509. Holding the printed standard error at 17.509, the coefficient magnitude would need to be at least 28.934, against the printed 24.702. Neither value is printed.

Rounding sensitivity was bounded directly. The coefficient and standard error are each printed to three decimals, so each can be off by 0.0005. Over the full combination of those bounds, t lies between -1.41089 and -1.41075, and the two-tailed p lies between 0.1598 and 0.1599. Rounding therefore cannot account for the gap between p = 0.160 and the threshold of 0.10.

The one-tailed reading gives p = 0.080, which falls below 0.10. This is the only reading in this review that reproduces the printed mark. The degrees-of-freedom assumption does not change the result: across 180 to 200 degrees of freedom the two-tailed p stays at 0.16 and the one-tailed p stays at 0.08.

## Falsification Checks & Alternative Explanations

Each check carries a methods-quote field. For chk-3 and chk-4 the quoted text is the Table 1 note sentence "Standard errors in parentheses." For chk-1 and chk-2 it is the Table 2 note "All values are percentages (numbers) except for the frequency of quality check and percentage of discarded food." These quotes support the reading of the printed cells, but they do not state the tailedness of the regression tests.

Alternative explanations for the Table 1 mark were examined. A one-tailed test explains it fully. A different standard-error estimator would change the printed standard error, but the table reports a single standard error and the methods do not name an estimator, so this reading cannot be tested from the printed values. A different degrees-of-freedom count does not change the result, as shown above. A different sample for Model 1 would change the observation count, but the printed count of 203 is used and the derived margins for Table 2 match the printed group sizes. No alternative explanation was found for the Table 2 cell at 13.13 beyond a transcription difference, and it is reported without a verdict.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the four checks listed above. These are recomputations from printed tables. The raw participant data are not in the article, so the regressions cannot be rerun and the reported coefficients are taken as printed. The two supplement files were not read, and no value from a figure image was used. Models 2 and 3 of Tables 1 and 3 were not recomputed because their control-variable counts are not printed.

The Table 1 Model 1 mark is an open question for human review. It is not counted as a defect because the regression test tailedness is not stated, and under a one-tailed reading the mark is reproduced. The Table 2 cell and the title-note mismatch are also left unresolved. No conclusion about the study's design, its conduct, or its substantive findings is drawn from this audit.

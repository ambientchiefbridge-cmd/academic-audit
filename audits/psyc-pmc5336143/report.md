# Audit Report: Early brain development in infants at high risk for autism spectrum disorder.

- Work ID: `psyc-pmc5336143`
- Track: `psych-behavior`
- DOI: `10.1038/nature21369`
- PMCID: `PMC5336143`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc5336143` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5336143&retmode=xml` (SHA-256: `660f8c1b2a7b78308448c0673d5749c24b4392c989e52c476ba652547113fc7b`)

The study is a prospective infant MRI report with 318 high-familial-risk infants (70 later classified with autism, 248 without) and 117 low-risk infants, of whom 106 high-risk and 42 low-risk infants had all three scans for the growth analysis. The source is the JATS XML of the author manuscript. Figure images were not read, and the supplementary information was not retrieved, so every value below comes from the printed tables and text. Extended Data Tables 1, 2, 3, 4, 6 and 7 were examined in full.

## Audited Claims & Verbatim Quotes

The principal claims are the growth-rate group differences (Extended Data Table 2), the classifier performance (Extended Data Table 4), and the demographic comparability of the groups (Extended Data Table 1). Each sealed check quotes its printed table or sentence verbatim from the cached source. The sealed discrepancies are:

- Extended Data Table 1, family income, Not Answered row, HR-ASD column: the printed value is `1 (2)`. The column total is 70, so the printed percentage is 1/70 = 1.43%, which rounds to 1%, not 2%.
- Extended Data Table 3, surface area at 24 months: the HR-neg standard deviation is printed as `70757 (4642)` in the HR-ASD comparison row and `70757 (70757)` in the LR-neg comparison row.
- Methods, scan-success paragraph: `X 2 (2, N=1,305) = 16.9, p =0.02`. The printed statistic with 2 degrees of freedom gives p = 0.0002.

Text claims that were checked by hand and not sealed are listed under the verification section.

## Deterministic Forensic Verification

Twelve kernel checks were run and sealed: ten `contingency` checks covering Extended Data Tables 1, 4 and 6, one `nhst` check and one `claim_consistency` check. Nine pass and three are sealed as discrepancies. Across the ten contingency checks, 77 printed percentages were recomputed from their counts and denominators at the printed precision. 76 reproduce; one does not (the family-income cell above). All counts in every table were added up, including the demographic rows. The row sums and column sums match the printed group totals in Extended Data Table 1 (117, 248 and 70), Extended Data Table 6 (15 and 53) and Extended Data Table 4 (179).

Printed values, derived values and figure values are kept separate. Printed values are the counts, percentages, totals and statistics quoted in the checks. Derived values are the percentages, chi-square p values and F-test p values recomputed from them. No value was read off a figure image.

Chi-square tests. The sex test (printed chi-square 15.7 with 2 df) reproduces from the Table 1 counts (derived 15.72). The mother's-education statistic (printed 36.4) reproduces from the counts with the Not Answered row included (derived 36.37), but the printed degrees of freedom (2) do not match a table of that shape, which has 6 df with that row included or 4 without. The p value (p < .01) is unaffected, so no kernel check fails on it. The scan-success statistic (chi-square 16.9, 2 df) gives p = 0.0002; the printed p = 0.02 corresponds to chi-square 7.82 at 2 df. The significance call (p < 0.05) is the same either way.

F tests. Extended Data Table 2 prints 15 overall F tests with df2 = 289. Thirteen reproduce at printed precision. Two sit at the edge of their rounding. For SA in year 1 (F 3.13, printed p 0.04), p is 0.0452 at F 3.13, and it falls below 0.045 only for F between about 3.134 and 3.135, which is inside the printed F's rounding interval. For CT in year 1 (F 0.00, printed p 0.99), p is at least 0.995 for any F below 0.005, so 0.99 is reached only at the rounding boundary. Neither is sealed, because both are inside the rounding of the printed F.

Classification table. The 2x2 counts in Extended Data Table 4 (TP 30, FP 7, FN 4, TN 138) reproduce the printed positive predictive value (30/37 = 81%), negative predictive value (138/142 = 97%), sensitivity (30/34 = 88%) and specificity (138/145 = 95%). The overall accuracy of 94% (168/179) is derived and matches the abstract.

Text claims not sealed. The Results text gives the male share as 83% in HR-ASD versus 59% in the other groups. The pooled male share of the two comparison groups is 211/365 = 58%; 59% equals the low-risk group alone. The text also describes the groups as 85% white, but the printed group percentages are 87%, 86% and 87%, and the pooled share is 376/435 = 86.4%. Neither statement matches a printed quantity, and no matched-claim mode applies.

Extended Data Table 3. The printed t and d values cannot be reproduced from the printed raw means, standard deviations and sample sizes: none of the 18 rows reproduces either value at two decimals. For the HR-ASD versus HR-neg comparison of TBV at 6 months the printed t is 0.54 and d is 0.15; from the printed means, SDs and n (15 and 91), the derived Student t is 1.62 and d is 0.45. The same pattern holds for every row: for example, SA at 24 months, HR-ASD versus HR-neg, prints t 2.49 and d 0.70 against derived t 1.89 and d 0.53. The printed t and d agree with each other for n = 15, 91 and 42, so the source of the difference is not stated. No kernel mode converts printed means and SDs into a t or d, so these rows are reported as unsealed.

Repeated standard deviation (chk-12). Extended Data Table 3 prints the HR-neg surface-area SD at 24 months twice. It is 4642 in the HR-ASD comparison row and 70757 in the LR-neg comparison row. The second value repeats the mean, which points to a typographical error. A related item is unsealed: Extended Data Table 2 prints the HR-neg standard error for TBV at 24 months as 84442, while the same column gives 6297 and 7843 at the earlier ages.

Subgroup count. Extended Data Table 6 prints 15 HR-ASD subjects with all three visits and 53 with partial visits, which totals 68. The Methods state that the HR-ASD sample was reduced from 70 to 15, which implies 55 with partial visits. The two missing subjects are not accounted for in the text.

Counts stated in this report: 12 checks run, 12 sealed (9 pass, 3 discrepancy); 77 printed percentages recomputed (76 reproduce, 1 fails); 15 F tests recomputed (13 reproduce, 2 at the rounding edge); 18 Extended Data Table 3 rows recomputed (none of the 18 reproduces either printed t or printed d at two decimals).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the family-income cell, the printed 2% is reproduced by a count of 1 out of a denominator between 40 and 66, and no integer count out of 70 rounds to 2%. The printed 2% is reproduced exactly by 1/53 = 1.89%, which is the partial-visit HR-ASD subgroup printed in Extended Data Table 6, where the same not-answered cell reads 1 (2). Whether the Table 1 percentage was computed on that subgroup is not stated in the paper, so the cell remains a discrepancy as printed.

For the scan-success test, the printed p = 0.02 would correspond to a chi-square statistic of 7.82 at 2 df. With the printed statistic of 16.9, the p value is 0.0002. Under the alternative of 1 df, p would be about 0.00004, which is also far below 0.02. No benign degrees-of-freedom or correction alternative that the paper states would move the printed p to 0.02.

None of the three discrepancies changes a decision at alpha = 0.05, and none concerns the growth-rate or classification results that form the headline.

## Falsification Checks & Alternative Explanations

For each discrepancy, the paper's Methods and table notes were checked for an explanation. For the family-income cell, the table gives no footnote on the denominator; the Not Answered row is counted within the HR-ASD total of 70. The alternative that the percentage was computed on the 53 partial-visit subjects is plausible but unstated. For the scan-success test, the Methods describe a chi-square comparison without adjustment, so the model-adjustment field is recorded as checked and no adjustment is stated.

The Table 3 mismatch was tested against the alternative that the printed t and d use a different standard deviation or a covariate-adjusted model. The printed t and d are internally consistent with each other for the stated sample sizes, but neither reproduces from the printed raw means and SDs. This points to a method not described in the paper, so it is reported as unsealed.

The chi-square p-value check does not depend on the Hochberg adjustment mentioned in the Methods, because the adjustment is stated for pairwise and correlation analyses only.

The correlation p values in the Results (for example r(194) = 0.17, p = 0.01) use the stated adaptive Hochberg adjustment. A p value adjusted by that procedure is not an unadjusted test, so these values were not checked with the nhst kernel and are not sealed.

## Limitations & Scope of Verdict

The verdict covers only the sealed table cells and the scan-success statistic. The mixed-model growth-rate estimates, the deep-learning classifier and its cross-validation folds, the surface-area regional analyses in Figure 2, and the supplementary information were not retrieved and were not recomputed. The raw NDAR data are not downloaded, so no check against individual-level records was possible.

The discrepancies reported here are small in size: one percentage cell differs by 0.6 points, one p value differs by a factor of about 100 without changing its significance call, and one standard deviation repeats the mean beside it. The t and d mismatch in Extended Data Table 3 is larger in magnitude and is reported as unsealed because it needs a derived t or d.

Figures were not read, and any statement about values shown only in a figure is outside this audit.

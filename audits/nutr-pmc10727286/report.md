# Social Networks and Cardiovascular Disease Events in the Jackson Heart Study

## Target Work & Canonical Source Anchors

This audit covers "Social Networks and Cardiovascular Disease Events in the Jackson Heart Study," published in the Journal of the American Heart Association in 2023 (DOI 10.1161/jaha.123.030149; PubMed Central PMC10727286). The source used was the full-text JATS XML. The analytic sample was 4,686 participants of the Jackson Heart Study. Social network categories were set at exam 1, and outcomes were followed for coronary heart disease (CHD), stroke, and heart failure. Three printed tables were in scope. Table 1 gives baseline characteristics by high and low social network score, Table 2 gives cumulative incidence by sex, and Table 3 gives hazard ratios with 95% confidence intervals by sex and adjustment model. The abstract and Results text restate several Table 3 values, and those restatements were the claims under test. The figure and supplementary material were not tested.

## Audited Claims & Verbatim Quotes

Two kinds of claim were tested. The first kind is each printed count and percentage pair in Table 1 that can be checked against its companion count. Those rows cover sex, education, smoking, physical activity, alcohol use, hypertension, diabetes, obesity, and the control rows for hypertension and diabetes. Each printed percentage was tested as the count for one score group divided by the sum of the two score-group counts for that row, rounded to two decimals.

The second kind is the CHD hazard ratio sentence in the Results. It states that a high versus low score was associated with a lower hazard "after full adjustment (HR, 0.65 [95% CI, 0.48-0.87] and HR, 0.71 [95% CI, 0.51-0.98], respectively)". The sentence assigns the first value to women and the second to men. Each value was compared with the matching Table 3 cell for Model 3.

The verbatim source locators are the Results sentence and the Table 3 window that contains the women and men Model 3 values. The Methods sentence beginning "Descriptive statistics, specifically differences in select characteristics by sex" serves as the methods quote for the Table 1 checks. The missing-data sentence "education (n=11)" is quoted from Results.

## Deterministic Forensic Verification

Twelve checks ran. Ten Table 1 checks used the contingency kernel, one per block, covering 16 printed rows and 32 printed percentages. Nine of those ten blocks reproduced exactly at the printed precision. The education block did not. Its high school diploma row prints 271 (19.54) and 1528 (80.46). The counts give 271 over 1,799, which is 15.06%, and 1,528 over 1,799, which is 84.94%. The printed percentages cannot be reproduced from the printed counts, and both percentages in that row fail.

Two claim checks ran in matched mode. The men's full-adjustment CHD hazard ratio, 0.71 with lower bound 0.51, matches its Table 3 Model 3 cell and reproduced cleanly. The women's value disagrees. The text prints 0.65 with lower bound 0.48, and Table 3 prints 0.69 with lower bound 0.54. The gaps are 0.04 for the point estimate and 0.06 for the lower bound. Both exceed the combined rounding tolerance of 0.01 for two-decimal values, so the mismatch verdict was returned. The upper bounds were compared by hand, outside the kernel: the text gives 0.87 and Table 3 gives 0.89 for women, and the men's upper bounds agree at 0.98.

The Table 3 log-scale interval midpoints were also checked by hand for every printed hazard ratio. Each geometric midpoint lies within 0.01 of its printed hazard ratio, so the intervals are internally consistent. No kernel check was sealed for those rows.

## Counterfactual Mechanism & Sensitivity Analysis

For the education row, the printed percentages are reproduced exactly by a low-score count of 371 with the same high-score count of 1,528, since 371 over 1,899 gives 19.54%. That observation is arithmetic only. It shows that the printed percentages are consistent with a single change to the low-score count, but this audit cannot determine which figure is correct from the paper.

The stated missing-data count for education is 11. The high-score column totals 3,895 across the three education levels, which is 11 below its stated N of 3,906, matching the stated count. The low-score column totals 678 with 271 and 778 with 371, against a stated N of 780. The 371 reading leaves a shortfall of 2 in that column, while the printed 271 leaves a shortfall of 102. The 371 reading is more consistent with the stated missing-data count, but that is an inference and not a proof.

For the women's CHD estimate, the sensitivity question is whether the conclusion changes. Both 0.65 and 0.69 are below 1, and both 95% intervals exclude 1. The direction and statistical significance of the association are therefore the same under either value. The difference changes the printed magnitude and the lower bound, which is a specific numerical discrepancy in a reported result.

## Falsification Checks & Alternative Explanations

The most direct alternative for the women's CHD mismatch is a column transposition. The text value 0.65 with lower bound 0.48 equals the men's Model 1 cell in Table 3. The men's Model 3 value in the same sentence, 0.71, matches its table cell, so a simple swap of sexes across the whole sentence does not explain the pattern. The Table 3 header order was read directly: women Model 1 to 3 appear before men Model 1 to 3. The mismatch is therefore not explained by a header misread.

Rounding cannot explain the mismatch, because the tolerance for two-decimal values is 0.01 and the observed gaps are 0.04 and 0.06. The paper does not name the model that produced 0.65, so an unreported analysis cannot be ruled out from the text alone. The Table 3 footnote defines Model 3 as Model 2 plus hypertension, obesity, diabetes, and depressive symptoms, and the text describes that same model as full adjustment.

For the education row, the principal alternative is a different analytic denominator for education. The printed percentages sum to 100 across the two score groups, which supports the two-column total as the denominator. A separate education denominator would have to be printed to test that alternative, and none is printed.

## Limitations & Scope of Verdict

This verdict covers only the checks described above. The kernel did not test the Table 1 means and standard deviations for age and depressive symptoms, the cumulative incidence estimates in Table 2, the figure, or the supplementary material. Table 2 cumulative incidence values are model-based estimates, so they are not counts over a printed denominator. The sex totals in Table 2 sum to 4,629, against an analytic sample of 4,686. The paper gives no printed explanation for the 57-participant difference, so that observation was reported as inconclusive and not sealed. Abstract values were compared with Table 3 by hand and agree at two decimals.

The verdict is FINDING_CONFIRMED, with severity tier two for table arithmetic. The headline impact is judged as not affecting the headline, because the direction and statistical significance of the women's association are unchanged. That judgment can be revisited by a reviewer.

![Mechanism diagram](diagrams/mechanism.svg)

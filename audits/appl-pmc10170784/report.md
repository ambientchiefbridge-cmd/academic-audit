# Audit Report: Economic effects of healthy ageing: functional limitation, forgone wages, and medical and long-term care costs.

- Work ID: `appl-pmc10170784`
- Track: `applied-econ`
- DOI: `10.1186/s13561-023-00442-x`
- PMCID: `PMC10170784`
- Journal: Health economics review

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10170784 (`pmc_pmc10170784`, retrieved 2026-12-26; SHA-256 `6d3d1a712484aa4c4daa4741b99bd218d258c2de4ede47caae842c47ec420ca4`). The article estimates economic losses linked to functional limitation among Japanese adults aged 60 and over. It combines a multilevel logit model that imputes functional limitation status from the National Survey of the Japanese Elderly (NSJE) into the Japan Household Panel Survey (JHPS/KHPS), linear panel models of labour, savings and consumption outcomes, and cost calculations that use official statistics and a previous study. Supplementary Appendix Tables A-1 to A-10 and Figure A-1 are referenced in the text but were not retrieved, so no value that depends on them is tested here.

The NSJE sample is printed as N = 8,540 in Table 1 and in Table 3, while the Methods and the Table 2 note state a final analysed sample of 8,456 person-wave observations by 4,148 individuals. The JHPS/KHPS descriptive sample (Table 4) has 21,149 person-year observations for the age variable.

## Audited Claims & Verbatim Quotes

The audited claims are the NSJE validation of the imputation (Table 3 and the sentence on predictive values), the labour and time-use estimates in Table 5 and the text, and the monetary totals in the abstract, Results and Discussion. The validation claim quotes the Methods sentence: "We defined respondents with a predicted probability larger than 0.5 as having functional limitations; our predictive values were very high (Table 3 )." Table 3 is quoted as printed in the JATS source: Predicted functional limitation 0 gives 6,637, 488, 6,472 and 93.15%, 6.85%, 100%; Predicted functional limitation 1 gives 112, 1,303, 1,984 and 7.92%, 92.08%, 100%; Total gives 6,749, 1,669, 8,540.

The monetary claims are "USD 266.4 million" for foregone wages (printed as JPY 32.3 billion, with the stated rate of "USD 1 is calculated as JPY 120"), "USD 72.7 billion" for medical and long-term care costs (printed as JPY 8.8 trillion), and their confidence bounds of "USD 72.8 million" to "USD 460.1 million".

## Deterministic Forensic Verification

Precheck reported 5 tables, 3 figures and no `nhst`-scannable statistics. Leads from the leads script: 0 count/percentage leads and 0 estimate/CI leads. Three contingency tests were run on Table 3. Two were sealed as findings; the third, on the printed percentages, could not be sealed because the binding gate cannot parse its denominators (see below). Their results are as follows.

First, the printed row totals do not equal the sum of the printed cells. The cells in the predicted-0 row sum to 7,125 (6,637 + 488) against a printed total of 6,472, and the predicted-1 row sums to 1,415 (112 + 1,303) against a printed total of 1,984. The printed percentages in both rows reproduce exactly from 7,125 and 1,415 (93.15%, 6.85%, 7.92%, 92.08%), so the cells and percentages agree with each other and the printed totals do not. The kernel returns a row-total mismatch for both rows (check `chk-t3-row-totals`, sealed as a finding).

Second, the printed column total for the actual functional limitation = 1 column is 1,669. The printed cells in that column sum to 1,791 (488 + 1,303). The first column total, 6,749, and the grand total, 8,540, agree with the cells. A total of 1,669 would be 19.54% of 8,540 (derived), while Table 1 prints functional limitation at 21.0% of N = 8,540, which corresponds to about 1,791 cases (20.97%, derived). The kernel returns a column-total mismatch (check `chk-t3-col-total-actual1`, sealed as a finding).

Third, the four printed row percentages reproduce at two decimals using the row sums as denominators (recomputed by hand, derived: 6,637/7,125 = 93.15%, 488/7,125 = 6.85%, 112/1,415 = 7.92%, 1,303/1,415 = 92.08%). This check is not sealed. Each denominator is a sum of two comma-formatted printed counts, and the binding gate rejects such operands, so it cannot be bound. It is listed as unsealed rather than counted as a clean check, and it does not affect the two findings.

Rows run: 3 contingency tests on Table 3 (two printed-total tests and one percentage test). Rows sealed: 2 (both FINDING_CONFIRMED). The percentage test is recomputed by hand and unsealed, so this paper has no sealed REPRODUCED_CLEAN check. Rows near a threshold: the 6.85% and 93.15% percentages sit at rounding edges but pass. Overall predictive accuracy from the printed cells is (6,637 + 1,303) / 8,540 = 92.97% (derived); the paper does not print this figure.

Not counted as substantive: the Table 2 regression coefficients (beta and SE with significance stars only, which tests nothing without a printed CI or t value); the Table 4 weighted mean of age (overall 68.25 in the text, subgroup means 67.99 with n = 20,395 and 75.36 with n = 754, which gives 68.2528 weighted, derived and inside the rounding bounds). The Table 4 check is not counted because Table 4 does not state whether its means are weighted.

Printed values that could not be tested here: the monetary totals, which need Appendix Tables A-8 and A-9 for the parameters and conversion checks with no kernel (see the next section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed Table 3 checks and the unsealed percentage recomputation. The counterfactual for the row totals is the cell counts: if the printed totals were the true row sums, the printed cells would have to change by 653 in the predicted-0 row and 569 in the predicted-1 row (both derived). Such a change would also break the printed percentages, which reproduce from the cell sums. If the printed percentages were instead computed from the printed totals, the percentage in row 0 would exceed 100% (6,637 / 6,472 = 102.55%, derived), which rules that reading out. For the column total, a value of 1,791 would reproduce the printed 21.0% of Table 1, while 1,669 does not. The sensitivity to the analysed sample is limited: using the 8,456 Methods sample as the denominator for the column check gives 19.74% (derived), still not 21.0%.

Rounding bounds: the printed percentages have half-unit bounds of 0.005 percentage points. Every percentage in the table is inside its bound from the cell counts, so no rounding explanation applies to the row and column total discrepancies, which are integer differences of 653, 569 and 122 (derived; the last is 1,791 - 1,669).

## Falsification Checks & Alternative Explanations

Benign alternatives considered. (1) A different denominator: the printed percentages fix the row denominators at 7,125 and 1,415, which are the cell sums; the printed totals fit no denominator the paper states. (2) A different analysed sample: the Methods sample of 8,456 and the Table 2 observation count do not match the 8,540 in Table 3, but this difference cannot account for the row totals, whose sum is 8,456 while the cells sum to 8,540. This is recorded as an unstated sample difference below. (3) A missing-data exclusion: the Table 3 note contains no missing-data statement, and Table 4 is the only table with a stated available-case basis. (4) A typo in one digit: neither printed column total nor row total closes with one digit changed, since 6,472 to 7,125 and 1,984 to 1,415 differ in several digits, and 1,669 to 1,791 differs in two.

Unsealed items, with the reason for each:

- Monetary conversions. The paper states USD 1 = JPY 120. Converting the printed JPY values gives USD 269.2 million for JPY 32.3 billion (printed 266.4 million; the half-unit bounds of JPY 32.3 billion are 268.75 to 269.58 million), USD 73.3 million for JPY 8.8 billion (printed 72.8 million; bounds 72.92 to 73.75 million), USD 465.8 million for JPY 55.9 billion (printed 460.1 million; bounds 465.42 to 466.25 million), and USD 73.3 billion for JPY 8.8 trillion (printed 72.7 billion; bounds 72.92 to 73.75 billion). The JPY 175.6 billion lifetime figure gives USD 1.46 billion, consistent with the printed "about USD 1.5 billion" at one decimal. No binding converts units, so these four gaps are listed unsealed with both printed values. The printed USD values and the printed JPY values cannot both come from the stated rate.
- Table 4 header versus text. The text says 3.6% of the JHPS/KHPS sample are estimated to have functional limitations. The column headed "Without functional limitations" has N = 754, which is 3.57% of 21,149 (derived), and that column has the older mean age (75.36). The headers appear to be swapped relative to the text. This is a labelling conflict, not a kernel check, and is listed unsealed.
- Table 1 and Table 3 sample size. Table 1 and Table 3 use N = 8,540, while the Methods and Table 2 state 8,456 analysed observations. The paper does not state whether the 84 difference is excluded observations. Unsealed: the two counts describe the NSJE sample but the paper does not show they are the same people.
- Table 5 hourly wage sample. Table 4 prints 7,947 hourly-wage observations (7,919 + 28, derived), and Table 5 uses 7,853 observations. Table 4 states that its counts use available cases, so this difference is explained by a footnote and is not a finding.
- Appendix-dependent values. The retirement probability of 0.08, the foregone wage parameters (Appendix A-8), the cost parameters (A-9), the 60 to 69 subsample (A-3) and the cost table (A-10) were not retrieved; they are not tested.

The regression results in Table 2 and Table 5 were not treated as substantive checks. Significance stars match the printed beta and SE in every row inspected by hand (derived t values), but a check without a printed CI or t value does not test anything.

## Limitations & Scope of Verdict

This audit tests only the printed tables of the JATS source. The text quotes were checked against the cached XML, and the appendices, supplement and any figure image were not retrieved, so statements that depend on them are not tested. The verdict is FINDING_CONFIRMED because the Table 3 margins fail a deterministic kernel check. The findings concern printed totals in a validation table; the paper's monetary estimates depend on parameters that were not retrieved and on a conversion that the paper states but does not reproduce, which is listed as unsealed. No intent is inferred from the discrepancies, and the findings are limited to what the printed numbers show. A reader can check each figure against the cached source using the quotes above.

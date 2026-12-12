# Audit Report: Conscription hurts: The effects of military service on physical health, drinking, and smoking.

- Work ID: `appl-pmc10139982`
- Track: `applied-econ`
- DOI: `10.1016/j.ssmph.2023.101391`
- PMCID: `PMC10139982`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

The article estimates the effect of compulsory military service on self-reported physical health, drinking, and cigarette smoking among South Korean men, using an event-study difference-in-differences design on the Korea Employment Information Service Youth Panel. The canonical source is the PMC JATS XML record (`pmc_pmc10139982`, `jats_xml`), retrieved at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10139982&retmode=xml` with SHA-256 `827ecc2e29c6c4a5d17e2a84e02209a7800c9f60b24793dd24b2aa35ba9964f3`. The audit uses only the printed text and tables of that XML. The article's Appendix tables (A1 to A7) are present in the cached XML but were not audited in this pass, and the Youth Panel microdata are not in the cache.

The regression tables examined are Table 6 (physical health, lag coefficients), Table 7 (placebo, health), Table 8 (drinking), Table 9 (placebo, drinking), Table 10 (smoking), and Table 11 (placebo, smoking). Each printed cell reports a coefficient, a standard error in parentheses, a p-value, and significance stars in four model columns. The sample sizes printed under those tables are 36,704 observations and 10,048 respondents for health, 36,710 for drinking, and 42,744 observations with 9,281 respondents for smoking.

## Audited Claims & Verbatim Quotes

The coefficient cells used for the four clean checks are quoted verbatim from the XML tables as extracted by the verification tool:

- Table 6, Model 1, lag t+0: coefficient -0.12872, standard error 0.09472, p-value 0.174 (`tbl6`).
- Table 8, Model 1, lag t+2: coefficient 0.25313, standard error 0.15336, p-value 0.099 (`tbl8`).
- Table 10, Model 1, lag t+0: coefficient 0.42025, standard error 0.23810, p-value 0.078 (`tbl10`).
- Table 7, Model 1, placebo lag t-3: coefficient 0.17891, standard error 0.16390, p-value 0.275 (`tbl7`).

The methods sentence used as the methods quote is: "is the regression residual clustered on the individual level" (`sec3`). The text paragraph audited for a descriptive claim reads that lag coefficients "all lie in the range between 0.13 and 0.41 which corresponds to a deterioration of health statuses between 3.5% and 12% compared to the mean (see Table 2)."

## Deterministic Forensic Verification

Four `nhst` checks were run. For each, the test statistic is the absolute printed coefficient divided by the printed standard error, rounded to four decimals. This statistic is derived by the auditor and is not printed in the article. The two-sided p-value uses a t distribution with 10,047 degrees of freedom (number of respondents less one) as the approximation for clustered standard errors.

1. chk-1 (Table 6, Model 1, t+0): derived statistic 1.359, recomputed p 0.17418, printed 0.174. Verdict REPRODUCED_CLEAN.
2. chk-2 (Table 8, Model 1, t+2): derived statistic 1.6506, recomputed p 0.09885, printed 0.099. Verdict REPRODUCED_CLEAN.
3. chk-3 (Table 10, Model 1, t+0): derived statistic 1.7650, recomputed p 0.07759, printed 0.078. Verdict REPRODUCED_CLEAN.
4. chk-4 (Table 7, Model 1, placebo t-3): derived statistic 1.0916, recomputed p 0.27504, printed 0.275. Verdict REPRODUCED_CLEAN.

Beyond the four counted checks, every coefficient row in the six regression tables was recomputed the same way (computed, 156 coefficient cells in total). All 156 printed p-values reproduce to three decimals. For 155 cells the point estimate matches. The remaining cell is Table 8, Model 2, lag t+0, with a point p of 0.53848 against a printed 0.539; its rounding range (bounds computed from the printed coefficient and standard error, each printed to five decimals) is 0.53844 to 0.53851, which includes the printed value, so it was not counted as a discrepancy.

One significance star does not follow from the printed numbers. Table 6, Model 3, lag t+9 prints a coefficient of -0.19347 and standard error 0.09872, with p 0.050 and two stars. The rounding range of the recomputed p is 0.05003 to 0.05007 (computed), which is above 0.05, so the two-star designation (p below 0.05) is not reproduced under the stated bounds. The one-star designation (p below 0.10) is reproduced. This was not counted as a check because the margin is small, about 0.00003 in p, and the table note gives the 10, 5, and 1 percent levels, so the two-star designation requires p below 0.05 under the printed convention.

Descriptive arithmetic in the text was also recomputed (computed). Of 46,226 drinking observations, 24,694 report no drinking (53.42 percent). Of 53,159 smoking observations, 44,045 are non-smokers (82.86 percent). The printed drinking mean of 1.59659 on a 0-to-5 scale, spread over the 21,532 drinkers, implies an average category of about 3.43, which corresponds to the text's "approximately 5-6 shots". The printed smoking mean of 1.88978 implies about 11.02 cigarettes per day among the 9,114 smokers, consistent with the text's "about eleven". The printed standard deviation of the binary sex variable (0.49936) matches the square root of 0.52542 times 0.47458 (0.49935) within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed coefficient and standard error to the derived statistic, the recomputed p-value, and the comparison with the printed p-value and stars.

For the Table 6, Model 3, lag t+9 cell, the absolute coefficient would need to be at least 0.19351 for the two-sided p to fall to 0.05 under the same t distribution (computed). The printed value is 0.19347, a difference of 0.00004. The sensitivity of this cell to rounding of the printed standard error is at the same scale, so the star designation for that single cell depends on the rounding interval used.

For the text claim, the coefficient corresponding to a 12 percent deterioration from the printed mean of 3.73089 is 0.4477 (computed). The largest Model 1 coefficient in Table 6 is 0.41322 at lag t+3, which corresponds to 11.08 percent (computed). No Model 1 coefficient is near the 0.4477 value. The nearest printed coefficient is -0.43997, which appears in Model 2 at lag t+1 and corresponds to 11.79 percent (computed). The upper figure of 12 percent therefore does not follow from the Model 1 range that the same sentence names. The lower figure of 3.5 percent corresponds to the 0.12872 coefficient at 3.45 percent (computed).

## Falsification Checks & Alternative Explanations

Each counted check records the methods quote about clustering at the individual level. The rounding and degrees-of-freedom alternatives were examined for the four counted checks. Using a normal rather than a t distribution changes the recomputed p by no more than 0.00003 for these rows (computed), so the counted checks do not depend on the degrees-of-freedom choice.

For the Table 6, Model 3, lag t+9 star, two alternatives were considered: a different standard error (for example an unclustered estimate that is not printed) and a different test or degrees-of-freedom convention. Either would change the implied p-value, and neither can be tested from the printed numbers. The star discrepancy is therefore reported without a verdict.

For the 12 percent sentence, the alternative explanation is that the authors intended Model 2 or the largest effect across models, rather than Model 1 as the sentence states. The article text does not specify which, so the mismatch is reported as a discrepancy in printed text and was not counted as a check.

Table 5 lists 13,710 respondents when its start-year counts are summed (computed), while the regression tables report 10,048 respondents for health and 9,281 for smoking. The article does not reconcile these totals in the text. The explanation may be sample restrictions that are not printed, such as the removal of respondents younger than 19 or with missing health data, but the printed numbers do not show that. The difference is reported without a verdict.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on four counted `nhst` checks. Two statements need to be read with care. First, the test statistics in the four checks are derived from printed coefficients and standard errors and are not printed in the article, so the checks verify internal consistency of the printed tables and do not verify the underlying microdata. Second, the Appendix tables (A1 to A7) are present in the cached XML but were not audited, and the Youth Panel microdata were not available, so the sample construction, the approximation of missing smoking observations, and the robustness results are outside the scope of this audit.

The discrepancies listed above (one star on a single cell, the 12 percent sentence, and the Table 5 total) were not counted as defects because each depends on a choice that the printed numbers do not settle. The verdict makes no claim about the causal interpretation of the estimates, the choice of model, or the mechanisms the authors discuss. Figure images were not used for any value.

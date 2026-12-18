# Audit Report: Relationship among state reopening policies, health outcomes and economic recovery through first wave of the COVID-19 pandemic in the U.S.

- Work ID: `appl-pmc8601438`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0260015`
- PMCID: `PMC8601438`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8601438` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8601438&retmode=xml` (SHA-256: `980032a136f40abdbd5f1624eabb0a3915b87285f0e135105b4669bac83078d8`)

The target paper studies U.S. state reopenings and COVID-19 incidence, and estimates a difference-in-differences effect of reopening on consumer card spending. The printed design compares 5 states that reopened between April 20 and 27, 2020 with 45 control states in Table 1, and with 21 control states in column (7). Table 2 repeats the estimate for card spending by households in top-income-quartile zip codes. The audit used the JATS full text in the local cache. The supplementary S1 File was not parsed. The paper lists two GitHub data sources, which were not accessed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed effect estimates, standard errors and 95% intervals for four regression columns. The quotes below were obtained with `desk.py quote`.

- "Effect of reopening policy 1.215 ** (0.515)" for Table 1 column (1).
- "1.129 * (0.671)" for Table 1 column (5), with the interval "(-0.186, 2.444)".
- "2.043 ** (0.825)" for Table 1 column (7), with the interval "(0.427, 3.659)".
- "1.445 * (0.819)" for Table 2 column (7), with the interval "(-0.161, 3.051)".
- The methods sentence "avoid understating the standard errors" for the choice of the Bertrand et al. correction.

The Results also state a 1.22% DiD estimate and a 1.46% estimate for high-income zip codes, and abstract percentages of 15.2% and 18.2%. These are discussed under the abstract rows in the inventory.

## Deterministic Forensic Verification

Four regression rows were run through the kernel with the normal reference, the printed beta and standard error, and the printed 95% interval. Each row was sealed as REPRODUCED_CLEAN with the methods quote. The beta, standard error and interval endpoints are the printed tokens, and the normal reference is stated in the parameters.

Rows run: 4. Rows sealed: 4. Results: row chk-1 (Table 1 column 1) has interval 0.205 to 2.225, and the normal-reference interval from the printed values is 0.206 to 2.224 before rounding; row chk-2 (Table 1 column 5) reproduces with interval -0.186 to 2.444; row chk-3 (Table 1 column 7) has interval 0.427 to 3.659 against a recomputed 0.426 to 3.660; row chk-4 (Table 2 column 7) has interval -0.161 to 3.051 against a recomputed -0.160 to 3.050. The chk-3 and chk-4 differences are each 0.001 and lie within the half-unit rounding of the printed beta and standard error.

Rows near a threshold: chk-3 and chk-4 sit at the edge of rounding, as stated above. Chk-1 is the primary effect. Its t-statistic is 2.36 and its normal-reference p-value is 0.018, which matches the double-star marking. The significance stars agree with the normal-reference p-values for all four sealed columns: columns (1) and (7) carry two stars (p = 0.018 and p = 0.013), column (5) carries one star (p = 0.09), and the Table 2 column (7) estimate carries one star (p = 0.08).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The primary estimate 1.215 is the difference in the change in card spending between the reopening states and the control states, in percentage points. The control-group change is printed as 8.02 percent in the Results. The paper's elasticity-style statement divides the estimate by that change. The abstract's 15.2 percent corresponds to 1.215 divided by 8.02, which equals 15.15 percent. Because 1.215 is rounded to three decimals, the quotient lies between 15.14 and 15.16 percent, so 15.2 percent is within the printed bounds and is not counted as a discrepancy. The Table 2 figure 1.46 divided by 8.02 gives 18.2 percent, which also agrees.

The printed group means, minus 23.3 and minus 15.24 for control states and minus 22.1 and minus 12.9 for reopening states, imply a control change of 8.06 and a reopening change of 9.2. The difference of those changes is 1.14, which is inside the rounding bounds of the four printed means (0.985 to 1.295) and is therefore consistent with the Table 1 estimate. The printed control change of 8.02 is inside the bounds of the two printed means (8.005 to 8.115).

Printed values in this report are the coefficients, standard errors, interval endpoints, group means and percentages in the Results. Derived values are the t-statistics, normal-reference p-values, interval recomputations and elasticity quotients, all computed by the audit. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The sealed checks use a normal reference. For Table 2 column (7), the degrees of freedom implied by the printed F-statistic are 154. A t-reference at 154 degrees of freedom would give an interval of -0.172 to 3.062, which differs from the printed interval by about 0.011, and that difference is larger than the rounding bounds. The printed intervals match the normal reference in every column checked. The paper does not state the reference distribution, so the normal reference is recorded as an explicit assumption. Under the t-reference the check would fail, and under the normal reference it passes. The stated assumption is therefore the basis of the reproduced verdict for that row.

Table 1 columns (8) and (9) have small state-level panels (N = 250 and N = 182). The same printed intervals reproduce under a normal reference, but those rows were not sealed because the reference is not declared, as recorded in the inventory.

The abstract figure 15.2 percent sits at the rounding edge of its quotient. A printed value of 1.2150 or higher is needed for 15.2 to round exactly, and the rounded 1.215 is consistent with that. This is recorded as explained in the inventory.

## Limitations & Scope of Verdict

The verdict covers the four regression columns sealed above, the printed significance markings for those columns, and the group-mean arithmetic in the Results. Hand recomputation of the remaining printed intervals in Table 1 columns (2) to (4), (6), (8) and (9), and Table 2 columns (1) to (6), agreed within rounding, but those rows are not sealed and do not appear in the verdict. The S1 File and figures were not parsed, so robustness results and residual diagnostics described there are not verified. The paper's design, the choice of control states, and the COVID-19 incidence analysis are outside this check. The verdict describes only the arithmetic consistency of the printed regression and summary values and does not assess the causal interpretation.

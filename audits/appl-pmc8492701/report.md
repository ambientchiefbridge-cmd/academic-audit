# Audit Report: Scientific prizes and the extraordinary growth of scientific topics.

- Work ID: `appl-pmc8492701`
- Track: `applied-econ`
- DOI: `10.1038/s41467-021-25712-2`
- PMCID: `PMC8492701`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8492701` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8492701&retmode=xml` (SHA-256: `baab9b763df1b6d998a3fa74137d3b4273966d0c07f36f5bbbc5c65002c5fb0e`)

The target is Jin, Ma and Uzzi, "Scientific prizes and the extraordinary growth of scientific topics", published in Nature Communications in 2021. The cached JATS full text is the only canonical source used. The JATS metadata gives a received date of 2020-12-03, an accepted date of 2021-08-23, and a published date of 2021-10-05. The paper reports 405 scientific prizes conferred 2900 times between 1970 and 2007, linked to 11,539 scientific topics in 19 disciplines. The study design is a difference-in-differences regression that compares prizewinning topics with matched topics before and after the prize year. Table 1 reports six regressions, one per growth measure, each with N = 1,453,914 and discipline and year fixed effects.

## Audited Claims & Verbatim Quotes

The audited object is the printed Table 1 row for the interaction term, labelled Prizewinning * Post (beta3 in the paper's notation). The printed coefficients for the six columns are 0.213, 0.169, 0.188, 0.271, 0.206 and 0.254. The printed standard errors are 0.0134, 0.0172, 0.0128, 0.0157, 0.0138 and 0.0137. The printed p-values are 8.207e-57, 8.735e-23, 3.447e-48, 2.928e-66, 2.126e-50 and 9.208e-76. The table's column headings are Productivity, Citations, Impact of topic's lead scientists, #Incumbents, #Entrants, and #Disciplinary stars working on the topic. The Results text states that beta2 and beta3 are significant for all six growth measures with all p-values below 0.001. The abstract states percentage increases for papers, citations, retained scientists, new entrants and star scientists, which are addressed in the falsification section below. The quoted table cells above are copied from the Table 1 locator returned by the quote tool for this work.

The Methods text states that the regression uses fixed effects for discipline and prize year and robust standard errors. This sentence is the methods quote used for each sealed check.

## Deterministic Forensic Verification

Each sealed check uses the regression_consistency kernel with printed beta, printed standard error, printed p-value, and printed N as the sample size. The kernel recomputes the two-sided p-value from the z statistic. The check is substantive because the printed standard error and printed p-value are both present, so the p-value can be tested against the coefficient and standard error. The rounding bounds are taken from the printed decimals: plus or minus 0.0005 on each coefficient and plus or minus 0.00005 on each standard error. The normal approximation is used because the sample size is above one million.

The values in this section fall into three groups. The coefficients, standard errors, p-values and N are printed in the table. The z statistics, the p-value ranges and the exp(beta)-1 figures are derived by me from those printed values. No value was read from a figure image.

Rows run: six Prizewinning * Post rows (beta3), one per column. Rows sealed as checks: four (columns 1, 2, 4 and 5). Rows not sealed: two (columns 3 and 6), described below. I also computed the six Prizewinning (beta1) rows as a pre-period placebo. All six printed beta1 p-values lie inside their rounding bounds. Those six rows were not sealed as separate checks.

| Column | Growth measure | beta3 | S.E. | Printed p | z (derived) | p range from rounding bounds (derived) | Printed p inside range |
|---|---|---|---|---|---|---|---|
| 1 | Productivity | 0.213 | 0.0134 | 8.207e-57 | 15.8955 | 1.441e-57 to 3.148e-56 | yes |
| 2 | Citations | 0.169 | 0.0172 | 8.735e-23 | 9.8256 | 4.915e-23 to 1.543e-22 | yes |
| 3 | Impact of lead scientists | 0.188 | 0.0128 | 3.447e-48 | 14.6875 | 1.849e-49 to 3.184e-48 | no |
| 4 | #Incumbents | 0.271 | 0.0157 | 2.928e-66 | 17.2611 | 2.034e-67 to 4.115e-66 | yes |
| 5 | #Entrants | 0.206 | 0.0138 | 2.126e-50 | 14.9275 | 5.582e-51 to 8.377e-50 | yes |
| 6 | #Disciplinary stars | 0.254 | 0.0137 | 9.208e-76 | 18.5401 | 1.395e-77 to 6.711e-76 | no |

Four sealed checks are substantive and each reproduces within rounding. The verdict REPRODUCED_CLEAN requires at least two, so the four sealed checks meet the threshold. Columns 3 and 6 are listed here and not counted as checks. Their printed p-values exceed the upper edge of the rounding range. Both differences are far below the 0.001 significance level, so the significance decision is unchanged. The brief's list of non-findings covers p mismatches that leave the significance decision unchanged, so these two rows are reported here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For column 3, the printed p-value of 3.447e-48 corresponds to an absolute z statistic of about 14.586. With the printed coefficient of 0.188, that z implies a standard error of about 0.012889. The printed standard error is 0.0128, and its rounding bound is 0.01275 to 0.01285, so the implied value sits just above the upper bound. For column 6, the printed p-value of 9.208e-76 corresponds to an absolute z statistic of about 18.419. With the printed coefficient of 0.254, that z implies a standard error of about 0.013790. The printed standard error is 0.0137, and its bound is 0.01365 to 0.01375. The implied value sits above the upper bound by about 0.00004.

These two gaps would close if the standard errors were computed from unrounded estimates that differ slightly from the printed values, or if the p-values came from a variance estimator other than the one described in the Methods. The text names only robust standard errors, so a cluster-robust variant is not excluded by the text. Neither gap changes the significance decision, because both implied p-values remain far below 0.001 for any value inside the rounding range.

The abstract's percentage claims were compared with the coefficients by computing exp(beta3)-1 for each column. The derived values are 23.7, 18.4, 20.7, 31.1, 22.9 and 28.9 percent. These do not match the abstract's figures of 40, 33, 55, 37 and 47 percent. The Results text defines the outcome as a log difference in growth, which I take as the dependent variable of Table 1, but the table itself does not label its dependent variable. The text also says the growth gap at ten years ranges from 25 to 55 percent depending on the measure, and that figure comes from time-specific estimates shown in a figure. Table 1 reports one coefficient averaged over the ten post-prize years, so the abstract percentages cannot be recomputed from the printed table. They are recorded here as unverified and are not counted.

## Falsification Checks & Alternative Explanations

The first falsification test was whole-row duplication. The six columns have distinct coefficient, standard error and p-value triples, so no cloned tuple was found. The sample size N = 1,453,914 is identical across the six columns, which is consistent with one shared sample. The fixed-effects rows read Yes in every column, which matches the Methods text.

The second test covered the sibling rows. The pre-period Prizewinning (beta1) rows were run for all six columns. Each printed p-value lies inside its rounding range, which is consistent with the Results statement that pre-period differences are not significant. The sibling beta2 rows were not run as checks because the Results text does not make a separate claim about them beyond significance.

The third test covered alternative denominators and tests. With a sample of this size, the t distribution and the normal distribution give practically the same two-sided p-values, so the choice between them does not explain the two gaps. The fourth test covered the methods statement. The Methods text states fixed effects for discipline and prize year and robust standard errors. That statement is the methods quote for each sealed check. The text does not state whether standard errors are clustered, so the alternative of clustered standard errors remains open for the two unsealed rows.

## Limitations & Scope of Verdict

The verdict covers only the printed beta3 rows of Table 1, tested through the printed standard errors and p-values. The microdata, the analysis code, the data deposit at the repository linked in the metadata, and the supplementary files were not accessed. No figure image was used for any number in this report. The checks use the printed rounding of each value, so they test consistency within rounding and cannot establish the unrounded estimates. The verdict does not assess the causal interpretation, the matching procedure, or the classification of papers into topics. Two printed p-values are outside their rounding bounds and are reported without being counted. The abstract percentages could not be recomputed from the printed table. The verdict REPRODUCED_CLEAN means that four printed rows are internally consistent within rounding, and it does not extend to the abstract or to the unrecomputed claims.

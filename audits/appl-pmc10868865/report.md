# Audit Report: Science at risk? Considering the importance of academic freedom for STEM research production across 17 OECD countries

- Work ID: `appl-pmc10868865`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0298370`
- PMCID: `PMC10868865`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10868865 (cached as `PMC10868865_fullText.xml`). The article estimates fixed-effects panel models of logged STEM publication counts on the V-Dem academic freedom indices for 17 OECD countries over 1981 to 2007. Section Analytic strategy states that the models include year and country fixed effects, use clustered standard errors, and were chosen by a Hausman test. The article states a balanced panel with N = 459 country-years, which equals 17 times 27. Tables 1 to 3 give descriptive statistics for 1981, 1993 and 2007, Table 4 gives the main fixed-effects models with T statistics in parentheses, and Table 5 gives robustness summaries. Precheck reported five tables, no figures, no supplement and no retraction or prior-scrutiny flag. The cached PDF was not used, and the title and authors in the XML match the work record.

## Audited Claims & Verbatim Quotes

- Table 1 row for Number of Sci. Orgs, 1981: "Number of Sci. Orgs 17 2.59 4.20 0.00 1.00 15.00".
- Table 2 row for Number of Sci. Orgs, 1993: "Number of Sci. Orgs 17 2.76 3.72 0.00 1.00 15.00".
- Table 1 row for Polity Index, 1981: "Polity Index 17 9.76 0.56 8.00 10.00 10.00".
- Table 3 row for Polity Index, 2007: "Polity Index 17 9.88 0.49 8.00 10.00 10.00".
- Methods: "we controlled for the number of scientific organizations" and "we controlled for level of democracy using the Polity IV scale".
- Table 4 and Table 5 footnote: "T statistics in parentheses * p < 0.05 ** p < 0.01 *** p < 0.001".

## Deterministic Forensic Verification

Rows run: eight descriptive checks, each a GRIM or GRIMMER test with n = 17, on four printed descriptive rows: Number of Sci. Orgs in 1981 and 1993 (mean, and mean with SD), and Polity Index in 1981 and 2007 (mean, and mean with SD). Rows sealed: 8 (chk-1 to chk-8). The count variable is integer valued by construction. The Polity Index is taken to be an integer on the Polity IV scale from -10 to 10, as the Methods' reference to the Polity IV scale implies, and that assumption is stated here rather than verified from the article. All eight checks reproduce: for example, 2.59 times 17 is 44.03, and 44 divided by 17 is 2.588, which rounds to the printed 2.59. Each check passed the kernel, so no arithmetic impossibility was found for these rows.

Rows that were not sealed. The Table 1 and Table 2 Polity Index SD for 1993 (0.00 with mean 10.00) and the Table 3 Number of Sci. Orgs row (0.00 with SD 0.00) are trivially feasible and carry no test, so no check was run on them. The other descriptive rows (for example GDP per capita, Proportion of World Trade and Univ. Enrollment per Capita) were not sealed because the article does not state whether those variables are integers, and GRIM depends on that. Those rows are listed as untested.

Table 4 coefficient cells (54 cells, 9 variables by 6 columns) and Table 5 cells (18 cells) were not sealed. The T statistics are printed, but converting each one into a p value requires the degrees of freedom of its t test, and the article does not state that value. The Methods describe year and country fixed effects with standard errors clustered on 17 countries. A t test with 441 residual degrees of freedom is an assumption (459 observations less a rough count of estimated terms), and a cluster-based value would be 16 (17 clusters less one). Under 441 degrees of freedom the printed stars mostly agree with the t statistics. Under 16 degrees of freedom several starred cells change. Table 4 Academic Freedom, second-quartile column, has t = 3.38 and is labelled ***; p = 0.0008 at 441 degrees of freedom, p = 0.0013 at 60, and p = 0.0038 at 16, the last of which would meet only **. Table 5 Freedom to Research and Teach, all-publications column, has t = 2.87 and is labelled **; p = 0.0043 at 441 degrees of freedom and p = 0.011 at 16. Because the paper does not state the df, neither result is a deterministic finding and both are reported as unsealed.

Rows near a threshold under the 441-degree basis. Table 4 Univ. Enrollment per Capita, second quartile column: t = 1.97, labelled *, with p between 0.0489 and 0.0500 for t between 1.965 and 1.975. Table 4 Population (logged), third quartile column: t = 2.59, labelled **, with p between 0.0098 and 0.0101 for t between 2.585 and 2.595. Table 5 Freedom of academic exchange, first-quartile column: t = -1.98, labelled *, with p = 0.048 at 441 degrees of freedom and p = 0.065 at 16. Table 4 Proportion of World Trade, third-quartile column: t = -1.95, unstarred, with p = 0.052 at 441 degrees of freedom. None of these is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shows how a printed descriptive mean and standard deviation, combined with the integer assumption and n = 17, determine whether the pair is arithmetically possible. For the 1981 Number of Sci. Orgs row, the possible means are multiples of one seventeenth, and 2.59 is the nearest value to 44 divided by 17. Each printed mean in the eight checks lies within rounding of some whole number divided by 17, which is what the GRIM test confirms. A printed mean that did not match any such multiple would have produced an impossibility result.

For the starred cells, the sensitivity is to the degrees of freedom. The Table 4 Academic Freedom cell with t = 3.38 keeps the *** label at 441 degrees of freedom (p = 0.0008) but not at 60 (p = 0.0013) or 16 (p = 0.0038). The sensitivity range is reported here as computed values rather than as a single asserted threshold. Rounding bounds of the T statistics were computed from their printed two decimals and are given in the list above. Rounding bounds of the descriptive means were not needed beyond the GRIM granularity of one seventeenth.

## Falsification Checks & Alternative Explanations

- Integer alternative: if the Polity Index is not an integer scale, the GRIM tests on the Polity rows are not valid, and the eight checks would be read as conditional on the Polity IV integer scale stated in the Methods. The Number of Sci. Orgs checks do not depend on that assumption, because a count is integer valued.
- Cluster alternative: the paper states clustered standard errors on 17 countries. A t distribution with 16 degrees of freedom gives different star labels for several cells, as set out above. This is an unstated test choice and is not a deterministic defect.
- Balanced-panel alternative: the paper says the models use a balanced panel. Table 4 prints N = 459 in every column, which matches 17 times 27, so no missing-data adjustment is indicated by the printed N.
- Lag alternative: the Methods say the dependent variables were lagged two years. The lag affects which publication years the outcome covers, and no table prints the outcome years, so the lag cannot be tested here.
- Robustness alternative: Table 5 reports only summary stars from models that the article says are on request. The stars there cannot be checked against full output.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the eight sealed GRIM and GRIMMER checks on four descriptive rows of Tables 1 to 3. It does not cover the fixed-effects coefficients in Tables 4 and 5, the clustering and degrees-of-freedom choice, the Hausman test, the lag structure, the variable construction from V-Dem, or the causal reading of the models. No full model output, replication code or raw panel was in the cache, and the article states that full results are available on request. Rows marked untested or inconclusive in the examination inventory are listed so that a reader can weigh them. None of them is a sealed defect.

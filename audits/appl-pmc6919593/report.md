# Audit Report: A study of the impact of data sharing on article citations using journal policies as a natural experiment.

- Work ID: `appl-pmc6919593`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0225883`
- PMCID: `PMC6919593`
- Journal: PLoS One (2019)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6919593, retrieved as the single source in `source_snapshot.json`. The paper studies whether posting data increases article citations, using journal data-policy changes as a natural experiment across 17 treatment journals and 13 control journals, with a closer look at four economics and political science journals. The tables audited here are Table 2 (OLS citation regressions), Table 3 (2SLS citation regressions with first-stage F statistics), and Table 4 (exclusion-restriction regressions on article characteristics). Table 1 (event-study citation coefficients) is present in the XML but no check was built on it. The supplementary files (Open Science Framework deposits and Table A17) were not retrieved, so no check depends on them.

## Audited Claims & Verbatim Quotes

The first audited claim is the headline 2SLS estimate. The text states that published articles with posted data "enjoyed an increase of 97.04 (standard error 34.12) to 109.28 (standard error 41.15) total citations over a mean of approximately 100". The Table 3 first and second columns print 97.04 (34.12) and 109.28 (41.15), so the printed values and the text agree. The abstract reports the same first-column estimate as "97 additional citations (estimate standard error of 34)".

The second audited claim concerns the exclusion-restriction table. The text states that experimental articles increased by 9 percentage points and observational articles decreased by 12 percentage points, and that "both estimates have standard errors of 5 percentage points and are thus significant at the 10 percent and 5 percent significance level, respectively". Table 4 prints 0.09* (0.05) and -0.12** (0.05) in the AER post-2005 row. The third audited claim is that top-institution submissions rose "by as much as 24 percentage points, statistically significant at the one percent level". Table 4 prints 0.24*** (0.06) in the Top 1 column.

The fourth audited quantity is sample size. The Table 2 second column reports 1,660 observations for the Data-NoPP sample, and Table 4 reports 1,658 observations in its first two columns and 1,653 in the remaining four. The methods text states that "Observations with missing data are excluded." The text also states that the authors checked data availability for "1660 empirical articles published in regular issues".

## Deterministic Forensic Verification

Four checks were run and all four reproduced at the printed values.

Check chk-1 (`nhst`, z test) uses the 2SLS coefficient and standard error. The statistic 2.8441 is derived as 97.04 divided by 34.12. The recomputed two-sided p-value is 0.00445, consistent with the printed triple-star marker, which denotes p below 0.01. Rounding the printed coefficient and standard error by half a unit in the last printed digit gives a |z| range of 2.8435 to 2.8446 and a p-value range of 0.00445 to 0.00446, so the threshold decision is fixed under rounding.

Check chk-2 (`nhst`, z test) uses the observational-methods coefficient. The statistic 2.4 is derived as 0.12 divided by 0.05. The recomputed two-sided p-value is 0.0164. Under rounding, |z| lies between 2.0909 and 2.7778 and p lies between 0.0055 and 0.0365, so the p-below-0.05 decision holds across the full rounding range.

Check chk-3 (`nhst`, z test) uses the Top 1 coefficient. The statistic 4.0 is derived as 0.24 divided by 0.06. The recomputed two-sided p-value is 0.00006. Under rounding, |z| lies between 3.6154 and 4.4545, so p is below 0.01 across the full range.

Check chk-4 (`economics_forensics`, cross-table sample conservation) compares 1,660 from Table 2 with 1,658 from Table 4. The absolute difference is 2 observations, a relative difference of 0.0012 derived as 2 divided by 1,660. The methods sentence about excluded observations is quoted as the disclosure. The verifier's pass threshold is a relative difference of 15 percent, so this check tests only broad consistency of sample sizes and is weaker than the three significance checks.

Two starred entries were recomputed but not counted as checks. For the AJPS post-2012 row (-0.13*, SE 0.08), the printed point estimate gives z = 1.625 and a two-sided p of 0.1042, which is above 0.10. Under rounding of the printed coefficient and standard error, p lies between 0.0719 and 0.1414, so the single-star marker is neither confirmed nor contradicted. For the AER experimental row (0.09*, SE 0.05), the point estimate gives p = 0.0719, but rounding gives a p range of 0.0348 to 0.1222. The text claim of significance at the 10 percent level is therefore consistent with the printed point estimate and not determined by the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes how the citation effect is estimated. The count of printed values is 4 coefficient estimates, 4 standard errors, and 2 star-marked claims in the text that were recomputed. Derived values are the four z statistics (2.8441, 2.4, 4.0 and the rounding bounds listed above) and the relative sample difference of 0.0012. Values read off a figure image: none, because all values used in the checks were printed in tables or in the body text.

The rounding bounds are computed as follows. Each printed coefficient and standard error is treated as correct to half a unit in its last printed digit, which is 0.005 for two-decimal values and 0.005 for the 97.04 and 34.12 pair. Each bound is the minimum and maximum of the absolute ratio across the four corner combinations. No counterfactual value was computed for the citation estimate itself, because the audit does not re-estimate the regression on the underlying article-level data.

Two sensitivity observations follow from the printed numbers. The 2SLS coefficient of 97.04 is 98.0 percent of the printed Data-Only mean of 99.03, and 109.28 is 94.1 percent of the Data-NoPP mean of 116.1, as derived from Table 3. The OLS coefficient of 64.15 is 64.8 percent of the Data-Only mean of 99.03, and 52.96 is 45.6 percent of the Data-NoPP mean of 116.1. These ratios are arithmetic derived from printed values and do not test any causal claim.

## Falsification Checks & Alternative Explanations

The falsification fields required for a REPRODUCED_CLEAN verdict were satisfied by quoting the methods text or table legend for each check: the table legend "Robust standard errors in parentheses" for chk-1, the authors' statement that standard errors are 5 percentage points for chk-2, the sentence "statistically significant at the one percent level" for chk-3, and "Observations with missing data are excluded." for chk-4.

Several alternative explanations were considered against the printed significance claims. The stars could reflect a different test than the z-based test used here, such as clustered standard errors with small-sample t distributions. The regressions use clustered or heteroskedasticity-robust standard errors and a finite number of journals, so a t distribution with few clusters could give larger p-values than the normal approximation. This alternative would affect the borderline 10 percent claims more than the 1 percent claim and is not resolved here, because the cluster count is not printed. The observation counts could differ between tables because of missing-covariate exclusion, which the methods text states; this is the explanation consistent with the 2 and 7 observation differences. A third alternative is that the 1,660 count in the text refers to all empirical articles in regular issues rather than the Data-NoPP sample in Table 2; the printed text does not settle this and the discrepancy is noted, not counted.

## Limitations & Scope of Verdict

This verdict covers only the printed tables and body text of the PMC XML. The article-level data and code on the Open Science Framework were not retrieved, so no regression was re-estimated, no first-stage F statistic was recomputed, and no residual or goodness-of-fit diagnostic was examined. The supplementary Table A17 and the appendix tables B21 to B23 were not available to the audit.

Discrepancies seen but not counted are listed here. Table 3 column 3, the economics-only 2SLS column, prints a coefficient of 672.53 with standard error 259.61, a mean dependent variable of 122.8, and an R-squared of -1.34. The text does not discuss that column, and a negative R-squared is possible for 2SLS, so it is noted and not counted. The Table 4 observation counts of 1,658 and 1,653 differ from the Table 2 Data-NoPP count of 1,660. The decision-letter reviewer text in the XML cites an increase of "90 to 125 citations", which differs from the printed 97.04 to 109.28 range; that text belongs to an earlier submission version and is not an author statement. The AJPS post-2012 and AER experimental star markers are described above and are not counted.

The verdict is REPRODUCED_CLEAN for the four printed-value checks listed, which satisfy the two-check minimum. It does not assess whether the identification strategy is valid, whether the exclusion restriction holds, or whether the pre-analysis plan was followed, because those questions depend on methods and data outside the deterministic scope of this audit.

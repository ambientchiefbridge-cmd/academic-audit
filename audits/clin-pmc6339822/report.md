# Audit Report: Dietary carbohydrate intake and mortality: a prospective cohort study and meta-analysis.

- Work ID: `clin-pmc6339822`
- Track: `clinical-trials`
- DOI: `10.1016/s2468-2667(18)30135-x`
- PMCID: `PMC6339822`
- Journal: The Lancet. Public health

## Target Work & Canonical Source Anchors

- `pmc_pmc6339822` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6339822&retmode=xml` (SHA-256: `ed2da7070ad1657ec6a9e675cf4a770f8f8d6f09e26ee746dafcc20e8d568ea0`)

The article reports a cohort analysis of 15,428 adults in the Atherosclerosis Risk in Communities study (four US communities, enrolled 1987-1989), with restricted cubic spline and residual-lifespan analyses. It also reports a random-effects meta-analysis of eight cohorts, with 432,179 participants and 40,181 deaths, and a substitution analysis of animal-based and plant-based sources. The checks in this bundle cover the quintile table (Table 1) and the hazard-ratio table (Table 3). Table 2 was used for sum checks only. The supplementary appendix and Figures 1 to 3 were not downloaded or read. The PubPeer thread linked to the article was not downloaded.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in each block of Table 1, the printed hazard ratios with their confidence intervals in Table 3, and the pooled p value printed for the animal-based and plant-based meta-analyses. The Table 1 quintile sizes are quoted from the table header, for example "Q1 (n=3086)". The smoking footnote is quoted as "Some missing values for this category." The pooled-analysis method is quoted as "We calculated pooled HRs with 95% CIs using a random-effects model with inverse-variance weighting." The Table 3 rows were bound to their printed ratio and limits, using the en dash in each printed interval.

## Deterministic Forensic Verification

Ten hazard-ratio checks and nine contingency checks were run on printed values. Nine contingency checks cover 106 printed table cells, of which 96 carry a printed percentage. In each table, counts were checked against the quintile size in the column header, or against each cell's own printed denominator where one is printed. Eight contingency checks reproduce all of their printed percentages. The ninth, which is the quintile 5 never-smoker cell, fails (see the next section). Ten log-scale midpoint checks reproduce the printed hazard ratio from its interval at the printed precision.

Checks sealed: 19. Passing: 18. Discrepancies: 1. Table 1 percentages tested: 96; passing: 95. Table 3 rows tested: 10 sealed plus two run and not sealed, for 12 in total.

Recomputed by hand, not sealed as checks: the eight Table 2 participant counts sum to 432,179 and the death counts sum to 40,181, which is 9.3%. The ARIC, HPFS, NHS and NIPPON DATA80 rows sum to 154,344 participants and 30,959 deaths, which matches the Table 3 footnote. The quintile sizes sum to 15,428, the ARIC cohort total. The Results sensitivity hazard ratio of 1.31 (1.07 to 1.58) with p=0.007 gives a two-sided p of about 0.0066 from its interval, which rounds to the printed value. The residual-lifespan differences of 4.0 and 1.1 years are consistent with the printed life expectancies.

Not sealed: the Table 1 means with standard errors or SDs. Means without cell counts cannot be tested by the GRIM or weighted-mean rules, and the age- and sex-adjusted values are not raw means. The spline estimates in Figure 1, the pooled low- and high-carbohydrate estimates in Figure 2, and the appendix values were not read. The Kaplan-Meier and residual-lifespan intervals depend on individual data that are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The defect in Table 1 is one percentage. For the quintile 5 never-smoker cell, the printed count is 1496 and the printed denominator is 3084. 1496 divided by 3084 is 48.51%, which rounds to 49% at whole-number precision. The paper prints 48%. The smoking row carries the footnote "Some missing values for this category.", so the denominator may differ by cell. The paper's own printed denominator for this cell, and for the Unknown row in the same quintile (2/3084), is 3084. Using the column header n of 3085 instead gives 48.49%, which does reproduce the printed 48%. The discrepancy is therefore one unit in the last printed digit, and it depends on which denominator the paper used for this cell. No analysis in the article uses this percentage.

Two hazard-ratio rows for Nakamura et al were run and not sealed. For animal-based substitution, 1.00 (0.87 to 1.19) has a log-scale midpoint of 1.0175, a difference of 0.0175 from the printed value. For plant-based substitution, 0.92 (0.80 to 1.09) has a midpoint of 0.9338, a difference of 0.0138. The kernel accepts differences up to 3% of the ratio for this mode, so these rows pass its rule. Under the half-unit rule instead, they would not round to the printed values. For the animal row to reproduce, its lower limit would need to be about 0.84. For the plant row, its upper limit would need to be about 1.06. The paper does not state the interval method for the Nakamura estimates.

The animal-based pooled estimate of 1.18 (1.08 to 1.29) is printed with p<0.0001. Taken at face value, the printed interval implies a two-sided p of about 0.00026. Rounding covers the gap: a ratio of 1.184 with an interval of 1.0845 to 1.2855 would print identically and gives p below 0.0001. The row passes the kernel. The z statistic is derived from the interval and is not printed, so it was not sealed as an exact-p check.

## Falsification Checks & Alternative Explanations

For the smoking cell, the alternatives are: the footnote on missing values, which would allow a different denominator; the column header n of 3085, which reproduces the printed value; and a rounding convention other than half-up or half-even. The footnote explains that the category has missing values, so the row denominators vary, but the paper prints 3084 for this cell itself. The header n is a different denominator from the one printed for the cell, and the paper does not state that this cell used it. A half-down convention would also round 48.51% to 49%, so it does not explain the printed value. The check was therefore not cleared and is sealed as a discrepancy of one unit.

For the two Nakamura rows, the alternatives are: the source study used an interval method that does not give a symmetric log-scale interval, or the printed interval was taken from a different model. Neither is stated in this paper, and the source study was not retrieved, so neither can be excluded from this bundle alone. Because the kernel already accepts these rows, they are reported and not sealed.

For the pooled animal-based p value, the alternatives are: a fixed-effects model, a different variance estimator, or a test other than a Wald z-test on the log hazard ratio. The paper reports that a fixed-effects sensitivity analysis gave similar findings but does not print its p value. None of these is needed, because rounding of the printed interval already accounts for the difference.

For the ARIC analyses, the covariate set and spline reference (50-55%) are stated in the Methods. The reference-group sensitivity analysis (50-60%) is described as giving similar results, with no figures printed.

## Limitations & Scope of Verdict

The verdict covers the cached full text of the article and the printed tables. Individual ARIC data were not available, so no spline, residual-lifespan or Kaplan-Meier value was recomputed. The supplementary appendix and Figures 1 to 3 were not read. The PubPeer thread linked in the precheck (one comment, 2019-01-22) was not downloaded, so its content is not reflected in this bundle.

The headline impact of the one sealed discrepancy is recorded as not affecting the headline, because it is a single Table 1 percentage that no analysis uses. The Nakamura rows and the pooled p value are recorded as unsealed observations that do not change the verdict. The verdict is limited to the printed values checked here.

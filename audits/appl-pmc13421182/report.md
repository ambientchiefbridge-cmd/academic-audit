# Audit Report: Intersectional approaches to cognitive aging: a practical guide to modeling heterogeneous trajectories with GLMM-trees

- Work ID: `appl-pmc13421182`
- Track: `applied-econ`
- DOI: `10.3389/fpsyg.2026.1738928`
- PMCID: `PMC13421182`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13421182` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13421182&retmode=xml` (SHA-256: `9ad59a082ba95f1bc52f8ba3f8000f2c4cffe657440651dbe2ce22d022d92010`)

The target is the Choi, Homer and Kim methods article, published in Frontiers in Psychology (DOI 10.3389/fpsyg.2026.1738928; PMCID PMC13421182). The JATS editorial metadata gives a received date of 2025-11-04, an accepted date of 2026-04-22, and a published date of 2026-07-16. The canonical source is the PMC JATS XML anchor listed above, and its SHA-256 digest is recorded in the source snapshot.

The article is a step-by-step protocol for generalized linear mixed model trees (GLMM-trees). It applies the method to the RAND HRS Longitudinal File 2020 (V2) for respondents born 1931 to 1941, observed at waves 3 through 7 (1996 to 2004). The printed cohort size is 10,252 individuals. The analytic samples are 5,475 respondents with complete episodic memory data and 1,341 with complete mental status data across all five waves.

The automated precheck reported five tables, four figures, one supplement file, and 54 reference DOIs. Its text-level scans returned zero flags for NHST, fabrication-lead, fragility, LLM-residue, and review-timeline patterns, and it scanned zero ratio confidence intervals. The precheck did not read the figures, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 3 prints, for each time-invariant variable, a count and a two-decimal proportion for the episodic memory sample (N = 5,475) and the mental status sample (N = 1,341). The verified source locators for the episodic memory columns are the Gender, Race, Education, and Religion blocks. For example, the table prints "Male 2,202 0.40" and "White/Caucasian 4,500 0.82", and "Below_HS 1,187 0.22" and "Protestant 3,646 0.67" appear in the same table.

The Results describe missingness: "5,495 participants (53.6%) had complete data across all waves (0% missing)". The same section states that the cohort "included 10,252 individuals", with 979, 853, 732, 846 and 1,347 participants in the remaining missingness categories.

The Methods state: "By restricting the analytic samples to participants with complete episodic memory (n = 5,475) and mental status (n = 1,341) data across all five waves". This sentence is the methods quote used in the falsification fields.

The Results also state: "Approximately 64% of the total variance was due to between-person differences, with a random intercept variance of 3.04 and a residual variance of 1.68." This statement is verified as a source locator and is recomputed below.

## Deterministic Forensic Verification

Four `contingency` checks were run on the episodic memory columns of Table 3. Each check enters the printed counts as a single-column table, sets the denominator to the stated N of 5,475, and compares each count's integer-percent rounding to the printed two-decimal proportion. The four blocks are Gender (2,202 and 3,273), Race (4,500, 797 and 178), Education (1,187, 295, 1,828, 1,099 and 1,066), and Religion (3,646, 1,454, 90, 249 and 36). All four returned REPRODUCED_CLEAN with no percentage mismatch and no total mismatch.

Derived checks not registered in the bundle, because no registered type covers a mixed model: all eight blocks of Table 3 (four variables in two samples, including the mental status columns) were compared on the same basis. Each printed proportion matched its count at two decimals, and each set of counts summed to its stated N (derived). The missingness categories in the Results sum to 10,252 (derived), which equals the printed cohort size. The printed percentages are reproduced at one decimal, with derived values of 53.599, 9.549, 8.320, 7.140, 8.252 and 13.139 percent for the six categories, which round to the printed 53.6, 9.5, 8.3, 7.1, 8.3 and 13.1.

The variance components were checked for consistency between each printed variance and its printed standard deviation. Table 4 intercept: the printed variance 7.43 implies a standard deviation between 2.7249 and 2.7267, and the printed 2.73 is compatible with that range, with feasible values between 2.7250 and 2.7267. Table 4 time: the printed variance 0.08 implies a standard deviation between 0.2739 and 0.2915, and the printed 0.29 is compatible with that range, with feasible values between 0.2850 and 0.2915. Table 4 residual: the printed variance 5.25 implies a standard deviation between 2.2902 and 2.2924, and the printed 2.29 is compatible with that range, with feasible values between 2.2902 and 2.2924. Table 5 intercept: the printed variance 3.04 implies a standard deviation between 1.7421 and 1.7450, and the printed 1.74 is compatible with that range, with feasible values between 1.7421 and 1.7450. Table 5 residual: the printed variance 1.68 implies a standard deviation between 1.2942 and 1.2981, and the printed 1.29 is compatible with that range, with feasible values between 1.2942 and 1.2950. Each printed standard deviation lies within the range implied by its printed variance at the printed precision (derived). The residual standard deviation of 1.29 in Table 5 sits at the lower edge of its feasible range, so it is consistent but narrow.

The t-ratio consistency of the fixed effects was checked against the printed estimate and standard error within half-unit rounding bounds. For the age slope in Table 4, the estimate of -0.15 and standard error of 0.01 imply a t-ratio between -31.00 and -9.67 (derived), which contains the printed t of -28.69. For the Table 4 intercept, the bounds are 311.86 to 437.00 (derived), containing the printed 312.57. For the Table 5 intercept, the bounds are 238.64 to 291.89 (derived), containing the printed 262. These checks establish arithmetic consistency only.

The statement that about 64 percent of variance is between persons was recomputed as 3.04 divided by the sum of 3.04 and 1.68, which gives 64.4 percent (derived), consistent with the printed 64 percent.

The text describes the mean income as "about $48,000 to $46,000". The printed means are 48,613.60 at wave 3 and 46,734.82 at wave 7, so the wording is approximate. This is recorded as loose rounding and is not counted as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the denominator question. The Results report 5,495 participants with complete data, while the Methods analyze 5,475. If the printed counts in Table 3 were instead divided by 5,495, every proportion would shift by less than 0.36 percentage points (derived, computed as 100 times 20 divided by 5,495, which is 0.364). For thirteen of the fifteen episodic memory counts examined, the integer-percent rounding is unchanged under either denominator. For the Protestant count of 3,646 and the Catholic count of 1,454, the proportions are 66.351 and 26.460 percent over 5,495 (derived), which would print as 0.66 and 0.26, rather than the printed 0.67 and 0.27. The printed Table 3 proportions for those two categories are therefore consistent with a denominator of 5,475 and not with 5,495 (derived). This favours 5,475 as the Table 3 denominator, but it does not explain why the Results print 5,495 complete cases.

A second sensitivity question concerns the t-ratios. The printed age-slope t of -28.69 is reproduced by an estimate and standard error that lie inside their rounding bounds, and the bounds span t between -31.00 and -9.67. A reader who wants a tighter bound would need the unrounded estimate and standard error, which the article does not print.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the 5,495 and 5,475 difference is that 20 participants with complete waves were removed for a reason the article does not print, such as a missing covariate in the model frame. This would be consistent with the printed counts, and it cannot be tested from the cached text. The discrepancy is recorded and not counted as a finding, because the article does not state that the two numbers describe the same population.

The second alternative explanation is that the Table 3 proportions were computed over a different denominator, such as the non-missing category totals. The category counts sum exactly to the stated N in every block, so this alternative does not change the printed values.

The third alternative explanation is that the reported standard deviations were computed from unrounded variances or from a different model. The rounding ranges above show that the printed pairs are consistent with the printed variances, which does not rule out a different model with the same variance components.

The methods quote used for the falsification fields is the Methods sentence that names the analytic samples. It does not specify the mixed-model software options, so the mixed-model results cannot be attributed to a specific estimation routine beyond the package names in the text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four registered `contingency` checks on the episodic memory columns of Table 3. The derived consistency checks in the verification section support the same reading but are not registered checks. The verdict does not assess the GLMM-tree results, the subgroup definitions, the figures, the cognitive measures, or the HRS data construction.

The individual-level HRS data are not in the cached source, and the RAND file was not read. The means and standard deviations in Tables 1 and 2 therefore could not be recomputed. The fixed-effect and random-effect estimates in Tables 4 and 5 could not be re-estimated, so only their arithmetic relationships were checked. The figures and the supplement were not used as numeric sources.

The unexplained difference between 5,495 complete-case participants and the 5,475 analytic sample is recorded here as an open point for the authors to clarify, and it is not treated as a verdict-changing discrepancy in this bundle.

# Audit Report: The role of self-efficacy and medication adherence in linking personality traits to health-related quality of life in middle-aged and older patients with chronic diseases.

- Work ID: `psyc-pmc13450479`
- Track: `psych-behavior`
- DOI: `10.1186/s40359-026-04858-y`
- PMCID: `PMC13450479`
- Journal: BMC Psychology (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13450479` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13450479&retmode=xml` (cached as `.desk/cache/psyc-pmc13450479/PMC13450479_fullText.xml`).

The paper is a cross-sectional survey analysis. It uses 1,037 patients aged 45 and older from the 2021 Psychology and Behavior Investigation of Chinese Residents. It reports three printed tables: Table 1 (sample characteristics), Table 2 (multiple regressions with 95% confidence intervals and stars) and Table 3 (structural equation model path coefficients after bootstrapping). The cached XML contains one supplement reference (Table S4), which was not in the cache. Precheck found no retracted reference and no prior-scrutiny notice.

## Audited Claims & Verbatim Quotes

Every count and percentage in Table 1 was quoted with `desk quote`. Each sealed block uses the Table 1 row text and the header "Complete Sample ( N = 1037)".

- Age: "482(46.48%) < 0.001 *** Young-old people 428(41.27%) Old-old people 127(12.25%)".
- Gender: "Female 464(44.74%) Male 573(55.26%)".
- Household registration: "Rural 429(41.37%) < 0.001 *** Urban 608(58.63%)".
- Marriage: "Currently not in marriage 174(16.78%) 0.008 Currently in marriage 863(83.22%)".
- Number of children: "0 64(6.17%) < 0.001 *** 1 409(39.44%) 2 383(36.93%) ≥ 3 181(17.45%)".
- Obesity: "Yes 439(42.33%) 0.038 * No 598(57.67%)".

The abstract and the Results text repeat several of these values. The Results text gives 55.26% male, 44.74% female, 46.48%, 41.27% and 12.25% for the age groups, 41.37% rural, 83.22% married and 42.33% obese, and all agree with Table 1. The Results text also gives the means and SDs of HR QoL (0.886, 0.167), Conscientiousness (7.208, 1.609), self-efficacy (20.607, 5.101), medication adherence (5.699, 2.198) and education (10.527, 4.912), and these agree with the table.

## Deterministic Forensic Verification

Six `contingency` checks were run, one per independent Table 1 block. Each block has its counts summed and its percentages recomputed as count divided by 1,037 and rounded to two decimals. Printed counts are the table's own values. The denominator 1,037 is the printed sample size. Derived values are the recomputed percentages, which were all computed by this audit.

- Age (482, 428, 127): sum 1,037. Recomputed 46.48, 41.27, 12.25. Pass.
- Gender (464, 573): sum 1,037. Recomputed 44.74, 55.26. Pass.
- Household registration (429, 608): sum 1,037. Recomputed 41.37, 58.63. Pass.
- Marriage (174, 863): sum 1,037. Recomputed 16.78, 83.22. Pass.
- Number of children (64, 409, 383, 181): sum 1,037. Recomputed 6.17, 39.44, 36.93, 17.45. Pass.
- Obesity (439, 598): sum 1,037. Recomputed 42.33, 57.67. Pass.

Rows run: 6 contingency blocks. Rows sealed: 6. None misses. No row sits near a rounding boundary; the closest is gender, where 573/1,037 = 55.2555 rounds to 55.26 with no slack.

Rows run but not sealed (derived by hand, no kernel mode):

- Table 2 and Table 3 confidence intervals. Each printed coefficient lies at the midpoint of its CI within rounding in every row checked. This is not a sealed test, because the kernel does not treat regression CI containment as substantive without a standard error or t statistic.
- Table 2 stars against CIs. The stars are consistent with the CIs in every row checked, but the kernel has no mode for it. Neuroticism to HR QoL in Table 3 (-0.007 *, CI -0.014 to -0.000) lies at the p = 0.05 boundary and cannot be decided from a bootstrap CI.
- Table 1 p values for covariates. No test statistic is printed, so none of them can be recomputed. The footnote says that chi-square results are given for dummy variables; only the p values are printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check failed, so no counterfactual value is needed. The one printed value that could not be reproduced from its printed inputs is the RMSEA, discussed under the falsification section. Its recomputed value is 0.0098 from the printed chi-square of 467.65, df of 425 and N of 1,037. Printed RMSEA is 0.002. For 0.002 to follow from the standard formula, the chi-square would need to be near 426.8 (derived). The paper does not say which chi-square the RMSEA used, so the gap is not sealed.

## Falsification Checks & Alternative Explanations

The six sealed blocks were checked for the one alternative that could change them: a different denominator. The printed sample of 1,037 is also the sum of every block, so the denominator is internally consistent. The age block was also checked against the Abstract's "1,037 patients aged 45 and older" and the Methods' 1,037 analytic sample. All agree.

The RMSEA was checked under the alternative that the value uses the sample size N rather than N - 1. That gives 0.0098 as well, so the mismatch does not depend on that choice. The paper uses robust standard errors (Table 3 footnote) and bootstrapping, so the RMSEA may have been computed from an unprinted robust chi-square. Because the paper does not state which chi-square it used, the RMSEA is listed as unsealed.

Bootstrap sizes: the Methods give 500 resamples for the SEM coefficients and 1,000 resamples for the indirect-effect significance. The two statements address different quantities, and the paper does not say whether they refer to one analysis, so the pair is listed as unsealed.

Sample flow: the Methods give 11,031 in the source file, then 3,365 aged 45 and older, then 2,046 with chronic disease, then 1,037 analysed. The 1,009 excluded between the last two steps are not broken down, so this cannot be tested as a partition. The cached text does not state the exclusion reasons.

## Limitations & Scope of Verdict

The verdict covers the six Table 1 count-and-percentage blocks only, which reproduce exactly. It does not assess the regression results in Table 2, the SEM path coefficients in Table 3, the fit indices, the mediation conclusions or the robustness of the bootstrap. No kernel mode covers those quantities, and the statements about them above are derived or unsealed.

The supplement (Table S4) was not in the cache and was not read. Figures were not used. Two points stay outside the verdict: whether the robust-estimation chi-square was used for the RMSEA, and which bootstrap size applied where. The author would need to supply those, and they are the stated reasons for not sealing.

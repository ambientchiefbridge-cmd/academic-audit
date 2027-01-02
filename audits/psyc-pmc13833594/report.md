# Audit Report: The value of finding your value: associations among autistic employee experiences of identity and well-being.

- Work ID: `psyc-pmc13833594`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1831416`
- PMCID: `PMC13833594`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13833594` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13833594&retmode=xml` (SHA-256: `782d87d7aab529a3d466ae2da7a913c1cbcfdbfa37e4e307b6ed06563c64e2a1`)

The target is a cross-sectional survey and daily-diary study. The Method section states that 55 full-time working adults who identified as autistic were enrolled (Eligible participants (N = 55)), and the cross-sectional survey was completed by that same group. Table 1 prints means, standard deviations and 55 pairwise correlations with 95% confidence intervals for 11 variables. Table 2 prints seven variables as within-person correlations (lower triangle) and between-person correlations (upper triangle), with means and standard deviations, and prints no sample size and no significance marks. The cached source is the PMC JATS full text. No supplementary files were present in the cached source, so none were checked. No trial registration applies, since the article is a cross-sectional survey. The automated pre-screen flagged no retraction, expression of concern or prior public scrutiny. The reference retraction lookup returned an HTTP 429 response and did not complete, so the retraction status of cited references was not checked.

## Audited Claims & Verbatim Quotes

The sample size and the significance convention were quoted from the source. The Method section reads "Eligible participants ( N = 55)". The Table 1 caption reads "Means, standard deviations, and correlations with confidence intervals." and its footnote reads "* indicates p < 0.05. ** indicates p < 0.01."

The ten Table 1 cells sealed as checks are quoted as printed: `0.47** [0.23, 0.65]` (Ability valued with Autism advantage), `-0.35** [-0.56, -0.09]` (Disability with Ability valued), `-0.33* [-0.55, -0.08]` (Social support with Disability), `-0.58** [-0.73, -0.37]` (Perceived stress with Ability valued), `0.37** [0.12, 0.58]` (Stress (DASS) with Disability), `-0.68** [-0.80, -0.50]` (Depression (CESD) with Social support), `0.71** [0.55, 0.82]` (Depression (CESD) with Stress (DASS)), `-0.28* [-0.51, -0.01]` (Cognitive interference with Autism advantage), `0.30* [0.03, 0.52]` (Cognitive interference with Disability), and `0.58** [0.37, 0.73]` (Cognitive interference with Anxiety (DASS)).

The Table 2 footnote reads "The upper triangle contains between-person correlations. The lower triangle contains within-person correlations." The Results text refers to it as "(see Table 2 for bivariate associations)".

Three Results p values are not in decimal form: "(b = -0.06, p = 629)" for fatigue and "(b = -0.55, p = 058)" for interference, both at the between-person level, and "(ab = 0.97, p = 015)" for the indirect path from disability belief to fatigue.

## Deterministic Forensic Verification

Table 1 was run through the nhst correlation test with n = 55, so df = 53, two tails, and the printed correlation allowed to vary by plus or minus 0.005. Starred cells were tested against their printed threshold (0.01 for two stars, 0.05 for one star) with a less-than operator. Unstarred cells were tested against 0.05 with a greater-than-or-equal operator. All 55 of 55 correlations were consistent with their printed star level. Ten of those rows were sealed, which is the cap of 10 passing rows per table and check type: r21, r32, r43, r52, r63, r94, r96, r111, r113 and r117. Seven carry two stars and three carry one star. The recomputed two-tailed values, with the range across rounding of r, are as follows.

| Cell (row with column) | Printed r | Stars | t (df 53) | Two-tailed p | p across rounding of r |
| --- | --- | --- | --- | --- | --- |
| Ability valued with Autism advantage | 0.47 | ** | 3.876 | 0.000294 | 0.000248 to 0.000348 |
| Disability with Ability valued | -0.35 | ** | -2.720 | 0.00881 | 0.00783 to 0.00989 |
| Social support with Disability | -0.33 | * | -2.545 | 0.01387 | 0.01242 to 0.01548 |
| Perceived stress with Ability valued | -0.58 | ** | -5.183 | 0.0000035 | 0.0000027 to 0.0000044 |
| Stress (DASS) with Disability | 0.37 | ** | 2.899 | 0.00543 | 0.00479 to 0.00614 |
| Depression (CESD) with Social support | -0.68 | ** | -6.752 | 0.0000000113 | 0.0000000080 to 0.0000000159 |
| Depression (CESD) with Stress (DASS) | 0.71 | ** | 7.340 | 0.0000000013 | 0.0000000009 to 0.0000000019 |
| Cognitive interference with Autism advantage | -0.28 | * | -2.123 | 0.03841 | 0.03494 to 0.04216 |
| Cognitive interference with Disability | 0.30 | * | 2.289 | 0.02606 | 0.02356 to 0.02878 |
| Cognitive interference with Anxiety (DASS) | 0.58 | ** | 5.183 | 0.0000035 | 0.0000027 to 0.0000044 |

The remaining 45 Table 1 correlations were run through the same kernel and are consistent with their printed stars, but they are not sealed individually because of the cap. Their printed star levels are reproduced at n = 55.

The Table 1 confidence intervals were also tested. All 55 printed pairs reproduce under the Fisher z method at n = 55 for some value of r within the printed rounding, and 34 of 55 reproduce exactly at the printed r. This supports n = 55 and a Pearson-type correlation. Interval containment is not counted as a substantive check because no standard error is printed.

Table 2 was run through the correlation-matrix kernel in positive-semidefinite feasibility mode, at three decimals, once for each triangle. The within-person triangle, which the footnote assigns to the lower triangle, is infeasible and is sealed as chk-t2-within-psd (tier 2). Its smallest eigenvalue is -0.518, and the most favourable value inside the rounding box is still -0.517. Four 3x3 subsets are impossible inside the rounding box. The largest determinant allowed by the rounding box is negative in each case: positive mood, vitality and fatigue (printed r 0.687, -0.607, 0.785) gives -1.108; negative affect, vitality and fatigue (-0.537, 0.496, 0.785) gives -0.566; interference, vitality and fatigue (-0.559, 0.521, 0.785) gives -0.654; and vitality, fatigue and effort (0.785, -0.364, 0.340) gives -0.056. All four contain the vitality and fatigue pair. The between-person triangle, which the footnote assigns to the upper triangle, is feasible, with a smallest eigenvalue of 0.0244. Neither Table 2 triangle could be tested for significance, because no sample size or standard error is printed.

Counts for this audit are as follows. Table 1 rows run through the nhst kernel: 55. Table 1 rows consistent with their printed star level: 55. Table 1 rows sealed: 10. Table 2 matrix checks run: 2, with 1 feasible and 1 infeasible. Sealed checks in total: 11, of which 10 pass (Table 1) and 1 fails (Table 2, within-person).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed star levels follow from the printed correlations together with n = 55. Each sealed cell would show a different star level only if the sample size or the tails were different. Every two-star row stays below 0.0099 across the full rounding range of r, and every one-star row (r43, r111 and r113) stays between 0.012 and 0.042 across that range. The one-tailed p values are half the two-tailed values, which keeps every sealed cell on the same star side.

The one near-threshold cell is Stress (DASS) with Autism advantage, printed r = -0.27 with one star. At n = 55 its two-tailed p is 0.0462. Across the rounding of r, p runs from 0.0422 to 0.0506, so the one-star level holds for only part of that interval. For r = -0.27 the one-star level requires n of at least 54. For r = -0.265 it requires n of at least 56. This cell was run through the kernel and passes, but it was not sealed because its star level depends on unrounded r.

For the Table 2 within-person triangle, the printed mood correlations (0.687 and -0.607) allow a vitality and fatigue correlation only between -0.994 and 0.160 on common data. The printed value is 0.785. Changing that one cell to -0.785 and keeping the other twenty values as printed gives a smallest eigenvalue of 0.191, so the matrix becomes feasible. The printed value is therefore consistent with a missing minus sign. The between-person correlation of the same two variables is printed as -0.422.

## Falsification Checks & Alternative Explanations

The test form for Table 1 is not named in the paper. A two-tailed Pearson test was assumed. The confidence intervals reproduce under the Fisher z method at n = 55, which supports that choice. A rank-based test would give different p values and was not tested. The one-tailed alternative was also computed: it halves each p value and does not move any sealed cell across its printed threshold.

The Table 2 within-person failure is not explained by rounding: the largest determinant the rounding box allows is negative for every impossible subset. Pairwise deletion is the one way in which genuine correlations can fail this test, because each pair then rests on different observations. The paper states no missing daily reports, no pairwise deletion and no sample size per pair; the seven variables come from the same daily survey, and the Methods name maximum likelihood estimation. The gap is also large, 0.625 above the highest feasible value. The Results text calls the values "bivariate associations", and bivariate correlations computed on the same observations must still form a feasible matrix. The check is sealed on that basis.

The Table 1 column header row reads 1 to 8, 10 and 11 over ten correlation columns. Each row carries one fewer correlation than its row number, and row 11 carries ten values, so the column headed 10 holds the correlations for variable 9 and the column headed 11 holds those for variable 10. No kernel checks column labels, so this is listed as a labelling discrepancy and not sealed. The row labelled Social support carries an asterisk with no footnote to explain it. That is also noted and not scored.

The Results p values printed as "p = 629", "p = 058" and "p = 015" most likely read as 0.629, 0.058 and 0.015. No standard error is printed alongside them, so the coefficient and p pairs cannot be recomputed and none is sealed.

The Results text and the Table 1 signs and star levels agree on the main directions. The disability belief is associated with more stress, anxiety, depressive symptoms and cognitive interference, and social support is associated with less of each. Fatigue is not mentioned for disability, and Table 1 shows no star for that cell, so there is no conflict.

The sample composition sums to 55 in each category: women, men, no response, multiple genders and non-binary (24 + 20 + 7 + 2 + 2); race (45 + 4 + 3 + 2 + 1); employment (52 + 3); and health-condition responses (53 + 1 + 1). The 49 percent who considered autism a disability correspond to 27 of 55 (49.1 percent), which matches the Disability mean of 0.49 in Table 1. The binary means of 0.49 and standard deviations of 0.50 for Autism advantage and Disability are also consistent with 27 of 55. These count-level checks are recorded as explained and are not sealed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one check, the within-person matrix in Table 2. The ten sealed Table 1 checks reproduce. The failing cell is a correlation between two outcome variables; it is not one of the multilevel coefficients on which the conclusions rest, so its impact is marked as not affecting the headline. The verdict does not cover the Table 1 header labels or the three p values printed without a decimal point.

The Table 2 means, standard deviations and the multilevel coefficients and p values in the Results text cannot be tested, because the paper prints no standard errors, no sample size for the daily variables and no model specification beyond the software and estimation method. Only the cross-sectional Table 1 correlations have a printed sample size.

The analysis used the cached JATS full text. The PDF was not examined, and the table layout was taken from the XML, where the column header labels are as shown above. No raw data, analysis code or supplement was retrieved, so those could not be checked. The reference retraction lookup did not complete, so cited works were not checked for retraction or correction.

The ten sealed rows are a subset of the 55 Table 1 correlations. The remaining 45 were consistent with their printed stars in the kernel run but are not individually sealed. The sealed checks depend on the two-tailed Pearson assumption, on n = 55 from the Method section, and on the printed two-decimal correlations. Under those assumptions, the Table 1 star levels reproduce.

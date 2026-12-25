# Audit Report: School belonging mediates the association between negative school climate and depressive symptoms among Chinese adolescents: a national population-based longitudinal study

- Work ID: `educ-pmc11160120`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1368451`
- PMCID: `PMC11160120`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11160120` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11160120&retmode=xml` (SHA-256: `a34f734ead0ad93532e5bac16db5182e1d092f698f1545c43d28d2899668b5fb`)

The target is a cross-lagged panel study by Yin, Su and Li (published 2024-05-24, received 2024-01-10, accepted 2024-04-25). It uses waves 2013 (T1) and 2014 (T2) of the China Education Panel Survey. The printed analytic sample is 7,049 students, drawn from 7,797 students at baseline, a retention figure the paper prints as 90.4%. The cached source contains the article text, three tables and two figures. Supplementary Table S1 (administrator characteristics) was not in the cached package. Precheck flagged no retracted reference and no Crossref update. Its reference-integrity lookup returned HTTP 400, so no reference was checked.

## Audited Claims & Verbatim Quotes

The audited printed values are the Table 1 participant counts and percentages, the Table 2 correlation p-values, the Table 3 path coefficients, standard errors, bootstrap intervals and p-values, and the mediation product reported in the abstract and Results 3.3. The sample statement is quoted from Methods 2.1: "Ultimately, 7,049 participants were included in the study and the exact retention rate of the sample was 90.4%." The Table 1 sex and residence rows are quoted as "Male 3,607 (51.2) Female 3,442 (48.8)" and "Urban 3,433 (48.7) Rural 3,616 (51.3)". The economic-level row is quoted as "Low 757 (10.7) Medium 5,287 (75.0) High 1,005 (14.3)". Every quote used in a check was taken with `routine.py desk quote` and anchored to the cached JATS XML. Figure 2, the path diagram, was not used as a source for any value.

## Deterministic Forensic Verification

Rows run: six Table 1 variables (ten two-category cells and three economic-level cells, thirteen printed counts and thirteen printed percentages); fifteen Table 2 coefficients with their fifteen printed p-values; nine Table 3 paths; and one mediation product. Rows sealed: two checks, `chk-1` and `chk-2`, both `contingency`. Both verify as printed.

Check `chk-1` treats the five two-category Table 1 variables (sex, residence, siblings, father's education and mother's education) as five rows of a 5 by 2 table. Each row sums to the printed N of 7,049, which is printed in Results 3.1. Each of the ten printed percentages was recomputed as count divided by 7,049 and rounded to one decimal. The results were 51.2, 48.8, 48.7, 51.3, 55.0, 45.0, 60.8, 39.2, 67.6 and 32.4, which match the printed values. These are derived values, not printed ones, except for the counts and the N.

Check `chk-2` treats the family economic level as a 1 by 3 table. The counts are 757, 5,287 and 1,005, which sum to 7,049. The recomputed percentages are 10.7, 75.0 and 14.3, which match the printed values.

Rows run but not sealed. The two numeric Table 2 p-values are for r = 0.036 (printed p = 0.003) and r = 0.037 (printed p = 0.002). The kernel r-test needs df = N - 2. The printed N has a comma and no operand in the sources can carry the digits 7049, so the df could not be bound. Hand recomputation at n = 7,049 gives p = 0.00250 and p = 0.00189. The first sits on the rounding boundary of 0.0025, so it is listed as near a threshold. The thirteen remaining Table 2 entries print p < 0.001; recomputation gives p below 0.001 for each, the largest being about 1.8e-5, for r = 0.051 (the smallest |r| carrying that label).

Table 3 was not sealed. The paper states that its intervals are bootstrap bias-corrected intervals and does not state how p-values were obtained. Wald intervals and p-values were therefore computed from the printed standard errors only as a reference. The reference values are: path 1 (0.252, SE 0.011) Wald CI 0.230 to 0.274 against printed 0.229 to 0.274; path 2 (0.342, SE 0.013) Wald CI 0.317 to 0.367 against printed 0.318 to 0.367; path 3 (0.371, SE 0.014) Wald CI 0.344 to 0.398 against printed 0.343 to 0.397; path 4 (-0.089, SE 0.011) Wald CI -0.111 to -0.067 against printed -0.111 to -0.067; path 5 (0.032, SE 0.011) Wald CI 0.010 to 0.054 against printed 0.012 to 0.054; path 6 (-0.045, SE 0.012) Wald CI -0.069 to -0.022 against printed -0.069 to -0.021; path 7 (-0.025, SE 0.012) Wald CI -0.049 to -0.002 against printed -0.050 to -0.001; path 8 (0.017, SE 0.013) Wald CI -0.009 to 0.043 against printed -0.010 to 0.042; path 9 (-0.072, SE 0.013) Wald CI -0.098 to -0.047 against printed -0.096 to -0.047.

Rows near a threshold or with a divergence from the reference. Path 5 (beta 0.032, printed p = 0.002) has a Wald p of 0.0036 and a printed lower CI bound of 0.012 against a Wald bound of 0.010. Path 7 (beta -0.025, printed p = 0.045) has a Wald p of 0.037, and its printed upper CI bound of -0.001 is close to zero. Paths 1, 3 and 9 print p = 0.001 where the printed SE gives |z| between about 5.5 and 26.5, so the printed p is not the SE-based p. These rows are not sealed because the bootstrap method is not stated.

The mediation product is the printed beta of path 4 times the printed beta of path 7, which is 0.00223 and prints as 0.002. This is consistent. The printed interval 0.001 to 0.005 and p = 0.041 depend on the bootstrap, so they were not sealed.

Claim-to-table consistency. The Results 3.1 and 3.2 text values (means and SDs of the four constructs, sample size, and the r values of -0.138, 0.066 and -0.154) match Tables 1 and 2 as printed. Those matches are reading comparisons and are not counted as sealed checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed Table 1 percentages reproduce only for denominators near the printed N. For the sex count of 3,607 to print 51.2, the denominator must lie between 7,039 and 7,051 (derived by enumeration over integer denominators). For the economic count of 5,287 to print 75.0, the denominator must lie between 7,045 and 7,054. For the economic count of 757 to print 10.7, it must lie between 7,042 and 7,107. The printed N of 7,049 falls inside all three intervals. The Methods report 7,797 students at baseline; a denominator of 7,797 would print 46.3% for the sex count of 3,607 rather than 51.2%, so the printed percentages do not match the baseline figure.

For the Table 2 p-values, the printed p = 0.003 for r = 0.036 requires an effective n between 6,578 and 7,050 (derived by enumeration). At n = 7,797 the same r would give p = 0.0015, which would print as 0.001. The printed value is therefore consistent with a listwise N at or below 7,050, and not with the baseline N. The printed p = 0.002 for r = 0.037 requires n between 6,675 and 7,359. Both results match a sample near 7,049.

The mediation claim is sensitive to the bootstrap, not to the rounding of the printed coefficients. Rounding each of the two printed coefficients by half a unit in the third decimal moves the product between 0.00217 and 0.00228 (derived by enumerating the corners of the rounding intervals), which still prints as 0.002. The printed interval of 0.001 to 0.005 cannot be tightened from the printed values without the bootstrap distribution.

## Falsification Checks & Alternative Explanations

Alternative denominators. Table 1 percentages were tested against the printed N of 7,049 and against the baseline N of 7,797. Only 7,049 reproduces the printed percentages. This rules out the baseline denominator for Table 1, but it does not rule out a subsample that also happens to total 7,049.

Alternative correlation sample. A pairwise N larger than 7,050 would move the Table 2 p-values below their printed values. The Methods state that participants with missing data on the study variables were excluded (Methods 2.1). The printed p-values for the two numeric correlations are therefore most consistent with the listwise sample of 7,049.

Alternative bootstrap p-value. The Table 3 p-values may follow the bootstrap percentile distribution rather than a Wald test. Under that reading the Wald differences listed above are expected and do not show a discrepancy. This is why the Table 3 rows were not sealed as findings.

Methods quote for every sealed check: "Ultimately, 7,049 participants were included in the study and the exact retention rate of the sample was 90.4%." Neither sealed check needed a re-run under an alternative denominator, because the printed percentages reproduce under the printed N.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with two sealed checks, which is the minimum the runbook accepts. Both checks cover Table 1 counts and percentages only. The Table 2 p-values and every Table 3 value were not sealed, so the verdict makes no claim about the regression model, the fit indices (CFI 0.994, TLI 0.971, RMSEA 0.021, SRMR 0.014), the mediation product's interval, or the causal reading of the model. Those values depend on raw data, which the paper states are not readily available, and on bootstrap details that are not printed.

The Supplementary Table S1 was not in the cached source and was not checked. Figure 2 was not used. No value was read from a figure image. Derived values in this report are the recomputed percentages, the sums, the Wald reference intervals and the sensitivity bounds; printed values are the counts, percentages, coefficients, standard errors, intervals and p-values quoted above. The reference-integrity lookup did not run, so no cited work was checked for retraction.

The verdict is limited to the printed values. It does not assess the validity of the school-climate measure, which is administrator-reported with eight items, or the scoring of the belonging and depression scales. It does not assess whether the cross-lagged design supports the mediation reading.

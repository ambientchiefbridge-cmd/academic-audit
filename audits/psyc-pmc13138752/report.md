# Audit Report: Understanding why people value working from home or hybrid workplace flexibility a study of preferences during the COVID-19 pandemic.

- Work ID: `psyc-pmc13138752`
- Track: `psychology`
- DOI: `10.1371/journal.pone.0348206`
- PMCID: `PMC13138752`
- Journal: PLOS ONE (2026)

## Target Work & Canonical Source Anchors

The audited article is an online survey of 751 US residents fielded between November 30 and December 8, 2021. Of these, 435 respondents were employed and answered the work-location and best-worst scaling questions. The article reports a best-worst scaling experiment (random-parameter and latent class models), a latent class demographic table, and a seemingly unrelated regression of personal-care behaviour changes.

The canonical source is the PMC JATS XML for PMC13138752 (source identifier `pmc_pmc13138752`). The article prints six tables (Tables 1 to 6). Table 1 defines regions, Table 2 gives the sample demographics against the US Census, Table 3 gives spending changes, Table 4 gives the best-worst models, Table 5 gives latent class demographics, and Table 6 gives the seemingly unrelated regression. The article has no figures in the cached text. The article's supporting files (questionnaire, dataset and checklist) were not downloaded. The article names no trial registration, so no registry record applies.

## Audited Claims & Verbatim Quotes

The Results state that 751 respondents completed the survey and that the sample closely matched the US Census except for the 25 to 34 age group (14% in the sample, 18% in the census). The latent class results state that four classes were retained, and Table 5 gives class sizes of 64, 43, 52 and 244. The Methods state that only respondents assigned to their highest-probability class by a difference of at least 50% were kept for the class tables, and Table 5's footnote says the same.

The class-demographic table states in its footnote that "The percentage of respondents in a particular demographic category were statistically compared across classes", and the printed class sizes sit in its header. Two printed cells were sealed as discrepancies: the class 1 Northeast residence percentage (24%, class size 64) and the class 2 attended-college-without-degree percentage (25%, class size 43).

Table 6 prints each coefficient with its standard error in parentheses and stars. Its footnote reads "Statistically significant at the *0.01 level, **0.05 level, *** < 0.001." The Results state that "Being a member of class 3 (balancing responsibilities, reduce exposure, and intermingling) decreased the likelihood the respondent showered less." The matching Table 6 cell is -0.028 with one star and a standard error of 0.056.

## Deterministic Forensic Verification

The kernel was run on two percentages and five regression cells. The percentages were run each as a GRIM check with class size as the sample size and the printed percentage as a proportion, and both returned ARITHMETIC_IMPOSSIBILITY. Both are sealed as FINDING_CONFIRMED. The five regression cells are described below.

The feasibility test used for every percentage without counts was run on 155 printed values: 104 values in Table 5 (26 rows in each of four class columns) and 51 values in Table 2 (44 demographic values at N = 751 and N = 435, plus seven living-situation values at N = 751). Of these, 153 values passed and 2 failed. Run count: 155. Passed: 153. Failed: 2. Sealed: 2 (both failing values, as kernel checks). The passing values are recorded in the examination inventory as feasible at the printed N.

Block-level arithmetic was also run. Every demographic block in Table 2 sums to 99 to 101, which is within rounding for blocks of four to six categories. In Table 5 every demographic block sums to 99 to 101 in each class column. Two blocks do not close at their printed class size: the region block for class 1 (printed sum 101) and the education block for class 2. Both failures come from the same two printed values that were sealed, so they add no separate finding.

The latent class preference shares in Table 4 sum to 100 in classes 1, 3 and 4 and to 101 in class 2, within rounding. The RPL preference shares sum to 100, and each printed share lies inside its printed confidence interval (for example 10% with interval 9 to 11, and 17% with interval 15 to 18).

Table 6 was tested by dividing each coefficient by its standard error and comparing the two-sided p, over the full rounding range of both values, with the level given by the star. A normal reference was used because N is 435; any t reference gives a larger p. Each of the 19 two-star and three-star cells agrees with its level. All five one-star cells return REGRESSION_CI_STAT_IMPOSSIBILITY against the printed 0.01 level and are sealed:

| Table 6 cell | Coefficient (SE) | p range |
| --- | --- | --- |
| First Class 3, showers less | -0.028 (0.056) | 0.61 to 0.63 |
| Spends less on makeup, less time on personal care | 0.092 (0.049) | 0.057 to 0.064 |
| Spends more on casual clothing, less time on appearance | 0.080 (0.047) | 0.083 to 0.094 |
| Spends less on professional clothes, cares less about clothes | 0.071 (0.039) | 0.063 to 0.074 |
| Constant, less time on personal care | 0.170 (0.096) | 0.074 to 0.079 |

The last four would meet a 0.1 level, so a footnote misprint (0.01 for 0.1) would explain them. It does not explain the first cell, whose coefficient is half its standard error.

The latent class shares in Table 4 were also recomputed by hand from the printed class coefficients, with the intermingle attribute at zero. All 32 agree with the printed whole percentages.

The text's demographic comparisons were checked against the printed significance letters in Table 5. Two comparisons are not supported by the printed letters, as listed under the limitations below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the class 1 Northeast value, the printed class size of 64 allows counts of 15 (23.44%, rounds to 23) and 16 (25.00%, rounds to 25), and no count rounds to 24. Testing every smaller base from 1 to 64 on the same column gives no base that reproduces all printed values of class 1, so a smaller class size does not explain the printed 24%. The four region percentages for class 1 must partition 64 respondents. The other three printed values fix the counts at 22, 15 and 13, which leaves 14 respondents for the Northeast, or 21.9%, printed as 22. The implied count is therefore 14 under the partition and 15 under the printed percentage alone. Both readings make 24 impossible.

For the class 2 education value, the printed class size of 43 allows counts of 10 (23.26%, rounds to 23) and 11 (25.58%, rounds to 26), and no count rounds to 25. Testing every smaller base from 1 to 43 on the class 2 column gives no base that reproduces the other printed values, and the closest alternatives (40 and 42) leave eleven or more of them unreproduced. The five education rows must partition 43 respondents. The other four printed values fix the counts at 2, 10, 15 and 5, a total of 32, leaving 11 respondents, which is 25.58% and prints as 26. The block therefore closes if this one printed value reads 26 instead of 25, a change of one digit.

Taken alone, the education block comes close at one smaller base, 40 (counts 2, 9, 10, 14 and 5). That base needs 22.5 rounded up to 23 and 12.5 rounded down to 12, so no single rounding rule fits it, and it would mean three class 2 respondents gave no education answer. The paper prints 43 for the column and states no missing answers, and the age, income and region blocks of class 2 fit only 43. For class 1, no base from 1 to 64 fits the four region percentages.

No weights, adjustments or averaging are described for Table 5. The Methods describe a quota-targeted sample and do not describe survey weights for the class tables.

## Falsification Checks & Alternative Explanations

The required falsification fields for ARITHMETIC_IMPOSSIBILITY were completed for both checks: each percentage is a mean of one 0/1 indicator per respondent (items per score 1), the footnote sentence defining the percentages as shares of respondents in each class is quoted, and the sample is described as unweighted in the sense that no weights are stated.

Alternative explanations considered for each sealed cell were: a smaller class size (ruled out by the other printed values of the same column), a different block partition (ruled out because the other printed values fix the count), a weighting or adjustment rule (not stated in the paper), and a transcription error in one printed digit (consistent with the class 2 education block, which closes at 26). Neither of these two cells is discussed in the text, so neither changes a reported comparison.

For the class 3 showering cell, the alternatives considered were a 0.1 level for one star, a t reference with few degrees of freedom, and rounding of the two printed values. None gives a p near 0.1. A star or a digit printed in the wrong cell remains possible: the unstarred First Class 2 cell directly above, -0.112 (0.062), has p of about 0.07. The paper does not resolve this, and its text states the class 3 result as an effect.

Statements in the text that the printed significance letters do not support are recorded as unsealed. The text says that class 2 had a higher share working from home sometimes than class 3, but the letters for that row give both classes the shared letter b, which marks them as not different. The text says that class 3 had a higher share aged 25 to 34 than class 2, but the letters give both classes the shared letter a. The text's reference to the 35 to 44 and 45 to 54 age groups as higher for classes 1 and 3 is not marked by any printed letter difference in the 35 to 44 row. These statements cannot be tested by the kernel because the counts behind the letters are not printed.

The Table 4 footnote gives both three stars and one star as 1% significance. Table 4 prints standard deviations of the random parameters rather than standard errors, and no error term for the class coefficients, so its stars cannot be tested by any kernel check.

## Limitations & Scope of Verdict

This audit covers the arithmetic of the printed percentages and blocks in the cached XML text of Tables 2 and 5, and the block and interval arithmetic in Table 4. It also covers the stars of Table 6 against the printed coefficients and standard errors. It does not test the random-parameter preference shares or refit the latent class model or the regressions, because the choice data and survey records were not used. It does not test Table 3, whose rows print percentages without counts at a large sample size. It does not test the supporting questionnaire or dataset, which were not downloaded.

The verdict is limited to the seven sealed cells. One of them, the class 3 showering coefficient, supports a sentence in the Results, and that sentence is not supported by the printed numbers. The main preference rankings and the links with having children and working from home rest on other cells that reproduce. The verdict does not extend to the survey design, the sampling quality, or the model specification.

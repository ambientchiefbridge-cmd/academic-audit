# Audit Report: Online risk exposure and anxiety among college students in China: the chain mediating role of negative attribution and interpersonal security

- Work ID: `educ-pmc11922264`
- Track: `educ` (education and psychology survey analysis)
- DOI: `10.1371/journal.pone.0319700`
- PMCID: `PMC11922264`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The target is a cross-sectional online survey of Chinese college students (PLOS ONE, 2025) that reports a stepwise regression, a Pearson correlation matrix, and a structural equation mediation model. The canonical source is the PMC JATS XML record, registered as source `pmc_pmc11922264` with SHA-256 `a8e9758147eea3002c84dbafa7d48fb8066814aff6b28037a72e38b5732140b6`. The Methods state that data were collected online in April 2023 from 986 usable questionnaires, after 64 were excluded for careless responding, and that 64.6% of the sample was female.

The precheck parsed three tables and two figures. It found one supplement file, which is the Supporting information S1 minimal dataset. That file was not retrieved and was not used in this audit. The precheck also listed one handling editor and one funding group with no linked trial registration. Crossref metadata links a PLOS ONE correction (DOI `10.1371/journal.pone.0322421`) to this article. The correction text was not retrieved.

## Audited Claims & Verbatim Quotes

Five checks were submitted. They cover the Table 1 correlation matrix, two stepwise models from Table 2, the age summary by sex in the Methods, and the RMSEA column in Table 3. The Table 2 rows were extracted with the quote tool. The Methods sentence that describes the sex-specific age summary is quoted as follows: "The sample consisted of both male ( n = 349, 35.40%, M age = 19.44, SD = 1.25) and female ( n = 637, 64.60%, M age = 19.88, SD = 0.81) participants". The Table 1 caption reads "Descriptive statistics and Pearson's correlation coefficient (N = 986)".

The abstract's mediation percentages (41.16%, 20.47%, and 4.65%) were compared with the Table 3 Model 5 rows. They match the printed values, and the direct-effect share of 33.95% in the Results also matches Table 3.

## Deterministic Forensic Verification

Check 1 tests whether the 12 by 12 printed correlation matrix (3-decimal entries, from Table 1) is positive semi-definite within rounding. The matrix is symmetric. Its smallest eigenvalue, computed by me, is -0.00023. A search over off-diagonal entries within their rounding intervals of plus or minus 0.0005 found a positive semi-definite matrix with the largest single-entry change of 0.00013. The matrix is therefore feasible within rounding.

Check 2 recomputes the stepwise model L2 (outcome anxiety; predictors cyberbullying and exposure to explicit content) from the Table 1 correlations. The derived standardized coefficients are 0.2843 for cyberbullying and 0.2305 for explicit content, with derived R-squared 0.20657. The printed values are 0.284, 0.230, and 0.206. Sampling the rounding intervals of all correlations gave ranges of 0.2832 to 0.2854, 0.2293 to 0.2317, and 0.20602 to 0.20713, which contain the printed values.

Check 3 recomputes model L4 with four predictors (cyberbullying, explicit content, information breaches, and online sexual solicitations). The derived coefficients are 0.0789, 0.1870, 0.2037, and 0.1236, with derived R-squared 0.23512. The printed values are 0.078, 0.186, 0.204, 0.125, and 0.235. The sampled rounding ranges contain each printed value.

Check 4 tests the sex-subgroup summary. The subgroup counts sum to 986. The derived weighted mean is 19.7243, against the printed total mean of 19.73, which lies within the two-decimal rounding tolerance. The derived pooled SD from the within and between sums of squares is 1.0099, against the printed 1.01.

Check 5 recomputes the RMSEA for Model 5 as the square root of (chi-square over df minus 1, divided by N minus 1). The df is not printed. The chi-square over df ratio of 3.949 was entered with df set to 1. This substitution does not change the result, because the RMSEA depends on the ratio and N. The derived value is 0.05472, against the printed 0.055.

The RMSEA values for Models 1 to 4 were also recomputed in the same way. Derived values are 0.0707, 0.0660, 0.0620, 0.0631, and 0.0750. Printed values are 0.071, 0.066, 0.062, 0.063, and 0.075. All agree at three decimals.

Printed values in this section are the table entries and Methods numbers. Derived values are eigenvalues, recomputed coefficients, weighted means, pooled SDs, and RMSEA values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mediation percentages in Table 3 are shares of the total effect. For a complete decomposition into a direct path and its indirect paths, the printed shares of each model should sum to 100 within two-decimal rounding. Model 2 meets this (54.98 + 45.02 = 100.00). The other models do not. Model 2a sums to 99.77, Model 3 to 99.76, Model 4 to 100.29, and Model 5 to 100.23.

The discrepancy can be described in terms of the inferred denominators. For Model 5, the four printed shares each match a common denominator of about 0.430, but the four printed path coefficients (0.146, 0.177, 0.088, and 0.020) sum to 0.431. For Model 4, the printed shares match 0.349, while the two path coefficients (0.297 and 0.053) sum to 0.350. For Model 3, the shares match 0.431, while the coefficients (0.279 and 0.151) sum to 0.430. For Model 2a, the shares match 0.436, while the coefficients (0.236 and 0.199) sum to 0.435.

As a counterfactual on the printed numbers: if the four Model 5 shares were exact, they would have to sum to 100, so the printed excess of 0.23 points is not explained by rounding of two-decimal shares, which can move a four-term sum by at most 0.02. The paper's stated percentages therefore cannot all be exact shares of one total. This is a statement about the printed table only.

## Falsification Checks & Alternative Explanations

Each check carries the Methods sentence that defines its procedure as its required falsification field. Three alternatives for the printed values were considered.

First, the correlation coefficients may have been computed on a different sample or with pairwise deletion. The Methods state that 986 usable questionnaires were analyzed. Checks 2 and 3 reproduce the printed coefficients from the printed correlations, so they do not depend on the sample definition. Pairwise missingness is not disclosed, and the printed correlations cannot be tested for it.

Second, the mediation shares may have been computed from unrounded coefficients or from a different total effect. The first explanation is consistent with the individual shares, because each share matches some denominator. It does not account for the sum, because the shares of a complete decomposition sum to 100 by construction. A different total effect would also not account for the sum, unless the total included effects that are not printed.

Third, the grade counts in the Methods may include duplicate or unlisted cases. The Methods list 483 freshmen, 271 sophomores, and 235 juniors. These sum to 989, against 986 usable questionnaires. The printed percentages (48.99, 27.48, and 23.83) each match a denominator of 986, and together they sum to 100.30. No count-sum kernel mode was run for this, because the kernel's subgroup-count logic requires subgroup means, which the grade breakdown does not provide.

The following observations were recorded and not counted as findings.

- The Table 1 header lists 11 column numbers for 12 variables, so the twelfth column has no header.
- The RMSEA values for Models 1 to 4 agree at three decimals with the recomputed values, but the Table 3 df column is absent, which is why Check 5 uses a normalized df.
- The Table 2 column of values for "Exposure to explicit content" begins at L2, which the layout does not label explicitly. The check treats the entries as printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to five checks. Two of them recompute regression coefficients from the printed correlations, one tests positive semi-definiteness of the printed correlation matrix, one tests a sex-subgroup summary, and one tests an RMSEA value. The verdict does not assert that the mediation model is correctly specified or that its fit indices were correctly estimated, because the raw data are not part of the canonical source and the model was not refit.

The S1 minimal dataset and the linked correction were not retrieved. The reference-integrity lookup was not completed for this article. The mediation-share sums and the grade-count sum described above are unresolved against the article and are not asserted here as errors. They would require the raw data, the correction, or the authors' clarification to resolve. The Cronbach alpha values were not tested because item counts and inter-item correlations are not printed.

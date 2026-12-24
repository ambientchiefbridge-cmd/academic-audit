# Audit Report: Salient syllabi: Examining design characteristics of science online courses in higher education

- Work ID: `educ-pmc9632807`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0276839`
- PMCID: `PMC9632807`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2022 study of design characteristics of science online courses in higher education, measured against the course grades of 635 students. The canonical source is the JATS XML full text cached as `PMC9632807_fullText.xml` in the audit cache, with the source snapshot recorded in `source_snapshot.json`. The precheck lists four tables, one figure and three supplement files. The handling editor is Heng Luo. The editorial timeline is received 2021-08-05, accepted 2022-10-15 and published 2022-11-03. No ClinicalTrials.gov identifier appears in the paper, so no registry comparison applies.

Table 1 is a coding rubric. Table 2 gives descriptive counts, percentages, means and standard deviations for N = 635 students (the grade and demographic N values vary between 584 and 635). Table 3 is a 4 by 4 Pearson correlation matrix in lower-triangular form. Table 4 gives two multiple linear regressions of course grades with clustered standard errors and N = 635.

## Audited Claims & Verbatim Quotes

Table 4 states its design in the title: "Multiple linear regression analysis on student grades with clustered standard errors, N = 635." Each coefficient row prints a coefficient, a standard error, a t-statistic and a p-value for Model 1, and the same four values for Model 2 where the variable enters the second model. Table 3 is titled "Pairwise Pearson's correlation of course design characteristics" and prints the correlations Technology with Course organization 0.287, Technology with Learning objectives and alignment 0.228, Technology with Interpersonal interactions 0.039, Course organization with Learning objectives and alignment 0.131, Course organization with Interpersonal interactions 0.308, and Learning objectives and alignment with Interpersonal interactions 0.266.

The claims audited are that each printed t-statistic equals the printed coefficient divided by the printed standard error within rounding, and that the printed correlation matrix is positive semi-definite, so that it could be the correlation matrix of real data.

## Deterministic Forensic Verification

Twenty-three checks were sealed, and all reproduced clean. Twenty-two are regression_consistency checks, one per coefficient row of Table 4. Model 1 contributes 13 rows (intercept, technology, course organization, learning objectives and alignment, interpersonal interactions, female, underrepresented minority, first-generation, low-income, English language learner, SAT or ACT mathematics score, transfer, years enrolled), and Model 2 contributes nine (intercept, female, underrepresented minority, first-generation, low-income, English language learner, SAT or ACT mathematics score, transfer, years enrolled). For each row the kernel compared coefficient over standard error with the printed t-statistic under half-unit rounding of each printed value, and found no mismatch.

The twenty-third check is a correlation_matrix_forensics psd_feasibility check on the 4 by 4 matrix, read from Table 3 at three decimals. Its minimum eigenvalue is 0.534 (eigenvalues 0.534, 0.870, 0.963 and 1.634), so the matrix is positive definite and the kernel returns a clean verdict.

The precheck flagged this matrix as impossible with a minimum eigenvalue of -0.497. That flag is a parsing artifact. The precheck's reconstructed matrix appears to include an extra leading row with an empty variable label and a correlation of 1.0, which is not in the printed table. The flag was not sealed, and the matrix sealed here is the 4 by 4 matrix printed in the table.

Counts run and sealed. Table 4 has 22 coefficient rows with three printed statistics each, and all 22 were sealed. Table 3 has six printed correlations, and the full symmetric matrix was sealed once. Table 2 has six percentage rows with printed N values; each percentage fits a whole-number count at the stated N (female 394 of 634, underrepresented minority 139 of 620, first-generation 260 of 604, low-income 219 of 626, English language learner 219 of 626, transfer 54 of 634). These fits were checked by hand and not sealed, because the paper prints no counts to bind.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No discrepancy was sealed, so no counterfactual value is required to reproduce a printed number. For the regression rows, the rounding box is set by the printed decimals. The coefficient and standard error each carry half a unit of rounding at their printed precision, and the printed t-statistic carries half a unit at its printed precision. Every row's printed t falls inside the range of coefficient over standard error across that box.

For Table 4 p-values, the sensitivity is larger. The paper does not state the degrees of freedom for its clustered standard errors. Under a common t-distribution, no degrees of freedom from 1 to 200, in steps of 0.1, reproduces every printed Model 1 p-value within half a unit of the third decimal. The Technology row alone needs about 10 degrees of freedom to reproduce its printed p-value of 0.482, while the Course organization row needs roughly 8 to 9. The discrepancy depends on the unstated reference distribution, so it is reported here and not sealed.

## Falsification Checks & Alternative Explanations

The t-statistic checks are arithmetic on printed values. They do not depend on the degrees of freedom, the variance estimator or the clustering, so they are not affected by the paper's unstated methods. A clustered variance estimator changes the standard errors, but once those errors are printed, the t-statistic is their ratio to the coefficient, and the check tests that ratio.

For the p-values, the alternatives that remain open are a cluster-based degrees-of-freedom rule (for example, number of clusters minus one), a small-sample correction applied to some coefficients but not others, or a rounding or reporting convention in the table. None is stated in the paper, so none can be confirmed or excluded from the printed values alone. For this reason the p-value discrepancy is not sealed as a finding.

The correlation matrix flag from the precheck was examined by hand. Reading the printed lower triangle directly gives a positive definite matrix, so the flag is not supported by the printed table.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed Table 4 coefficient, standard error and t-statistic triples, and the positive semi-definiteness of the printed Table 3 correlation matrix. It does not assess the study's design, measurement of course design characteristics, causal interpretation, sampling, or whether the regression specification is appropriate.

Not verified: the Table 4 p-values, because the degrees of freedom are not stated; the R-squared values of 0.086 and 0.148, because no F-statistic or degrees of freedom are printed; and the Table 2 means and standard deviations, because the course-grade scale is not stated, so GRIM cannot be applied. Table 1 is a coding rubric with no statistics. The three supplement files and the figure were not opened, and the abstract was not checked against the tables. The verdict is REPRODUCED_CLEAN for the checks listed above and does not extend to the unverified items.

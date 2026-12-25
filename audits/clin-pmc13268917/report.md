# Audit Report: Baseline serum metabolites predict fractures in individuals who were Black and had type 2 diabetes.

- Work ID: `clin-pmc13268917`
- Track: `clinical-trials`
- DOI: `10.3389/fendo.2026.1777636`
- PMCID: `PMC13268917`
- Journal: Frontiers in endocrinology

## Target Work & Canonical Source Anchors

The audited article reports a case-control comparison nested in the ACCORD trial (ClinicalTrials.gov NCT00000620). The analysed group is 571 participants who were Black and had type 2 diabetes and whose baseline serum was available. Of these, 40 later fractured and 531 did not (Table 1 header: n 571, 531, 40). The metabolomic panel targeted 465 metabolites (Methods, metabolomic analysis).

The canonical sources are the cached JATS full text (`pmc_pmc13268917`) and the cached ClinicalTrials.gov record (`ctgov_nct00000620`), both listed in `source_snapshot.json` with their SHA-256 hashes. All numeric checks use the JATS tables and text. The trial record was used only to confirm the trial identifier. Supplementary Tables 1 to 3 are cited by the article but are not in the cached source, so nothing from them was checked.

Precheck reported 4 tables, 3 figures, 1 registry identifier, 1 funding group and 1 supplement reference. The nhst scan count was 0, so the tables were opened before any check was drafted, as the brief requires. Tables 1 to 4 hold counts, means with standard deviations, p-values, effect sizes and confidence intervals, so they are checkable. Figures 1 to 3 were not read numerically and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Claims in the article that the printed tables can test:

1. Table 1 total column: baseline means and standard deviations for the 571 participants (for example, baseline HbA1c 8.58 (1.16)). Quoted from the table: "Baseline HbA1c 8.58 (1.16) 8.58 (1.16) 8.64 (1.25)".
2. Results text: "Female participants, representing 61% of the dataset, fractured at a higher rate than males (8.0% versus 5.4%), although this was not significantly different (p=0.23)."
3. Results text: thiazolidinediones "were evenly distributed between those who fractured and those who did not fracture (p=0.97)".
4. Table 3 row 4-Guanidinobutanoate: effect size "-.01774" with 95% confidence interval "(-0.2743, -0.0805)". The Results text lists this metabolite as decreased in participants who later fractured, and the table row is the only one whose effect size lies outside its interval.
5. Table 4 caption and Results text: four metabolites with both adjusted and unadjusted p below 0.05, and "ten additional metabolites" with unadjusted p below 0.05 and adjusted p below 0.25.
6. Abstract: "One metabolite had both adjusted and unadjusted p-values that reached significance: 7,8-dihydrofolate."

Claims 1 to 3 reproduce from the printed numbers (see the verification section). Claim 4 is the one printed value that fails a deterministic check. Claims 5 and 6 disagree with each other and with Table 4, and are reported in the falsification section without being sealed.

## Deterministic Forensic Verification

Rows run: I ran 16 kernel checks on printed numbers. 14 are sealed in `proof.json`; 2 (the thiazolidinedione and estrogen chi-square tests) are not, for the reason given below.

- 12 checks on the continuous rows of Table 1 (the subgroup weighted-mean and pooled-SD conservation mode). Each row uses the printed subgroup means and SDs for the 531 non-fractured and 40 fractured participants, the printed total mean and SD, and total n 571. All 12 rows pass both the mean and the SD identity. Rows checked: baseline age, weight, height, waist circumference, BMI, baseline HbA1c, fasting plasma glucose, diabetes duration, weekly alcohol drinks, eGRP, urinary albumin, and urinary albumin to creatinine ratio. No sibling row failed, so no failures are listed. Rounding bounds use the coarsest printed decimal place of each row. The sample-SD and population-SD conventions were both rerun, and both pass.
- 1 contingency check that reproduces a printed chi-square p-value from a fully printed 2x2 table: sex (p = 0.23; female and male rows of Table 1). The uncorrected Pearson test reproduces the printed p at the printed two-decimal precision. The Yates-corrected (0.30) and Fisher (0.31) p-values do not, so the printed value matches the uncorrected test, which the Methods name as "Chi-Square tests" for sex and medication use.
- 1 check on Table 3, which is the finding below.

Substantive clean checks: 13 (12 Table 1 rows and the sex test). The brief requires at least two, so the clean count is not in doubt.

Rows run but not sealed: the thiazolidinedione (printed p = 0.97) and estrogen (p = 0.26) chi-square tests. Each reproduces under the uncorrected Pearson test when recomputed by hand. Their non-user cells are not printed; each is the printed group total minus a printed user count. Both rows pass, so they are reported here as hand recomputations and are not counted among the sealed checks. Also not sealed: the chi-square tests for neuropathy (printed p = 0.86), history of cardiovascular disease (p = 0.98), cigarette smokers (p = 0.74) and solitary residents (p = 0.26). Each reproduces under the uncorrected Pearson test when recomputed by hand, but the Methods name the chi-square test only for sex and medication use, so the test is not stated for these four variables. They are reported here and not counted, as the brief requires for an unstated test.

Table 3 rows NAD (effect size -0.0034, CI -0.0054 to -0.0014) and cortisol (effect size -0.0877, CI -0.1396 to -0.0358) pass the interval containment check by hand. They are containment-only checks, so they are not counted and not sealed.

Discrepancies found and not sealed (with reasons):

- Table 3, Welch recomputation: from the printed means, SDs and group sizes, a Welch t-test gives p = 0.00044 for 4-guanidinobutanoate (printed 0.0005), p = 0.00088 for NAD (printed 0.0009) and p = 0.00135 for cortisol (printed 0.0014). The first value falls outside the half-unit rounding interval for four decimal places. No kernel mode binds a t-statistic computed from printed summaries, the variance assumption is not stated beyond "individual t-tests ... in R", so this result is not sealed. A Student test does not reproduce any of the three printed p-values (derived p = 0.085, 0.103 and 0.0088).
- Table 3 and Table 4 adjusted p-values (Benjamini-Hochberg). Table 4 is consistent with a family of m = 465 (derived range 464.2 to 465.4 across the six rows with adjusted p between 0.05 and 0.25, under the assumption that these six are ranks 5 to 10). The 465 matches the Methods. Table 3 is also consistent with m = 465 within rounding. The full family of unadjusted p-values is not printed, so a BH check cannot be bound and is not sealed.
- Table 4 ANCOVA p-values. The model with 18 covariates is described, but no coefficients or standard errors are printed. The p-values cannot be recomputed from printed quantities.
- Table 2 top-10 contributors. The starred set matches the top 10 by signed loading for both principal components, not by absolute loading. For PC2, betaine (-0.096), choline (-0.089) and acetylcarnitine (-0.085) would enter an absolute-value top 10 instead of nonanedioate, proline and indoxyl sulfate. The Methods do not state the sign rule, so the choice is not deterministic and no check is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The finding concerns one cell. In Table 3, the effect size for 4-guanidinobutanoate is printed as -.01774, and its printed 95% confidence interval is (-0.2743, -0.0805). The printed effect size lies outside that interval by 0.0628. Three printed or derived values agree with each other and not with the effect-size cell:

- The printed means give a fractured-minus-non-fractured difference of 0.6093 - 0.7878 = -0.1785 (derived).
- The midpoint of the printed interval is -0.1774 (derived).
- The printed effect size equals that midpoint with one decimal place shifted, and is 0.099 times the mean difference (derived).

Under the rerun with beta = -0.1785 (derived, not printed), the containment check passes, so the means and the interval agree with each other. The two other rows of the table print effect sizes equal to their printed mean differences (-0.0034 and -0.0877). That argues against a different scale for this row alone.

The printed unadjusted p-value (0.0005), the printed adjusted p-value (0.2099), the sign of the difference and the interval are not changed by the effect-size cell. The text describes the metabolite as lower in participants who later fractured, which the printed means also show. The cause of the printed value is not established by these checks.

The sensitivity analysis is limited to the rounding bounds described above and the sample-SD convention. No rounding bound changes any sealed verdict.

## Falsification Checks & Alternative Explanations

Alternatives considered for the finding:

1. A different scale for the 4-guanidinobutanoate row only. Not supported: the NAD and cortisol rows print effect sizes equal to their mean differences.
2. The interval is wrong and the effect size is right. Not supported: the interval midpoint and the derived mean difference agree within 0.0011 of each other.
3. A different definition of the effect size. The article does not define the column. The printed effect sizes of the other two rows match the raw mean differences, so the most consistent reading is the raw difference.

Alternatives considered for the Table 1 checks: population-SD rather than sample-SD (both pass); a different rounding convention (both pass with the coarsest-decimal bound). The Yates alternative for the chi-square tests does not reproduce the printed p-values (for example, the Yates p for sex is 0.30 and the Fisher p is 0.31).

Statements in the article that the printed numbers reproduce (derived, not sealed as checks): 7.0% fractured (40 of 571 = 7.0%); female share 61% (349 of 571 = 61.1%); fracture rate 8.0% in women (28 of 349) and 5.4% in men (12 of 222); thiazolidinedione use 22% (127 of 571 = 22.2%); total mean age 62.1 in the abstract and Table 1.

Statements that disagree with each other or with the tables (reported, not sealed, because each is a count stated in prose and cannot be bound to a printed numeric value by any kernel mode):

- Abstract: "One metabolite had both adjusted and unadjusted p-values that reached significance." Results: four metabolites had both below 0.05, and Table 4 prints four rows with adjusted p below 0.05 (4-pyridoxic acid, thiamine, 2,8-dihydroxyadenine, ascorbic acid).
- Results: "We identified ten additional metabolites of interest." Table 4 prints six rows beyond the four that meet both thresholds, for ten rows in total.
- Results text names "4-guanidinocutanoate"; Table 3 prints "4-Guanidinobutanoate".

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of one printed effect-size cell in Table 3 that lies outside its own printed interval. The finding is provisional, as the brief requires, and its headline impact is recorded as does-not-affect-headline. The finding does not change the reported p-values, the printed interval, the sign of the association or the sample sizes. The headline claims in the abstract depend on counts and on Table 4 values that could not be fully verified, as described above.

The audit covers the printed tables and text in the cached JATS full text. It does not cover the raw metabolomic data, the supplementary tables, the ANCOVA and generalized linear model outputs, the principal component scores, the silhouette scores, or the figures. Nothing in this report asserts a cause for any printed value or any intent on the part of the authors. The statements are limited to what the printed numbers do and do not reproduce.

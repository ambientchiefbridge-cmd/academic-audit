# Audit Report: Associations of Immune Cell Subsets With Coronary Artery Calcium Incidence and Progression in the Multi-Ethnic Study of Atherosclerosis.

- Work ID: `nutr-pmc12684560`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.042502`
- PMCID: `PMC12684560`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

- `pmc_pmc12684560` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12684560&retmode=xml` (SHA-256: `a6fa0a483ea4aea27db8f1f2c093c583093ff0511b1864758d8c5c8668428dc8`)

The target article reports an analysis of immune cell subsets measured by flow cytometry at MESA examination 1 in 378 participants with coronary artery calcium (CAC) equal to zero and 597 participants with CAC greater than zero at baseline (Table 1 header). Incident CAC was followed from examination 2 through examination 5 in the zero-CAC group using weighted Cox regression with robust standard errors (Table 2, Table 3). CAC progression in the non-zero group was modeled with weighted linear mixed effects models (Table 4). The canonical source is the PMC JATS XML record listed above. The cached full text contains four tables and two figure images. The figure images were not used for any value in this report. The publication timeline fields in the proof metadata are empty, so no review or turnaround figures are asserted.

## Audited Claims & Verbatim Quotes

The audited claims are the primary-model (Model 1) hazard ratios for incident CAC in Table 2, each printed with a 95% confidence interval and a P value. The abstract states that natural killer cells were associated with higher incident CAC (hazard ratio 1.26, P = 0.03), which matches the printed Table 2 row for CD3-CD16+CD56+ (1.264, 1.026 to 1.558, P = 0.028). The abstract also states that T helper type cells were associated with lower incident CAC (hazard ratio 0.81, P = 0.04), which matches the printed row for CD4+interferon+ (0.809, 0.662 to 0.988, P = 0.038). Each printed row was located with the verbatim-quote tool, and each row's source locator is stored in the corresponding check in proof.json.

The methods sentence used as the falsification anchor reads "weighted Cox regression with robust standard errors", located verbatim in the JATS XML. The text also describes the associations as borderline and not meeting Bonferroni-corrected significance. That description is not recomputed here because no correction was reproduced.

## Deterministic Forensic Verification

Table 2 Model 1 was run as 28 checks of kernel type `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with `ratio_kind` set to HR, `decimals` set to 3, `ci_level` set to 0.95, and `reported_p` set to the printed value with `p_decimals` set to 3. All 28 rows were run and all 28 were sealed. Every row returned REPRODUCED_CLEAN from the kernel, which tests log-scale midpoint symmetry and CI and P decision agreement. The row count is 28 because the table contains 28 immune subsets. The sealed proof therefore contains no finding.

Separately, outside the kernel and not sealed, I recomputed the Model 0 rows of Table 2 (28 rows) and the Model 1 rows. The Wald P value implied by each printed CI, using a standard error derived from the log-scale CI width, was compared with the printed P value over the rounding box (each printed HR and CI bound moved by plus or minus 0.0005). All 28 Model 1 printed P values and all 28 Model 0 printed P values fall inside the rounding box. The largest absolute gap between the natural log of the printed HR and the log-scale midpoint of the printed CI was 0.00083 for CD8+CD28-CD57+CD45RA+ in Model 1, which is within the rounding half-unit. Values I derived are marked as derived here; printed values are the table entries.

Table 4 (CAC progression, linear mixed effects) prints a coefficient, a 95% CI, and a P value but no standard error or t statistic. Under the kernel rules for `regression_consistency`, a CI without se or t_stat tests only CI containment, so these rows were not counted as substantive. I computed the midpoint of each Model 1 CI for all 28 rows. The largest absolute gap between the printed coefficient and that midpoint was 0.0005 (CD8+CD45RA+), which equals the printed rounding half-unit.

Table 1 gives percentages and means without counts for the weighted immune-cell subsample. No count-sum reconciliation was attempted. The four race percentages in the CAC equal to zero column sum to 100.01, which is consistent with rounding of four printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Near-threshold rows were identified from the rounding boxes, not from the printed values alone. CD4+interferon+ in Model 1 (HR 0.809, CI 0.662 to 0.988, P = 0.038) has an implied rounding box for P of 0.0368 to 0.0392, so the printed value stays below 0.05 under every rounding combination I tested. CD4+IL4+ in Model 1 (HR 0.796, CI 0.640 to 0.989, P = 0.039) has a box of 0.0388 to 0.0410. Its upper CI bound of 0.989 sits close to 1, but the CI excludes 1 at the printed precision. CD8+CD28-CD57+CD45RA+ in Model 1 (HR 0.828, CI 0.677 to 1.011, P = 0.064) has a box of 0.0634 to 0.0667 and a CI whose upper bound sits just above 1, so it is above 0.05 under every rounding combination. CD3-CD16+CD56+ in Model 0 has a printed P of 0.021 with a box of 0.0206 to 0.0216.

No row changes its significance decision at alpha 0.05 under the rounding bounds. Counterfactual values that would have reproduced a printed P value were not derived, because no printed value fell outside its box.

## Falsification Checks & Alternative Explanations

The falsification anchor for every check is the methods phrase "weighted Cox regression with robust standard errors". The model is described as weighted with robust standard errors. The symmetry and P-value checks were applied to the printed CIs and P values as printed, without any assumption about the weights, and the rows tested agree with one another at the printed precision.

Alternative explanations that would change a printed value, such as a different denominator or covariate set, were not tested because the supplementary material was not examined. The Table 2 footnote specifies the Model 1 covariates, and no printed value in the sealed rows required a different specification to reproduce within rounding.

Two textual discrepancies were seen and are not counted. First, the Results paragraph labels the same Table 2 estimates as "odds ratio (OR)", while the Table 2 caption and the abstract label them hazard ratios. The kernel check used the hazard ratio label. Second, the abstract gives the T helper type cell HR as 0.81 with P = 0.04, which matches the CD4+interferon+ row (0.809, P = 0.038). The Results paragraph gives T helper type cells as OR 0.80 (0.64 to 0.99), which matches the CD4+IL4+ row (0.796, 0.640 to 0.989, P = 0.039). The two text values refer to different printed rows, and the text does not name the subset. Neither discrepancy changes a printed value or a significance decision.

Table 3 (sex-specific models) was not counted. Its interaction HRs are from a model with a different specification than the stratified fits, so a direct recomputation of the interaction ratio from the sex-specific HRs was not treated as a check.

## Limitations & Scope of Verdict

The verdict covers only the 28 Model 1 rows of Table 2 that were sealed as checks. Model 0 rows and Table 3 rows were not sealed. Table 4 was not counted as substantive because no standard error or t statistic is printed. The two figure images were not read, and no value was taken from them. The supplement and the underlying MESA data were not available, so no check depends on a raw-data recomputation. The verdict does not address the weighting construction, the selection of the 378 and 597 participants, or the causal interpretation of the associations. The sealed count is 28 of 28 rows run.

# Audit Report: Statin use and risk of developing diabetes: results from the Diabetes Prevention Program.

- Work ID: `nutr-pmc5652620`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjdrc-2017-000438`
- PMCID: `PMC5652620`
- Journal: BMJ open diabetes research & care

## Target Work & Canonical Source Anchors

- `pmc_pmc5652620` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5652620&retmode=xml` (SHA-256: `033169d06ce9e1e7e87d45ab135ab268dd994f226cb5018e186bab5e96843c50`)
- `ctgov_nct00038727` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00038727` (SHA-256: `f3f7e66c4f4e1a7afbb82650612e76270fe7afc0c5cbdd708e13ecfbde32f110`)

The target is a 2017 report from the Diabetes Prevention Program (DPP) and its Outcomes Study (DPPOS). It asks whether reported statin use is associated with incident diabetes among 3,234 adults at high risk for diabetes, with statin use recorded at each semiannual visit and diabetes ascertained by an annual oral glucose tolerance test or a semiannual fasting glucose test. The main estimates are time-dependent Cox hazard ratios (HR) by randomized treatment group (placebo, metformin, lifestyle) and pooled, reported in Table 2 with 95% confidence intervals and group heterogeneity p values. Table 1 gives baseline characteristics by statin use, and Table 3 gives mean changes in metabolic variables.

The article's JATS XML links forward to a published correction (PMC5663260), which states that the Model 5 text in Table 2 has been corrected. The correction does not describe a numeric change. The audit uses the cached article XML and the version of Table 2 that it contains. The ClinicalTrials.gov record NCT00038727 was cached, but no registry-outcome check was run, because the audited analyses are not described in the article as pre-registered.

Supplementary figures A and B and the Figure 1 and Figure 2 curves were not retrieved, and no values were read from figure images.

## Audited Claims & Verbatim Quotes

The Methods state the estimator used for the hazard ratios: "Univariate and multivariate Cox proportional hazards models were used to assess the time-dependent association between statin use and diabetes onset risk." The Methods also state that "The Wald test provided p values and R2 values for individual covariates," which supports reading the printed intervals as Wald intervals on the log scale. That assumption is needed for any midpoint test of a hazard ratio and is recorded here as an assumption, not as a fact the article states outright.

The Abstract reports the pooled hazard ratio as "pooled HR (95% CI) for incident diabetes of 1.36 (1.17 to 1.58)". The Results text and Table 2 model 1 give the same pooled estimate with an upper limit of 1.59. The two upper limits differ by 0.01, which equals the sum of two half-units at two decimals, so they are not treated as a discrepancy: a single exact upper limit near 1.585 rounds to either printed value.

The Results give the per-visit hazard ratio for the lifestyle group as 1.06 (1.02 to 1.11), p=0.007. Computed by hand from the printed interval, on the log scale with a normal approximation, the two-sided p is about 0.0069, which rounds to the printed 0.007. This was not sealed as a kernel check.

The Results text states that "In the lifestyle group, Insulinogenic Index declined with statin use, compared with modest increase without statin use (p=0.013)." Table 3 prints 0.01 for the same comparison, which is consistent at two decimals.

## Deterministic Forensic Verification

Twenty-four `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode were sealed. Twenty of them cover every hazard ratio in Table 2 (five models by four columns: pooled, placebo, metformin and lifestyle). The other four cover the hazard ratios printed in the Results text: the three per-visit estimates (lifestyle 1.06, metformin 1.01 and placebo 1.02) and the low-versus-high potency estimate of 0.96. Each check takes the printed hazard ratio and its printed lower and upper limits at two decimals, and tests whether the geometric midpoint of the interval, sqrt(lower times upper), rounds to the printed hazard ratio. All 24 return REPRODUCED_CLEAN, and no check fails. Verify reports 24 checks and an overall verdict of REPRODUCED_CLEAN.

The rounding bounds were computed for every hazard ratio, not asserted. For each cell, the lower and upper limits were allowed to vary across their half-unit ranges, and the range of possible geometric midpoints was compared with the printed hazard ratio's half-unit range. Two cells sit close to the edge of consistency. Model 2 pooled prints 1.35 (1.15 to 1.57), with an exact midpoint of 1.3437 and a bound range of 1.3386 to 1.3487; that range overlaps the printed band from 1.345 up to 1.355. Model 4 metformin prints 1.36 (1.04 to 1.76), with an exact midpoint of 1.3529 and a bound range of 1.3477 to 1.3581, which overlaps the printed band from 1.355 up to 1.365. Both are consistent under rounding and are sealed as reproduced. The remaining 22 cells have bound ranges that include the printed hazard ratio with margin.

Heterogeneity p values in Table 2 (column "Group p value") were not sealed. The Methods say only that "a test of heterogeneity was used", without naming the test. As an approximation, I computed Cochran's Q on the three group hazard ratios from their printed intervals (two degrees of freedom). The approximate p values are 0.363, 0.418, 0.702, 0.714 and 0.705 for models 1 to 5, computed from the printed values. Over the rounding bounds of the printed hazard ratios and limits, the ranges are 0.339 to 0.389, 0.393 to 0.443, 0.675 to 0.730, 0.687 to 0.743 and 0.680 to 0.729. Each printed value (0.36, 0.41, 0.71, 0.71 and 0.70) falls inside its range. The printed values are therefore consistent with that approximation, but the approximation is not the paper's stated test, so no deterministic check was sealed.

Table 1 percentages were not sealed. Cells are printed as whole percentages with the group size in the column header (n from 407 to 672), so every whole percentage is attainable and no kernel check is informative. The six group sizes sum to 3,234 (614 + 468 + 629 + 444 + 672 + 407 = 3,234), which matches the cohort size in the text. A count-only sum is not a substantive check on its own. The race/ethnicity rows sum to 100 in four of the six columns, to 101 for placebo statin users (57 + 19 + 15 + 6 + 4) and to 99 for metformin non-users (54 + 20 + 16 + 3 + 6). With five rounded categories, a sum anywhere from 97.5 to 102.5 is within rounding, so neither value is a finding.

The Table 1 asterisk footnote assigns one asterisk to p<0.001, two to p<0.01 and three to p<0.05. The markers were read as printed. The p values behind them are not printed, so they were not recomputed.

Table 3 mean changes and their p values were not sealed, because the mixed-model standard errors are not printed.

The precheck leads for this paper were empty for count/percentage and estimate-versus-interval checks. A retrospective-registration lead was raised for NCT00038727 (the registry shows a study start of 1996-07-31 and a first submission of 2002-06-04). That is a fact about the trial record, not a statement this article makes about its analysis, and it was not run as a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed hazard ratio failed, so there is no counterfactual value to report. The sensitivity question that remains is how close the closest cells come to failing. The two near-edge cells are the model 2 pooled estimate and the model 4 metformin estimate. In both, the printed value is reproduced only at the extreme of the rounding bounds: model 2 pooled reaches the printed band only when both printed limits come from values near the top of their rounding ranges (1.145 to 1.155 and 1.565 to 1.575), and model 4 metformin does so only when both limits come from values near the top of theirs (1.035 to 1.045 and 1.755 to 1.765). Consistency for these two cells therefore depends on the printed limits being rounded from values at the upper edge of their ranges.

For the abstract's upper limit of 1.58 against the Table 2 value of 1.59, a hazard ratio of 1.36 with lower limit 1.17 allows an upper limit anywhere from about 1.562 to 1.599, so both printed values can arise from one exact figure.

The hand-computed per-visit p of about 0.0069 for the lifestyle group matches the printed 0.007 under the Wald log-scale assumption. Changing the assumption (for example, to a profile-likelihood interval) would move the p value, and the article does not name the interval method.

## Falsification Checks & Alternative Explanations

Benign alternative for each midpoint check: the interval could be asymmetric on the log scale if the article used a method other than Wald. The Methods support Wald tests, and every one of the 24 intervals is consistent with a symmetric log-scale interval within rounding, so an asymmetric method is not needed to explain the printed values. This is recorded as an assumption and is not used to clear any cell.

Benign alternative for the heterogeneity p values: a different heterogeneity test (for example, the Wald interaction test in the joint Cox model, which uses the covariance between groups). The article names no test, so these p values are not deterministic from the printed numbers. They were left unsealed, and the approximation's ranges are reported above.

Alternative explanation for the Table 3 significance statement: the Results sentence "Statin use was associated with significantly smaller favorable changes in fasting glucose, 2-hour glucose, HbA1c and BMI" does not hold for every group in Table 3. For BMI, the printed p values are 0.84 (placebo), 0.04 (metformin) and 0.06 (lifestyle), so the lifestyle comparison does not reach p<0.05 at the printed precision (0.055 to 0.065 in exact terms). For 2-hour glucose the placebo p is 0.38. The sentence holds in the metformin group for all four variables, and in the lifestyle group for three of the four, so it does not hold for every group as worded. This is a wording observation, not a kernel discrepancy, and it was not sealed.

Table 2 Model 5 label: the cached XML reads "dully adjusted". The published correction (PMC5663260) addresses the Model 5 text, and its notice does not describe a change to any number. The five Model 5 cells were therefore sealed as printed in the cached XML.

## Limitations & Scope of Verdict

The verdict covers the 20 Table 2 hazard ratios and their printed intervals, and the four hazard ratios printed in the Results text, tested as midpoints of their intervals at two decimals. It does not test the model's hazard ratios themselves, the p values of Table 3, the Table 1 percentages, or the heterogeneity p values, for the reasons given above. It does not test the registry record.

The check is a consistency check on printed numbers. It cannot show that the intervals came from a Wald method, and it cannot recover the individual-level data. The supplementary figures and the correction notice's full text were not read. The verdict is limited to the arithmetic consistency of the printed hazard ratios and intervals, and it does not address the study's design, its confounding, or whether the association is causal.

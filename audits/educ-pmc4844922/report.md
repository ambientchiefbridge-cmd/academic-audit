# Audit Report: Chinese Preservice Teachers' Professional Identity Links with Education Program Performance: The Roles of Task Value Belief and Learning Motivations

- Work ID: `educ-pmc4844922`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2016.00573`
- PMCID: `PMC4844922`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4844922` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4844922&retmode=xml` (SHA-256: `cb5d0a457dcb73fd5f44a986b7cb166eb48d96c26c627662ef990dae3f9732e6`)

The target is a 2016 cross-sectional study of 606 preservice teachers in the first three years of a teacher-training program in mainland China. The authors measured professional identity with a 15-item, three-dimension scale, task value belief and intrinsic and extrinsic learning motivation with questionnaires, and program performance as z-standardised course grade-point average. Analyses are a structural equation model with a latent identity factor (Mplus v.7), fitted in three nested models, and a correlation table (Table 2). The canonical source is the PMC JATS record above. No supplementary file is listed for the article, and none was retrieved.

## Audited Claims & Verbatim Quotes

The audit examined the sample description, the correlation matrix in Table 2, the model-fit statistics and the structural path coefficients in the Results text. Quotes were extracted from the cached JATS record and are reproduced as printed, including the paper's own typographic marks.

- Participants paragraph: "Of the participants, 28.7% were males ( n = 174) and 67.98% were female ( n = 412), with 20 not reporting their gender."
- Program-year paragraph: "with first year students making up 37.95% ( n = 230), sophomores 36.80% ( n = 223), juniors 25.08% ( n = 152), and one who did not report a program year."
- Model 2 path: "( B = 0.43, SE = 0.40, p < 0.001)" for identity to extrinsic learning motivation.
- Model 3 path: "( B = 0.19, SE = 0.06, p < 0.001)" for the same link in the final model.
- Table 2 footnote: "N = 606. ∗ p ≤ 0.05, ∗∗ p ≤ 0.01."
- Model fit statements: "χ 2 (2) = 2.07, p = 0.35" (Model 1), "χ 2 (10) = 172.71, p < 0.001" (Model 2) and "Model fit: χ 2 (8) = 28.10, p = 0.0005" (Model 3).

## Deterministic Forensic Verification

Fifteen checks are sealed in `proof.json`. Two are FINDING_CONFIRMED and thirteen are REPRODUCED_CLEAN.

1. `contingency` (gender row, counts 174 and 412 over 606). The percentage for females is printed as 67.98%. The exact value is 412/606 = 67.9868%, which rounds to 67.99% at two decimals. The printed 28.7% for males (174/606 = 28.71%) reproduces. Result: FINDING_CONFIRMED, tier 3, not affecting the headline.
2. `regression_consistency` (Model 2, identity to extrinsic learning motivation, B = 0.43, SE = 0.40, p < 0.001). The printed estimate and SE give z = 1.075 and a two-sided normal p of 0.282. Result: FINDING_CONFIRMED, tier 2, not affecting the headline (Model 2 is not the final model).
3. `contingency` (program year, counts 230, 223 and 152 over 606). The printed 37.95%, 36.80% and 25.08% all reproduce. Result: REPRODUCED_CLEAN.
4. `nhst` chi-square (Model 1, chi2(2) = 2.07, p = 0.35). The exact p at the printed statistic is 0.3552. Over the rounding bounds of the statistic (2.065 to 2.075) it spans 0.3543 to 0.3561, so the printed 0.35 agrees with the recomputation only at the upper edge of those bounds. Result: REPRODUCED_CLEAN as sealed.
5. `nhst` chi-square (Model 3, chi2(8) = 28.10, p = 0.0005). Recomputed p is 0.000456, which rounds to the printed 0.0005. Result: REPRODUCED_CLEAN.
6. Table 2 correlations, ten of eighteen sealed as `nhst` with test type r, N = 606 and df = 604. The ten sealed values are 0.50, 0.66, 0.39, 0.40, 0.27, 0.24, 0.36, 0.25, 0.22 and 0.51, all marked ** and all recomputed with two-tailed p below 0.01. Result: REPRODUCED_CLEAN for each.

Rows run and counted by the script after the last change: Table 2 correlations run 18, passed 18, sealed 10. Of the eighteen, 17 carry a star and one (0.04, Performance with Intrinsic learning motivation) carries none; its recomputed two-tailed p is 0.326, consistent with the absence of a star. The eight passing rows not sealed are 0.28, 0.19, 0.30, 0.41, 0.31, 0.10 (one star, p = 0.0138), 0.04 and 0.19 (Performance with Extrinsic learning motivation), which were recomputed by the script and reproduce their stars; they were left unsealed under the ten-row cap per table and check type.

Path statistics not sealed. The remaining path estimates carry a printed SE and p but no printed confidence interval or t value, and each agrees with its printed p within the rounding of B and SE, so none is a discrepancy. They are listed here instead of being sealed. Their recomputed two-sided normal p values were: Model 1 identity to performance, B = 0.15, SE = 0.07 gives p = 0.032 (printed 0.03); Model 2 identity to performance, B = 0.07, SE = 0.09 gives p = 0.437 (printed 0.47; the rounding bounds give 0.378 to 0.494, which contains the printed value); Model 3 identity to intrinsic learning motivation, B = 0.19, SE = 0.05 gives p = 0.00014 (printed p < 0.001); Model 3 identity to extrinsic learning motivation, B = 0.19, SE = 0.06 gives p = 0.0015 at the point estimate, and the rounding bounds give 0.0004 to 0.0044, so p < 0.001 holds only at the edge of the bounds. Model 3 task value belief to intrinsic learning motivation, B = 0.37, SE = 0.04 and to extrinsic learning motivation, B = 0.33, SE = 0.05, both p < 0.001 and both consistent. Model 3 intrinsic and extrinsic learning motivation correlation, B = 0.02, SE = 0.009, p = 0.04 gives p = 0.026 at the point estimate and 0.003 to 0.114 over the bounds, which contains the printed value. Model 2 extrinsic learning motivation to performance, B = 0.26, SE = 0.07 and Model 3, B = 0.27, SE = 0.06, both p < 0.001 and both consistent.

Arithmetic from printed numbers. The three participant counts for gender sum to 606 (174 + 412 + 20), and the four program-year counts sum to 606 (230 + 223 + 152 + one unreported). Root-mean-square error of approximation values recomputed from the printed chi-square statistics and N = 606 are 0.0076 (printed 0.008), 0.164 (printed 0.16) and 0.064 (printed 0.06), all consistent. The comparative fit index, the root-mean-square error 90% intervals and the standardised root-mean-square residual require quantities not printed and were not recomputed. Bootstrap indirect effects (5,000 resamples) cannot be recomputed from the printed summaries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the gender percentage, the printed count pair and the denominator 606 imply 67.99%. No whole-number denominator gives 67.98% from the count 412: the printed value needs a denominator between 606.02 and 606.10. Equivalently, at n = 606 the printed percentage corresponds to a count between 411.93 and 411.99, which contains no integer. The gap of 0.0068 percentage points exceeds the 0.005 half unit at two decimals. A one-digit change from 67.99 to 67.98 would close it. The percentage is a descriptive statistic and no analysis uses it.

For the Model 2 path, the rounding bounds of B (0.425 to 0.435) and SE (0.395 to 0.405) give z between 1.049 and 1.101. Two-sided normal p lies between 0.271 and 0.294. Treating the reference distribution as t with 5, 40 or 600 degrees of freedom gives p ranges of 0.321 to 0.342, 0.277 to 0.300 and 0.271 to 0.294, none below 0.001. A multiple-testing correction can only raise p. The printed p of less than 0.001 would be reproduced by an SE of 0.04 (z = 10.75), which suggests that the printed SE may contain a single-digit error. The audit does not establish that. Either way, the printed B, SE and p cannot all hold as printed.

## Falsification Checks & Alternative Explanations

For the contingency findings the counts are printed in the text and sum to the stated analysed N of 606, so the denominator is not in doubt. The 20 participants who did not report gender are the only stated exclusion from the gender percentages. The program-year percentages use the same denominator and reproduce.

For the Model 2 finding, the alternative readings considered were: a different reference distribution (t with 5, 40 or 600 degrees of freedom, all rejected above), a multiple-testing correction (which only raises p), rounding of B or SE within half units (which leaves p above 0.27), and a typographical error in the SE (which would reproduce p < 0.001 but is not established by the paper). The path belongs to Model 2, which the paper reports as failing to fit (chi2(10) = 172.71, RMSEA = 0.16) and does not use for its conclusions. The same link in Model 3 is printed as B = 0.19, SE = 0.06, p < 0.001 and is consistent over the rounding bounds only at their edge, so the final-model inference is not contradicted by this finding.

The chi-square and correlation checks were run with two-tailed tests unless noted. The paper does not name a tail convention for the correlations, so two-tailed is the default reported. The Table 2 footnote assigns one star to p ≤ 0.05 and two stars to p ≤ 0.01; the sealed correlations all carry two stars and pass the ≤ 0.01 threshold by a wide margin.

The paper describes standardising grade-point average within each department and program year. Because these z-scores are standardised within groups, their pooled mean should be near zero, but the Table 2 row for program performance reports only correlations and no mean or standard deviation. This is noted, not sealed. The Table 2 caption describes the correlations as within-subject; the design is a single cross-sectional questionnaire, so the label is unexplained.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the cached JATS record and the deterministic kernel checks listed in `proof.json`. It does not assess the measurement model, the choice of structural equation model, the bootstrap procedure, or whether the constructs or the sample support the causal reading the paper proposes. The paper itself states that its design is correlational.

The two findings are small. The gender percentage differs in the second decimal place and the Model 2 path concerns an intermediate model that the paper does not rely on. Neither finding is a recomputation of the headline result, which rests on the final Model 3 and on the correlation matrix. The sealed correlation checks confirm that the printed stars agree with the printed coefficients and N, not that the coefficients are correct.

Several quantities were not recomputed because the information is not printed: the comparative fit index, the RMSEA confidence intervals, the bootstrap indirect effects, the item-total correlations in Table 1, and the Cronbach alpha values. No supplementary file was retrieved. Statements in this report are limited to the printed values and the stated arithmetic.

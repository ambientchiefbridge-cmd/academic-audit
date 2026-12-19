# Audit Report: The Relationship Between Physical Exercise and Subjective Well-Being in College Students: The Mediating Effect of Body Image and Self-Esteem

- Work ID: `educ-pmc8194825`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.658935`
- PMCID: `PMC8194825`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a cross-sectional questionnaire study published in Frontiers in psychology in 2021. The canonical source is the PMC JATS XML record `pmc_pmc8194825` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8194825&retmode=xml` (SHA-256: `b6784f3d46b448ed0024393240816f74eb1e52a5c701b737b7a4d70de185608e`).

The Methods state that 688 undergraduates from Sichuan were recruited, that 17 copies were excluded for incomplete or missing data, and that 671 copies were valid. The arithmetic 688 minus 17 equals 671 was computed and matches the stated sample. The paper reports Pearson correlations (Table 2), a one-way ANOVA across three exercise-volume groups (Table 3), ordinary least squares regressions (Table 4), and a PROCESS bootstrap decomposition with 5,000 resamples (Table 5). Precheck found five tables and one figure. The figure was not used for any number. Precheck raised no retraction or prior-scrutiny notice, so no `prior_scrutiny` entry is recorded.

## Audited Claims & Verbatim Quotes

Three claim sets were audited. The first is the sample composition in Table 1. The quote is "Table 1 Summary of the sociodemographic information of the respondents. Category Frequency Percent Gender Female 150 22.4 Male 521 77.6 Origin Rural 473 70.5 Urban 198 29.5 Education level Freshman 435 64.8 Sophomore 185 27.6 Junior 51 7.6". The second is the Table 4 regression set. The text describes it as "As shown in Table 4, first, with physical exercise as an independent variable, body image as a dependent variable, the regression coefficient of physical exercise was statistically significant (β = 0.22, p < 0.001)." The table rows used are "GWB 0.02 0.51 0.05 1.58 0.63 19.90 *** 0.42" and "MHM -0.01 -0.15 0.025 0.73 0.58 17.43 *** 0.35", with the remaining rows quoted in the checks. The third is the Table 5 decomposition, whose total effect row reads "Total effect PARS→GWB 0.151 0.038 0.076 0.226".

Five Table 4 regressions with two or three predictors were tested for R-squared consistency with the Table 2 correlation matrix. They are the self-esteem outcome and the four well-being outcomes (GWB, SIL, MHM, RT). The body image regression has one predictor and was hand-checked only, because the kernel's OLS mode requires at least two predictors.

## Deterministic Forensic Verification

Eight checks were recorded in `proof.json` and are listed below. Each is a substantive check: Table 1 count-sum reconciliations with printed percentages (3 checks), and Table 4 R-squared reconstructions from printed standardized coefficients and Table 2 correlations (5 checks). Nine Table 1 and Table 4 rows were examined. Eight were run as kernel checks and sealed, and the ninth was hand-checked and not counted. The verdict claimed for each is REPRODUCED_CLEAN.

1. chk-1, Table 1 gender block (counts 150 and 521, total 671, printed 22.4 and 77.6).
2. chk-2, Table 1 origin block (counts 473 and 198, total 671, printed 70.5 and 29.5).
3. chk-3, Table 1 education block (counts 435, 185, and 51, total 671, printed 64.8, 27.6, and 7.6).
4. chk-4, self-esteem outcome (two predictors, printed R-squared 0.11).
5. chk-5, GWB outcome (three predictors, printed R-squared 0.42).
6. chk-6, SIL outcome (printed R-squared 0.27).
7. chk-7, MHM outcome (printed R-squared 0.35).
8. chk-8, RT outcome (printed R-squared 0.25).

The body image outcome (one predictor, printed R-squared 0.05) was hand-checked. Its single-predictor R-squared equals the squared correlation 0.22 squared, or 0.0484, which rounds to 0.05. It is not counted.

The percentages are computed from the printed counts over 671. Gender gives 22.3547 and 77.6453, origin gives 70.4918 and 29.5082, and education gives 64.8286, 27.5708, and 7.6006. Each printed percentage equals the computed value rounded to one decimal. The sum of printed coefficient times printed correlation gives the R-squared values 0.0484 (body image), 0.1148 (self-esteem), 0.4187 (GWB), 0.2651 (SIL), 0.3460 (MHM), and 0.2550 (RT). Each rounds to the printed value, but SIL sits 0.0001 above the 0.265 boundary and RT sits exactly on the 0.255 boundary, so the RT result depends on the rounding convention.

Table 3 was not tested for F values. The table prints group means and standard deviations, but the group sizes for the small, medium, and large exercise groups are not printed in the table or the text, so the F statistic cannot be recomputed.

Table 5 was tested by hand but not counted as a kernel check. For the total-equals-direct-plus-indirect identity, GWB gives direct 0.016 plus indirect 0.011, 0.087, and 0.038, a sum of 0.152 against the printed total of 0.151. The difference of 0.001 is inside the bound of plus or minus 0.002 that four rounded three-decimal terms allow. SIL (0.032 plus 0.112 equals 0.144), MHM (-0.005 plus 0.121 equals 0.116), and RT (0.019 plus 0.105 equals 0.124) match exactly.

The indirect effects were checked as products of Table 4 coefficients, using the printed values as the factors. The results are: PARS to MBSRQ to GWB, 0.22 times 0.05 equals 0.011 (printed 0.011); PARS to SES to GWB, 0.14 times 0.63 equals 0.0882 (printed 0.087); PARS to MBSRQ to SES to GWB, 0.22 times 0.28 times 0.63 equals 0.0388 (printed 0.038). The SIL, MHM, and RT indirect products also fall within their printed values' rounding bounds, as listed in the Counterfactual section. Because these identities use the same Table 4 coefficients as the sealed checks, they are reported here and not counted again.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three mediation paths reported in Table 5: a direct path from physical exercise to well-being, a single path through self-esteem, and a serial path through body image and then self-esteem. The Table 5 indirect effect through body image alone has a 95% interval that includes zero, and the paper labels it not significant.

For the GWB outcome, the printed coefficients (0.02, 0.05, 0.63) reproduce the printed R-squared of 0.42 at 0.4187. A different solution exists when the coefficients are recomputed from the printed two-decimal correlations. Solving the normal equations from those correlations gives coefficients of 0.0139, 0.0547, and 0.6203, and an R-squared of 0.4128. That value rounds to 0.41, not 0.42. The coefficient for self-esteem therefore moves from 0.63 to 0.620 under the same rounding. Both values are derived, not printed.

A sampling test was run to bound this sensitivity. It perturbed each printed correlation and each printed coefficient within its plus or minus 0.005 half-unit and kept the draws whose correlation matrix is positive semi-definite. Across 20,000 draws, the implied GWB R-squared ranged from 0.4057 to 0.4198, which overlaps the printed rounding interval of 0.415 to 0.425. The self-esteem coefficient ranged from 0.6119 to 0.6287, which overlaps the printed interval of 0.625 to 0.635. Only a small share of draws satisfied all printed coefficients jointly, so the result depends on the rounding combination. These sampled ranges are derived values and are not asserted as proven bounds.

Indirect effect products for the other outcomes, computed from printed coefficients: SIL, 0.22 times 0.07 equals 0.0154 (printed 0.016), 0.14 times 0.48 equals 0.0672 (printed 0.067), and 0.22 times 0.28 times 0.48 equals 0.0296 (printed 0.029). MHM, 0.22 times 0.025 equals 0.0055 (printed 0.005), 0.14 times 0.58 equals 0.0812 (printed 0.081), and 0.22 times 0.28 times 0.58 equals 0.0357 (printed 0.035). RT, 0.22 times 0.04 equals 0.0088 (printed 0.008), 0.14 times 0.49 equals 0.0686 (printed 0.068), and 0.22 times 0.28 times 0.49 equals 0.0302 (printed 0.029). Every printed indirect value lies within the interval produced by multiplying each factor across its half-unit rounding bounds, computed by interval arithmetic. The MBSRQ to MHM product of 0.0055 sits at the edge of the printed 0.005 bound.

Source of each value: printed values are the Table 1, Table 2, Table 4, and Table 5 entries. Derived values are the percentages, the R-squared products, the coefficient solutions, and the indirect products. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The Table 1 percentages were tested against an alternative denominator. The recruited sample of 688 gives 21.80 percent for female respondents and 75.73 percent for male respondents, which do not match the printed 22.4 and 77.6. The printed percentages therefore use 671, which is the valid sample. This rules out the alternative denominator for Table 1.

The R-squared values were tested for a possible second regression specification. The coefficient set and correlations used are the ones printed in the paper. A different coefficient solution from the same correlations exists, as described above, and it moves the GWB R-squared to 0.41. The sealed checks use the printed coefficients, which is the specification the paper states.

Several discrepancies were seen and are not counted. The Results text gives the serial indirect interval as (0.022, 0.058), while Table 5 prints 0.021 for the lower bound. The Results text gives the self-esteem interval as (0.038, 0.141), while Table 5 and the abstract print 0.037. The Table 5 path label "PARS→ Energy" does not match any variable in Table 2, and the paper does not define it. The Table 3 header renders the plus-minus symbol as a replacement character in the source XML, so the standard deviations are read with that symbol assumed. None of these changes a verdict.

## Limitations & Scope of Verdict

The verdict covers the eight checks listed above and nothing else. No raw data were available, so the bootstrap intervals in Table 5, the regression t values in Table 4, and the F statistics in Table 3 were not recomputed from data. Precheck counted one supplement reference; its contents were not retrieved or tested. The Table 4 GWB coefficients are sensitive to the two-decimal rounding of the correlations, as described in the Counterfactual section, so the GWB R-squared result is reported with that sensitivity stated. The verdict is REPRODUCED_CLEAN for the printed sample composition and the Table 4 R-squared values. It is not a judgment about the study's design, its measures, or its causal interpretation.

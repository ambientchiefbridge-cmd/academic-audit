# Audit Report: How physical activity enhances academic engagement in middle school: a serial mediation model of interpersonal relationships and academic support

- Work ID: `educ-pmc12376789`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1632130`
- PMCID: `PMC12376789`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12376789` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12376789&retmode=xml` (SHA-256: `762b9eed0ffffbc7fa2f72ee5d7c2e6c51d1875b45e3c6bb15c730bc38eb7ed9`)

The target is a cross-sectional survey study of middle school students in two schools in Sichuan Province, China, published in Frontiers in Psychology in 2025. The canonical source is the PMC JATS XML listed above, parsed from the cached full text. The article reports three tables and three figures. Precheck found no supplement files, no trial registration identifiers, no retraction flags, and no printed test statistics that the NHST sweep could parse, so the audit rests on the tables and on statistics printed in the Results text.

The Methods section describes 760 students aged 13 to 17 years involved in the survey, of whom 746 provided valid information. The printed counts are 365 male (48.9%) and 381 female (51.1%). Measures are the Physical Activity Rating Scale (PARS-3), the interpersonal relation diagnostic test with 28 dichotomous items, an academic support scale, and a 17-item academic engagement questionnaire scored on a 7-point scale. The analysis is a serial mediation model with bias-corrected bootstrap confidence intervals. The XML gives received 2025-05-20, accepted 2025-07-28, and published 2025-08-11.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition, the means reported in Table 1, the standardized path coefficients in Table 2 for the total effect (Model 1), the interpersonal relationship path to engagement (Model 4), and one correlation reported in the Results text. Verbatim quotes used as anchors include:

- "365 participants were male (48.9%), and 381 were female (51.1%)."
- "contains 17 items rated on a 7-point Likert scale"
- "contains 28 dichotomous items"
- "Standardized regression coefficients are displayed, with standard errors in parentheses."
- "( r = 0.13, p < 0.001 )"

Each quote was extracted with the quote tool from the parsed XML. Table values were read from the table-wrap elements. Values in this report are labelled as printed (taken directly from the article), derived (computed by the auditor from printed values), or read from a figure image. No figure image was read for this audit, so no value is labelled as read from a figure.

## Deterministic Forensic Verification

Six checks are recorded in proof.json, each with claimed verdict REPRODUCED_CLEAN.

1. Contingency check on gender percentages. Printed counts 365 and 381 with denominator 746 give 48.93% and 51.07% (derived). These round to the printed 48.9% and 51.1%. The counts also sum to the stated N of 746.
2. GRIM check on academic engagement, mean 86.01 at n = 746, 17 items scored 1 to 7. Integer totals from 64160 to 64166 round to 86.01 (derived). The printed mean is arithmetically possible.
3. GRIM check on interpersonal relationships, mean 18.77 at n = 746, 28 dichotomous items. Integer totals from 13999 to 14005 round to 18.77 (derived).
4. Regression consistency for the physical activity total effect in Model 1, beta 0.360 with SE 0.033 on 743 residual degrees of freedom. The derived t is 10.91, consistent with the three-star marking (printed).
5. Regression consistency for the interpersonal relationship path in Model 4, beta 0.338 with SE 0.032 on 741 residual degrees of freedom. The derived t is 10.56, consistent with the three-star marking (printed).
6. Correlation test for r = 0.13 at n = 746, df 744. The derived t is 3.58 and the two-tailed p is 0.00037, consistent with the printed p less than 0.001.

Additional derived consistency checks were run but are not recorded as checks because no check type covers them. Adjusted R-squared values in Table 2 were recomputed from n = 746 and the predictor count of each model. Each printed adjusted value is consistent with some unrounded R-squared inside its printed rounding interval, though the windows are narrow for Models 1 and 4 (R-squared between 0.20350 and 0.20364 for Model 1, and between 0.31719 and 0.31750 for Model 4). Mediation products were computed from printed coefficients: a1 times b1 is 0.0585, a2 times b2 is 0.0117, a1 times d times b2 is 0.0015, and their sum is 0.0717 (derived). Adding the printed direct effect 0.288 gives 0.3597, consistent with the printed total 0.360.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four-variable serial model using the printed standardized coefficients. Physical activity acts on engagement directly (c' = 0.288) and through three indirect routes: through interpersonal relationships (a1 times b1), through academic support (a2 times b2), and through the chain from interpersonal relationships to academic support (a1 times d times b2).

Table 3 prints proportions of the total effect. Using the printed total 0.360 and printed indirect total 0.072, the implied proportion is 20.00%, not the printed 20.28%. The rounding window for the indirect total (0.0715 to 0.0725) and the total (0.3595 to 0.3605) gives a proportion range of 19.83% to 20.17% (derived). The value that would reproduce the printed 20.28% at total 0.360 is an indirect total of 0.0730 (derived), which lies outside the printed rounding window for 0.072. The direct-effect proportion has a window of 79.75% to 80.25% (derived), and the printed 79.72% falls just below it. Both mismatches are small and are listed under discrepancies below rather than counted.

The printed bootstrap effects are estimates from resampling and need not equal the product of the printed point coefficients. The comparison above is therefore a consistency check, not a reproduction of the bootstrap distribution.

## Falsification Checks & Alternative Explanations

The GRIM checks assume that each scale score is an integer sum or product of integer-valued items. This holds for the 17-item seven-point scale, the 28 dichotomous items, and the gender coding, but the paper does not state the gender code values. The code values 1 and 2 were inferred from the printed median of 2 and the mean of 1.51, which matches 381 of 746 coded 2 (derived 1.5107).

The regression checks use standardized coefficients as printed. Because the text says standardized coefficients are displayed, the derived t value is a ratio of a standardized estimate to its standard error, which is the form the printed stars imply. No raw data were available to test unstandardized estimates.

Alternative explanation for the grade counts: the printed grade counts sum to 750 rather than 746. Either one cell is mistyped or the grade distribution was computed on a different subset. Neither explanation changes any recomputed check in this bundle, because the grade variable is not used in a recorded check.

Harman's single-factor test (first factor 21.10%) is reported in the text and was not recomputed, because the item-level data are not public.

## Limitations & Scope of Verdict

The verdict covers six recorded checks: one contingency check, two GRIM checks, two regression coefficient checks, and one correlation test. These are the statistics the printed tables and text allow to be recomputed deterministically. The audit does not assess the causal interpretation, the choice of measures, the cross-sectional design, or the use of self-report data.

The Methods section states 5,000 bootstrap resamples, while the Table 3 note states 1,000 bootstrap samples. No deterministic recomputation can settle which figure governed the reported intervals, so this inconsistency is recorded here and not counted.

The printed lower limit of the third indirect effect is 0.000. The printed values cannot show whether that interval excludes zero, so the Results claim of significance for that path is not verified.

Discrepancies seen but not counted, each under the printed rounding or a single-figure typo rule:

- 746 of 760 is printed as 96.84%. The derived value is 98.16%, and 96.84% corresponds to 736 of 760. A single printed percentage contradicted by its own sentence's counts is treated as a typo and not counted.
- The ninth-grade count is printed as 144 (18.8%). The grade counts sum to 750, not 746, and 144/746 is 19.30%. A count of 140 reconciles the sum, the printed percentage (140/746 = 18.77%), and the printed grade mean (8.95). This is a single-cell typo.
- The text gives 31.8% of variance for R-squared 0.317. The derived percentage is 31.7%, a 0.1 point difference.
- The text gives 51.10% female. The derived value is 51.07%, a 0.03 point difference.
- The text gives 71.60% only children. The printed mean 1.71 implies a share between 70.5% and 71.5% for the code-2 category, so the printed text value lies 0.1 point above that window.
- Table 3 prints proportions of 20.28% and 79.72%. The derived windows are 19.83% to 20.17% and 79.75% to 80.25%, so the mismatches are 0.11 and 0.03 points.

Scope: this verdict applies only to the arithmetic consistency of the printed tables and text with the stated sample. It does not confirm the underlying data or the study design.

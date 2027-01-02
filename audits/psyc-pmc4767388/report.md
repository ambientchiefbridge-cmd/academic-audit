# Audit Report: Scientists' Prioritization of Communication Objectives for Public Engagement.

- Work ID: `psyc-pmc4767388`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0148867`
- PMCID: `PMC4767388`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4767388` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4767388&retmode=xml` (SHA-256: `5798e48bb81d157305ad9e8663f7eb9346114534fe92c48c962b184b0c067756`)

The paper reports an online survey of members of the American Association for the Advancement of Science, fielded October and November 2013. It states 390 usable surveys from 5,000 invitations, and it reports the rankings of five public engagement objectives (inform, excite, build trust, tailor messages, defend science) by personal and colleague priority. Table 1 gives paired-sample t-tests, and Table 2 gives hierarchical OLS regressions of the five objectives on five blocks of predictors, with an ANOVA F for each model. One figure is printed. The Supporting Information files (S1 to S3 Tables and the S1 Dataset) are not downloaded. The source is the cached JATS XML of the publication, published in 2016.

## Audited Claims & Verbatim Quotes

The audited claims are the survey size and response rate in the Methods, the paired t-tests and means in Table 1, the regression coefficients and stars in Table 2, the ANOVA F statistics labelled F(22, 389), the CFA fit statistics in the Measures text, and the Results statements that interpret the coefficients.

The quotes that carry a finding are the following. From Table 2: "ANOVA F 22,389 F 22,389 F 22,389 F 22,389 F22,389 11.10 *** 11.49 *** 11.56 *** 9.75 *** 9.08 ***". From the Table 2 notes: "* p < .05 ** p < .01 *** p < .001". From the Methods: "A total of 390 usable surveys were returned for a response rate of 8%". From the Measures: "Confirmatory Factor Analysis (CFA) with Mplus was used to ensure that the two factor media use measurement was consistent with the data (Chi-square = 82.00 [ df = 36, p < .00]".

## Deterministic Forensic Verification

Six kernel checks were run and all six fail. Five are F-tests and one is a chi-square test.

1. ANOVA F, five rows: each printed F has the labelled denominator df of 389. With 390 usable surveys and 22 predictors plus an intercept, the residual df is 390 - 23 = 367. The F statistics are then reproduced from the printed total R2 within the rounding bounds of the R2 for Defend (11.10; derived range 11.098 to 11.144), Inform (11.49; 11.473 to 11.521) and Build Trust (9.75; 9.734 to 9.776). At df2 = 389 the same R2 values would give about 11.8, 12.2 and 10.3 (derived). Each of the five rows is sealed as a separate check, with the nhst mode and the stated sample size and parameter count.

2. CFA chi-square: a chi-square of 82.00 on 36 df, printed as p < .00. The upper-tail probability is about 0.00002 (derived), so the printed threshold cannot be below zero. The value supports "p < .001", which is the sealed correction.

Recomputation of the other printed statistics gave the following results, none of which could be sealed:

- Table 1 paired t-tests: the five two-sided p values computed from the printed t and df are all below .001 (derived), as printed.
- Table 2 standardized coefficients: 16 text statements about starred coefficients were compared with the printed stars and all agree. The coefficients have no printed standard errors, so their p-values cannot be recomputed.
- Response rate: 390 of 5,000 is 7.8%, printed as 8% (derived). The margin of error for n = 390 at 95% is 4.96%, printed as about 5% (derived).
- Media CFA RMSEA: the printed chi-square, df and N give 0.057, printed as .06 (derived).

Counts: six checks were run and sealed. Of five Table 1 t-tests recomputed, five were consistent. Of 16 text statements about starred regression coefficients, all were consistent. Five ANOVA F values and one chi-square were checked, and all six failed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the F statistics, the degrees of freedom change the F value strongly. The printed F values reproduce with df2 = 367 and do not reproduce with df2 = 389 (derived: the same R2 gives F values about 0.7 higher at 389). A residual df of 389 would require 412 observations with 22 predictors and an intercept, which is 22 more than the 390 usable surveys. The printed p values are all far below .001 at either df, so the significance stars are unchanged.

For the chi-square, the correct threshold is below .001 at any plausible df, so the printed stars and conclusions are unchanged. The RMSEA of .06 that the text prints with the same fit statistics is consistent with N = 390 (derived: 0.057).

## Falsification Checks & Alternative Explanations

For the F statistics, the alternative explanations are a different denominator df, a different model, or a different sample. The model lists 22 predictors across five blocks, and the text states 390 usable surveys, so N = 390 gives df2 = 367. The Methods and Table 2 notes state no missing-data rule and no change in sample size, so a smaller regression sample would lower df2 below 367, not raise it to 389. The printed 389 equals 390 - 1, which is the total df of the regression, so the label most likely shows the total df in the place of the residual df. F(22, 389) is still not the distribution of these statistics.

For the chi-square, the only alternative is a scaled or robust chi-square, but the paper names none. Mplus is named, and the uncorrected chi-square is the form the text reports. The printed value of 82.00 on 36 df gives an RMSEA consistent with the printed .06, so the statistic is the one the text describes.

The other two F values were also compared with their printed R2. Tailor Messages prints F = 9.08, whose rounding interval (9.075 to 9.085) overlaps the derived range of 9.082 to 9.121, so it reproduces. Excite prints F = 11.56, whose interval (11.555 to 11.565) ends 0.004 below the derived range of 11.569 to 11.616. No kernel mode tests F against R2, so the Excite gap is listed here and not sealed.

The Table 1 paired-test degrees of freedom (368 to 376) imply 369 to 377 complete pairs out of 390. The paper states no pairwise missing-data rule, so this is not sealed. The Inform significance cell in Table 1 prints only "<". The recomputed p is consistent with "< .001", so it is also not sealed.

The text says the regression models explain "slightly more than a third" of the variance. The printed total R2 ranges from 35.3% to 41.0%, and the adjusted R2 from 31.4% to 37.4%. This is a wording question and is not sealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on six sealed kernel failures. All six are labelling or reporting errors in test statistics. None changes a regression coefficient, a star, a conclusion or a reported mean.

The Supporting Information files were not downloaded, so the S1 to S3 Tables and the S1 Dataset were not checked. The standardized regression coefficients have no printed standard errors, so they were checked only against their stars and the text. The descriptive control-variable means in the Measures section are not printed in a table in the cached source, and no raw data were available to recompute them. The CFI, SRMR and RMSEA confidence interval require the covariance matrix and were not tested.

# Audit Report: Psychometric properties and gender invariance of the 8-item emotion regulation questionnaire (ERQ-8) among Chinese university students

- Work ID: `educ-pmc10760882`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0296035`
- PMCID: `PMC10760882`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC10760882 retrieved from NCBI efetch (`pmc_pmc10760882`, SHA-256 `3d7a43cf1662a7dc6e866319c327cc7b5ee2d7b117d1c30fdbd1f4d68e2558c6`). The paper is a survey of university students from Jiangsu Province, China, that evaluates a two-factor eight-item version of the emotion regulation questionnaire (ERQ-8) and tests its invariance across gender. The Methods report that 1660 questionnaires were received, 126 were excluded, and 1534 remained for analysis, with no missing data. The printed numbers audited here are the demographic counts in Table 1, the fit tables in Table 2 and Table 6, the reliability table in Table 4, and the test-retest counts in the Results text and Table 5. The supplementary files were not analysed in this bundle.

## Audited Claims & Verbatim Quotes

The fit statistics for the two candidate models appear in Table 2. The source line for Table 2 reads: "TLI RMSEA (90% C.I.) SRMR Model 1-10 132.219 34 3.89 0.967 0.957 0.043 (0.036-0.051) 0.029 Model 2-8 43.010 19 2.26 0.989 0.984 0.029 (0.017-0.040) 0.021".

The invariance steps appear in Table 6. The source line for the configural row reads: "Configural 68.203 38 1.79 0.987 0.980 0.032 (0.019-0.044) - - Metric 71.831 44 1.63 0.988 0.984 0.029".

The gender counts in Table 1 read: "Gender Male 454 29.60% Female 1080 70.40%". The methods state: "the study utilized a sample size of 1534, fulfilling this criterion". The test-retest sentence reads: "11 responses were discarded due to ineligibility, resulting in 54 valid questionnaires (14 males and 40 females)."

The Table 4 reliability values are Cronbach alpha 0.840 and 0.745 with composite reliability 0.846 and 0.747, and the factor correlation is 0.084, marked significant at the 0.01 level (one-tailed).

## Deterministic Forensic Verification

Thirteen rows were run and thirteen were sealed as REPRODUCED_CLEAN. Eight rows recompute RMSEA from the printed chi-square, degrees of freedom and sample size with the closed-form kernel check. Their recomputed values are Model 1-10 0.04341 (printed 0.043), Model 2-8 0.02871 (printed 0.029), male group 0.01800 (printed 0.018), female group 0.03687 (printed 0.037), and the four invariance steps configural 0.03221 (printed 0.032), metric 0.02874 (printed 0.029), scalar 0.02913 (printed 0.029) and strict 0.02565 (printed 0.026). The largest absolute gap is 0.00035 for the strict row, below the 0.0005 half-unit of a three-decimal value. The four invariance rows use two groups; the kernel applies a factor of the square root of G = 2, and the paper does not state that convention, so this is recorded as an assumption.

Three Table 1 count-sum rows were run, one per categorical variable: gender (454 + 1080 = 1534), major (36 + 1311 + 3 + 32 + 38 + 20 + 87 + 7 = 1534) and class year (718 + 583 + 132 + 63 + 38 = 1534). All three sibling variables reproduce exactly. Two test-retest flow rows were run: 54 analysed + 11 discarded = 65 invited, and 14 male + 40 female = 54. Both reproduce.

Values derived but not sealed: the composite reliabilities recomputed from the Model 2-8 loadings in Table 3 are 0.8458 (reappraisal) and 0.7474 (suppression), matching the printed 0.846 and 0.747. The Table 6 delta columns match subtraction of the printed rows: metric minus configural gives 0.001 and 0.004, scalar minus metric gives -0.002 and 0.000, and strict minus scalar gives 0.001 and 0.003. The paper states the estimator is MLM (robust maximum likelihood), so plain chi-square differences are not used as a test.

Discrepancies seen but not counted: (a) the configural chi-square of 68.203 differs from the sum of the male and female chi-squares, 21.788 + 46.867 = 68.655, by 0.452. Under a robust estimator the group and joint scaled values need not add, and the paper does not report the scaling details, so this cannot be resolved from the printed values. (b) The printed percentage 0.19% for three students recomputes to 0.196%, and the printed 4.10% for 63 seniors recomputes to 4.107%. Each misses its rounding bound by less than 0.2 percentage point and is treated as a non-finding under the brief. (c) The one-factor alpha approximation gives 0.842 and 0.744 against printed 0.840 and 0.745; it assumes equal loadings and is not a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for the RMSEA rows. The printed RMSEA is three decimals, so its rounding half-unit is 0.0005. Under the kernel's rounding test, a row would be flagged only when the printed value differs from the derived value by more than the flag floor of 0.015, and no row approaches that level. Read against the stricter two-half-unit rule (0.001), all eight rows also pass. Under the N - G denominator the derived single-group values are 0.04341, 0.02871, 0.01800 and 0.03687. The N denominator gives values within 0.00003 of every derived value in the eight rows, so the denominator choice does not change any row at three decimals.

For the configural row, if the group-level chi-squares had been additive, the joint value would have been 68.655 and its RMSEA would be 0.03245 under the same G = 2 convention, which also rounds to the printed 0.032, so the RMSEA row cannot distinguish the two chi-square values at three decimals. The chi-square itself is the figure that does not reproduce from the group values. No counterfactual value was needed for the count rows, because each sum equals the analysed sample of 1534 exactly; a sum that differed by one student would have been an unexplained gap of one.

## Falsification Checks & Alternative Explanations

Each sealed row was tested against the alternatives that the paper does not rule out. First, the robust MLM estimator means the printed chi-square values are scaled. The RMSEA rows reproduce from the printed chi-square as printed, so the check tests internal consistency of the printed values, not the estimator itself. Second, the denominator convention (N or N - G) was tried, and each row reproduces under at least one of them. Third, the two-group convention for the invariance rows was tried, and the rows reproduce only with the G factor; a single-group reading would miss each invariance row by about 0.008 to 0.009 at three decimals, which is far above the rounding tolerance.

Fourth, the Table 1 partition was tested against the alternative that the rows overlap. The rows are single-response demographic items, and the exact sums to 1534 are consistent with a partition. A multi-select item would not sum exactly to n, so the exact sums support the partition reading. Fifth, the test-retest count of 54 could be a different subset than the 65 invited. The Results text states the 11 discards and the 54 valid questionnaires directly, so the reconciliation uses the paper's own wording.

The configural chi-square discrepancy has at least one plausible benign explanation, the robust estimator's scaling, which the paper states. The percentage misses are under the 0.2 point threshold. The Table 4 composite reliability and alpha checks are consistent with the printed loadings, so they do not suggest a second defect.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics in the JATS source: Tables 1, 2, 4, 5 and 6, the Abstract, and the Methods and Results sentences quoted above. No raw data were available, so the Table 5 intraclass correlations and their intervals, and the Table 2 CFI, TLI and SRMR values, could not be recomputed. The conclusion that gender invariance holds rests on the delta thresholds of 0.01, which no kernel check tests; the RMSEA rows that feed that conclusion are sealed. The supplementary files were not analysed. The significance claim for the factor correlation has no printed p-value, so only the derived one-tailed value of about 0.0005 is reported.

The verdict REPRODUCED_CLEAN means the thirteen sealed checks reproduced within rounding and that no kernel failure was confirmed in the rows run. It is not a finding about the validity of the scale, the adequacy of the sample, or the study design, which are outside this audit's scope.

# Audit Report: Effects of context and discrepancy when reading multiple documents

- Work ID: `educ-pmc9244203`
- Track: `education-policy`
- DOI: `10.1007/s11145-022-10321-2`
- PMCID: `PMC9244203`
- Journal: Reading and writing

## Target Work & Canonical Source Anchors

- `pmc_pmc9244203` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9244203&retmode=xml` (SHA-256: `8f2b28425e9ac8fc468da5cede27ab657dc10b1f6ab449b6af79d7f752bf1eea`)

The study reports an experiment with 160 university students at a German university, mainly enrolled in sociology, educational science, psychology or teacher education. Context was manipulated between subjects: a university context (a university seminar scenario) and a personal context (a scenario in which the reader creates their own podcast). Discrepancy, meaning whether the two texts were consistent or inconsistent, was manipulated within subjects across eight target topics, with six filler topics. Outcomes include reading-process measures (time on texts, text switches), coded essay features and presentation measures. The cached JATS XML of the article was audited. The online supplementary material listed in the source was not retrieved.

## Audited Claims & Verbatim Quotes

The Methods state the sample: "Participants were 160 university students of a German university mainly enrolled in sociology (26.3%), educational science (16.9%)," and continue "They were 18 to 32 years old ( M = 23.6, SD = 3.02, 76.9% female) and on average in their 8th semester at the university ( M = 7.9, Median = 8, SD = 4.11, range 1-18)."

The Results section reports the manipulation-check chi-square tests: "significant difference across contexts (behaved as in the real situation at least most of the time : χ 2 = 1.29, df = 1, p = 0.256; behaved as in the real situation at least now and then : χ 2 = 1.96, df = 1, p = 0.162)."

The Methods report the trust-in-science scale: "a CFA showed a suboptimal fit (χ 2 = 49.49, df = 19, p < 0.001; RMSEA = 0.10; CFI = 0.92; SRMR = 0.05)."

The analysis section states: "The data were analyzed by means of (generalized) linear mixed models with the R package lmerTest."

The Table 5 footnote states: "Significance testing was not corrected for repeated measurement." Footnote 5 explains the continuous-essay odds ratio: "This huge odds ratio is due to the fact that in the university condition, almost every essay was written as continuous text, thus this signals a ceiling effect."

## Deterministic Forensic Verification

Five checks were run and all five reproduce.

Three chi-square checks were recomputed with the `nhst` kernel (chi2, two-sided). The manipulation-check statistic 1.29 with 1 df gives p = 0.2560 against the printed 0.256. The statistic 1.96 with 1 df gives p = 0.1615 against the printed 0.162. The trust-in-science CFA statistic 49.49 with 19 df gives p = 0.000156 against the printed bound of p < 0.001. All three return REPRODUCED_CLEAN.

Two bounded-distribution feasibility checks (`sprite_milp`) were run on the printed sample summaries at n = 160. For age (integers 18 to 32, mean 23.6, SD 3.02) and for semester (integers 1 to 18, mean 7.9, SD 4.11), the kernel returned an exact integer witness, so both printed summaries are arithmetically possible. These two checks establish feasibility only and do not show that the reported range endpoints occur.

Two checks were run by hand and are not sealed as checks. First, the printed sample percentages (26.3, 16.9, 16.3, 13.8 and 76.9) are each consistent with whole counts out of 160 (42, 27, 26, 22 and 123), but the paper does not print the counts, so the agreement is not substantive. Second, a GRIM-style check of the means 23.6 and 7.9 at n = 160 is feasible. One decimal place at this n is a weak test, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each chi-square check, the rounding interval on the printed statistic gives a p-value interval that contains the printed value. For 1.29, a statistic between 1.285 and 1.295 gives p between 0.2551 and 0.2570 (derived). For 1.96, a statistic between 1.955 and 1.965 gives p between 0.1610 and 0.1620 (derived). For 49.49 with 19 df, the p-value is about 0.000156, below the printed bound.

Table 4 can be tested only in its equal-weight form. The overall essay-page time of 313.93 seconds equals the mean of the four cell means (256.40, 275.61, 341.48, 382.22), which is 313.93 (derived). The continuous-essay share of 0.72 equals the mean of the four cell values (0.46, 0.44, 0.98, 0.99), which is 0.7175 (derived). A weighted check would need the cell sizes, which are not printed, so the weighted form cannot be tested.

## Falsification Checks & Alternative Explanations

The first alternative for the manipulation-check values is a continuity-corrected chi-square. A correction would reduce the statistic and raise the p-value. The printed p-values match the uncorrected chi-square with 1 df at the printed precision, so the uncorrected reading fits. The paper does not name the variant used, so this is an inference from the printed numbers.

The second alternative for the CFA concerns the sample size, which is not printed. The printed RMSEA of 0.10 is consistent with chi-square 49.49, 19 df and N = 160, since sqrt((49.49 - 19) / (19 x 159)) = 0.1005 (derived). This agreement is noted only as a consistency observation and is not a separate check.

The third alternative is that the odds ratio printed as 7,694,331,690.17 reflects a model error. Footnote 5 gives a ceiling-effect explanation. The Table 4 continuous-essay values (0.98 and 0.99 in the university-context cells against 0.46 and 0.44 in the personal-context cells) match that explanation, so the printed value is explained by the descriptive data.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML only. The supplementary material was not retrieved and the OSF data deposit was not downloaded, so no reanalysis of raw data was run. The verdict REPRODUCED_CLEAN covers the five checks listed above and the equal-weight Table 4 consistency observation. It does not cover the coefficients reported as beta and p-value without standard errors, the correlation stars in Table 5 (the case counts behind them are not printed), or the weighted Table 4 means. The verdict says nothing about whether the design or the analysis choices suit the research question.

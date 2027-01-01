# Audit Report: Correlates of Positivity Among a Sample of Lebanese University Students

- Work ID: `educ-pmc9084318`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.880437`
- PMCID: `PMC9084318`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9084318` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9084318&retmode=xml` (SHA-256: `997bc9bcd8f378aab41d127cb28353540bfc0df09dd13a7e0ef1d1343318975c`)

The target is a cross-sectional online survey of university students in Lebanon, conducted between November and December 2021. The article reports 333 participants (219 female and 114 male) recruited by convenience sampling, with a mean age of 22.95 years (SD 4.79). The analysis uses a Student t test for two means, Pearson correlations, a forward linear regression in Table 4 and a PROCESS model 4 mediation analysis with bias-corrected bootstrap intervals in Table 5. The Methods state that weighting to the general population was applied by gender and education. The weights are not printed, and the supplementary material is not in the cached source. The cached JATS record gives a received date of 2022-02-21, an acceptance date of 2022-03-28 and a publication date of 2022-04-25. Five tables are printed in the article. The audit covers all five tables, the abstract and the Results text that refers to them.

## Audited Claims & Verbatim Quotes

The Table 1 block for sex, marital status and region reads, verbatim: "participants ( N = 333). Variable N (%) Sex Male 114 (34.2%) Female 219 (65.8%) Marital status Single 266 (80.1%) Married 66 (19.9%) Region of living Urban 210 (63.1%) Rural 123 (36.9%) Education".

The Methods state, verbatim: "There was no missing data in both databases since all questions were required in the online forms."

The sample statement reads, verbatim: "A total of 333 participants (219 females and 114 males; mean age = 22.95 ± 4.79 years) was recruited through convenience".

The Results text reads, verbatim: "A higher mean positivity score was seen in those living in urban cities compared to rural ones." The Table 2 row for region reads, verbatim: "Region of living Urban 24.59 ± 5.18 <0.001 0.87 Rural 28.44 ± 3.52".

These quotes were checked against the cached JATS XML. Each numeric token used in a sealed check appears inside its quoted passage.

## Deterministic Forensic Verification

Across the article, 66 printed statistics were recomputed: 8 Table 1 percentages, 8 Table 2 values (four p values and four effect sizes), 36 Table 3 correlation coefficients, 6 Table 4 coefficient rows and 8 Table 5 effects. The counts of the four Table 1 blocks were also summed. After the final seal, 5 checks are in the bundle: 2 failing checks and 3 passing checks.

Table 1 count sums. The sex block (114 + 219 = 333), the residence block (210 + 123 = 333) and the education block (18 + 315 = 333) each sum to the printed N of 333, and their percentages reproduce on that base at one decimal place. The marital status block sums to 266 + 66 = 332. The Methods state that all questions were required and that there was no missing data, so the shortfall is not a skipped answer, and the block is sealed rather than treated as an unanswered item. The printed N is 333 and the Methods state that no data were missing. This block is sealed as a failing check (chk-t1-marital-sum), and its two printed percentages are sealed as a failing contingency check (chk-t1-marital-pct). The percentages 80.1 and 19.9 reproduce only on a base of 332, because 266/332 = 80.12 and 66/332 = 19.88, while 266/333 = 79.88 and 66/333 = 19.82.

Table 2 p values. The paper states both a Student t test and weighting, and it prints no weights. Unweighted recomputation from the printed means, SDs and group sizes gives the following. For sex, the Student t is t = 2.33 with df = 331 and p = 0.021, and the Welch t is t = 1.97 with df = 151 and p = 0.051, against the printed 0.052. For marital status, the Student t gives p = 0.201 and the Welch t gives p = 0.137, against the printed 0.203. For region, both forms give p below 0.001, matching the printed value. For education, both forms give p = 0.607 against the printed 0.372. Because the results depend on the unprinted weights and on the choice of test, these four p values are listed as unsealed.

Table 2 effect sizes. The printed effect sizes 0.25, 0.19, 0.87 and 0.13 equal the mean difference divided by the square root of the mean of the two variances, within rounding: 0.245, 0.189, 0.869 and 0.126. The formula is not stated in the article. No kernel tests effect sizes, so these values are listed as unsealed.

Table 3 correlations. All 36 coefficients were tested as two-tailed Pearson correlations at n = 333. Every printed star is consistent with the printed coefficient within rounding. Three coefficients sit near a threshold. Positive experiences with age (r = 0.14, marked **) gives p between 0.008 and 0.014 over the rounding range; the ** mark requires r of about 0.1436 or more, which lies inside the rounding range of 0.135 to 0.145, so it is consistent but at the edge. Positive experiences with financial burden (r = -0.14) and age with financial burden (r = -0.14), both marked *, give p between 0.008 and 0.014, consistent with *. Positive experiences with household crowding (r = -0.15, marked **) gives p between 0.005 and 0.008, consistent with **. The weighting prevents an exact test, so no correlation check was sealed.

Table 4 regression. The standard errors were derived from the printed 95% CIs as (upper minus lower) divided by 3.92. The resulting t values are 2.90 for gender (printed p 0.004, computed 0.004), 5.74 for religion of living (printed p below 0.001), 4.36 for flourishing (printed p below 0.001), 7.11 for positive experiences (printed p below 0.001), 0.23 for positive religious coping (printed p 0.880, computed 0.818) and -0.98 for negative religious coping (printed p 0.310, computed 0.328). For positive religious coping, the printed p lies inside the range obtained by rounding the coefficient to 0.005 through 0.015. For negative religious coping, the printed p lies inside the range obtained by rounding the coefficient to -0.045 through -0.035. The standard errors and residual degrees of freedom are not printed, so these rows are listed as unsealed. The row label "Religion of living" appears to refer to region of living, which is the variable described in the text.

Table 4 variable selection. The Methods state that variables with an absolute correlation above 0.24 with positivity were entered. In Table 3, the correlations above that threshold are flourishing (0.52), positive religious coping (0.32), negative religious coping (-0.26) and positive experiences (0.59). Those four are the continuous variables in Table 4, so the selection is consistent. Negative experiences (-0.23), household crowding (-0.22) and financial burden (-0.16) fall below the threshold and are absent from Table 4.

Table 5 mediation. The direct effects give z = 4.0 for positive experiences in both mediator models (SE 0.05) and z = -7.0 for the negative experiences model (SE 0.04), consistent with the printed p values below 0.001. Every printed indirect-effect interval contains its point estimate. The indirect effects come from a bootstrap and carry no printed standard error, so they are listed as unsealed.

Text and abstract statements. The sample size 333, the 219 female and 114 male split, the 65.8 percent female share and the mean age 22.95 with SD 4.79 all agree with Table 1. The sentence "A higher mean positivity score was seen in those living in urban cities compared to rural ones" conflicts in direction with Table 2 (urban 24.59, rural 28.44) and with Table 4 (rural minus urban = 3.06). A sentence without a printed number cannot be tested by a kernel, so it is reported here and not sealed. The Methods state that positivity scores range from 0 to 40 for eight items scored 1 to 5, but the arithmetic range is 8 to 40. The power analysis states a minimum of 316 students for f squared of 2.5 percent, 5 percent alpha, 80 percent power and 10 predictors. The printed 316 reproduces for a test of one regression coefficient (one numerator degree of freedom). An overall test of all 10 predictors would need about 659. The paper does not say which test was meant, so this is not a discrepancy, and no kernel tests power analyses.

Rows that were run, passed and sealed. 66 printed statistics were run. The sealed checks are 5 in total: 2 failing and 3 passing, and the passing checks are the three sibling Table 1 blocks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed marital counts sum to 332, while the printed N is 333. The two printed percentages reproduce only on a base of 332, because 266/332 = 80.12 and 66/332 = 19.88 round to the printed 80.1 and 19.9, and no other integer base gives both values. Changing either printed count by one would close the sum of 333. Changing 266 to 267 would make the count 80.2 percent on 333, and changing 66 to 67 would make the count 20.1 percent on 333 with the 266 unchanged, so neither single-digit change reproduces both printed percentages. The value that would reproduce the printed percentages is a base of 332, which implies that one participant is missing from the printed N in the marital block or that the N in the caption is the larger value.

The other three blocks each reproduce on 333, so the caption N is the base for them. The discrepancy is therefore confined to the marital block. The marital variable is not an input to the regression in Table 4 or the mediation in Table 5, so no printed regression or mediation estimate depends on the discrepancy.

The Methods describe weighting for the analyses, not for the counts printed as N (%) in Table 1, so the text does not show that weighting explains the count sum. It could affect the means and p values in Table 2, and the sensitivity of those values to the weights cannot be computed from the printed summaries. The unweighted Student t gives p = 0.021 for sex, which is significant at 0.05, while the printed value is 0.052. The Welch form gives 0.051. The printed decision therefore depends on the unprinted weights and on the choice between the Student and Welch forms. The education p value changes from 0.372 printed to 0.607 unweighted, which is larger than any rounding range.

## Falsification Checks & Alternative Explanations

Alternative 1: a participant with a missing marital status. The Methods state that all questions were required in the online forms and that there was no missing data. Under that statement the marital counts should sum to 333, so this explanation is excluded by the article's own statement. If a missing-data rule had been used, the paper would need to print the missing count, and it does not.

Alternative 2: a denominator other than the caption N. The three blocks that sum to 333 reproduce on 333, so the caption N is consistent with them. The marital percentages reproduce on 332, and that is the only alternative base consistent with both printed percentages. This explanation is consistent with the printed percentages but conflicts with the article's statement that no data were missing and with the caption N.

Alternative 3: a transcription error in one printed count. A single-digit change in either marital count closes the sum of 333 but does not reproduce both printed percentages on 333, as shown above. The printed counts and percentages therefore point to the base of 332 rather than to one transposed digit.

Alternative 4: weighting. The Methods state that weighting by gender and education was applied. The weights are not printed. Weighting can change the means, SDs and p values in Table 2 and the correlations in Table 3, so those values are not deterministic from the printed summaries. The article does not describe weights for the Table 1 counts, so weighting is not shown to explain them.

Alternative 5: a different test for the Table 2 p values. The Methods name the Student t test. The printed sex p value of 0.052 matches the Welch form more closely than the Student form, and the printed education p value of 0.372 matches neither unweighted form. Because the article does not state which form or which weights produced each p value, those values are not sealed.

Alternative 6: the direction sentence in the Results. The sentence that urban participants had higher mean positivity conflicts with Table 2 and Table 4. The article's Discussion states that rural residents reported higher positivity, which agrees with the tables. The sentence is therefore most likely a reversed statement, but the article does not say so, and a kernel cannot test a sentence without a number. It is listed as unsealed.

Falsification of the sealed passing checks. The passing checks for sex, residence and education reproduce on 333. On a base of 332 the sex block would give 34.3 percent for males (114/332 = 34.34), the residence block would give 63.3 percent for urban (210/332 = 63.25) and 94.9 percent for university (315/332 = 94.88), none of which match the printed values. A denominator change therefore does not explain those blocks.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the cached JATS record. The raw data, the weights, the supplementary material and the analysis output were not available. Each recomputed value uses the printed summaries only, so any value that depends on the unprinted weights is listed as unsealed and not treated as a finding.

The verdict is FINDING_CONFIRMED on the single sealed discrepancy in the marital status block of Table 1. That discrepancy does not affect the headline correlates, because the marital variable is not in the regression or mediation models. The failing checks are tier 2 table arithmetic, and the passing checks are tier 3 minor rounding with no effect on any result.

The verdict does not address the correctness of the measures, the sampling, the cross-sectional design or the causal interpretation. The article itself states that the scales were not validated in Lebanon and that convenience sampling limits generalization. Those limits are outside the scope of a deterministic recomputation and are not assessed here.

Items listed as unsealed are the four Table 2 p values, the Table 2 effect sizes, the 36 Table 3 coefficients, the six Table 4 rows, the Table 5 indirect effects, the direction sentence, the scale range, and the power analysis. Each is reported with its printed value and its recomputed value above, so that a reader can test them with the weights and standard errors if those are obtained.

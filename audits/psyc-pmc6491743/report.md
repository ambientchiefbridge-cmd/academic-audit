# Audit Report: Social Antecedents to the Development of Interoception: Attachment Related Processes Are Associated With Interoception.

- Work ID: `psyc-pmc6491743`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2019.00712`
- PMCID: `PMC6491743`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is Oldroyd, Pasupathi and Wainryb (2019), published in Frontiers in Psychology. The canonical source is the PMC JATS XML recorded in `source_snapshot.json` (SHA-256 `8f9e0af9d360cbefa58724eac1a3a50d77edbd0fcaaeaa87a6ec6572fe8ec5ef`). The article reports two studies. Study 1 uses survey data from students, described in Methods as 135 participants (68 male); the abstract gives n = 132 and 66 males. Study 2 uses 108 youth and their mothers, and its multiple regression is reported with N = 108 in Table 5. The article contains five tables and one figure (scatterplots, Figure 1). The figure image was not digitized for this audit.

Every number in this report falls into one of three groups. Printed values are the F statistics, p-values, correlation coefficients, degrees of freedom and sample sizes that appear in the article text or tables. Derived values are the t statistics, recomputed p-values and rounding bounds computed here with the forensic kernel in `tools/forensics/stat_consistency.py` and with SciPy. No values were read off a figure image.

## Audited Claims & Verbatim Quotes

The Study 1 Methods state that every questionnaire was scored and an ANOVA was run on each one "to make sure that scores did not differ by assigned narrative condition." The Results then report two of these tests: "MAIA: F (3,129) = 11.96, p = 0.41 and ECRS: F (3,131) = 42.20, p = 0.94." Both p-values are non-significant, and the sentence treats the two tests as balance checks. The audit checks each F statistic against its printed p-value.

The Study 1 Results also report Pearson correlations with 133 degrees of freedom. Three of them are checked here: "r (133) = -0.43, p < 0.001" for attachment anxiety and the not-worrying subscale, "r (133) = 0.18, p < 0.05" for attachment anxiety and the noticing subscale, and "r (133), -0.20, p < 0.05" for attachment avoidance and attention regulation. The Methods state: "Tests of the a priori hypotheses were conducted using Bonferroni adjusted alpha levels."

The Study 2 Results report the overall regression as "The model was statistically significant, F (1,107) = 2.92, p = 0.05." That sentence is discussed under the discrepancies below.

## Deterministic Forensic Verification

The MAIA ANOVA line was run through the nhst kernel and is reported as an uncounted discrepancy. The printed F(3,129) = 11.96 gives an upper-tail p-value of 5.8e-07 (derived). Rounding the F to two decimals gives F between 11.955 and 11.965, which gives p between 5.80e-07 and 5.86e-07. The printed p = 0.41 would require F between about 0.958 and 0.979. The kernel returns DECISION_P_MISMATCH because the printed p is non-significant at alpha 0.05 and the recomputed p is significant.

The ECRS ANOVA line was run the same way and is also uncounted. The printed F(3,131) = 42.20 gives p of about 3.8e-19 (derived), with rounding bounds from 3.76e-19 to 3.79e-19. The printed p = 0.94 would require F between about 0.125 and 0.141. The kernel returns DECISION_P_MISMATCH on the same basis.

Check chk-3 tests r(133) = -0.43. The derived t statistic is 5.493 and the two-tailed p-value is below 1e-6 across the rounding range of r from -0.435 to -0.425. The printed p < 0.001 reproduces, and the kernel returns REPRODUCED_CLEAN.

Check chk-4 tests r(133) = 0.18. The derived t statistic is 2.110 and the two-tailed p-value is 0.0367. Across the rounding range of r from 0.175 to 0.185 the p-value lies between 0.0317 and 0.0424, below the printed threshold of 0.05. The kernel returns REPRODUCED_CLEAN.

Check chk-5 tests r(133) = -0.20. The derived t statistic is 2.354 and the two-tailed p-value is 0.0200, below the printed threshold of 0.05. The kernel returns REPRODUCED_CLEAN.

Counted results: three REPRODUCED_CLEAN checks (chk-3 to chk-5). These are correlation p-values, which the kernel can recompute exactly from the printed r and degrees of freedom. The two ANOVA lines return DECISION_P_MISMATCH in the kernel but are not counted, for the reason given in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each ANOVA line is the value that would make the printed F and printed p agree. For the MAIA line, a p-value of 0.41 corresponds to F of about 0.97 with df (3,129). For the ECRS line, a p-value of 0.94 corresponds to F of about 0.13 with df (3,131). Neither printed F is near those values, and the printed F values give p-values many orders of magnitude below the printed ones.

The sensitivity analysis varied the degrees of freedom that a reader might assume. Holding df1 at 3 and varying df2 across every integer from 100 to 10000, the p-value for F = 11.96 stays between 8.2e-08 and 9.3e-07, and the p-value for F = 42.20 stays between 4.3e-27 and 1.0e-17. Taking df1 as 1, 2, 3 or 10 with df2 fixed at 129 gives p-values for F = 11.96 of 7.4e-04, 1.7e-05, 5.8e-07 and 2.0e-14, all of which are below the printed 0.41. The stated sample sizes are consistent with the df2 values only with a shift: Study 1 is described as N = 135, which gives df2 = 131 for four groups, matching the ECRS line; the MAIA line's df2 = 129 corresponds to N = 133 for four groups. That two-participant gap is not explained in the text.

For a Bonferroni-type multiplier to move p = 5.8e-07 up to 0.41, the multiplier would need to be about 7.1e+05. For the ECRS line, moving 3.8e-19 up to 0.94 would need a multiplier of about 2.5e+18. Neither is a plausible count of comparisons for a set of balance checks on questionnaires.

The regression discrepancy is handled separately. The text reports the overall F as F(1,107) = 2.92 with p = 0.05, but the model described in Methods has four predictors (parental acceptance, parental rejection, age and gender), which would give df (4,103). Under df (4,103), F = 2.92 gives p = 0.025 (derived), which keeps the decision unchanged. The reported R-squared of 8.4 percent with four predictors and N = 108 implies F of about 2.36, with p of about 0.058 (derived, using R-squared bounds from 0.0835 to 0.0845). That implied F does not reproduce the printed F = 2.92 and would change the significance decision, but this comparison uses a derived value rather than a printed statistic, so it is recorded as a discrepancy and not counted.

## Falsification Checks & Alternative Explanations

For the two ANOVA lines, the falsification fields were run as follows. The model adjustment field is true: the Methods describe one ANOVA per questionnaire with no covariates, and the recomputation assumes that structure. The tailedness field is true because the F test is upper-tail by construction. The methods quote is the Study 1 sentence describing the balance ANOVA.

The benign explanations were tested in turn. A single-character typographical error does not explain either line: converting 11.96 into a value near 0.97 requires more than one edit, and converting 42.20 into a value near 0.13 requires more than one edit. A different degrees-of-freedom convention does not reconcile the MAIA line (see the sensitivity analysis above). A correction for multiple comparisons would need an implausibly large multiplier. An undisclosed exclusion of participants changes df2 but does not change the p-value enough to match the printed value. The paper does not mention another test or a different analysis that these F values might belong to. One transcription explanation remains open. A standard one-way ANOVA output table prints the mean square next to the F value, and the printed 11.96 and 42.20 are of a size that could be mean squares for questionnaire scores. If the authors copied a mean square into the F slot, the printed p-values would be the true results and the reported balance would stand. The printed numbers cannot rule this out, and the printed p-values agree with the sentence's conclusion that scores did not differ by condition. The two lines are therefore recorded as a discrepancy, not a finding.

For chk-3 to chk-5, the methods quote is the Bonferroni sentence. The printed p-values reproduce at the raw, uncorrected level. The Bonferroni-adjusted alpha in the Methods is a decision threshold for the a priori tests and does not change the raw p-values recomputed here, so the three checks are recorded as clean on the printed values.

The discrepancies below were seen but not counted as findings.

Trust correlation: the text gives r(133) = -0.26 with p < 0.001. The derived two-tailed p-value is 0.0023. The printed significance level is the same at alpha 0.05, so the decision is unchanged.

Maternal warmth correlation: the text gives r = -0.18, p = 0.04 without a sample size. With N = 135 the derived p-value is 0.037, which matches. With N = 108 (the Study 2 sample) the derived p-value is 0.062 and the decision would change. Because the reproduction depends on an unstated denominator, the mismatch is not counted.

Table 1 significance stars: the Not-worrying and Attention-regulation cell is printed as 0.32* in one triangle and 0.32** in the mirror cell. The Not-worrying and Self-regulation cell is 0.31* and 0.31**. At N = 135 the derived p-values are 0.00016 and 0.00025, which correspond to the double-star level, so one cell per pair carries the wrong star. The single-cell typo class is excluded.

Study 1 sample size: the abstract states n = 132 (66 males) and the Methods state 135 (68 male). The Table 2 descriptive statistics and the df = 133 correlations use 135.

Demographic percentages: the Study 1 ethnicity percentages sum to 99.09 percent, and the Study 2 youth percentages sum to 104.0 percent. The Study 1 categories of 0.05 percent and 0.02 percent cannot be whole-person counts at N = 135, where one participant is 0.74 percent. The denominators are not stated, so these are not counted.

Table 2 standard deviations: the ECRS anxious and ECRS avoidant rows both print SD = 6.43. This is a coincidence of two values, not a duplicated row, and is not counted.

## Limitations & Scope of Verdict

This verdict covers the statistics printed in the article text and Tables 1 to 5 of the JATS XML. The raw data, the supplementary materials and the figure image were not available for recomputation, and no data deposit is listed. The verdict is REPRODUCED_CLEAN on three counted correlation checks. The two ANOVA lines in one sentence print F values that cannot produce the printed p-values. They are not counted, because the paper alone cannot establish which printed value (F or p) is in error and a transcription of another output column into the F slot would explain both. The audit does not assess the broader conclusions about attachment and interoception.

The ANOVA discrepancy could be resolved by the authors' analysis output. The uncounted discrepancies above, including the two ANOVA lines, including the regression degrees of freedom and the sample-size mismatches, are listed for reference and are not part of the verdict.

# Audit Report: Blunted reward-related striatal activity and behavioral disinhibition as a pathway to adolescent cannabis and e-cigarette use.

- Work ID: `psyc-pmc13411140`
- Track: `psych-behavior`
- DOI: `10.3389/fradm.2026.1741884`
- PMCID: `PMC13411140`
- Journal: Frontiers in adolescent medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13411140` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13411140&retmode=xml` (SHA-256: `d3c86eb94d7fa92593a14d93998abc5f31001aef78da678af9ef46d943751562`)

The paper reports a Monetary Incentive Delay fMRI task, with self-reported impulsivity (UPPS-P) at Wave 1 and externalizing symptoms (YSR) and days of cannabis, e-cigarette and alcohol use at Wave 2, about 15 months later. Table 1 prints Wave 1 n = 153 and Wave 2 n = 140. The Methods describe the analysed subsample as 140 adolescents, and the text gives Wave 1 n = 164 and Wave 2 n = 151 before 11 exclusions. The source audited is the JATS full text. Supplementary Tables S1 to S8 and the supplementary text were not retrieved, so the mediation models could not be checked beyond their printed summaries.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the printed statistics of the behavioral ANOVAs (Results and Figure 1), the t tests on striatal and insula activity (Figure 2), the Pearson correlations (Results and the Figure 2 caption), the sample-size statements (Methods and Table 1), and the indirect-effect confidence intervals (abstract, Results and Figure 3). The quotations below are verbatim from the source.

- Results, Figure 1B: "F (2,304) = 164, p > 0.001" for hit rates by cue valence.
- Results: "r (107)=-0.09, p = 0.6" and "r (107) = 0.12, p = 0.3" for insula activity against impulsivity and target reaction time.
- Figure 2 caption: "Insula activity did not correlate with RT", followed by r(151) = 0.12, p = 0.3.
- Methods (not sealed): "An additional 11 participants were excluded from subsequent analyses given failed MRI quality control (e.g., excessive motion, n = 5)", followed by "incomplete behavioral data (e.g., terminated scan earlier, n = 5)".
- Table 1: "Wave 1 ( n = 153)" and "Wave 2 ( n = 140)", with the sex, Hispanic and race rows.

## Deterministic Forensic Verification

Of 26 reported test statistics (13 t, 4 F and 9 r), the kernel was run on the F and r rows, and the t rows were recomputed by hand, because the Methods state a Bonferroni correction (n = 3) for the follow-up comparisons and the nhst kernel tests only unadjusted p values. In total 14 checks were sealed: 4 that fail and 10 that reproduce. Table 1 rows were checked as contingency tables with the printed percentages.

Sealed failures:

- chk-f-hr-inequality (MINOR_NHST_DRIFT): F(2,304) = 164 is printed with p > 0.001. Computed p = 4.9e-49 (derived). The inequality is false under the printed df, and the decision is unchanged.
- chk-r107-insula-rt-p (MINOR_NHST_DRIFT): r = 0.12 with printed df 107 gives two-tailed p = 0.214 (derived), against the printed 0.3.
- chk-r107-insula-impulsivity-p (MINOR_NHST_DRIFT): r = -0.09 with printed df 107 gives two-tailed p = 0.352 (derived), against the printed 0.6.
- chk-insula-rt-df (CLAIM_CONSISTENCY_MISMATCH): the Results print r(107) = 0.12, p = 0.3 for insula activity against reaction time, and the Figure 2 caption prints r(151) = 0.12, p = 0.3 for the same correlation. The degrees of freedom differ by 44. The Wave 1 sample of 153 gives 151.

Sealed passes: Table 1 Wave 1 and Wave 2 sex and Hispanic rows (chk-t1-sex-w1, chk-t1-sex-w2, chk-t1-hispanic-w1, chk-t1-hispanic-w2), Table 1 race rows (chk-t1-race-w1, chk-t1-race-w2), the trial composition of 72, 72 and 24 of 168 (chk-trial-composition), and F(2,304) = 66.3, 21.1 and 3.96 (three checks). Derived percentages from the Table 1 counts reproduce at the printed decimals, and the counts sum exactly to the printed header n.

Rows that were run and not sealed, with the reason for each:

- Exclusion breakdown (Methods). The text gives 11 exclusions and two counts of n = 5. Each count follows an "e.g." example, so the text does not say that the two counts cover all exclusions, and the sum of 10 is not a stated total. The total of 11 is consistent with 164 - 11 = 153.
- r(107) = -0.18, p = 0.03 (Results, impulsivity). Two-tailed p at df 107 is 0.061 (derived; rounding range 0.054 to 0.069). One-tailed p is 0.031. At df 151, the value the Figure 2 caption prints for sibling correlations, the two-tailed p is 0.026, which rounds to the printed 0.03. The tails are not stated and the df is inconsistent in the paper, so the result depends on an unstated choice and is not sealed. This row bears on the abstract's claim of lower impulsivity, and the Introduction states that the direction of this association was not specified.
- r(107) = -0.17, p = 0.04 (Results, insula activity and hit rate). Two-tailed p 0.077 at df 107 and 0.036 at df 151; one-tailed 0.039 at df 107. Unsealed for the same reason.
- r(151) = 0.12, p = 0.3 and r(151) = -0.10, p = 0.4 (Figure 2 caption). Two-tailed p 0.140 and 0.219. Multiplying by 2 gives 0.279 and 0.437, which round to the printed values. A correction of 2 is not stated in the paper, so these are unsealed.
- r(107) = 0.03, p = 0.7. Two-tailed 0.757 at the point value, and 0.718 to 0.796 across the rounding of r. The kernel passes it, so it is not sealed.
- Figure 1 t tests (t = 9.04, 9.62, 5.88, 9.01, 15.4, 10.5, 6.26, 4.52 and 2.47). Unadjusted p values for the first eight are below 0.001, and each stays below 0.001 under a factor of 3. t = 2.47 gives 0.0146 unadjusted and 0.044 under a factor of 3, which rounds to the printed 0.04.
- Figure 2 t tests (3.34, 3.27, 3.62, 1.92). Under a factor of 3, t = 3.34 gives 0.0032 (printed 0.003), t = 3.62 gives 0.0012 (printed 0.001) and t = 1.92 gives 0.170 (printed 0.17). t = 3.27 gives 0.0040 against the printed 0.002. No integer multiplier of the unadjusted 0.0013 gives 0.002 (factors 1, 2 and 3 give 0.0013, 0.0027 and 0.0040). These are reported by hand because the kernel tests unadjusted p only.
- Abstract and Results confidence limits for the indirect effects. The abstract prints (-0.04, -0.001) for cannabis and (-0.05, -0.004) for e-cigarettes. Results and Figure 3 print (-0.03, -0.001) and (-0.06, -0.003). Each pair meets only at a rounding tie (-0.035, -0.055 and -0.0035), so the matched-claim tolerance passes them and they are listed here.
- Table 1 multiracial footnote. The footnote percentages (0.7, 1.4, 2.9 and 2.1) reproduce on n = 140 but three of the four do not reproduce on the Wave 1 header n of 153 (1.3, 2.6 and 2.0 would be printed). The footnote states no denominator, so this is unsealed.
- Grade-level counts (Wave 1: 95 + 58 = 153; Wave 2: 62 + 71 + 7 = 140) sum to the header n. They are count-only rows and are not substantive.
- Retention rate. The printed 91.5% equals 140 / 153 (derived 91.50%). It reproduces but was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The sealed failures change the printed p values by amounts that do not alter any significance decision. For the F statistic, the printed p > 0.001 contradicts the printed F of 164, for which p = 0.001 would need F of about 7.07. For the two correlations at df 107, the printed p of 0.3 would require r of about 0.100 (derived), and the printed p of 0.6 would require r of about 0.051. The printed coefficients are 0.12 and -0.09, so the printed p values do not follow from them at this df.

For the degrees of freedom, using 151 in place of 107 would bring the printed p values for r = -0.18, r = -0.17 and r = 0.03 into line with two-tailed tests (0.026, 0.036 and 0.713, derived). It would not bring the two insula p values (0.3 and 0.6) into line. This suggests, but does not establish, that 107 is the value in error.

For the impulsivity correlation, the printed p of 0.03 at df 107 is reproduced as a one-tailed value (0.0305, derived) and not as a two-tailed value. At df 151, which corresponds to the Wave 1 n of 153 in Table 1, the two-tailed p is 0.026 and the one-tailed p is 0.013. Under a two-tailed test at df 107 the p would be 0.061, so the abstract's statement about lower impulsivity would not reach the 0.05 threshold. Which df and test were used cannot be determined from the printed text, and this is the main unresolved point in the paper's correlational results.

The mechanism diagram shows the analysis chain as printed: left striatal gain-cue activity, impulsivity, externalizing symptoms, and later substance-use days. It is a description of the model structure and carries no numerical result.

## Falsification Checks & Alternative Explanations

For each sealed failure, the alternatives were rerun. For the F inequality, a second denominator df (N = 140, df2 = 280) gives p = 7.2e-48, so no df reproduces the printed inequality. For the two correlations, a denominator of N = 153 (df 151) gives two-tailed p = 0.140 for r = 0.12 and 0.269 for r = -0.09, and a one-tailed test gives 0.107 and 0.176 at df 107. Only a factor of 2 at df 151 reproduces the printed value for r = 0.12 (0.279), and that factor is not stated. For r = -0.09, the same factor gives 0.537 at the printed r and 0.486 to 0.592 across its rounding, so 0.6 is reached only at the edge. The factor does not fit the other correlations: doubling gives 0.052 for r = -0.18 (printed 0.03) and 0.071 for r = -0.17 (printed 0.04) at df 151. No single tested method reproduces the whole set. For the df mismatch, no subsample of 109 participants is described that would give df 107.

Alternative explanations that the paper does not rule out include a different degrees-of-freedom convention for the correlations, a different tail for the correlations, an unstated correction across the striatal and insula regions, and missing-data handling that differs between analyses. Each would change the printed p values for the rows listed above. The report does not decide between these. It records that the printed p values for the correlations are consistent with a two-tailed test at df 151, or a one-tailed test at df 107, for r = -0.18 and r = -0.17, and that the two insula correlations do not follow from the same choices.

The Methods state that tests on the behavioral outcomes used Bonferroni-corrected follow-up comparisons with n = 3, and the figures carry the same correction. The adjusted p values were therefore recomputed by hand and not sealed. The reproduction of the Figure 2 t values under a factor of 3 is consistent, except for t = 3.27, which is listed above.

The paper's own limitations section acknowledges the directional ordering of the mediation chain, the single-timepoint brain measurement, the predominantly Hispanic sample, and the COVID-19 disruption at follow-up. These limitations bear on the mediation claims, which this audit could not recompute.

## Limitations & Scope of Verdict

The audit covers the JATS full text of the paper. Supplementary Tables S1 to S8 and the supplementary text were not retrieved, so the mediation models, bootstrap confidence intervals and the Table S3 to S8 coefficients could not be checked. No participant-level data were available, so the mediation and bootstrap results are reported only as printed.

Four sealed checks show a discrepancy in a p value or a degrees-of-freedom value. None of them changes a significance decision. The row that could, the impulsivity correlation, is unsealed because its df and tails are uncertain. The verdict is therefore limited to the rows sealed here. It does not state whether the impulsivity result is significant under the test the authors used, because the printed text does not identify that test.

The verdict is FINDING_CONFIRMED on the four sealed checks. The headline impact is recorded as not affecting the headline, because the sealed rows are a misprinted F inequality, two non-significant insula correlations, and the degrees of freedom of one of them. This judgment does not extend to the unsealed impulsivity row, which is the item most likely to bear on the headline claim.

# Audit Report: Overcoming Bias: Cognitive Control Reduces Susceptibility to Framing Effects in Evaluating Musical Performance

- Work ID: `psyc-pmc5906609`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-018-24528-3`
- PMCID: `PMC5906609`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc5906609` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5906609&retmode=xml` (SHA-256: `f6c719a1b262ea8f589775030bb95d0416469a146ea74f521da28f5e73c0083c`)

The paper reports an fMRI study with 20 participants without formal music training. Each participant heard eight pairs of piano excerpts, each pair framed once as professional and once as student. The behavioral outcome is the difference in enjoyment ratings between the two framings, and the neural and structural measures are regional activity in the dorsolateral prefrontal cortex (dlPFC) and ventromedial prefrontal cortex (vmPFC), together with diffusion-based structural connectivity of cortico-striatal pathways. The audit used the JATS full text. No registry record was retrieved for this paper, and no value was read off a figure image. The audit used only the statistics printed in the Results text and the two regression tables.

## Audited Claims & Verbatim Quotes

The behavioral framing effect is reported as "Wilcoxon signed-rank test, z = 2.750, p = 0.006, paired two-sided test", with means of 4.74 (SD 0.65) for professional framing and 4.48 (SD 0.72) for student framing.

The vmPFC activation difference is reported as "Wilcoxon signed-rank test, z = 2.203, p = 0.0276, two-sided", and the dlPFC time-course difference as "Wilcoxon signed-rank test, z = 3.472, p = 0.0005, two-sided".

The structural connectivity correlation is reported as "Spearman's rho = -0.4917, P = 0.0277, two-sided", with the statement that the average connectivity of both cortico-striatal pathways negatively correlated with the tendency to prefer a professional player.

Table 1 reports unstandardized OLS coefficients with clustered standard errors for four regional predictors and a constant, with a printed R-squared of 0.426 and N = 20. Table 2 reports coefficients with robust standard errors for three predictors and a constant, with a printed R-squared of 0.420.

## Deterministic Forensic Verification

Four checks were run and each reproduced. Every value in this section is printed in the paper unless marked as derived.

Check 1 (`nhst`, z). The printed z = 2.750 gives a derived two-sided p of 0.00596, which rounds to the printed p = 0.006 at three decimals.

Check 2 (`nhst`, z). The printed z = 2.203 gives a derived two-sided p of 0.02759, which rounds to the printed p = 0.0276 at four decimals.

Check 3 (`nhst`, z). The printed z = 3.472 gives a derived two-sided p of 0.00052, which rounds to the printed p = 0.0005 at four decimals.

Check 4 (`nhst`, r). The printed Spearman rho of -0.4917 with n = 20 (df = 18) gives a derived two-sided p of 0.02767, which rounds to the printed P = 0.0277 at four decimals. The audit code transforms rho to t using df = N - 2.

Derived t and p values for the regression tables were computed from the printed coefficients and standard errors and were not counted as checks. For Table 1, the vmPFC coefficient (0.838, SE 0.300) gives a derived t of 2.79 and p of 0.014 on 15 residual degrees of freedom, consistent with its single star. The fusiform, left OFC and constant rows are unstarred and give derived p values of 0.082, 0.749 and 0.875 on the same basis. For Table 2, the four starred coefficients give derived p values of 0.034, 0.023, 0.019 and 0.040 on 16 residual degrees of freedom, each below 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three stages of the audit: the canonical source, the four counted statistic checks, and the verdict. No counterfactual value was needed, because every counted check reproduced within its printed precision.

One starred coefficient in Table 1 does not reproduce under one plausible degrees-of-freedom convention, and it is discussed but not counted. The dlPFC coefficient (-0.788, SE 0.372) gives a derived t of -2.118. Across the rounding interval of the coefficient and its SE (coefficient between -0.7885 and -0.7875, SE between 0.3715 and 0.3725), the derived t lies between -2.114 and -2.122. On 15 residual degrees of freedom the two-sided p lies between 0.051 and 0.052, which does not fall below 0.05 and so does not match the single star. On 19 degrees of freedom, which corresponds to the 20 participant clusters named in the Table 1 note, the derived p lies between 0.047 and 0.048 and matches the star. The paper does not state which convention was used. Because the mismatch disappears under a plausible clustered-error degrees-of-freedom convention that the paper does not rule out, it is recorded here and not counted.

For the Table 1 R-squared of 0.426 with four predictors and N = 20, the implied overall F(4,15) is derived as 2.78 and was not printed. No overall F was reported, so no test of the model was counted.

The Results text reports mean ratings of 4.74 and 4.48 without a stated number of ratings per condition. Because the number of ratings entering each mean is not printed, a GRIM or GRIMMER test was not run.

## Falsification Checks & Alternative Explanations

The verdict is REPRODUCED_CLEAN. Each counted check reproduced, and a methods statement is recorded for each. The principal alternative explanation for the starred dlPFC coefficient is the degrees-of-freedom convention noted above, which the paper does not state. The second alternative is that the Wilcoxon and Spearman p-values were computed with exact or permutation methods rather than the normal approximation used here. The printed values match the normal approximation to the printed precision, so that alternative is consistent with the reproduced p-values, but the paper does not state which method was used, and the audit does not rule out an exact method with a similar result.

No multiple-comparison correction is reported across the four regions, the two regression tables, and the connectivity analyses. The audit did not test whether such a correction would alter any starred result.

## Limitations & Scope of Verdict

This audit covers the statistics printed in the Results text and in the two regression tables of the JATS full text. It does not assess the fMRI preprocessing pipeline, the design, the choice of regions of interest, or the interpretation of the findings. The Table 1 and Table 2 regression statistics were not counted as substantive checks because only standard errors and coefficients are printed, not t values or confidence intervals. The figures, the supplementary information, and the time-course analyses were not checked and no value was read off a figure image. The structural connectivity results are reported as Spearman and regression statistics; the underlying tractography outputs were not available and were not re-estimated. The verdict is therefore limited to the recomputability of the printed statistics and does not extend to the neural measurements themselves.

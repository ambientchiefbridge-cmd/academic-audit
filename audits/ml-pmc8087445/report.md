# Audit Report: High social status males experience accelerated epigenetic aging in wild baboons.

- Work ID: `ml-pmc8087445`
- Track: `ml-compbio`
- DOI: `10.7554/elife.66128`
- PMCID: `PMC8087445`
- Journal: eLife

## Target Work & Canonical Source Anchors

This audit covers the eLife research article with DOI 10.7554/elife.66128 (PMCID PMC8087445, published 2021). The canonical source is the PMC JATS XML retrieved from the NCBI efetch endpoint listed above, with SHA-256 deeaa33d529bb127107211c278b43acd90773bd04f26eb3305c0f1a6b8d516c7. The cached file was parsed for one table, 17 figures, and six referenced supplement files. The precheck reported no retracted references and no spinbot or fabrication leads. The reference-integrity lookup returned HTTP 429 and was not completed, so the citation check is not part of this audit.

The methods state a sample of N = 277 blood samples from 245 wild baboons in the Amboseli population. They also state that 13 females and 15 males were sampled twice, and one female and one male were sampled three times. These counts reconcile arithmetically: 245 animals plus 32 additional samples (13 + 15 + 2 + 2) gives 277 samples (derived). The clock results give 142 female samples and 135 male samples, which sum to 277 (printed values, derived sum).

The editorial metadata lists data-deposit DOIs and a GitHub repository. Those resources were not downloaded for this audit, and no value in this report comes from them.

## Audited Claims & Verbatim Quotes

Three printed Pearson correlations between predicted and chronological age are audited. Each quote was extracted with `desk.py quote` and matches the cached XML. The spacing inside exponents (for example "10 -30") is an artifact of the JATS export and is reproduced as the locator returns it.

1. Female clock, Figure 1 caption: "Pearson’s r = 0.78, p=6.78×10 -30 , N = 142 samples".
2. Male clock, results text: "Pearson’s r = 0.86, p=5.49×10 -41" with "males: N = 135".
3. Pooled clock, results text: "Pearson’s r = 0.762, p=9.70×10 -54", with the full sample given in the methods as "N = 277 samples from 245 animals".

Table 1 is quoted for its heading and sample sizes only: "Separate linear models for Δ age were fit for females (N = 66) and for males (N = 93) for whom no data values were missing." Its coefficients were not used in a check.

## Deterministic Forensic Verification

Three `nhst` checks were run with test type r, two-sided, and degrees of freedom N − 2. The printed inputs are r, N, and the reported p-value. The derived values are the degrees of freedom, the recomputed p-value, the rounding interval for r, and the p-value range over that interval.

| Claim | Printed r | Printed N | df (derived) | Recomputed two-sided p (derived) | Printed p | r interval from rounding (derived) | p range over interval (derived) | Printed p inside range |
|---|---|---|---|---|---|---|---|---|
| Female | 0.78 | 142 | 140 | 2.71×10−30 | 6.78×10−30 | 0.775 to 0.785 | 6.56×10−31 to 1.08×10−29 | yes |
| Male | 0.86 | 135 | 133 | 1.11×10−40 | 5.49×10−41 | 0.855 to 0.865 | 1.17×10−41 to 9.59×10−40 | yes |
| Pooled | 0.762 | 277 | 275 | 8.02×10−54 | 9.70×10−54 | 0.7615 to 0.7625 | 6.24×10−54 to 1.03×10−53 | yes |

Each printed p-value lies inside the range implied by rounding the printed r at the printed N, so all three checks return a clean verdict. The `nhst` kernel compares the recomputed and printed p-values with an absolute tolerance of 0.5×10^(−p_decimals). At the default p_decimals of 3, that tolerance is 0.0005, which is larger than all three printed p-values. The tool-level comparison is therefore not informative for these values. The substantive basis for the verdict is the rounding-interval analysis above.

A binomial result is also printed: "binomial test p=5.95×10−5" for 26 of 30 later-collected samples predicted to be from older animals (26 of 30 is 86.7 percent, printed as 87 percent). The two-sided exact binomial p-value at p = 0.5 recomputes to 5.9476×10−5, which matches the printed value at its printed precision. This result is not counted as a verified check because the kernel has no binomial test type.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: the printed r and N, the degrees of freedom, the recomputed two-sided p-value, and the comparison with the printed p-value through the rounding interval.

For each check, the counterfactual question is which r would reproduce the printed p-value at the printed N. The implied values are 0.86158 for the male correlation (N = 135), 0.7767 for the female correlation (N = 142), and 0.76162 for the pooled correlation (N = 277), all derived. Each implied value lies inside the printed-rounding interval for its r, so no r outside printed rounding is needed.

Sensitivity to r is large. Across the male interval r in [0.855, 0.865] at N = 135, the recomputed p-value ranges from 1.17×10−41 to 9.59×10−40, a span of roughly 80-fold (derived). Sensitivity to N at the printed r of 0.86 is also visible: N = 134 gives p = 2.18×10−40, N = 135 gives 1.11×10−40, and N = 136 gives 5.62×10−41 (derived). The N = 136 value is close to the printed 5.49×10−41 but is not an exact match. This audit does not determine whether the printed male p-value reflects rounding of r or a one-sample difference in N.

## Falsification Checks & Alternative Explanations

Non-independence is the main alternative explanation. Thirty-two of the 277 samples are repeats from the same animal (derived), and the N − 2 degrees of freedom used here treat every sample as independent. The printed p-values are consistent with that convention, which indicates the authors used it, but the audit cannot confirm it. A model with animal-level random effects would produce different degrees of freedom and different p-values. That alternative was not tested.

The pooled correlation is assumed to refer to the full N = 277 samples, because the text gives no other sample size for that statement. If it refers to a subset, the implied N changes and the pooled result would need to be recomputed.

A discrepancy was noticed but not counted. The revised text says "males in the data set (N = 140)" for a new age-prediction analysis, while the male correlation in the Figure 1 caption uses N = 135. The Table 1 models use 66 females and 93 males after excluding missing values, and the text says so. These are described as different analyses, and no check depends on the difference.

The following were not checked. Table 1 prints β and p-values but no standard errors or t-statistics, so those p-values cannot be recomputed from the printed values. The paired t-test (t = −2.99, p = 0.011) was not checked because the degrees of freedom are not printed in the sentence reviewed. The sex-by-age interaction (β = 0.448, p = 9.66×10−19, N = 277) was not checked because no standard error is printed. The BMI correlations were not checked because their sample sizes are not printed in the sentences reviewed.

## Limitations & Scope of Verdict

The clean verdict covers three printed Pearson correlation p-values. Each was checked against its printed r and printed sample size under a two-sided test with N − 2 degrees of freedom. The verdict does not cover the raw RRBS data, the deposited archive, the GitHub code, the supplement files, or any regression coefficient in Table 1.

Printed values used in this report are the r values (0.78, 0.86, 0.762), the sample sizes (142, 135, 277, 245, 66, 93), the printed p-values, the 26 of 30 count and the printed 87 percent. Derived values are the degrees of freedom, the recomputed p-values, the rounding intervals, the implied r values, the exact binomial p-value, and the arithmetic sums. No value was read from a figure image. All numbers come from the cached XML text or from the computations described above.

The verdict is limited to whether the printed correlation p-values agree with the printed r and N. It does not evaluate whether the paper's interpretation about social status and epigenetic aging is supported, and it does not evaluate the dominance-rank or sex-difference analyses.

# Audit Report: Impulsivity is the principal correlate of problematic internet use in young adults with attention-deficit/hyperactivity disorder: a cross-sectional clinical study.

- Work ID: `psyc-pmc13752202`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyt.2026.1974570`
- PMCID: `PMC13752202`
- Journal: Frontiers in psychiatry

## Target Work & Canonical Source Anchors

The target is a 2026 cross-sectional clinical study of adults with attention-deficit/hyperactivity disorder who were screened for problematic internet use with the Internet Addiction Test (IAT). The canonical source is the PMC JATS XML cached at the anchor below. The source contains four tables. This audit uses Table 2 (the Spearman correlation family of nine psychometric measures) and Table 3 (BIS-11, DERS, and related measures compared across three internet-use categories), together with the Results and Methods text that describes the same analyses.

- `pmc_pmc13752202` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13752202&retmode=xml` (SHA-256: `bf5b3d333494b608735d179c9620383413cd2b79d4917fec0c9f6a56eaee6f26`)

Every value in this report is either printed in the source, derived by the audit from printed values, or a deterministic output of the verifier named in the checks. No figure image was read for any value. The derived quantities are labeled where they appear.

## Audited Claims & Verbatim Quotes

The five checks recompute the following printed claims. Each quotation is returned by the verified quote tool against the cached JATS XML.

- Emotional dysregulation and IAT score: "rho = 0.229, n = 198, p = 0.001" (Results, Table 2 family).
- Depressive symptoms and IAT score: "rho = 0.205, n = 179", with unadjusted p = 0.006 reported in the same sentence.
- BIS-11 across internet-use categories, Table 3: "BIS-11 total 75.43 (12.77) [49] 82.18 (16.27) [131] 90.19 (15.96) [31] 15.67" with the printed H statistic in the final column.
- Methods, correlation test: "bivariate associations were tested with Spearman rank correlations".
- Methods, group comparison: "Continuous variables are mean (SD) [n] and were compared with the Kruskal-Wallis test".

The bracketed values in Table 3 are group sizes under the stated convention "mean (SD) [n]". The three bracketed sizes for BIS-11 sum to 211 (49 + 131 + 31, derived), which equals the n printed for the impulsivity correlation in the Results. The three bracketed sizes for DERS sum to 198 (46 + 123 + 29, derived), which equals the n printed for the emotional dysregulation correlation. These two sums support reading the brackets as group sizes.

## Deterministic Forensic Verification

Check 1 (`nhst`, Spearman, rho = 0.229, n = 198). The verifier computes a two-sided p from the t approximation with df = 196. The recomputed value is p = 0.00117 (derived). The printed value is p = 0.001. Rounding rho to the interval 0.2285 to 0.2295 yields p between 0.00114 and 0.00120 (derived). The printed value falls inside those bounds at three decimals.

Check 2 (`nhst`, Spearman, rho = 0.205, n = 179). The recomputed p is 0.00591 (derived, df = 177). Rounding rho to 0.2045 to 0.2055 yields p between 0.00579 and 0.00603 (derived). The printed value is 0.006, which is inside the bounds.

Check 3 (`nhst`, chi-square approximation, H = 15.67, df = 2). The recomputed p is 0.000396 (derived). The df of 2 follows from three groups (derived). The printed value is p < 0.001, which is satisfied. The table's Benjamini-Hochberg adjusted value of 0.005 was not recomputed, because that requires all eighteen omnibus p values, which are not printed in full.

Check 4 (`grim`, n = 49, mean 75.43). The integer sum 3696 divided by 49 gives 75.4286 (derived), which rounds to the printed 75.43. The check assumes integer item scores, which the cached text does not state explicitly for the BIS-11 total.

Check 5 (`grimmer`, n = 131, mean 82.18, SD 16.27). The verifier finds a feasible integer-score configuration under the sample-SD convention. The closest feasible SD on the two-decimal grid is 16.2653 (derived), which rounds to 16.27.

The Holm family check on Table 2 is a separate computation outside the registered check types. Table 2 reports 36 pairwise Spearman correlations with asterisks, and gives the pairwise n only as a range of 172 to 211. Bounding each adjusted p over that range (derived) reproduces the printed significance symbols. For the emotional dysregulation and IAT correlation (rho = 0.229), the Holm-adjusted p lies between 0.0153 and 0.0478, which contains the 0.022 stated in the Results. For the depressive and state-anxiety correlations (rho = 0.205), the adjusted p lies between 0.0499 and 0.1257, which contains the 0.106 stated in the Results.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows how each printed statistic is traced to its input. The inputs are the printed rho, the printed n, and the printed test. The output is a recomputed p, which is then compared with the printed p using the rounding interval of the input.

The sensitivity to the sample size is large for the correlation tests. For rho = 0.229, the recomputed p is 0.00117 at n = 198 (derived). At the lower bound of the pairwise n range, n = 172, the same rho gives p = 0.00251 (derived), and at the upper bound, n = 211, it gives p = 0.0008 (derived). The printed p of 0.001 is consistent with n = 198 but would also be consistent with a different n within this range, so the sample size used for each pair is an unresolved input.

The Kruskal-Wallis result is insensitive to the rounding of H. The p-value stays below 0.001 for any H of at least 13.816 (derived from the chi-square threshold with df = 2), and the lower rounding bound of H = 15.665 is well above that threshold.

## Falsification Checks & Alternative Explanations

The GRIM and GRIMMER checks are only valid if the BIS-11 total is a sum of integer item scores over the stated group sizes. If some totals were prorated for missing items, the mean would not be an integer divided by n, and the check could fail for benign reasons. The checks did not fail, which is consistent with complete integer totals but does not establish that the totals were complete.

The Spearman p-values were recomputed with the t approximation used by the verifier. An exact permutation test would give a slightly different p. An exact permutation test could give a different p-value; it was not computed in this audit.

The Holm bounds in the Results depend on the pairwise n, which is printed only as a range. A different per-pair n within 172 to 211 would move the adjusted values, so the bounds are wide. The check shows the printed values are inside the bounds, not that they are uniquely determined.

Alternative explanations that would produce the same printed numbers include a different tie-handling convention in the Spearman computation and a missing-data pattern that shifts n within the range. Neither was tested against raw data, which are not available.

## Limitations & Scope of Verdict

The verdict covers five registered checks and one separate Holm-bound computation. It does not cover the Benjamini-Hochberg adjusted p-values in Table 3, the multivariable regression coefficients (b = 0.317 and b = 0.091), or the post hoc Dunn comparisons, because those require data or inputs that are not printed in full. The supplementary tables cited in the paper were not used, and the cache does not contain them.

The verdict does not assess the study design or the interpretation of the correlations as a principal correlate. Only the arithmetic of the printed statistics is audited here.

The REPRODUCED_CLEAN verdict means that the five recomputed values match their printed values within rounding, and that the Holm-adjusted symbols in Table 2 fall within bounds derived from the printed n range. It does not mean the paper is free of error.

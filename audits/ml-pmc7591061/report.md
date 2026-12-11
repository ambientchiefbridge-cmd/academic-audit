# Audit Report: Finding, visualizing, and quantifying latent structure across diverse animal vocal repertoires.

- Work ID: `ml-pmc7591061`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pcbi.1008228`
- PMCID: `PMC7591061`
- Journal: PLoS computational biology

## Target Work & Canonical Source Anchors

- `pmc_pmc7591061` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7591061&retmode=xml` (SHA-256: `b5d3f5356e063ee1c2fb5c6de44e55d88f29a7f109a836747ac03133da0efa73`)

The target is a 2020 PLoS Computational Biology article by Sainburg, Thielk, and Gentner. It applies UMAP latent projections to vocalizations from several species and compares clustering of those projections with hand-labeled categories. The only canonical source used is the PMC JATS XML listed above, which was retrieved into the local cache and hashed. The precheck output reports one table, twenty figures, twelve supplement files, and four GitHub repository links; these counts are printed values from the precheck run. The supplement files and the repositories were not retrieved for this audit, and no raw vocalization recordings were analyzed.

## Audited Claims & Verbatim Quotes

Three printed test statistics in the Results section were selected because each has a printed degree-of-freedom value and a printed p bound. Each is quoted from the cached JATS record in section `sec003`:

- Silhouette comparison across projections: "H(2) = 632; p < 10 -10". The spacing in "10 -10" is the JATS flattening of a superscript and is kept as returned by the quote tool.
- Silhouette comparison against chance: "H(2) = 1396, p < 10 -10".
- Songbird versus mammal comparison: "χ 2 (1) = 20, p < 10 -5".

The methods passages that define each test are quoted in the falsification section below.

## Deterministic Forensic Verification

Three `nhst` checks were run, each with `REPRODUCED_CLEAN` as the claimed verdict. Each check takes the printed statistic and degrees of freedom, recomputes the upper-tail probability, and tests that value against the printed bound. The recomputed probabilities below were computed by the check and by a separate calculation:

1. H = 632 at 2 degrees of freedom. Recomputed p = 5.8e-138 (derived). The printed bound p < 10^-10 holds.
2. H = 1396 at 2 degrees of freedom. Recomputed p = 7.3e-304 (derived). The printed bound p < 10^-10 holds.
3. chi-square = 20 at 1 degree of freedom. Recomputed p = 7.7e-6 (derived). The printed bound p < 10^-5 holds.

These are asymptotic chi-square approximations to the Kruskal-Wallis and likelihood-ratio statistics. Exact permutation p-values were not recomputed.

Discrepancies seen but not counted:

- The methods describe the chance comparison as real silhouette coefficients against permuted labels, which is two groups. Under that description the degrees of freedom would be 1, not the printed 2. The printed bound holds at either value; at 1 degree of freedom the recomputed p is 1.6e-305 (derived).
- Table 1, Cassin's vireo, KMeans/UMAP row: the printed V-measure is 0.875. The harmonic mean of the printed homogeneity (0.9280) and completeness (0.8290) is 0.8757 (derived). Rounding of the four-decimal inputs bounds that harmonic mean to [0.87566, 0.87576] (derived). The printed value's own rounding interval is [0.8745, 0.8755], so the two do not overlap. The gap is 0.0007 and was not counted as a check.
- The other three Cassin's vireo rows agree with the harmonic mean within their rounding intervals (derived).
- The finch rows report means and standard deviations across individual birds (printed). The harmonic-mean identity is therefore not expected to hold for them. For example, the Koumura HDBSCAN/PCA row prints V = 0.902, while the harmonic mean of the printed mean homogeneity (0.968) and completeness (0.86) is 0.9108 (derived). These differences were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct consistency test. The printed statistic and degrees of freedom fix one tail probability, and the printed bound either contains that probability or does not. The thresholds below were computed from the chi-square survival function (derived). At 2 degrees of freedom, the upper-tail probability is exp(-H/2), so a printed H below 46.05 would fail p < 10^-10. At 1 degree of freedom, a printed chi-square below 19.51 would fail p < 10^-5. The printed values 632, 1396, and 20 all lie above these thresholds.

For the H = 1396 comparison, changing the degrees of freedom from 2 to 1 moves the recomputed probability from 7.3e-304 to 1.6e-305 (derived). The bound holds under both values. No value in this section was read from a figure. Every number is either printed in the Results text or derived from printed values.

## Falsification Checks & Alternative Explanations

Each `REPRODUCED_CLEAN` check carries a methods quote. For the H = 632 comparison, the methods state: "Silhouette scores were compared across projections using a Kruskal-Wallis H-test over silhouette coefficients." For the H = 1396 comparison, the methods state: "Silhouette scores were compared to chance using a Kruskal-Wallis H-test over silhouette coefficients versus silhouette coefficients where labels are randomly permuted." For the songbird comparison, the methods state: "we used a likelihood ratio test between linear mixed-effects models predicting the Hopkin’s statistic for each individual." A likelihood-ratio test that adds one class term has one degree of freedom, which matches the printed df of 1.

Alternative explanations considered. First, the printed H values could come from an exact permutation test rather than the chi-square approximation. The printed bounds would then be checked against a different reference distribution, which this audit did not compute. Second, the H(2) label on the two-group chance comparison may be a reporting convention. The degrees-of-freedom note above addresses this, and the bound holds under either value. Third, the songbird statistic is a likelihood-ratio chi-square, so it is checked as chi-square. The mixed-model coefficient estimates cannot be recomputed from the text because the per-individual Hopkin’s values are not printed. None of these alternatives changes the outcome of the three recomputed checks.

## Limitations & Scope of Verdict

The verdict covers three printed test statistics and their printed bounds. It does not cover the Hopkin’s statistic values, the mixed-effects coefficient estimates, the silhouette values themselves, the UMAP or HDBSCAN outputs, or any figure. The per-individual data and the code were not retrieved, and no GitHub repository was pinned to a commit, so no paper-to-code drift check was run. The supplement files were not examined. The Table 1 discrepancy noted above was not counted, and the finch rows were not tested under the harmonic-mean identity. The `REPRODUCED_CLEAN` verdict means that the three printed test statistics are arithmetically consistent with their printed degrees of freedom and bounds. It does not establish that the underlying analyses are correct.

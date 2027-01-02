# Audit Report: Regional, Layer, and Cell-Type-Specific Connectivity of the Mouse Default Mode Network.

- Work ID: `psyc-pmc8150331`
- Track: `psych-behavior`
- DOI: `10.1016/j.neuron.2020.11.011`
- PMCID: `PMC8150331`
- Journal: Neuron

## Target Work & Canonical Source Anchors

- `pmc_pmc8150331` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8150331&retmode=xml` (SHA-256: `feacc0ce2eceb8c9c2e241841595a130e230262f22306b38a7bf9080615edc93`)

The paper combines whole-brain anterograde viral tracing in mice (300 isocortical injection experiments in wild-type, Emx1-IRES-Cre and Rbp4-Cre lines), resting-state fMRI in 40 mice, and a comparison of matched wild-type and target-defined tracing experiments. The only table in the cached source is the Key Resources Table. It lists reagents, software and data sources and contains no test statistics, counts or percentages. The statistical content appears in the Results text, the figure legends and the Quantification and Statistical Analysis section. Supplementary figures and tables (Figures S2 to S6, Tables S2 to S5) are referred to in the text but are not present in the cached source, so they were not examined.

## Audited Claims & Verbatim Quotes

Two printed statements were recomputed. Both are verbatim from the cached JATS XML.

1. Results, projection analysis: "(projection DMN fraction). We observed a significant positive correlation between these measures (Pearson correlation [r] = 0.94, p < 0.001; Figure 2 B)." The sample size for this correlation is printed in the Figure 2A legend: "the 300 tracing experiments used to quantify fraction of DMN projections (shown by colormap)."
2. Results, matched replicate comparison: "Observed r s values were outside the 95% prediction interval of the model in 21% of all WT-TD pairs (43 pairs above, 80 pairs below)." The denominator is printed in the Methods: "we identified 586 pairs of matched TD and WT experiments, including at least one matched WT for all except 11 TD injections."

The Methods state the convention for the correlation coefficients: "Correlation coefficients reported as "r" refer to the Pearson correlation, and as "r s " refer to the Spearman correlation."

## Deterministic Forensic Verification

Precheck reported tables=1 and nhst_scanned=0. Because a test statistic is printed in the Results text, the paper was not released, and the text was searched for p values, F, t, chi-square, rank sums, n and percentages. The Key Resources Table was opened and contains no statistics. The leads scan listed no count/percentage leads and no estimate-versus-CI leads.

Three substantive checks were run on the printed values, and all three reproduced.

- `chk-r-projection-dmn-fraction` (nhst, Pearson r): r = 0.94 with N = 300 (printed in the Figure 2A legend) gives df = 298 and a two-tailed p of about 3.3e-141 (derived). The printed p < 0.001 is satisfied. The result does not depend on the tail convention.
- `chk-r-l23-class-injection-projection` (nhst, Pearson r): r = 0.91 with N = 46 (the L2/3 IT group printed in the Figure 3A legend) gives df = 44 and a two-tailed p of about 2e-18 (derived), which satisfies the printed p < 0.001.
- `chk-r-l5-class-injection-projection` (nhst, Pearson r): r = 0.96 with N = 76 (the L5 IT group printed in the Figure 3A legend) gives df = 74 and a two-tailed p of about 1e-42 (derived), which satisfies the printed p < 0.001.

Rows run: 3 substantive kernel checks. Rows passed: 3. Rows sealed: 3.

The following printed statements were examined and not sealed. Each is listed with the reason.

- The 21% statement (43 + 80 = 123 of 586 pairs, 123 / 586 = 20.99%, rounds to 21%): the printed arithmetic reproduces, but its only kernel-testable form is a GRIM-type percentage check at n = 586, which the verifier does not count as substantive. Listed rather than sealed.
- r = -0.16, p = 0.005 (Figure S2C) and r = 0.60, p < 0.001 (Figure S2D): the sample size is not printed in the main text and the supplementary legend is not in the cached source, so the df cannot be bound. At N = 300 the r = -0.16 gives a two-tailed p of 0.00548 (derived), which is consistent with the printed 0.005. Not sealed because N is unbound.
- r = 0.91 and r = 0.96 (Figure 3C), and r = 0.94, 0.96 and 0.95 (Figure 4G): the subset sizes are not printed in the text. The printed p < 0.001 is satisfied by any N of about 9 or more (derived), so these statements would not test anything even with N bound.
- WT-WT 0.86 ± 0.07 versus WT-TD 0.78 ± 0.10, p < 0.001, Student's t test: the text does not state the group sizes for these means. If the 627 replicate pairs and the 586 matched pairs are used as the group sizes, a pooled t of about 16.2 (derived) gives p far below 0.001. This is consistent with the printed value but is not sealed, because the mapping of the 627 pairs to this mean is not printed.
- TD 33 ± 17 versus WT 63 ± 21 projected targets, p < 0.001, Student's t test: the group sizes are not printed, so the df cannot be bound.
- Multi-way ANOVA with Tukey post hoc tests (for example p = 0.007, 0.003, 0.01, 0.04 in the Figure 3 and 4 legends and the text), the two-way ANOVA values (p = 0.13, p < 0.0001, p = 0.006 and others), and the one-way ANOVA followed by multiple t tests (p < 0.02). The methods name adjusted procedures and the numerator and denominator degrees of freedom are not printed, so these cannot be recomputed deterministically.
- Voxel percentages (77.6% of the DMN mask in the isocortex, 22.3% elsewhere, 89.6% of the core mask, 2% in the thalamus). These are percentages of a physical voxel mask with an unstated denominator, so they are not testable as findings. The two printed values 77.6 and 22.3 sum to 99.9 (derived), which lies inside the combined rounding range of two values printed to one decimal.
- Count sums: 129 + 66 + 105 = 300 (derived), matching the printed total of 300 experiments, and 12 of 15 in-DMN regions. These are count-only sums with no printed percentages that reproduce, so they are not substantive on their own.
- The fMRI group of 40 mice is not checked against the two Mendeley data parts, whose N values are not reproduced in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three checks and the printed values they use. For the projection correlation, N = 300 (printed) gives df = 298 (derived) and a p below the printed bound. For the two Figure 3 correlations, N = 46 and N = 76 (printed in the Figure 3A legend) give df = 44 and 74 (derived) and p values below the printed bound. The 21% statement, with the printed denominator of 586 and counts 43 and 80, gives 123 outside the interval (derived), which is 20.99% (derived) and rounds to the printed 21%; it is not sealed.

Sensitivity. If the denominator of the percentage were 585 or 587 instead of 586, the value would be 21.03% or 20.96% (derived), which still rounds to 21%, so the check is not sensitive to a one-pair change in the denominator. If the correlation used N = 300 but the degrees of freedom were taken as N - 1 = 299 (derived), the two-tailed p would still be far below 0.001 and the printed statement would be unchanged. The result of each check is therefore insensitive to the alternatives that the paper does not rule out.

Printed, derived and figure-read values. Printed values are r = 0.94, p < 0.001, N = 300, 586 pairs, 43 and 80 pairs, 21% and 11 TD injections. Derived values are the df of 298, the p-values, the count of 123, the fraction of 0.2099, the feasible count range 121 to 125, and the pooled t of about 16.2. No value in either check was read from a figure image.

## Falsification Checks & Alternative Explanations

For each correlation, the alternatives considered were a one-tailed test, a Spearman correlation and a different df convention. For the two Figure 3 correlations, the group sizes are taken from the Figure 3A legend, and the p < 0.001 inequality holds for any N of nine or more, so the result does not depend on which group size is the correct one. The Methods name the Pearson correlation for "r", so the Pearson convention was used. One-tailed and two-tailed tests give the same inequality at this value, and a df of 299 gives the same conclusion. A Spearman correlation would be labeled "r s" in the text, and the printed label is "r", so it was not substituted.

For the percentage (listed, not sealed), the alternatives considered were denominators of 585 and 587, a denominator from the sum of the 586 matched pairs with the 11 unmatched TD injections removed, and a zero-decimal versus two-decimal rounding convention. Each alternative still rounds to the printed 21%. The check therefore reproduces under each of these assumptions.

The checks do not test whether the matching criteria select appropriate replicates, whether the prediction-interval model is correctly specified, or whether the fMRI and tracing datasets are comparable. These are design questions and are outside what a deterministic recomputation from the printed values can address.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with three substantive checks. It reflects only the three printed statements above. The supplementary figures, supplementary tables and the legends of the supplementary figures were not in the cached source and were not examined. Many of the statistical statements in the paper use multi-way ANOVA with Tukey post hoc tests, and their degrees of freedom and adjusted p-values are not printed, so they were listed above rather than sealed.

The data files referenced in the Data Availability section (Mendeley Data) and the online Allen Mouse Brain Connectivity Atlas records were not downloaded or retrieved for this audit. The values checked are those printed in the cached full-text XML. The verdict makes no statement about the correctness of the biological interpretation, the anatomical assignments, or the choice of statistical model.

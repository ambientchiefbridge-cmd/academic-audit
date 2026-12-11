# Audit Report: Opposite initialization to novel cues in dopamine signaling in ventral and posterior striatum in mice.

- Work ID: `psyc-pmc5271609`
- Track: `psych-behavior`
- DOI: `10.7554/elife.21886`
- PMCID: `PMC5271609`
- Journal: eLife

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5271609, cached locally and pinned by SHA-256 `7ba4fa2d2c0b57f5ceae5322e2230ac02144b65d3d8be38ab0dce56fc2c739b3`. The article is a 2017 eLife neuroscience study by Menegas, Babayan, Uchida and Watabe-Uchida. It reports fiber-photometry recordings of dopamine axon signals in ventral striatum (VS) and tail of the striatum (TS) in mice during odor, water and air-puff conditioning. The XML metadata give a received date of 2016-09-27, an acceptance date of 2017-01-04 and a publication date of 2017-01-05. The 99-day turnaround was derived from the first two dates and matches the metadata value.

The XML contains no tables and 25 figures. No figure image was opened, so no value in this report was read from a figure. All values were taken from the running text. The precheck citation screen returned HTTP 400 and did not check references, so no reference-level retraction result is reported. The statistical statements are almost entirely p-values with test names and animal counts (for example "p = 1.76x10^-6, t-test, n = 12 animals"). Those statements do not print a test statistic or degrees of freedom, so they cannot be recomputed deterministically from the text. Only the Pearson correlations, which print r and n, were recomputable.

## Audited Claims & Verbatim Quotes

The Results section reports that novelty responses were correlated with the anterior-posterior location in the striatum: "Novelty responses were correlated with location along the anterior-posterior axis (r = -0.92, p = 1.68x10-9, n = 40 animals, Pearson's correlation)." The next paragraph reports the same analysis for cue and outcome responses, with the statement "Responses for all these factors were correlated with the location along anterior-posterior axis to various degrees (water: r = 0.61, p = 5.76x10-5, nothing: r = -0.16, p = 2.61x10-7, air puff: r = -0.76, p = 4.58x10-8, and omission: r = -0.38, p = 1.68x10-9, n = 40 animals)." The Methods section states: "All analyses considered a value of p≤0.05 significant, and exact p-values are reported in the text."

The audit tests the two statements in which the printed p-value is inconsistent with the printed correlation at the stated sample size: the "nothing" correlation (r = -0.16, p = 2.61x10-7) and the "omission" correlation (r = -0.38, p = 1.68x10-9).

## Deterministic Forensic Verification

Two checks were run with the repository kernel. Both use a two-tailed Pearson test with df = n - 2 = 38, where n = 40 is printed.

1. Check c1, nhst with test r, r = -0.16, printed p = 2.61e-7. The kernel recomputes p = 0.324 (derived). The printed p is significant at alpha 0.05 and the recomputed p is not, so the kernel returns DECISION_P_MISMATCH. The printed r and p cannot both hold at n = 40.
2. Check c2, nhst with test r, r = -0.38, printed p = 1.68e-9. The kernel recomputes p = 0.0156 (derived). Both values are below 0.05, so no decision changes, but the magnitudes differ by about seven orders of magnitude. The kernel returns MINOR_NHST_DRIFT because its drift threshold is an absolute difference of 0.005.

Several other printed correlations were recomputed and are listed here, but they were not counted as defects. The kernel marked them consistent because its tolerance is absolute, and at these magnitudes an absolute tolerance does not detect relative differences. For r = -0.92 (printed p = 1.68e-9), the exact two-tailed p is about 4.8e-17 (derived). For r = 0.61 (printed p = 5.76e-5), the recomputed p is 2.93e-5 (derived), about half the printed value. For r = -0.76 (printed p = 4.58e-8), the recomputed p is 1.29e-8 (derived). The printed p-value for the novelty correlation is the same string as the printed p-value for the omission correlation, which is discussed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares the printed p-values with the values recomputed from each printed r at n = 40, on a log scale. The recomputation uses t = |r| x sqrt((n - 2) / (1 - r^2)) with df = 38, and a two-tailed p from the t distribution (all values derived).

For the nothing correlation, the printed r = -0.16 gives p = 0.324 (derived). Across the printed rounding interval [-0.165, -0.155] the p ranges from 0.309 to 0.340 (derived). A printed p of 2.61e-7 would require |r| of about 0.712 at n = 40, or n of about 1025 at r = -0.16 (both derived).

For the omission correlation, the printed r = -0.38 gives p = 0.0156 (derived). Across the rounding interval [-0.385, -0.375] the p ranges from 0.0142 to 0.0171 (derived). A printed p of 1.68e-9 would require |r| of about 0.787 at n = 40, or n of about 235 at r = -0.38 (both derived).

The rounding of r to two decimals therefore cannot account for either gap. Rounding of p to three significant figures is likewise negligible at these magnitudes (derived).

## Falsification Checks & Alternative Explanations

Each defect check carries three falsification fields. Model adjustment: the text describes these as Pearson correlations with n = 40 animals, and no covariate adjustment is described, so the unadjusted test applies. Tailedness: two-tailed values were used. The one-tailed values are 0.162 for r = -0.16 and 0.0078 for r = -0.38 (derived). Neither tail choice reconciles the printed p-values with the printed correlations. Methods: the quoted methods sentence, "All analyses considered a value of p≤0.05 significant, and exact p-values are reported in the text," confirms the significance threshold but does not specify the correlation test or unit of analysis beyond the text's own description.

Four alternative explanations remain open and cannot be tested from the printed text. The first is a transcription error in r, the correlation: a printed r of about 0.71 (for nothing) or 0.79 (for omission) would reproduce the printed p-values at n = 40. The second is a transcription error in p, with the printed p-values belonging to other rows; the duplicated string 1.68x10-9 for the novelty and omission rows is consistent with this, but cannot be confirmed. The third is a different unit of analysis, for example correlations computed over sessions or recording sites rather than animals, which would give a different effective n (about 1025 or about 235, derived, as noted above). The fourth is a different correlation method, such as Spearman's rho, which the text does not label for these rows. Each explanation predicts a different correction, and none can be chosen from the printed values.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict is provisional. It rests on two Pearson correlations whose printed r, p and stated n cannot all hold together under the kernel's standard two-tailed test. It is not a judgment about the study's conclusions, and it does not establish which printed value is wrong.

The audit does not cover the t-tests, ANOVAs and paired tests, because the text prints no test statistic or degrees of freedom for them. It does not cover the 25 figures, the figure supplements, the raw photometry data or the code, none of which were available in the cache. No figure image was opened. The kernel's MINOR_NHST_DRIFT threshold is absolute, so relative mismatches among very small p-values (for example the novelty, water and air-puff rows noted above) are reported here but not counted. Reference-level screening did not run because of the HTTP 400 response.

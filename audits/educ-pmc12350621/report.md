# Audit Report: Distinct neural representational changes following cross-format number tutoring in children with mathematical difficulties

- Work ID: `educ-pmc12350621`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00345-y`
- PMCID: `PMC12350621`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

The target is a 2025 npj Science of Learning article (DOI 10.1038/s41539-025-00345-y, PMCID PMC12350621) reporting a four-week cross-format number tutoring program for children with mathematical difficulties (MD) and typically developing (TD) peers, with fMRI representational-similarity and behavioral outcomes. The single canonical source is the JATS full text recorded as `pmc_pmc12350621` in `source_snapshot.json` (SHA-256 `a353386f...`). The article reports no trial registration in the cached record.

Values in this section are printed. The Methods state that the behavioral sample included 53 children, 25 with MD and 28 TD. They state that the fMRI sample included 36 children, 16 with MD and 20 TD. They also state that time (pre and post tutoring) was a within-subject factor. The article has no table element in the JATS file and four figure entries. No figure image was read, so no value in this report comes from a figure. The reference lookup returned HTTP 429 and no reference was checked. One supplementary file is referenced and is not part of the snapshot.

## Audited Claims & Verbatim Quotes

Four printed test statistics from the behavioral results were audited. They are the between-group comparison of between-format dissimilarity, "( t (51) = -1.99, p = 0.052, Cohen's d = -0.55)"; the between-group comparison of arithmetic fluency, "( t (51) = 8.47, p < 0.001, Cohen's d = 2.33)"; the Group by Time interaction on dissimilarity, "( F (1,51) = 10.17, p = 0.002, η 2 = 0.08)"; and the TD paired change, "( t (26) = 2.71, p = 0.012, Cohen's d = 0.55)". The verbatim locators are stored in `proof.json`.

Several other printed statistics were examined and are not counted, as described below. They include the MD paired t-tests, the correlation between arithmetic gains and dissimilarity change, the regional t-tests, and the averaged neural interaction. Their sentences are quoted in the discrepancy list.

## Deterministic Forensic Verification

Four nhst checks were run with the repository's forensic verifier. All four returned REPRODUCED_CLEAN.

1. `chk-t51-dissimilarity-pre`. The printed t of -1.99 with 51 df gives a derived two-sided p of 0.052 (printed 0.052). The printed Cohen's d of -0.55 is reproduced under either group split (derived 0.5476 for 25 and 28, and 0.5468 for 26 and 27).
2. `chk-t51-fluency-pre`. The printed t of 8.47 with 51 df gives a derived two-sided p of 2.7e-11, below the printed bound of 0.001. The printed d of 2.33 is reproduced for both group splits (derived 2.3306 and 2.3273).
3. `chk-f151-dissimilarity-interaction`. The printed F of 10.17 with 1 and 51 df gives a derived upper-tail p of 0.0024, which rounds to the printed 0.002.
4. `chk-t26-td-tutoring`. The printed t of 2.71 with 26 df gives a derived two-sided p of 0.0118, which rounds to the printed 0.012. A paired df of 26 implies 27 TD children with both timepoints. Because the mixed ANOVA error df of 51 implies that all 53 children had both timepoints, the stated 28 TD children would give a paired df of 27. The derived p depends only on the printed t and df, so this check is unaffected, but the TD df is part of the group-size question below.

No printed p in these four checks changes its significance decision under recomputation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four counted tests and the discrepancy items that were excluded. The counted statistics depend only on printed t, F, and df values, and the Cohen's d values depend only on the group sizes. The Cohen's d sensitivity to group split is small. For t of -1.99, the d value is 0.5476 for 25 and 28 and 0.5468 for 26 and 27 (both derived), and both round to the printed 0.55. The derived p values are not sensitive to the split, because they depend on df only.

The more consequential sensitivity concerns the degrees of freedom. The paired MD tests report df of 25, which requires 26 MD children with both timepoints. The Methods report 25 MD children. A 26-and-27 split also reproduces the between-group df of 51 and the printed d values, so the printed sample description and the printed df cannot both be correct as written. The TD paired df of 26 points the same way: it implies 27 TD children, and 26 plus 27 equals the 53 children in the between-group test. No recomputation here resolves which is correct, so the paired MD results were not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation for the MD paired df: the reported group sizes are incorrect, and the true MD group contained 26 children. This would reconcile the df but would contradict the Methods. It was not counted, because the denominator change is not disclosed.

Alternative explanation for the averaged neural F test: the analysis used 2 times 36 minus 4, equal to 68, as its error df. A standard two-by-two mixed design with 36 children has error df of 34. The printed p is below 0.001 under either df (derived 1.0e-04 at 34 df and 3.9e-05 at 68 df), so the significance decision is unchanged and the item was not counted.

Discrepancies that do not change a significance decision, and were therefore not counted:

- The regional TD-group decrease printed as t(19) = -2.36, p = 0.036. The derived p at 19 df is 0.0291 (printed 0.036 matches 12 df, derived 0.0361). Both values are below 0.05.
- The regional MD-group increase printed as t(15) = 3.49, p = 0.015. The derived p at 15 df is 0.0033 (no df from 5 to 7 reproduces 0.015; 6 df gives 0.013). Both values are below 0.05.
- The arithmetic-gain correlation printed as r(26) = -0.393, p = 0.048. The derived two-sided p at 26 df is 0.0386 and at 24 df is 0.047. Both values are below 0.05. A df of 26 implies 28 pairs, which exceeds the 25 MD children stated.
- The MD paired dissimilarity test printed as t(25) = -1.93, p = 0.064. The derived p at t of 1.93 with 25 df is 0.065. The printed value falls within the rounding range of t (p of about 0.0644 at t of 1.935), so this item is feasible at the edge of rounding and was not counted.

Permutation p values, SVM accuracies, and false-discovery-rate corrected region-level p values were not recomputed, because the underlying neural data are not part of the snapshot.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the four behavioral test statistics listed. It does not assess the neural normalization claims, the whole-brain or regional fMRI analyses, the classification results, the motion exclusions, or the causal interpretation of the tutoring effects. The 36-child fMRI sample and its exclusions (13 for head motion, 3 for image quality, and 1 for co-registration, per the Methods) could not be checked against the data.

Discrepancies seen but not counted: (a) the MD paired df of 25 against 25 stated MD children; (b) the r(26) df against 25 stated MD children; (c) the averaged neural F with 68 df against a 36-child sample; (d) the p values for t(19), t(15), r(26), and t(25) listed above, none of which changes a decision; (e) the permutation and false-discovery-rate p values, which cannot be recomputed from printed information.

A limitation of this audit is that the group-size question is open. The printed totals of 53 children fit either a 25-and-28 or a 26-and-27 split, and the printed d values do not distinguish them. Both paired df values (25 for MD and 26 for TD) fit the 26-and-27 split, while the Methods state 25 and 28. The paper should be read with that uncertainty in mind.

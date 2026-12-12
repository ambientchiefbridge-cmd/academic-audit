# Audit Report: A generalized higher-order correlation analysis framework for multi-omics network inference.

- Work ID: `ml-pmc11996223`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pcbi.1011842`
- PMCID: `PMC11996223`
- Journal: PLOS Computational Biology

## Target Work & Canonical Source Anchors

The target is a 2025 methods paper that proposes a higher-order correlation framework (SGTCCA-Net) for building multi-omics networks. The paper reports simulation studies, an application to TCGA breast cancer data for tumor purity, and an application to COPDGene data for FEV1. The canonical source is the PMC JATS XML record, registered as `pmc_pmc11996223` (`jats_xml`), as recorded in `audits/ml-pmc11996223/source_snapshot.json`.

Precheck (`python tools/desk.py precheck ml-pmc11996223`) reported tables=4, figures=7, supplements=3, github_repos=1, nhst_scanned=0, and retracted_refs=0. The scanner found no test statistics in its patterns, but the Results do print correlations with p-value bounds and several count statements, which were read manually. The supplements and the code repository were not retrieved or executed.

## Audited Claims & Verbatim Quotes

Three printed values were checked. The first is a count statement for the TCGA network, which says that 55 molecular features in the SGTCCA-Net network have weak correlation with tumor purity (FDR-adjusted > 0.05). A robustness passage earlier in the same section prints 136 features of which one is not significantly associated, and 164 remaining features of which 54 are not significantly associated. The second and third are correlations with FEV1 in the COPDGene analysis: troponin T with rho of -0.278 and C-reactive protein with rho of -0.190, each with a printed bound of p < 10^-3. The COPDGene analysis uses 461 subjects, as printed in the data section.

The Methods state the cohort size for the TCGA analysis ("we obtained a cohort of 105 subjects") and the covariate adjustment applied to each molecular feature ("we regressed out effects from sex, age, and clinical center"). Table 3 and Table 4 print feature counts per profile, which sum to 300 and 170. Those sums are derived and were not counted as checks.

## Deterministic Forensic Verification

Three checks were run with the kernel. Parameters come from `python tools/desk.py schema contingency` and `python tools/desk.py schema nhst`.

- chk-1 (`contingency`, REPRODUCED_CLEAN): table `[[1, 54]]` with `reported_row_totals` `[55]`. The recomputed row sum is 1 + 54 = 55, which equals the printed weak-feature count. No margin anomaly was reported.
- chk-2 (`nhst`, REPRODUCED_CLEAN): test type r, stat -0.278, df 459 (N - 2 with N = 461), two-sided, reported bound p < 0.001. The recomputed two-sided p is 1.26e-09, which satisfies the bound.
- chk-3 (`nhst`, REPRODUCED_CLEAN): test type r, stat -0.190, df 459, two-sided, reported bound p < 0.001. The recomputed two-sided p is 4.03e-05, which satisfies the bound.

All three values are derived from printed numbers. The 300 and 170 totals in Tables 3 and 4 are derived sums and were not used as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity values are derived. For chk-2 the rounding interval of rho runs from |0.2775| to |0.2785|, giving p between 1.17e-09 and 1.35e-09 at df 459. If three degrees of freedom were removed for the covariate adjustment (df 456), p would fall between 1.33e-09 and 1.53e-09. For chk-3 the interval |0.1895| to |0.1905| gives p between 3.84e-05 and 4.22e-05 at df 459, and between 4.07e-05 and 4.48e-05 at df 456. At df 459 the printed bound p < 0.001 holds for any |rho| above 0.153, so the printed bound is not sensitive to the rounding of the printed coefficients.

For chk-1, replacing the 54 with 53 or 55 would change the row sum to 54 or 56, and the margin check would report a mismatch. Neither value is printed. No value was read from a figure image. The 2 x 2 simulation tables and bar plots were not measured.

## Falsification Checks & Alternative Explanations

The `methods_quote` field is the cohort-size sentence for chk-1 and the covariate-adjustment sentence for chk-2 and chk-3. An alternative explanation for the correlation checks is that rho in the Results is a Spearman coefficient rather than a Pearson coefficient. The Methods mention Pearson's correlation for edge filtering but do not state which correlation gives the FEV1 values. The Spearman alternative would shift the p-value by a small amount, and the printed bound would still be met, since the recomputed p values are far below 0.001.

Discrepancies were seen but not counted. First, the Table 3 caption says the table reports p-values, but its columns are labelled FDR. Second, the text describes ACVRL1 and KAT2A as having low correlation with tumor purity (FDR > 0.001), while Table 3 lists FDR values of 0.003 and 0.001 for those two nodes, and the same passage says all features in the table are significantly correlated. Third, the Methods text does not describe the FDR procedure that produces the significance counts, and a search of the cached text found no description of Benjamini-Hochberg or another named procedure. The FDR counts were therefore not recomputed.

## Limitations & Scope of Verdict

The verdict covers three arithmetic checks: one count-sum check and two correlation p-value checks. It does not re-run the simulation studies, the AUC medians or interquartile ranges in Table 2 (which require the replicate-level results), the FDR-based significance counts, or the network construction. It does not assess the method's claims.

No supplementary file was opened, the code repository was not cloned or executed, and no figure image was read. The printed sample sizes (105 TCGA subjects and 461 COPDGene subjects) were taken as printed. The correlation checks assume a two-sided test on N - 2 degrees of freedom, which the paper does not state. The sensitivity values above show that the printed bound holds across the plausible degrees of freedom and rounding intervals examined.

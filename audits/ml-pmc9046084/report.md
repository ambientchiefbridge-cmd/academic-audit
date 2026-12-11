# Audit Report: Cell type and gene expression deconvolution with BayesPrism enables Bayesian integrative analysis across bulk and single-cell RNA sequencing in oncology.

- Work ID: `ml-pmc9046084`
- Track: `ml-compbio`
- DOI: `10.1038/s43018-022-00356-3`
- PMCID: `PMC9046084`
- Journal: Nature Cancer (2022)

## Target Work & Canonical Source Anchors

The target is a 2022 Nature Cancer paper that introduces BayesPrism, a Bayesian method for estimating cell type composition and cell-type-specific expression from bulk RNA-seq. Its survival analysis uses TCGA cohorts of glioblastoma (GBM), head and neck squamous cell carcinoma (HNSCC), and skin cutaneous melanoma (SKCM), and reports hazard ratios with 95 percent intervals in the Results text. The canonical source is the PMC JATS XML record for PMC9046084, cached with SHA-256 `b1e75baff172f504cb012762f573990d255659b4f8d1069f85f922d8d2b3dd66`. The XML lists 15 figures, the media manifest lists 19 supplementary files, and the precheck found one linked code repository. None of the figure images or supplementary files was downloaded or opened for this audit.

The audit covers four hazard ratios that are printed in the main text together with their 95 percent intervals. The Figure 2 legend states that P values for those survival panels were derived from the log-rank test, that the hazard ratio was defined by high versus low group, and that Cox proportional-hazards models were used. The paper's sample sizes for the survival cohorts are not fully printed in the text, so the audit does not recompute cohort-level counts.

## Audited Claims & Verbatim Quotes

The Results text gives the SKCM macrophage association as: "Macrophage estimates by BayesPrism were positively associated with survival in SKCM (HR = 0.648[0.464,0.906]; P = 0.01, log-rank test; Fig. 2c)." The SKCM CD8 T-cell association is given as: "CD8+ T cells had a stronger correlation with survival (HR = 0.498[0.356,0.698]; Fig. 2b and Supplementary Fig. 3)." The HNSCC B-cell and mast-cell associations are given as: "BayesPrism also revealed significant positive survival associations with B cells and mast cells in HNSCC (HR = 0.694[0.509,0.948] and HR = 0.668[0.49,0.912], respectively)."

The Methods description of the survival model reads: "We examined the association between cell type abundance and survival using two Cox proportional-hazards models by (1) stratifying samples into high and low cell type abundance using the median value, and (2) treating cell type abundance as a continuously valued variable (Methods)."

The GBM statement reads: "In GBM the trend was in a consistent direction (HR = 0.648[0.464,0.906]), although the log-rank test did not show statistical significance (P = 0.3; Supplementary Fig. 3)." This sentence was extracted and examined, and it is discussed below in the counterfactual section and in the limitations.

## Deterministic Forensic Verification

Four `table_ratio_and_subgroup` checks were run in the `log_ratio_ci_midpoint` mode. Each compares the printed hazard ratio with the geometric midpoint of its printed 95 percent interval, using the printed decimal precision as a rounding tolerance. All four returned REPRODUCED_CLEAN with no anomaly.

The SKCM macrophage check also received the printed P value of 0.01. The kernel derives a Wald two-sided p-value of 0.01103 from the printed interval, which rounds to 0.01. The kernel checks decision agreement, not exact equality, and the printed P is from a log-rank test, so this is a consistency result. The SKCM CD8 T-cell check has no printed P value in the text, so it tests only interval symmetry. The geometric midpoint is 0.49849, which lies in the rounding range 0.49796 to 0.49901 that contains the printed 0.498.

The two HNSCC checks give geometric midpoints of 0.69465 (B cells) and 0.66849 (mast cells). For the B-cell hazard ratio, the central value rounds to 0.695 rather than 0.694, but the printed 0.694 lies inside the endpoint rounding range 0.69412 to 0.69517. This is a pass at the tolerance boundary, not at the central value, and it is recorded as such. The mast-cell value passes at its central value.

Derived values in this section were computed from the printed numbers. No values were read from figure images.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two routes used. Printed hazard ratios and intervals feed the midpoint test, and the SKCM interval also feeds a Wald p-value that is compared with the printed P value. The GBM sentence is shown separately because it was not counted as a check.

The SKCM Wald calculation uses a log-scale standard error of 0.17071, derived from (ln 0.906 minus ln 0.464) divided by 2 times 1.95996. The two-sided p is 0.01103. For the printed P of 0.01, the rounding interval is 0.005 to 0.015, and 0.01103 lies inside it. Read the other way, a printed P of 0.01 with a rounding range of 0.005 to 0.015 implies a log-scale standard error between 0.155 and 0.179. The interval-derived standard error of 0.17071 lies inside that range.

For the GBM sentence, the printed hazard ratio 0.648 with the same interval 0.464 to 0.906 would give a two-sided Wald p of about 0.011, not 0.3. A p-value of 0.3 for a hazard ratio of 0.648 would require a 95 percent interval of about 0.29 to 1.47, which includes 1. The printed interval and the printed P value therefore cannot both describe a single Wald test. The kernel flags this as a ci_p_decision_contradiction. The log-rank test and the Wald test are asymptotically related but not identical, so the mismatch was recorded as a discrepancy and not as a defect. The GBM interval and hazard ratio are identical to the SKCM values to three decimals, which may indicate a transcription or reuse error. A different model or analysis for the GBM estimate cannot be excluded from the main text.

## Falsification Checks & Alternative Explanations

The first alternative for each hazard ratio is rounding. Each midpoint check uses the printed three-decimal precision as a tolerance, and each printed value was tested against its full rounding range. The HNSCC B-cell value passes only at the boundary of that range, and the SKCM CD8 value passes with a small margin.

The second alternative is a different estimand, such as an adjusted hazard ratio whose interval is not symmetric on the log scale. The kernel tested the asymmetry statistic and did not flag any of the four printed intervals. The methods quote for each check is the Cox model sentence above, which states the high versus low and continuous variable models.

The third alternative for the SKCM macrophage P value is the log-rank versus Wald distinction. The Wald value from the interval matches the printed 0.01, so the printed P is consistent with the interval at two-decimal precision, even though the test types differ.

The fourth alternative for the GBM discrepancy is that the GBM hazard ratio and interval were correctly reproduced from a different analysis or cohort, with the P value taken from a separate test. This explanation cannot be checked here, because the Supplementary Fig. 3 image and the GBM survival data are outside this audit. A transcription error is also a plausible explanation. For these reasons the discrepancy is reported, and it is not counted as a confirmed defect.

## Limitations & Scope of Verdict

This verdict covers the four hazard ratios and their intervals that are printed in the Results text, the SKCM P value of 0.01, and the Wald consistency derived from the SKCM interval. It does not cover the GBM P value of 0.3, the HNSCC continuous-model P value of 0.001 (Wald test), the t-test P values for the PI3 and POSTN validation panels, or the Pearson correlations and MSE values reported only in figures.

The GBM sentence is reported as an unresolved discrepancy and is not counted as a defect. The Figure 2 legend also describes the interval as a "95th percentile confidence interval", which is a wording error for a 95 percent interval. It was noted and not counted. The supplementary figures, the supplementary tables, and the linked code repository were not opened, so no value was read from a figure image or from supplementary data. The derived values are the geometric midpoints, the rounding ranges, the Wald p-values, and the 0.29 to 1.47 interval used in the counterfactual. Printed values are the hazard ratios, intervals, and P values quoted above.

The verdict is limited to arithmetic consistency of the printed survival statistics. It does not assess the deconvolution method, the choice of cohorts, or the biological interpretation of the survival associations.

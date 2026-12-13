# Audit Report: Genome-wide association and epidemiological analyses reveal common genetic origins between uterine leiomyomata and endometriosis.

- Work ID: `psyc-pmc6813337`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-019-12536-4`
- PMCID: `PMC6813337`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6813337` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6813337&retmode=xml` (SHA-256: `92cfad14a43bc0705122afe091cd3bf5e4df181d8fde5d03fed8cf1c8dea0280`)

The target paper reports a genome-wide association meta-analysis of uterine leiomyomata (UL) in women of white European ancestry, with 35,474 cases and 267,505 female controls. It identifies 29 independent loci, and it reports a separate epidemiologic meta-analysis of endometriosis and UL in three cohorts (NHSII, WHS, and UKBB) totaling 402,868 women. The cached JATS full text contains two tables and four figures. The precheck lists ten supplementary files, which were not in the cache and were not used. It also links one code repository, which was not examined. The precheck reports zero retracted references, but its reference lookup was not completed and that count is not relied on.

This audit covers the printed pooled estimate and the printed confidence intervals in Table 2 and the text. The GWAS lead-SNP table (Table 1) was not used for any check beyond the log-scale symmetry test described below. The snapshot hash above is the one recorded in the source snapshot file for the cached JATS source.

## Audited Claims & Verbatim Quotes

The epidemiologic claim is stated in the Results as follows: "Women with endometriosis had a significantly higher likelihood of UL diagnosis (multivariable-adjusted summary relative risk (RR) [95% CI] = 2.17 [1.48-3.19])." The Figure 4 legend describes the method as: "Random-effects, inverse-variance-weighted meta-analysis was performed across the effect sizes and standard errors in 402,868 women from three cohorts (NHSII, WHS, and UKBB)."

The per-cohort inputs appear in Table 2, which reads, for the multivariable column: "Nurses' Health Study II 102,545 10,714 1.61 (1.50-1.73) 1.57 (1.45-1.68)", "Women's Health Study 26,868 1,262 2.04 (1.78-2.34) 1.97 (1.71-2.26)", and "UK Biobank 273,455 19,789 3.11 (2.86-3.37) 3.50 (2.77-4.38)". The table footnotes state that the NHSII estimates are hazard ratios from Cox regression models, and that the WHS and UKBB estimates are odds ratios from logistic regression models.

The Results also state: "All cohort-specific analyses demonstrated at least a doubling of risk, suggesting a robust association (Table 2)."

## Deterministic Forensic Verification

Four checks were run and each returned REPRODUCED_CLEAN.

The first check recomputes the DerSimonian-Laird random-effects pooled estimate from the three printed multivariable ratios and intervals, on the log scale, with standard errors taken from the interval widths. The recomputed pooled ratio is 2.1788 with a 95% interval of 1.493 to 3.1795, a between-cohort variance of 0.1051, Cochran's Q of 46.28 on 2 degrees of freedom, and I-squared of 95.7 percent (all derived). The printed pooled value is 2.17 with interval 1.48 to 3.19. The Q statistic gives a p-value of about 8.9 times 10 to the minus 11 (derived), which is consistent with the printed heterogeneity statement that P is below 1 times 10 to the minus 4. The check was run with the verifier's log-scale tolerance of 0.05, and it passed on that basis.

The next three checks test each printed multivariable interval for log-scale midpoint symmetry. The NHS II ratio of 1.57 (1.45 to 1.68) has a geometric midpoint of 1.561 (derived). The WHS ratio of 1.97 (1.71 to 2.26) has a midpoint of 1.966 (derived). The UK Biobank ratio of 3.50 (2.77 to 4.38) has a midpoint of 3.485 (derived). The verifier accepted all three at its tolerance. The same symmetry test was also run on the 29 rows of Table 1 and on the three age-adjusted rows of Table 2; all of those passed and are not listed as checks.

The printed values are the ratios, interval bounds, cohort sizes, case counts, and the pooled estimate with its interval. The derived values are the pooled estimate, the variance and heterogeneity terms, the midpoints, and the rounding ranges. No value was read off a figure image. The fixed-effect pooled ratio, 1.745 (derived), is shown for comparison; it is not printed in the paper.

Several discrepancies were observed and are not counted as findings. First, the recomputed pooled ratio of 2.1788 is 0.004 above the strict rounding range of the printed 2.17, and the recomputed interval bounds of 1.493 and 3.1795 are 0.008 and 0.006 away from the strict rounding ranges of the printed 1.48 and 3.19. Each gap is below 0.2 point. Second, the UK Biobank midpoint of 3.485 is 0.010 below the strict rounding range of the printed 3.50. This is also below 0.2 point.

Third, the Results describe the pooled estimate as a summary relative risk, while Table 2 reports hazard ratios for NHSII and odds ratios for WHS and UKBB. The pooled estimate therefore combines two ratio types under one label. The checks do not evaluate that choice. Fourth, the Results sentence that all cohort-specific analyses showed "at least a doubling of risk" is not consistent with the printed multivariable estimates for NHSII (1.57) and WHS (1.97). No defined check type evaluates a verbal characterization of this kind, so the sentence is recorded here and was not counted.

Fifth, the Methods give the epidemiologic sample as 402,869 women, while the Results give 402,868; the cohort sizes in Table 2 sum to 402,868 (derived). The one-woman difference is treated as a typographical discrepancy and was not counted. Sixth, the HMB-limited GWAS section gives the UK Biobank cohort as 220,759 women in the Methods, while the Results give 3,409 cases and 199,171 controls, a sum of 202,580 (derived). The gap of 18,179 is not explained by any denominator stated in the paper. This is an unresolved count discrepancy. It is not sealed as a finding because the audit cannot determine whether the difference reflects an undisclosed exclusion or a reporting error, and a human reviewer should decide.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the three printed ratios to the recomputed pooled estimate and the verdict. The sensitivity of the pooled estimate to the heterogeneity term is the main counterfactual question. With the between-cohort variance set to zero, the fixed-effect pooled ratio is 1.745 (derived). That value is 0.425 below the printed 2.17 and is not reported in the paper. The random-effects estimate with the derived between-cohort variance of 0.1051 reproduces the printed 2.17 to within 0.004, so the printed pooled value depends on the between-cohort variance term.

For the interval-symmetry checks, the counterfactual value is the ratio that would make each printed interval symmetric on the log scale. For NHSII the symmetric ratio is 1.561 (derived) and for WHS it is 1.966 (derived). For UK Biobank it is 3.485 (derived). Each differs from its printed ratio by less than 0.2 point, so none of the three would change a verdict under the stated rule.

## Falsification Checks & Alternative Explanations

The first alternative is that the pooled estimate used a different heterogeneity estimator, such as restricted maximum likelihood. The check uses DerSimonian-Laird because the Methods state that model. A different estimator would change the between-cohort variance and therefore the pooled interval, so this alternative is not excluded for the interval; the recomputed point estimate is nonetheless within 0.004 of the printed value.

The second alternative is that the pooled estimate was computed on the untransformed ratio scale rather than the log scale. The log-scale recomputation reproduces the printed point estimate to within the rounding gap, and the untransformed scale was not tested, so this alternative is not excluded for the interval.

The third alternative is that the interval bounds in Table 2 were rounded from unrounded estimates. This is the most likely explanation for the small gaps described above, and the verdict does not depend on the gaps.

The methods quotes used for the checks are the random-effects statement from the Figure 4 legend and the footnote statements for the hazard and odds ratio models. These quotes establish the model type for each printed estimate.

## Limitations & Scope of Verdict

The verdict covers four checks: one recomputation of the random-effects pooled estimate from three printed cohort estimates, and three log-scale interval symmetry tests. It does not verify the GWAS meta-analysis. The per-locus p-values, allele frequencies, conditional analysis, Bayes factor calculations, LD score regression, Mendelian randomization, and DEPICT results were not recomputed, because the summary statistics and the supplementary files were not in the cache. The precheck identified ten supplementary files, which were not used.

The verdict also does not resolve the sample-count discrepancy in the HMB-limited GWAS section or the labeling of the pooled ratio as a relative risk. The sentence describing a doubling of risk in every cohort is recorded but was not counted. The verdict is limited to the internal arithmetic consistency of the printed epidemiologic estimates and does not evaluate study design, confounder selection, or the biological interpretation of the loci.

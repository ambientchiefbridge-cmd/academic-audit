# Audit Report: Additive genetic effect of GCKR, G6PC2, and SLC30A8 variants on fasting glucose levels and risk of type 2 diabetes.

- Work ID: `nutr-pmc9165855`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0269378`
- PMCID: `PMC9165855`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC9165855, cached from the NCBI E-utilities endpoint listed below. The paper reports a genome-wide analysis of fasting glucose in 9,232 discovery individuals of European ancestry (8,902 without type 2 diabetes plus 330 with untreated type 2 diabetes, a sum that matches the printed total), followed by replication in 14,303 individuals across six cohorts and a joint analysis of type 2 diabetes (T2D) status in 28,120 individuals. The 28,120 total is the sum of 9,731 T2D-analysis discovery individuals and 18,389 replication individuals, and it also equals the printed 4,585 cases plus 23,535 non-cases. These sums were computed for this audit and all reconcile exactly.

- `pmc_pmc9165855` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9165855&retmode=xml` (SHA-256: `cac37ca2382d6fc0d66bd14c90948e646a3966d8059e0ac49860e9a36c39a7d5`)

The publication timeline printed in the cached metadata runs from receipt on 2021-07-26 to acceptance on 2022-05-19 and publication on 2022-06-03. No registry identifier is printed, and the paper's data are available from the corresponding author or through dbGaP, so no supplementary tables were recomputed in this audit.

## Audited Claims & Verbatim Quotes

Four recomputable statistics were selected. The first is the joint odds ratio for T2D, quoted from the Results section:

> "with an odds ratio of 0.93 (95% confidence interval [0.88, 0.98], p = 0.0062"

The second, third and fourth are the lead-SNP rows of Table 1. The GCKR row reads "-0.0113 0.0020 1.06E-08" (beta, standard error, p-value), the G6PC2 row reads "-0.0132 0.0020 4.39E-11", and the SLC30A8 row reads "-0.0120 0.0019 4.28E-10". Each row was extracted with `desk.py quote` and the locator is pasted unchanged into `proof.json`.

Two printed values conflict across the text. The abstract gives the joint discovery p-value as "( p = 8.0×10 -28 )", while the Results give "p = 3.0×10−28" for the same -0.012 mmol/L effect. The abstract also gives the G6PC2 p-value as "p = 3.39×10−11", while Table 1 prints "4.39E-11". These are quoted here as printed and are analysed in the Falsification section.

## Deterministic Forensic Verification

Four checks were run with the kernels named in `proof.json`.

Check chk-1 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) used ratio 0.93, interval 0.88 to 0.98, two decimals, p = 0.0062 with four p-decimals. The kernel returned REPRODUCED_CLEAN. The printed ratio, bounds and p-value are printed values. The log-scale standard error of 0.02746 and the centred z of 2.643 (implied p = 0.0082) are derived values computed for this audit.

Checks chk-2, chk-3 and chk-4 (`nhst`, two-tailed z) used stat values derived from the printed beta and SE: -5.65 for GCKR, -6.60 for G6PC2 and -6.3158 for SLC30A8. The kernel returned REPRODUCED_CLEAN for all three. The stat values are derived, and the reported p-values are printed.

Rounding bounds were computed separately and are reported here as derived values, not as kernel output. Because the SE is printed to two significant figures, each z-statistic carries a range. For GCKR the z range is 5.488 to 5.821 and the implied two-sided p range is 5.87e-9 to 4.07e-8; the printed 1.06e-8 lies inside. For G6PC2 the z range is 6.415 to 6.795 and the p range is 1.08e-11 to 1.41e-10. For SLC30A8 the z range is 6.128 to 6.514 and the p range is 7.34e-11 to 8.89e-10; the printed 4.28e-10 lies inside. For the T2D odds ratio, the z range over all rounding corners of 0.93, 0.88 and 0.98 is 2.22 to 3.16, giving a p range of 0.0016 to 0.026; the printed 0.0062 lies inside.

The kernel verdicts for chk-2 to chk-4 are weaker than the bounds above. The `nhst` kernel accepts any printed p-value within 0.0005 of the recomputed value at three p-decimals, so for p-values below 0.0005 it cannot discriminate magnitude. Its MINOR_NHST_DRIFT threshold is 0.005 in absolute p, so it cannot flag these rows at all. The substantive content for these three checks is the bounds computed above, and the kernel result should be read as confirming only that the printed p-values are not decisively wrong.

Sample-size arithmetic was also recomputed by hand and reconciles exactly: the six replication cohort totals sum to 14,303 and the T2D-analysis totals sum to 18,389. Neither sum was submitted to a kernel.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for this paper is which printed value would reproduce a different printed value under the same beta and SE. For G6PC2, the abstract value 3.39e-11 corresponds to a z of 6.63 and the Table 1 value 4.39e-11 corresponds to a z of 6.59; both fall inside the z range of 6.415 to 6.795 implied by the printed beta and SE (derived). The two values therefore cannot be separated by rounding, and the discrepancy is not counted as a defect.

For the discovery joint effect, the abstract value 8.0e-28 corresponds to a z of 10.93 and the Results value 3.0e-28 corresponds to a z of 11.02 (derived, two-sided). The joint SE is not printed, so these two p-values cannot be tested against a single printed SE, and the discrepancy is not counted. The printed beta of -0.012 is rounded to two significant figures and could shift the implied z by roughly 4 percent, which is larger than the 0.8 percent gap between the two z values.

The printed T2D odds ratio gives a centred z of 2.643 and a centred p of 0.0082 (derived), while the printed p is 0.0062. The printed p-value corresponds to a z of 2.737. The difference between the two is inside the rounding bounds, so no counterfactual adjustment is needed to reproduce the printed value. The seven percent reduction in T2D odds stated in the Conclusions equals 1 minus 0.93, computed for this audit. The Results also state that none of the individuals with six T alleles had T2D, compared with 27 percent of those with zero T alleles. Those prevalences appear only in Figure 5 and were not recomputed; they are read from the figure label and are not verified here.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote, quoted here from the Additive association evaluation section: "Linear regression and logistic regression were used to determine the joint additive effect across associated independent loci for fasting glucose levels and T2D status, respectively." This quote names the regression models that yield the printed odds ratio and effect sizes, so the odds ratio check is tied to the logistic model the paper describes.

Three discrepancies were seen and are not counted. First, the joint discovery p-value differs between the abstract (8.0e-28) and the Results (3.0e-28), as described above. Second, the G6PC2 p-value differs between the abstract (3.39e-11) and Table 1 (4.39E-11). Third, the Discussion refers to "rs13255534" for the SLC30A8 variant that is rs13266634 elsewhere, and Figure 3 lists "rs1326634". These are typographical differences in identifiers and do not change any computed value.

Alternative explanations for the printed p-value differences include rounding of beta or SE, use of different model fits between the abstract and the Results, or transcription error. The printed digits do not distinguish among these explanations, so the audit makes no choice among them. The paper's Results also state that the joint model was fitted by backward regression with SLSTAY of 0.10, and the final model after selection was not re-fitted here.

The precheck reported zero retracted references, no newer published version and no registry entry for the target DOI. Its citation-integrity lookup returned an HTTP 400 error and checked no references, so citation integrity was not assessed. The precheck also reported zero correlation-matrix and seeded-RNG leads; supplement conservation was not run.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for four recomputable statistics: one odds ratio and three lead-SNP z-tests. It is a statement about the printed values only. The supplementary XLSX files (association results, trans-ethnic results, GTEx QTL data and regression parameters) were not available in the cache and were not recomputed. The per-allele beta and SE of the joint model, which would be needed to test the two joint p-values, are not printed in the main text.

Figure values, including the 27 percent prevalence in Figure 5 and the forest-plot contents, were not verified against the image files. The three nhst checks have limited discriminating power for p-values below 0.0005, as described above, so the substantive verification for those rows is the rounding-bound analysis rather than the kernel verdict. The discrepancies listed in the Falsification section are reported as printed and are not treated as defects. No intent is attributed to any discrepancy, and the verdict makes no statement about the causes of the printed differences.

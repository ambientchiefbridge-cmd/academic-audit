# Audit Report: Selection in Europeans on Fatty Acid Desaturases Associated with Dietary Changes.

- Work ID: `nutr-pmc5435082`
- Track: `nutrition-epi`
- DOI: `10.1093/molbev/msx103`
- PMCID: `PMC5435082`
- Journal: Molecular biology and evolution

## Target Work & Canonical Source Anchors

- `pmc_pmc5435082` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5435082&retmode=xml` (SHA-256: `4977a58cdc909f4c98f64e5fb1db33ef4bccfed0a46ccb993553fe4df257652b`)

The paper (Buckley, Racimo, Allentoft and colleagues, 2017) is a population-genetic scan of the FADS gene cluster. It compares allele frequencies in 101 Bronze Age genomes (54 or 57 European individuals, depending on the comparison) with 1000 Genomes panels, reports GTEx expression associations, and reports regression results from two cohorts: ADDITION-PRO (2,082 participants) and a nested NHS/HPFS case-control sample (2,288 participants, with 342 and 435 coronary heart disease cases). Table 5 of the JATS full text gives linear regression coefficients, standard errors and p-values for an rs174594 genotype term, a dietary EPA intake term and their interaction, for total cholesterol and LDL cholesterol. This audit uses the JATS full text only. The supplementary files, which hold the likelihood model and the CAVIAR inputs, were not part of the bundle.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the printed coefficient, standard error and p-value triples in Table 5. Each triple was extracted with `desk.py quote` from the table block `msx103-T5`. The total cholesterol block contains the rs174594 row (5.8, 1.69, 0.0005), the EPA row (53.9, 19.76, 0.0063) and the interaction row (-28.7, 12.60, 0.02). The LDL block contains the rs174594 row (5.4, 1.53, 0.0004), the EPA row (49.5, 17.91, 0.006) and the interaction row (-28.9, 11.42, 0.01). The Methods sentence used as the falsification anchor reads: "Association analyses were conducted using linear regression, regressing fatty acid and lipid measurements on genotype dosages. For interaction analyses," (body text, `.//body`).

The Results text makes a related claim about the EPA slope by genotype. It gives 53.9 mg/dl per g/day for CC homozygotes with a 95% CI of 15.2 to 92.7, and -3.49 for AA homozygotes with a 95% CI of -21.7 to 14.7, with an interaction P value of 0.02. These text values are checked below by hand and are not sealed as separate checks.

## Deterministic Forensic Verification

Row count: 6 rows were run and 6 were sealed. The six rows are every Table 5 row that prints both a standard error and a p-value. The two intercept rows print no p-value or test statistic, so they were not run. Each row is sealed as a `regression_consistency` check with `REPRODUCED_CLEAN`.

Method. The z statistic is beta divided by SE, and the two-sided p is taken from the standard normal distribution. The printed betas are treated as exact to one decimal (half unit 0.05) and the printed SEs to two decimals (half unit 0.005). The range of derived p across those half-unit bounds is reported. Degrees of freedom and the analysis sample size for Table 5 are not printed, so the normal approximation is used.

| Row (derived from printed values) | beta | SE | z | derived p | p range across rounding | printed p | result |
|---|---|---|---|---|---|---|---|
| TC interaction, rs174594 x EPA | -28.7 | 12.60 | 2.278 | 0.0227 | 0.02245 to 0.02303 | 0.02 | consistent |
| LDL interaction, rs174594 x EPA | -28.9 | 11.42 | 2.531 | 0.0114 | 0.01121 to 0.01156 | 0.01 | consistent |
| TC EPA main effect | 53.9 | 19.76 | 2.728 | 0.00638 | 0.00632 to 0.00644 | 0.0063 | consistent |
| LDL EPA main effect | 49.5 | 17.91 | 2.764 | 0.00571 | 0.00565 to 0.00578 | 0.006 | consistent |
| TC rs174594 main effect | 5.8 | 1.69 | 3.432 | 0.000599 | 0.000517 to 0.000693 | 0.0005 | consistent, near bound |
| LDL rs174594 main effect | 5.4 | 1.53 | 3.529 | 0.000416 | 0.000352 to 0.000492 | 0.0004 | consistent |

All six printed p-values reproduce at their printed precision. The TC rs174594 main-effect row is the one that sits near a threshold. Its printed 0.0005 covers the interval 0.00045 to 0.00055, and the derived range of 0.000517 to 0.000693 overlaps that interval only in its lowest part. At the point estimate the derived p is 0.0006, so this row is consistent only at the edge of the rounding bounds. A printed p of 0.0005 at the point estimate would require |z| of about 3.46 or more.

Values from the Results text, computed by hand and not sealed. (1) The EPA slope for AA homozygotes is 53.9 + 2 x (-28.7) = -3.5, with a range of -3.65 to -3.35 across the half-unit bounds. The printed -3.49 lies inside that range. This derivation assumes the additive per-copy coding stated in the Table 5 footnote. (2) The CC-homozygote CI is 53.9 +/- 1.96 x 19.76, which gives 15.17 to 92.63. The printed upper limit of 92.7 is reproduced only when the upper half-unit bounds are used, so it sits near a rounding threshold. (3) The NHS/HPFS total cholesterol association (beta 3.50, CI 0.99 to 6.01) implies a two-sided p of 0.00627, which rounds to the printed 0.006. The LDL association (beta 3.03, CI 0.76 to 5.30) implies p 0.00889, which rounds to the printed 0.009. (4) The ADDITION-PRO beta of 0.096 with CI 0.069 to 0.12 has a midpoint of 0.0945, which lies inside the rounding range of the printed value.

Discrepancies not counted. (a) The Results text refers to rs174595 as an intronic FADS2 variant, while the SNP in the table and elsewhere in the text is rs174594; this is a label mismatch, not a numeric finding. (b) The Results cite 54 Bronze Age Europeans and the Methods cite a subset of 57 for several comparisons; the paper describes these as different comparisons, so no contradiction is counted. (c) The Table 1 allele frequencies (for example 64% for rs174546 in CEU) are printed as percentages without counts and cannot be recomputed. The GTEx and GWAS p-values in Tables 2 to 4 are printed without the underlying statistics and are not recomputable from the bundle. None of these items was counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram above shows the verification path used for each row: printed beta and SE give z, z gives a two-sided p, and the derived p is compared with the printed p at its printed precision. Nothing in this section is a claim about the biological mechanism.

Sensitivity of the interaction rows. For the TC interaction, the printed 0.02 covers derived p values from 0.015 to 0.025, which correspond to |z| between 2.241 and 2.432. With SE 12.60 held fixed, that window corresponds to |beta| between 28.25 and 30.64. The printed beta of -28.7 lies inside that window. For the LDL interaction, the printed 0.01 covers derived p values from 0.005 to 0.015, which correspond to |z| between 2.432 and 2.807. With SE 11.42 held fixed, that corresponds to |beta| between 27.8 and 32.1. The printed beta of -28.9 lies inside that window.

Sensitivity of the rs174594 TC row. The printed 0.0005 requires |z| of about 3.46 or more at the point estimate. The printed beta of 5.8 and SE of 1.69 give |z| of 3.43, so a small change in either printed value at the stated precision would move the derived p across the printed interval. This row is recorded as consistent but near the bound, and it is not an exception.

No value in the report was asserted from a figure image. Every derived number above was computed from the printed table values.

## Falsification Checks & Alternative Explanations

For each sealed row the required REPRODUCED_CLEAN falsification field is the Methods sentence quoted above. That sentence confirms the model family (linear regression on genotype dosages) and the use of an interaction term for dietary EPA. It does not print covariates, degrees of freedom or the sample size for Table 5.

Alternative explanations considered. (1) A t distribution with finite degrees of freedom would give slightly larger p values than the normal approximation for the same z. With a cohort of about 2,000 participants the difference is expected to be small, but the degrees of freedom are not printed, so the check cannot rule this out for each row. The rs174594 TC row is the one where a larger p would move the derived value further from the printed bound. (2) The SE and p-value could come from a model with a different covariate set than the one described in the Methods. The check tests the internal consistency of each printed row (its beta, SE and p), not the adequacy of the covariate set. (3) The per-copy coding stated in the Table 5 footnote changes what the coefficients mean but not the z computed from them. (4) Rounding of the printed betas and SEs was handled by the half-unit bounds above; no benign alternative in the paper changes a printed value.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the six Table 5 rows. It means that each row's printed coefficient, standard error and p-value agree with one another under a normal approximation and the printed rounding. It does not verify the population-genetic selection analysis (the likelihood model in the supplementary information, the haplotype network, the CAVIAR allelic-heterogeneity analysis), the GTEx eQTL results, the GWAS associations, the Bronze Age allele frequency comparisons, or the supplementary tables, none of which were in the bundle. Table 5 does not print its sample size or degrees of freedom, so the row checks rely on the normal approximation. Six of the rows sealed; the two intercept rows, which print no p-value, were not run. The verdict says nothing about whether the selection interpretation or the dietary conclusions in the Discussion are correct.

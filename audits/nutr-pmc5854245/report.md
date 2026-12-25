# Audit Report: Type 2 diabetes is associated with loss of HDL endothelium protective functions.

- Work ID: `nutr-pmc5854245`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0192616`
- PMCID: `PMC5854245`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5854245` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5854245&retmode=xml` (SHA-256: `d67b8c712315918fc0dc22b1ce9ee01e556cc6270d79df06af50e81a91bd4209`)

The study is a case-control comparison of 41 people with type 2 diabetes and 41 matched non-diabetic controls drawn from a preventive-medicine cohort. It measures HDL-mediated activation of endothelial nitric oxide synthase (eNOS) and suppression of TNF-alpha-driven NF-kB signalling in cultured endothelial cells, plasma sphingosine-1-phosphate (S1P), circulating P-selectin, and 34 to 36 HDL-associated proteins by targeted proteomics. The canonical source is the JATS XML above. The supporting peptide table and the supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state a pooled mean BMI of 29.3 +/- 4.6 kg/m2 for all subjects. Table 1 prints group values of 29.1 +/- 4.5 (controls, n = 41) and 29.5 +/- 4.7 (type 2 diabetes, n = 41). The Results also state an adjusted odds ratio for phos-p65 of 2.8 (95% CI 1.6 to 5.5, P = 0.001), which rounds the printed Table 2 value 2.78 (1.59 to 5.48) for the model adjusted for age, sex and HDL-C. The Results state an adjusted odds ratio for phos-eNOS of 0.08 (95% CI 0.02 to 0.2, P < 0.001). Table 2 prints 0.07 (0.02 to 0.21) for the same adjustment. The Results further state correlations of HDL eNOS activity with glucose (r = -0.32, P = 0.01), HbA1c (r = -0.35, P = 0.01) and P-selectin (r = -0.32, P = 0.007), and a count of quantified proteins of 36, while the Discussion gives 35.

## Deterministic Forensic Verification

The subgroup mean and SD conservation check was run on the Table 1 BMI row. The two group values give a pooled mean of 29.30 and a pooled SD between 4.52 and 4.63 under the printed rounding, which contains the stated 29.3 and 4.6. This check is sealed and reproduces.

The log-scale midpoint check was run on all 12 odds ratios in Table 2. Ten rows reproduce under the kernel. One row, phos-p65 adjusted for age, sex and glucose (7.31, 2.45 to 36.97), is flagged for log-scale asymmetry: its geometric mean of the limits is 9.52 against the printed 7.31. The paper does not state how its intervals were computed, so that flag depends on an unstated method and is not sealed. One row, phos-eNOS adjusted for age, sex and glucose, has a printed lower limit of 0, so no log midpoint can be computed. Four checks are sealed as clean: univariate glucose, univariate phos-eNOS, phos-eNOS adjusted for age, sex and HDL-C, and the BMI conservation check above. Their geometric means fall inside the rounding corners of the printed limits.

The two-sample t-test p values in Table 1 were recomputed from the printed means and SDs with n = 41 per group. Each p value falls inside the range produced by the printed-rounding corners of its means and SDs: age 0.52 (range 0.497 to 0.583), BMI 0.71 (0.620 to 0.771), hsCRP 0.16 (0.143 to 0.194), HDL 0.95 (0.906 to 0.953), LDL 0.47 (0.464 to 0.480), total cholesterol 0.57 (0.563 to 0.579), triglycerides 0.74 (0.727 to 0.742), mean arterial pressure 0.97 (0.934 to 1.000). The glucose and HbA1c rows are below 0.001. These are not sealed, because the kernel's test needs a printed test statistic.

Rows run: 1 BMI conservation, 12 Table 2 odds ratios, 10 Table 1 p values and 1 Table 1 count row. Rows sealed: 4 checks (the BMI conservation check and three midpoint checks).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed midpoint checks, the printed ratio sits inside the rounding corners of the printed limits. For the BMI check, the implied pooled mean of 29.30 equals the printed value to the printed precision. The one flagged row would reproduce its printed ratio only if the interval were computed on a different scale or method. The paper does not state the method, so no value is asserted for what the interval would be under a different method. The text's 0.08 differs from the printed 0.07 by 0.01, which equals the sum of the two half-units at two decimals. The kernel accepts this as rounding, so it is reported and not sealed.

## Falsification Checks & Alternative Explanations

The methods statement that association with diabetes status was estimated by logistic regression supports the odds-ratio checks. The methods statement that subjects were matched by age, sex and BMI supports the BMI comparison. Both are quoted in the proof.

Alternative explanations for the flagged row include a penalized or profile-likelihood interval, which is asymmetric on the log scale, and a different model specification. The paper does not state which was used, so the discrepancy is not treated as a finding.

Several text claims cannot be tested with the printed material. The correlations report P values that depend on a sample size the paper does not print: r = -0.32 gives p = 0.041 at n = 41 and p = 0.003 at n = 82, and neither matches the printed 0.01. The S1P and P-selectin percentages and p values depend on values that are not printed. The text gives 36 quantified proteins in the Results and 35 in the Discussion, while Table 3 lists 34 names. One of those names covers SAA1 and SAA2 together. The two text counts differ by 1, which equals the matched-comparison tolerance for whole numbers, so the kernel does not flag the difference. It is listed here as unsealed.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the printed tables and the stated text figures that match them. It does not cover the functional assay values, which appear only in figures, nor the proteomic comparisons, whose p values depend on a family of tests the paper does not print in full. The Holm-type family size and the adjusted significance decisions for proteins cannot be recomputed. The flagged odds ratio and the count discrepancy are listed as unsealed, so the REPRODUCED_CLEAN verdict applies to the sealed checks only. The supplementary peptide table was not retrieved, and the verdict is provisional until a reviewer checks the flagged row against the publisher's copy.

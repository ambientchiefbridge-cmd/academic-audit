# Academic audit: genomics and phenomics of body mass index (PMC9798356)

## Target Work & Canonical Source Anchors

The target is "Genomics and phenomics of body mass index reveals a complex disease network" by Huang and co-authors, published in Nature Communications in 2022 (DOI 10.1038/s41467-022-35553-2; PMCID PMC9798356). The canonical source is the PMC JATS full text. The paper reports genome-wide association results for body mass index in the Million Veteran Program, a phenome-wide Mendelian randomization analysis, and a comorbidity network. The Supplementary Data files 1 to 9, the Supplementary Figures and Tables, and the Supplementary Methods were not retrieved, and the Million Veteran Program individual-level data are restricted, so the audit is limited to the printed main text, Table 1 and Table 2.

![Summary of the checks run on the printed numbers](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Table 1 gives counts and percentages for the non-Hispanic European American (EA, N = 215,734) and African American (AA, N = 55,525) participants: male sex, overweight, obesity, statin use, coronary heart disease and peripheral artery disease. The printed percentages were tested against the printed counts and denominators. The quoted Table 1 row reads: "Male gender n (%) 200,733 (93.0%) 48,628 (87.6%)". The sample sentence in the Results reads: "Among 215,734 EA (93.0% male) and 55,525 AA (87.6% male) MVP participants".

The text quotes odds ratios with 95% confidence intervals from the phenome-wide Mendelian randomization analysis: "T2DM (OR = 2.64 per SD of BMI [95% CI 2.54 to 2.75])", sleep apnea 2.36 (2.26 to 2.46), hypertension 2.20 (2.10 to 2.30), ischemic heart disease 1.67 (1.60 to 1.74) and asthma 1.25 (1.17 to 1.33). Each was tested for agreement with its CI. The African-ancestry sleep apnea estimate, OR 2.09 with CI 1.48 to 2.96 and p = 3.04 × 10−5, was tested for agreement with both its CI and its p value.

Table 2 lists 51 phecode rows with beta, standard error, odds ratio, 95% CI and p value. Each row was tested for CI midpoint and Wald p agreement. The morbid obesity row (278.11) prints SE 0.04 with CI (9.76, 11.18), which was not consistent, as discussed below.

## Deterministic Forensic Verification

Substantive checks sealed: 7. One contingency check covers all 12 printed percentages in Table 1 (6 rows by 2 groups), with its counts and denominators. Six table_ratio_and_subgroup checks cover the text odds ratios: five restate Table 2 rows and one is the African-ancestry sleep apnea estimate with its p value. All 7 pass.

Table 1 percentages: each of the 12 printed values reproduces from its count over its denominator when rounded to one decimal (derived). The largest exact difference is 0.0465 percentage points (male EA: 200,733 divided by 215,734 is 93.0465%, printed 93.0), inside the half-unit of 0.05. The printed rows overlap (male sex is not a partition with other rows), so no row totals were tested.

Text odds ratios: each printed OR is inside its printed CI and within the half-unit tolerance of the log-scale midpoint of the CI (derived). The same values appear in Table 2 with identical printed figures (matched by hand).

African-ancestry sleep apnea: the log-scale midpoint of 1.48 and 2.96 is 2.095 (derived), which rounds to the printed 2.09. The Wald standard error from the CI is 0.1768 (derived), giving z = 4.17 and two-sided p = 3.07 × 10−5 (derived). The printed p = 3.04 × 10−5 lies inside the range given by the rounding of the CI bounds, which is about 2.7 to 3.5 × 10−5 (derived).

Table 2, batch run: all 51 printed rows were run through the same log-scale midpoint and Wald p checks in a local batch. The kernel flagged none of the 51 rows. The 50 rows other than morbid obesity were not sealed individually because they pass; the bundle holds 7 sealed checks, which include the 6 text odds ratios that restate Table 2 rows. The morbid obesity row is discussed next, because the kernel does not flag it but its printed SE cannot be reconciled with its CI.

Morbid obesity (278.11): the printed OR 10.44 agrees with beta 2.35 (exp(2.35) = 10.49, printed 10.44, within the rounding of beta). The printed CI (9.76, 11.18) gives a log-scale half-width of 0.0677 to 0.0684 (derived), which implies an SE of 0.0344 to 0.0349 (derived). The printed SE is 0.04, and the rounding interval of the printed SE is 0.035 to 0.045, so the two do not agree. The kernel has no OR-scale SE check, and the log-scale values are not printed, so this row cannot be bound. It is listed as unsealed and not as a finding.

Count and percentage checks in the text: 493 of 661 phecodes positive is 74.6% (derived), printed 75%; 11 of 316 is 3.5% (derived), printed 3.5%; 305 of 316 is 96.5% (derived), matching the abstract. The Bonferroni thresholds 0.05/1244 = 4.02 × 10−5 and 0.05/833 = 6.00 × 10−5 (derived) match the printed values. The community threshold printed as 0.0041 is 0.05/12 = 0.00417 (derived), which would print as 0.0042. No kernel check covers this, and no decision changes.

## Counterfactual Mechanism & Sensitivity Analysis

The checks pass with margins inside the rounding tolerances. The AA sleep apnea p-value check has the widest sensitivity: the rounding of the CI bounds moves the Wald p across roughly 2.7 to 3.5 × 10−5 (derived), and the printed value sits inside that range. The Table 1 percentage checks have no sensitivity to the denominator, because the denominators are printed.

The abstract's GRS size of 2446 variants differs from the 2428 EA SNPs stated in the Results. The Results explain that some SNPs were available only in MVP and so were removed from the score, which accounts for the gap of 18 (derived). The gap is therefore explained and not a finding.

## Falsification Checks & Alternative Explanations

Both possible explanations for the morbid obesity row were considered. The first is that the printed SE is correct and the printed CI was computed from a different method, such as a profile-likelihood interval. The paper does not state the CI method, so this cannot be ruled out, and it is one reason the row is unsealed. The second is that the printed SE contains a single-digit typo for 0.03. The printed values are insufficient to decide between these, and both are listed.

The Table 1 percentages are not checked against the GWAS or PheWAS sample sizes in the supplement. The 197 phecodes that are associated with BMI but not with genetically influenced BMI appear only in Supplementary Data 7, which was not retrieved, so they are untested.

Text claims that restate Table 1 values were checked by hand. The age and BMI means and SDs in the text (64.0 (13.1), 57.9 (12.0), 29.9 (5.9), 29.2 (4.8)) match Table 1 to the printed precision. Mean and SD values were not sealed because no integer-scale check applies.

The regression-based GWAS and LDSC statistics (heritability 0.188, SE 0.008; LDSC intercept 1.053, SE 0.011; ratio 0.062) and the network statistics were not checked, because the printed values do not include the test statistics or the data needed to recompute them.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN applies to the seven sealed checks: the Table 1 percentage reconciliation and six odds-ratio checks. It does not validate the causal interpretation of the Mendelian randomization results, the GWAS loci counts, the polygenic risk score variance, or the network analysis. The verdict also leaves one item unsealed: the morbid obesity standard error in Table 2, which cannot be reconciled with its printed confidence interval at the printed precision and cannot be bound to a kernel check. The supplement and the individual-level data were not retrieved, and nothing in this bundle depends on them.

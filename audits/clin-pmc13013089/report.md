# Audit Report: Exercise and neuronal extracellular vesicle insulin signaling in adults with cardiometabolic risk

- Work ID: `clin-pmc13013089`
- Track: `clinical-trials`
- DOI: `10.1002/cph4.70131`
- PMCID: `PMC13013089`
- Journal: Comprehensive Physiology (2026)

## Target Work & Canonical Source Anchors

The target is a within-subject study of 15 sedentary adults with obesity and impaired glucose tolerance, who completed a rest condition and an acute moderate to high intensity exercise condition in randomized, counterbalanced order. Plasma neuronal extracellular vesicle (nEV) insulin signaling proteins were measured at fasting, after intranasal insulin, and during an oral glucose tolerance test. The canonical source is the JATS XML full text, `pmc_pmc13013089` (`jats_xml`), retrieved for PMC ID 13013089. The study sample is stated as "Fifteen sedentary adults" in the Abstract and as "the same 15 participants" in the Methods. The registry record (NCT05853913) is cached but was not compared with the paper. The article lists no supplementary file, and the Data Availability Statement says the data are available on request; no supplementary material was retrieved.

The audit covers Table 1 (glucose and insulin tAUC), Table 2 (six nEV proteins, repeated-measures ANOVA p values and partial eta-squared), the Results text for condition and interaction tests and the three Pearson correlations, and the Abstract. Figures 2 and 3 are plots; their values are not printed in the text and the figure images were not read.

## Audited Claims & Verbatim Quotes

The Abstract and Results report that exercise tended to lower glucose tAUC over 0 to 150 min (p = 0.08, d = 0.50), with no difference in insulin tAUC (p = 0.99, d = 0.00). The Methods state: "Significance was accepted as p ≤ 0.05", in the context of Pearson correlations. The Methods apply the Benjamini-Hochberg false discovery rate procedure to pairwise comparisons, and state that a repeated measures analysis of variance (ANOVA) was used with log-transformed data.

The Results report the right hemisphere cerebellum correlation as r = 0.46 with p = 0.07, described as a trend. The left hippocampus (r = 0.51, p = 0.05) and pallidum (r = 0.57, p = 0.02) correlations are reported as significant. The sample size is stated as: "These were the same 15 participants enrolled in prior studies". The constant 2 used in the df binding comes from a passage in the Discussion that describes another study's 2-week exercise intervention; it is used only as that constant.

## Deterministic Forensic Verification

One check is sealed: the correlation between pIR-Tyr1162/Tyr1163 change and right hemisphere cerebellum CBF (`chk-nhst-cerebellum-r`). The kernel recomputes the two-tailed p from r = 0.46 with df = 13 (N = 15 minus 2). The recomputed value is 0.0845, which rounds to 0.08 against the printed 0.07, and the rounding bounds of r (0.455 to 0.465) give a p range of 0.0807 to 0.0884. The kernel verdict is MINOR_NHST_DRIFT, which does not change the decision at 0.05. The check is sealed as a tier 3 minor rounding finding.

The three printed correlations were each run through the kernel on both tails, because the paper does not state tails: two-tailed, the left hippocampus (p = 0.05) and the pallidum (p = 0.02) both reproduce within rounding; the cerebellum fails. One-tailed, all three fail: the left hippocampus flips the decision (recomputed 0.026), the pallidum drifts (recomputed 0.013, which rounds to 0.01), and the cerebellum flips (0.042). Because the two results that pass under two-tailed tests fail under one-tailed tests, and the paper does not say which was used, they are not sealed. Of the 6 kernel runs (three correlations, two tails each), 2 two-tailed runs pass, 1 two-tailed run fails and is sealed, and 3 one-tailed runs fail.

Table 1 glucose and insulin rows: the means are mean ± SEM with n = 15, so the SDs are SEM × √15 (glucose 2589.5 and 2326.9; insulin 1873.0 and 2000.0). The test is a two-tailed paired t, but the t statistic is not printed. The glucose Cohen's d computed from the average SD is 0.17 against the printed 0.50; if d is d_z, then d = 0.50 implies two-tailed p of about 0.073, and the printed 0.08 sits at the edge of the rounding range. The paper does not state which d is used, so the glucose row is not sealed. For insulin, the average-SD d is 0.002, which rounds to the printed 0.00, and the p of 0.99 cannot be tested without t.

The repeated-measures ANOVA results are not sealed. The F statistics and their degrees of freedom are not printed, so the kernel has no statistic to test. The paper defines eta-squared as partial. With df (1, 14) from N = 15, the printed condition p values imply partial eta-squared of 0.25 (p = 0.05), 0.33 (p = 0.02), 0.29 (p = 0.03) and 0.39 (p = 0.01), against printed values of 0.05, 0.07, 0.06 and 0.08. For the interaction rows in Table 2 (df 2, 28), the printed p of 0.39 for pPTEN implies 0.07 against printed 0.03, and the printed p of 0.13 for pIGF1R implies 0.14 against printed 0.06. The kernel has no mode that compares eta-squared with p, so these pairs are listed as unsealed.

Counts for this run, computed by the script after the last change: 1 checks sealed (chk-nhst-cerebellum-r). Kernel runs: 6 (three correlations, two tails). Statistics not runnable because no F or t is printed: 3 Table 1 p values and d values, 18 Table 2 p values, 6 Table 2 partial eta-squared values, and 12 Results condition and interaction tests (six unadjusted, six adjusted for fasting changes). Consistent: 1 statistic (insulin d, which rounds to the printed 0.00 under the average-SD reading) and 2 correlations under two-tailed tests.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed p value depends on N and on the tails. With N = 15 and two-tailed tests, the cerebellum p is 0.0845. If one participant is excluded (N = 14), the two-tailed p is 0.0979, which is further from the printed 0.07. The only sample size from 10 to 24 that reproduces 0.07 is N = 16, and the paper describes 15 participants, so that reading is ruled out. Under one-tailed tests the p is 0.0422, which would flip the decision at 0.05. The check is sealed on the two-tailed reading, because it fails under both readings and the two-tailed reading is the one that gives the smaller discrepancy.

For the other two correlations, the sensitivity is to tails only. The left hippocampus r = 0.51 gives two-tailed p = 0.0521 and one-tailed p = 0.0261; the printed 0.05 matches the two-tailed value and flips under the one-tailed value. The pallidum r = 0.57 gives two-tailed p = 0.0265 with bounds 0.0249 to 0.0282, and one-tailed p = 0.0133. These two rows depend on a choice the paper does not state, so they are listed as inconclusive.

For the ANOVA results, the sensitivity is to the definition of eta-squared. Generalized eta-squared is smaller than partial eta-squared for within-subject factors, so a generalized definition would narrow the gap; it would not close it for every row. The paper states partial eta-squared, so the pairs are reported as not agreeing under its definition.

For Table 1 glucose, the sensitivity is to the definition of Cohen's d. Under average-SD d, the value is 0.17. Under d_z, the printed p of 0.08 requires d_z of 0.4966 or less (the value at which two-tailed p reaches 0.075), and the printed 0.50 rounds from values between 0.495 and 0.505. The two printed values therefore agree under d_z only for d_z between 0.495 and 0.4966, the low edge of the rounding range.

## Falsification Checks & Alternative Explanations

The cerebellum check was tested against the alternatives a reader might raise. A sample of 14 does not reproduce the printed 0.07 either. A one-tailed test does not reproduce it (0.04). A multiple-comparison correction cannot explain it, because such corrections raise p values, and the printed 0.07 is already below the unadjusted two-tailed p of 0.0845. The Methods apply the false discovery rate correction to pairwise comparisons and do not state it for correlations. The printed p and the recomputed p differ by 0.0145, and the verdict is MINOR_NHST_DRIFT rather than a decision flip under the two-tailed reading.

The left hippocampus and pallidum correlations were tested with the same alternatives. Both reproduce under two-tailed tests, so they were not treated as findings. The one-tailed readings fail, and the paper does not state tails, so they are not sealed. Their outcome depends on a choice the paper does not make.

The ANOVA p values were tested for consistency with their printed eta-squared values under the paper's definition of partial eta-squared. The mismatch is large and systematic across the condition and interaction rows. Because no F statistic is printed, the kernel cannot bind these values, and the mismatch is reported rather than sealed. The adjusted models (after fasting changes) are reported as untested, since the covariate model is not described beyond the covariate.

The Abstract and the Results text agree with Table 1 and with each other on glucose and insulin p and d values. The Abstract's "Fifteen sedentary adults" agrees with the Methods' "same 15 participants". These are explained, not findings.

## Limitations & Scope of Verdict

The verdict covers the cerebellum correlation, the one printed p value that the kernel can bind to a printed r and a printed sample size. It does not cover the repeated-measures ANOVA results, the Table 1 paired-t results, the Figure 2 and 3 values, or the adjusted models. The headline claim of the paper, that a single bout of exercise increases nEV insulin signaling markers, rests on those untested p values. The sealed check does not test that claim, and the sealed finding is recorded as not affecting the headline, because the cerebellum result is described as a trend that is not significant.

The sample size used for the correlations is the study sample of 15 stated in the text. The paper does not print a sample size for each correlation. If some correlations used fewer participants, the cerebellum p would be larger, so the sealed discrepancy would be larger, not smaller. The registry record and the Figure 2 and 3 plotted values were not compared with the paper.

The supplementary material is not retrieved: the article lists none, and the data are stated to be available on request. Any analysis that depends on raw data is untested.

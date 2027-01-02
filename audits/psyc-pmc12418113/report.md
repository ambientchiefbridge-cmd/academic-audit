# Audit Report: Right posterior theta reflects human parahippocampal phase resetting by salient cues during goal-directed navigation.

- Work ID: `psyc-pmc12418113`
- Track: `psych-behavior`
- DOI: `10.1162/imag.a.105`
- PMCID: `PMC12418113`
- Journal: Imaging neuroscience (Cambridge, Mass.)

## Target Work & Canonical Source Anchors

The target is a two-experiment human study of right posterior theta (RPT) during a virtual T-maze task. Experiment 1 (n = 11 after one exclusion) recorded EEG and MEG from the same participants. Experiment 2 (n = 25 after three exclusions) recorded simultaneous EEG and fMRI in a T-maze condition and a No-maze control. The canonical source is the JATS full text cached from PubMed Central: `pmc_pmc12418113` (`jats_xml`, SHA-256 `150c4d605a8637baf0abc2bc71044256783205194fa8889617b68a474cc22f48`). The paper prints two tables: Table 1 (whole-brain cluster statistics with FDR-corrected p values) and Table 2 (fixed-effects estimates of linear mixed-effects models, with standardized betas, t values, FDR-corrected p values and 95% confidence intervals). Supplementary Tables S1 to S7 and supplementary figures are cited; they were not retrieved and were not checked. The Methods give no trial registration, and the automated scan found no registry identifiers. Publication dates are 2025-02-11 (received), 2025-06-25 (accepted) and 2025-09-08 (published). The data deposit URL printed in the paper was not retrieved.

## Audited Claims & Verbatim Quotes

Every check below is tied to a verbatim quotation from the cached full text. The central Experiment 1 statistics are a main effect of feedback alley type on the RVL, F(1, 10) = 7.66, p = 0.019, and a main effect of frequency, F(1, 10) = 12.51, p = 0.005. In Experiment 2 the main claims are a Task by Alley interaction on RPT latency, F(1, 24) = 10.14, p = 0.003, and the PHG coupling in Table 2. The Experiment 1 correlation between EEG and MEG RPT amplitude is printed as r(10) = 0.616, p = 0.044. The quotations for these values were taken with the desk quote tool and are stored in the source_locator fields of proof.json. The two Table 2 rows are quoted from the table body, where the en dash in each confidence interval is kept as printed. Text and table values that repeat the same quantity were compared: the text values for the 7-8 Hz aPHG2 and pPHG2 coefficients (beta 0.129 and 0.148; t 2.81 and 3.207; p 0.030 and 0.008 in the table) agree with Table 2.

## Deterministic Forensic Verification

Nine kernel checks were sealed: six F or t statistics, one correlation and two Table 2 coefficient triplets. Of these, six reproduced their printed values (the F(1, 10) = 12.51 and 0.008 tests, the F(1, 24) = 4.067 test, the t(24) = 1.81 test, and the two Table 2 triplets). Three did not and are sealed as findings:

1. F(1, 10) = 7.66, p = 0.019. Recomputed p is 0.01987 (rounding window of F gives 0.01984 to 0.01990). At three decimals this is 0.020, not 0.019.
2. F(1, 24) = 10.14, p = 0.003. Recomputed p is 0.00399 (window 0.00398 to 0.00400), which is 0.004, not 0.003.
3. r(10) = 0.616, p = 0.044. At the printed df of 10 the two-tailed p is 0.0329. The printed p is reproduced at df = 9 (two-tailed 0.0436; one-tailed 0.0218). The paper reports 11 participants for this analysis, which gives df = 9.

Each finding was rerun under the benign alternatives that the paper does not rule out. For the two F tests, df1 = 1, so no sphericity correction applies. Alternative denominators do not reproduce the printed p values: df2 = 9 and 11 give 0.0218 and 0.0183 for the first test, and df2 = 23 and 25 give 0.0041 and 0.0039 for the second. For the correlation, the rerun at df = 9 reproduces the p; the printed df label is therefore the value that disagrees with the printed p and with the paper's stated sample size. The significance decision is unchanged in all three cases.

Counting by script after the final seal: 9 kernel checks sealed, 6 passed, 3 discrepancies sealed as findings. Table 2 was also recomputed by hand for all 30 weights: each beta equals the midpoint of its printed interval within rounding, and each interval half-width equals about 1.96 standard errors (beta divided by t) within rounding. Only two of the 30 rows were sealed as kernel checks; the other 28 are listed in the examination inventory as untested by kernel.

Values that were not sealed, with the reason for each:

- Wilcoxon signed-rank tests (Experiment 1, all W and p pairs). No kernel mode covers signed-rank statistics. The paper does not state whether exact or asymptotic p values were used, whether tests were one- or two-sided, or how ties and zero differences were treated. With n = 11 the exact two-sided p is 0.0010 for W = 0 and the asymptotic p is 0.0034. The printed p for W = 0 appears as 0.001, 0.003 and 0.007 in different places. Printed W = 2 gives p = 0.015 (exact two-sided 0.0029; asymptotic 0.0059). Printed W = 4 gives p = 0.009 (exact 0.0068; asymptotic 0.0099). These values are listed rather than sealed because the test variant is not stated.
- Holm-corrected t(24) = 2.51, p = 0.039. The paper says the p is Bonferroni-Holm corrected and does not state the number of comparisons. The raw two-tailed p is 0.0192. A family of two comparisons gives 0.0384, which rounds to 0.038; at the lower end of the rounding interval for t (2.505) it gives 0.0389, which rounds to 0.039.
- FDR-corrected p values in Table 1 and Table 2 and in the ROI text. Adjusted p values cannot be recomputed without the voxel or model families. The ROI text gives t(24) = 6.51 with p = 0.026, while Table 1 and the whole-brain text give the same t with p = 0.023. The two analyses use different families, so the difference is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the three sealed findings and the six sealed checks that reproduced. Each sealed finding was tested under its recomputed alternative. For F(1, 10) = 7.66, the printed p of 0.019 needs an F between about 7.72 and 7.89 under the same df. For F(1, 24) = 10.14, the printed p of 0.003 needs an F between about 10.49 and 11.40. For r = 0.616 the printed p of 0.044 needs df = 9 with a two-tailed test. None of these changes alters a significance decision at alpha 0.05.

Printed values are the p values, F and t statistics, correlation and Table 2 betas and intervals. Derived values are the recomputed p values, the df alternatives, and the one-tailed and two-tailed comparisons. Values read off Figure 2 or other figures were not used. The rounding bounds in the check outputs come from the printed decimals of each statistic.

Table 1 has a labelling problem that is not a kernel quantity. The row labelled "Right Precuneus, Right Cuneus" (t = 6.53, p = 0.026) has a peak x coordinate of -40, which is a left-hemisphere position in MNI space. The row labelled "Left Middle Occipital Gyrus" (t = 8.28, p = 0.004) has x = +20. The text assigns t = 8.28 to the right cuneus and t = 6.53 to the left temporal-occipital cortex. The Results also describe the t = 9.99 No-maze cluster as the medial occipital gyrus, while Table 1 labels it cuneus. These are reported as observed; no statistic changes with the label.

Two unit labels were also noted. The ITC peak values in the EEG and MEG text are given as "0.63 μV" and "0.71 fT". ITC is a dimensionless phase-consistency index between 0 and 1, so the unit labels appear to be incorrect. The values themselves were not tested.

## Falsification Checks & Alternative Explanations

For each F test, the falsification fields require the model term and the correction status. The Experiment 1 RVL ANOVA is described as a standard two-way repeated-measures ANOVA, and no post hoc correction is described for these omnibus tests. The Experiment 2 RPT latency ANOVA is described as a two-way repeated-measures ANOVA, and the Holm correction in the text applies to the paired post hoc t-tests, not to the omnibus F. Tailedness is not printed for F tests, and the upper-tail F p is the only form the kernel applies to them.

For the correlation, the falsification fields record that the sample is defined in the Methods as 11 participants after one exclusion for MEG artifacts. Under that definition the degrees of freedom are 9. The paper prints df = 10, which would need 12 participants. The Methods state no correlation-specific adjustment, and the two-tailed test is the only one that reproduces the printed p (one-tailed 0.0218 does not match 0.044 at df 9 either). Under the printed df of 10 the two-tailed p is 0.033, which does not match.

For the regression checks, the falsification field records that the fixed-effects weights were tested with t-tests on standardized betas. The two sealed checks use only the printed beta, t value and 95% interval; the FDR-corrected p values in Table 2 are not used, so the correction does not affect them.

The t(24) = 1.81, p = 0.082 test is reproduced at two-tailed p. The one-tailed value is 0.041, which does not match. An adjusted p cannot be smaller than its raw p, so the printed value is unadjusted.

Alternative explanations for the three findings were not exhausted, because the paper does not print the underlying subject-level data. The findings depend only on the printed statistics and the printed df. Each finding is a reporting difference in a p value or a df label. None affects the directional conclusions of the paper.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the full text as cached. The supplementary tables and figures were not retrieved, so any statistic that appears only in the supplement was not checked. Table 1 and Table 2 p values were adjusted by methods that the paper only partly describes. The verdict does not test the FDR families, the LME degrees of freedom, or the Wilcoxon test variant. The Wilcoxon values are the largest unresolved group and are listed without a sealed verdict. The verdict is limited to internal consistency of printed numbers; it does not assess the experimental design, the neural interpretation, or whether the replication claims hold. The ages in the abstract (18 to 34 years) are not printed in the Methods and were not verified. The overall verdict is a finding because three deterministic discrepancies were sealed. None of them changes a significance conclusion.

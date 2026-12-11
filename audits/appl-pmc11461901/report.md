# Audit Report: The glucagon-like peptide-1 and other endocrine responses to alcohol ingestion in women with versus without metabolic surgery.

- Work ID: `appl-pmc11461901`
- Track: `applied-econ`
- DOI: `10.1111/adb.13441`
- PMCID: `PMC11461901`
- Journal: Addiction biology

## Target Work & Canonical Source Anchors

The target is the 2024 research article in Addiction Biology on plasma glucagon-like peptide-1 (GLP-1), ghrelin, glucose, insulin and C-peptide responses to an oral alcohol challenge in women with and without prior metabolic surgery. The canonical source is the PMC JATS XML record for PMC11461901, anchored in the scaffold snapshot as `pmc_pmc11461901` (`jats_xml`). The Results section states that 32 women completed the study, of whom 18 had metabolic surgery and 14 were non-operated controls. Figure 2 legends repeat the group sizes of n = 14 and n = 18 and the combined n = 32.

The track label recorded in the scaffold (applied-econ, subfield Economics) does not match this clinical pharmacology study. The label was left as scaffolded. This audit covers only the reported F and t statistics and their printed degrees of freedom and P values.

## Audited Claims & Verbatim Quotes

The first group of audited claims is the mixed-model results for plasma GLP-1. The verified source text reads: "Main effect of group: F (1,30) = 11.62, P = 0.002; time × condition: F (9,270) = 2.72, P = 0.005 (C); time × condition". A second audited claim, for the glucose triple interaction, reads: "Glucose: time × condition × group, F (10,300) = 2.32, P = 0.01".

The third audited claim is a set of two-sample t tests on area-under-the-curve differences. The verified text reads: "Glucose: t (30) = - 1.07, P = 0.29; insulin: t (30) = 1.54, P = 0.13; C‐peptide: t (30) = 1.07, P = 0.29." The fourth audited claim reads: "Individual differences in GLP‐1 AUCs between alcohol and placebo conditions (delta GLP‐1 AUC) were analysed using a two‐sample independent t ‐test. t (23) = 1.32, P = 0.20." The Figure 2 legend states the group sizes used for the same delta comparison: "for the control group (A; n = 14), for the surgery group (B; n = 18) and for both groups averaged (C; n = 32)."

The Results paragraph on the same comparison reads: "mean difference in delta GLP‐1 AUC between groups = 9.1 pmol/L × h (0-3) , 95% CI, -5.2-23.4 pmol/L × h (0-3) ; P = 0.19." This sentence is recorded as an uncounted discrepancy, described below.

## Deterministic Forensic Verification

Five nhst checks were run. All five reproduce their printed P values at the printed precision. For F(1,30) = 11.62, the exact p-value is 0.001879, which rounds to the printed 0.002 (`chk-1`). For F(9,270) = 2.72, the exact p-value is 0.004743, which rounds to the printed 0.005 (`chk-2`). For F(10,300) = 2.32, the exact p-value is 0.012149, which rounds to the printed 0.01 (`chk-3`). For the insulin t(30) = 1.54, the exact two-sided p-value is 0.134043, which rounds to the printed 0.13 (`chk-4`). These four checks were classed as REPRODUCED_CLEAN, and their rounding intervals were computed by this audit: F values between 10.889 and 12.209 for `chk-1`, between 2.672 and 2.737 for `chk-2`, and between 2.254 and 2.592 for `chk-3`, each containing the printed F value.

The fifth check (`chk-5`) tests the delta GLP-1 AUC t test. The printed t(23) = 1.32 gives an exact two-sided p-value of 0.199823, which rounds to the printed 0.20. The printed P-value is therefore reproduced. The degrees of freedom differ from the pooled-variance value implied by the stated group sizes. The text states that 32 women completed the study, and the Figure 2 legend gives 14 control and 18 surgery participants. A two-sample t test on those groups has df = 14 + 18 - 2 = 30, and the paper's own delta-AUC tests for glucose, insulin and C-peptide report t(30). A df of 23 corresponds to 25 participants (25 - 2 = 23). At df = 30 the same statistic gives a two-sided p-value of 0.196819, which also rounds to 0.20. The difference is therefore in the reported degrees of freedom, and it does not change the P decision. A df of 23 is consistent with a Welch unequal-variance t test, whose Satterthwaite df for groups of 14 and 18 falls below 30 when the group variances differ, or with a subset of participants with complete GLP-1 data. The article does not state the variant used, so the check was scored on the printed t, df and P (`chk-5`, REPRODUCED_CLEAN), and the df difference is recorded as an observation.

The Results text also reports P = 0.19 for the same between-group delta comparison. Recomputing from the printed mean difference of 9.1 and 95% CI of -5.2 to 23.4 gives a standard error of 6.913 at df 23, a t of 1.316 and a two-sided p-value of 0.201. At df 30 the same construction gives a t of 1.300 and a p-value of 0.204. The printed P = 0.19 is not reproduced by either df. This is recorded as an uncounted discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the single statistic that differs from the design. The delta GLP-1 comparison uses a two-sample test whose df is fixed by the number of participants in each group. With 14 and 18 participants the df is 30. The reported df of 23 would require 25 participants. The counterfactual calculations keep the printed statistic at t = 1.32 and vary only the df. At df 23 the two-sided p-value is 0.199823. At df 30 it is 0.196819. Both round to 0.20, so the printed P-value is consistent with either df, and the sensitivity of the decision to the df is nil at this statistic.

The paper reports that pharmacokinetic data from four participants were excluded, citing problems with the arterialised technique. That exclusion concerns pharmacokinetic measures and does not by itself reduce the GLP-1 sample by seven participants. The Figure 1 flow diagram accounts for the screening of 82 parent-study participants, of whom 50 were excluded from this data set. It does not state a per-analysis count for the delta GLP-1 test.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the Methods quotation describing the general linear mixed models (PROC MIXED) with fixed condition, time and group effects and a random subject effect. The alternative explanations for the df mismatch in `chk-5` are that the delta analysis used a subset of participants with complete data on both visits, that the df was entered in error, or that the table of statistics was transcribed from an earlier analysis. A further alternative is a Welch unequal-variance test, which yields non-integer df below 30 for these group sizes. The text does not state a subset or the test variant, so no explanation can be confirmed from the article. On review, the mismatch was not classed as a defect because these benign explanations cannot be excluded, and the check was scored on its printed t, df and P. The `exclusions_searched` and `model_adjustment_checked` fields were completed against the Methods text and the Figure 1 and Table 2 notes.

Two further observations were recorded without being classed as defects. The glucose and C-peptide t tests in the same paragraph both report t(30) = 1.07 with P = 0.29. This is a coincidence at two decimal places and is not evidence of copying. The degrees of freedom of the time-by-condition interaction also differ between analytes (9 for GLP-1, 10 for glucose), which is consistent with different sampling schedules but is not confirmed by the text.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on five nhst checks. The verdict is limited to the F and t statistics quoted in the Results text. The mixed-model analyses were not recomputed from raw plasma concentrations, which are not printed in the article text retrieved for this bundle. The Table 2 descriptive statistics and the figure-based values were not used in any check. No value was read from a figure image. The P = 0.19 discrepancy in the Results text and the df difference are reported as observations and are not classed as defects. The verdict makes no statement about the intent of any author and does not evaluate the physiological conclusions of the study.

# Audit Report: Supramammillary glutamate neurons are a key node of the arousal system.

- Work ID: `psyc-pmc5680228`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-017-01004-6`
- PMCID: `PMC5680228`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc5680228` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5680228&retmode=xml` (SHA-256: `3079d2b078fe726b4cf19d97f9d5a3f870eee35dcfae6763cc827ef23444d264`)

The target is a 2017 mouse study by Pedersen and colleagues on glutamate neurons in the supramammillary nucleus (SuM). The authors use cell-type-specific viral expression with chemogenetic activation and inhibition (hM3Dq and hM4Di) in vglut2, vgat and Nos1 Cre lines, together with EEG and EMG sleep-wake recording. The Methods state a total of n = 58 mice in vivo and n = 8 in vitro. Precheck found no clinical trial registration, no linked code repository, no retraction and no newer published version. It found 0 printed tables, 8 figures and 2 supplementary files. The text reports its statistics inline, so the checks below use the Results text and the Figure 8 legend.

The source snapshot hash matches the cached PMC JATS XML. Precheck did not flag any duplicated figure, any Spinbot-style text, or any LLM residue. No figure image was used to derive any value in this report.

## Audited Claims & Verbatim Quotes

Six printed statistics were recomputed. Each is a test statistic reported with a degrees-of-freedom term and a p-value. The first is the Results text on sleep after Nos1 inhibition, "no overall increase in sleep over the first 6 h ( p = 0.31, two-way ANOVA for dose, n = 4, F (2, 6) = 1.423)". The second is in the same paragraph, "( p = 0.7588, n = 4, t = 0.3363, df = 3)". The third is in the Results text on saline versus CNO, "( p = 0.1744, two-way ANOVA, saline versus CNO 0.9 mg/kg, n = 4, F (1, 18) = 1.999)". The remaining three come from the Figure 8 legend, panels g and h, which reads "separate two-way ANOVA, wake, REM, and NREM: F (2, 192) = 1.709, 0.8381, 2.04; p = 0.1837, 0.4341, 0.1329, respectively, n = 5".

The Methods state the test family as "Statistical analysis used two-way repeated-measures ANOVA for analysis of spectral and sleep−wake effects." They also state "Student’s t -test was used for parametric two-tailed comparison." These two sentences are the methods quotes used in each check.

Several other p-values in the text are printed without a test statistic, for example p = 0.0199 for the two-way ANOVA on NREM sleep and p = 0.0027 for a paired t-test with n = 4. They could not be recomputed and were not checked.

## Deterministic Forensic Verification

All six checks were run with the nhst kernel, with two-tailed tests and alpha = 0.05.

The check `check_fig8_dose_anova_F_2_6` used F(2, 6) = 1.423 with printed p = 0.31. The verdict is REPRODUCED_CLEAN.

The check `check_fig8_fragmentation_t_3` used t = 0.3363 with df = 3 and printed p = 0.7588. The verdict is REPRODUCED_CLEAN.

The check `check_fig8_saline_vs_cno_F_1_18` used F(1, 18) = 1.999 with printed p = 0.1744. The verdict is REPRODUCED_CLEAN.

The check `check_fig8_legend_wake_F_2_192` used F(2, 192) = 1.709 with printed p = 0.1837. The verdict is REPRODUCED_CLEAN.

The check `check_fig8_legend_rem_F_2_192` used F(2, 192) = 0.8381 with printed p = 0.4341. The verdict is REPRODUCED_CLEAN.

The check `check_fig8_legend_nrem_F_2_192` used F(2, 192) = 2.04 with printed p = 0.1329. The verdict is REPRODUCED_CLEAN.

The overall verdict is REPRODUCED_CLEAN on six checks, which meets the minimum of two.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed p-value is reproduced at its printed precision from the printed statistic (derived). The rounding windows are narrow, so the statistic and the p-value must be consistent with each other as well as with their own rounding. The derived ranges below use the F or t value that gives a p-value inside the printed rounding window. Each is then compared with the printed statistic and its own rounding window.

For F(2, 6), the printed p of 0.31 (window 0.305 to 0.315, derived) requires F between 1.409 and 1.457. The printed F of 1.423 has a window of 1.4225 to 1.4235, which lies inside that range.

For t on 3 df, the printed p of 0.7588 (window 0.75875 to 0.75885, derived) requires t between 0.33622 and 0.33636. The printed t of 0.3363 has a window of 0.33625 to 0.33635, which lies inside that range.

For F(1, 18), the printed p of 0.1744 (window 0.17435 to 0.17445, derived) requires F between 1.99915 and 2.00013 (derived). The printed F of 1.999 has a window of 1.9985 to 1.9995. The two windows overlap between 1.99915 and 1.9995, so the statistic and the p-value are consistent with each other, although the overlap is narrow. The derived p at F = 1.999 is 0.17447, which would round to 0.1745. The printed 0.1744 therefore sits at the edge of the rounding window, a difference of 0.00007 that does not change any conclusion. It was not counted as a discrepancy.

For the three legend statistics on 2 and 192 df, the joint ranges are as follows. For wake, the printed p of 0.1837 requires F between 1.7092 and 1.7098, and the printed F of 1.709 has a window of 1.7085 to 1.7095, so the joint range is 1.7092 to 1.7095. For REM, the printed p of 0.4341 requires F between 0.8380 and 0.8382, which overlaps the printed 0.8381 window. For NREM, the printed p of 0.1329 requires F between 2.0391 and 2.0399, and the printed F of 2.04 has a window of 2.035 to 2.045. Each of these overlaps. The derived p-value for NREM at F = 2.04 is 0.13284, which would round to 0.1328. As for F(1, 18), the difference is 0.00006 and is treated as the same rounding convention.

The error degrees of freedom are also informative. For a repeated-measures design with 3 doses and n = 4 mice, the error df is (3 − 1) × (4 − 1) = 6, which matches the printed F(2, 6). The printed df of 18 for F(1, 18) and 192 for F(2, 192) do not match a per-mouse design with n = 4 or n = 5 (derived values 3 and 8). They do match 3 × 6 and 8 × 24, which would arise if observations were counted per time bin. The Methods do not state the unit of analysis, so this was not counted as a defect.

## Falsification Checks & Alternative Explanations

The most likely benign explanation for the 18 and 192 df is that the ANOVA counted time bins rather than mice as observations. The Methods state that a repeated-measures ANOVA was used, but they do not say which unit was repeated, and the legend uses the phrase "separate two-way ANOVA" for the same statistics. Terminology of this kind does not change any printed p-value. It does mean that the effective sample size for these tests cannot be read from the paper.

A second explanation is rounding. The three legend p-values differ from the derived values by at most 0.00009, and the joint ranges for each statistic and p-value overlap, so the printed values are consistent with one another. A third possible explanation is that the printed statistics come from a different analysis than the one described. The check does not test this and has no access to the underlying traces.

The t-test check treats the printed df of 3 as n − 1 for n = 4. This matches a paired or one-sample comparison, but the Methods do not name the paired comparison, so the choice of test was not confirmed independently.

## Limitations & Scope of Verdict

This audit covers six printed test statistics: three F-tests from the Results text, one t-test from the Results text, and three F-tests from the Figure 8 legend. It uses only printed text and legend values. It does not read any figure image, it does not use the supplementary files (precheck found two), and it does not use the raw EEG or EMG traces.

The REPRODUCED_CLEAN verdict means only that these six printed statistics and p-values agree with each other and with the stated degrees of freedom to within their printed rounding. It does not test the experimental design, the choice of comparison, the unit of analysis, the effect sizes, the figures, or the interpretation. Several printed p-values without a test statistic were not checked. The degrees-of-freedom observation above was seen but not counted, and it is recorded here for a human reviewer to decide.

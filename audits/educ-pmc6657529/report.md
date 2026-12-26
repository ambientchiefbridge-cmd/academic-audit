# Audit Report: Automatic Inattention to Attractive Alternative Partners Helps Male Heterosexual Chinese College Students Maintain Romantic Relationships

- Work ID: `educ-pmc6657529`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.01687`
- PMCID: `PMC6657529`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is Ma, Xue and Tu (2019), an open-access report in Frontiers in Psychology. The canonical source is the PMC JATS XML record (source id `pmc_pmc6657529`, SHA-256 recorded in `source_snapshot.json`). The design has two between-subjects factors, relationship status (52 single men, 57 committed men) and priming condition (love words or control words), and one within-subjects factor, target type (attractive men, attractive women and average-looking targets). The dependent measure is a dot-probe disengagement index in milliseconds, calculated as the reaction time on incongruent face-neutral trials minus the reaction time on neutral-neutral trials.

The paper prints one data table (Table 1, with means, SDs and n for each cell) and four figures. The figures plot the same indices. No value in this report was read from a figure image. The supplementary word list and any raw trial data were not retrieved, and the paper states that the raw data are available only from the corresponding authors. Every statistic audited here is therefore either printed in the main text or printed in Table 1.

## Audited Claims & Verbatim Quotes

The audited claims are the Results statements on the disengagement index for each target type and condition, the three-way and simple-effect F tests, the covariate sensitivity tests, the stimulus-norming t tests in the Methods, and the participant counts in the Methods and Table 1. Each statistic was entered as a check whose source locator was produced by the verified quote extraction. The Results sentence for single men reads: "t (26) = 4.152, p < 0.001, indicating that single men had difficulty in disengaging attention from attractive women". The committed-men sentence reads: "t (28) = -1.519, p = 0.140, or in the love priming condition, t (27) = -1.675, p = 0.105". The three-way interaction is quoted as "F (2, 210) = 6.842, p = 0.001, partial η 2 = 0.061". The full quotes and anchored numbers are stored in the check entries of `proof.json`.

Participant counts agree across the text and the table. The Methods give 52 single and 57 committed men. Table 1 gives 27 and 25 single men (love and control) and 28 and 29 committed men (love and control). These sum to 52 and 57, and to 109 in total, which matches "One hundred and nine male undergraduates".

## Deterministic Forensic Verification

Thirteen `nhst` checks were run and all thirteen were sealed as REPRODUCED_CLEAN. Each check takes the printed test statistic and its printed degrees of freedom, recomputes the p value with the kernel, and compares it with the printed p at the printed number of decimals. Precheck reported thirteen candidate statistics. It flagged three of them as MINOR_NHST_DRIFT: t (27) = -1.675, p = 0.105; F (2, 210) = 6.842, p = 0.001; and F (2, 110) = 0.042, p = 0.958. Those flags came from precheck setting p_decimals one place too high. Rerun with the decimals actually printed, all three reproduce.

Printed values, derived values and recomputed values are kept apart below. The printed values are the t, F, df and p figures. The derived values are partial eta-squared, computed as F times df1 divided by (F times df1 plus df2). The recomputed values are two-tailed p values from the t and F distributions, with the printed rounding of each statistic applied.

| Statistic (printed) | Recomputed p (rounding interval) | Result |
|---|---|---|
| t (26) = 4.152, p < 0.001 | 0.00031 (interval 0.00031 to 0.00031) | consistent |
| t (28) = -1.519, p = 0.140 | 0.1400 | consistent |
| t (27) = -1.675, p = 0.105 | 0.1055 | consistent |
| t (27) = -0.269, p = 0.790 | 0.7900 | consistent |
| F (2, 210) = 6.842, p = 0.001 | 0.00132 | consistent |
| F (1, 105) = 15.284, p < 0.001 | 0.00016 | consistent |
| F (1, 105) = 14.563, p < 0.001 | 0.00023 | consistent |
| F (1, 105) = 0.000, p = 0.986 | 1.000 (0.982 to 1.000) | consistent |
| F (1, 105) = 0.002, p = 0.963 | 0.9644 (0.9602 to 0.9692) | consistent |
| F (2, 106) = 0.007, p = 0.993 | 0.99303 | consistent |
| F (2, 110) = 0.042, p = 0.958 | 0.95888 (0.95841 to 0.95936) | consistent, near the edge |
| t (15) = -0.36, p = 0.722 | 0.7239 (0.7202 to 0.7275) | consistent |
| t (19) = 1.40, p = 0.18 | 0.1776 (0.1762 to 0.1791) | consistent |

The partial eta-squared values printed in the text match the derived values: 0.061 against 0.0612 for the three-way effect, 0.127 against 0.1271 for the first simple effect, and 0.122 against 0.1218 for the second. Two-tailed p values were used because they reproduce every printed p. The one-tailed values for the two committed-men tests (0.070 for t (28) and 0.053 for t (27) = -1.675) do not match, so the printed p values are two-tailed.

Table 1 was checked by hand because the kernel has no check for a difference of two printed means. Each disengagement index should equal the incongruent-trial mean minus the neutral-neutral mean. The table prints integer means, so each difference is known only to within one millisecond. All sixteen printed indices fall inside that band. The table prints no overall or marginal means, so no subgroup or weighted-mean conservation check could be run. Standard deviations in the table were used to recompute the one-sample t values from the printed means and n; the printed t values for the four one-sample tests against zero fall inside the bands produced by the rounded summaries. These re-expressions of the same t values were not counted as additional checks.

The leads script returned no count, percentage or estimate leads.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from printed statistic to kernel recomputation to verdict. The only check that sits near a rounding boundary is F (2, 110) = 0.042, p = 0.958. For that p value to round to 0.958, the unrounded F must be at least about 0.0424, while the printed value 0.042 only guarantees F below 0.0425. The reproduction therefore holds only in the upper part of the F rounding interval, a window of roughly 0.0001 in F. The t (15) = -0.36 check is also consistent only in a narrow part of its band: the printed p of 0.722 requires an unrounded t between 0.3619 and 0.3632, which lies inside the printed rounding interval of -0.36 (0.355 to 0.365).

The t (19) = 1.40 check uses two decimals for both the statistic and the p value. The printed p of 0.18 requires an unrounded t between 1.3754 and 1.4073, which contains the whole printed rounding interval of 1.40 (1.395 to 1.405). Those values give p between 0.1762 and 0.1791. The t (26) = 4.152 check gives a p below 0.001 for every value in its rounding interval, so the threshold statement is not sensitive to rounding.

A sensitivity check on the single-men simple effect cannot be run from the printed summaries. The F values in the simple-effect paragraph use the error term of the full mixed model, which is not printed. A pooled-variance approximation from the four Table 1 cells gives F of about 14.5 for the love-versus-control contrast among single men on attractive women. This is close to the printed F of 15.284, but it is an approximation and was not sealed as a check.

## Falsification Checks & Alternative Explanations

The paper describes the disengagement-versus-zero tests as an "independent-samples t -test". An independent-samples test compares two groups, while these tests compare one mean with zero. The printed degrees of freedom (n minus 1) match a one-sample test. The printed p values reproduce under that reading, so the difference is a naming inconsistency and not a numerical discrepancy. It was not sealed as a finding.

The two stimulus-norming tests do not name their test. The printed degrees of freedom are 15 and 19. Welch-type degrees of freedom computed from the printed means and SDs are about 15.5 and 19.1, which suggests unequal-variance comparisons. The p values reproduce under the printed degrees of freedom either way, so the test choice does not change the outcome. These two checks were sealed on the printed t and df only.

For the three-way and simple-effect F tests, the printed degrees of freedom were checked against the design. The between-subjects error df of 105 equals 109 participants minus 4 cells. The within-subjects error df of 210 equals 2 times 105. The covariate analyses use 106 and 110. These equal 2 times (57 committed men minus 2 groups minus 2 covariates) and 2 times (57 minus 2 groups), which match the printed sample sizes.

The paper's null results for committed men rest on p values above 0.10 or on F values near zero. Non-significance is not treated here as evidence of absence. The checks confirm that the printed p values are arithmetically consistent with the printed statistics; they do not test whether the design or the analysis was appropriate for the question.

## Limitations & Scope of Verdict

The verdict covers the thirteen statistics printed in the Results and in the Methods word-norming paragraph, and the Table 1 disengagement indices and participant counts. It does not cover the full mixed-model ANOVA, because its error terms and cell-level residuals are not printed. The supplementary material, including the word list and any raw data, was not retrieved. Figures 2 to 4 were not used as a source of numbers.

The verdict is REPRODUCED_CLEAN, meaning that every substantive check that could be run from printed values reproduced. It does not state that the analysis is correct for the research question, and it does not evaluate the sample, the measurement or the interpretation of the findings.

# Audit Report: Effects of outdoor sports on college students' learning burnout: a multiple mediation model of social support and self-regulation

- Work ID: `educ-pmc12592052`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1629986`
- PMCID: `PMC12592052`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article is a 2025 cross-sectional questionnaire study in Frontiers in psychology with a single listed author. The canonical source is the PMC JATS full-text XML retrieved from the NCBI efetch endpoint for PMC ID 12592052 (SHA-256 a411770d546254713a116d72ca274a48552ef2b4eeaf4bfffe8c7c73a2220c7e). All quotations in this report and in `proof.json` were extracted with the repository quote tool from that file.

The Methods state that 1,000 questionnaires were distributed to college students in Sichuan, Chongqing and Guizhou, that 976 were returned, and that 34 were excluded, leaving 942 valid responses. The 976 and 942 figures and the reported rates of 97.60% and 96.52% reproduce from those counts. The study measures four constructs: physical exercise (labelled outdoor sports in the analysis tables), learning burnout, social support and self-regulation ability. Table 2 gives means, standard deviations, Cronbach's alpha and CFA fit for each construct. Table 3 gives Pearson correlations. Table 4 gives gender and grade subgroup statistics. Table 5 gives model fit, and Table 6 gives total, direct and indirect effects with 2,000 bootstrap resamples. Figure 2 is the structural model diagram. No value was read from the figure image; every number used here is either printed in a table or text, or derived by the auditor from printed values.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims. Each is anchored to a verified source locator in `proof.json`.

- Gender differences in outdoor sports, social support, self-regulation and learning burnout, with t values of 6.611, 6.275, 5.145 and 2.072 (Table 4). The learning-burnout result is stated in the text as "t = 2.072, p = 0.039".
- Grade differences in outdoor sports, with a one-way ANOVA F of 28.782 (Table 4; four groups and N 942 give df 3 and 938).
- Total-row means and SDs for outdoor sports (3.624, 0.802) and learning burnout (3.375, 0.828) in Table 2, which should equal the weighted combination of the gender and grade subgroups in Table 4.
- Table 6 path values: direct effect of -0.170, indirect effects of -0.121, -0.097 and -0.184, and total effect of -0.572 with ratio shares of 29.72%, 21.16%, 16.96% and 32.17%, and 70.29% for the total indirect share.

## Deterministic Forensic Verification

Five substantive checks were run through the kernel. All five reproduce within rounding.

1. Table 4 gender t for outdoor sports (printed 6.611, df 940). Derived from the printed cell means and SDs with n 472 and 470, the pooled SD is 0.784 and t is 6.617. Allowing each printed mean and SD to vary by its half-unit gives a range of 6.593 to 6.641, which contains the printed value. The p value is far below 0.001.
2. Text t for learning burnout by gender (printed t 2.072, p 0.039, df 940). The two-tailed p for the printed t is 0.03854, which rounds to the printed 0.039. The derived t from the cells is 2.080 (range 2.060 to 2.099).
3. Table 4 grade ANOVA F for outdoor sports (printed 28.782, df 3 and 938). Derived from the four grade cells, F is 28.780, with a rounding range of 28.643 to 28.918. The printed partial eta-squared values (0.084, 0.057, 0.071 and 0.029) also match the printed F values with df 3 and 938.
4. Weighted-mean and pooled-SD conservation for outdoor sports across the gender subgroups against Table 2. The derived weighted mean is 3.62436 (range 3.62386 to 3.62486) and the derived pooled sample SD is 0.80151 (range 0.80092 to 0.80211). Both printed totals fall inside these ranges.
5. Weighted-mean and pooled-SD conservation for learning burnout across the four grade subgroups against Table 2. The derived weighted mean is 3.37536 (range 3.37486 to 3.37586) and the derived pooled SD is 0.82804 (range 0.82748 to 0.82860). Both printed totals fall inside these ranges.

Additional derived values, not counted as checks: the Table 4 gender row counts (472 + 470) and the grade row counts (242 + 231 + 238 + 231) both sum to 942. The five printed RMSEA values in Tables 2 and 5 reproduce from the printed chi-square-to-df ratios and N = 942 using sqrt((chi2/df - 1)/(N - 1)): 0.062, 0.063, 0.029, 0.042 and 0.043. Table 6 is internally consistent: the direct effect plus the three indirect effects equals the total effect exactly (-0.170 - 0.121 - 0.097 - 0.184 = -0.572). Each printed ratio share falls inside the rounding range implied by the three-decimal coefficients.

Discrepancies seen but not counted:

- Table 4 lists the learning-burnout Cohen's d as 0.315. The text gives 0.135, the derived value from the same cells is 0.1355, and the printed t of 2.072 is consistent only with about 0.135. This is a single-cell discrepancy contradicted by the text and the other cells, so it is reported here and left out of the checks.
- The Table 6 bootstrap p for the sequential path social support to lower burnout is printed as 0.005. A normal approximation from the printed coefficient (-0.121) and bootstrap SE (0.042) gives z of about 2.88 and p of about 0.004. Bootstrap p values are not reproducible from printed SEs and CIs, so this is not counted.
- The total effect of -0.572 in Table 6 differs from the zero-order correlation of -0.452 for outdoor sports and learning burnout in Table 3, a gap of 0.120. The paper does not state whether the structural model uses latent constructs or observed scale scores. If latent constructs were used, measurement error would account for the gap, so this is not counted.
- Table 6 reports the outdoor-sports total indirect share as 70.29%. The derived share from the printed coefficients is 70.28%, and 70.29% lies within the rounding range.

Whole-row duplication was checked across Tables 2 through 6. No two rows are identical, so no cloned-tuple finding was considered.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows only the path values printed in Table 6. Outdoor sports reduces learning burnout directly by -0.170 and indirectly through three routes: via social support (-0.121), via self-regulation ability (-0.097), and via social support then self-regulation ability (-0.184). The indirect routes sum to -0.402, and the direct and indirect parts together sum to the printed total of -0.572. The per-path a and b coefficients that define these routes are not printed in the article, so the diagram does not show them.

The sensitivity bounds in this section come from the rounding of printed values. Each three-decimal path coefficient can move by up to 0.0005. Under that range, the derived share of the total effect for the sequential route ranges from about 32.05% to 32.28%, which includes the printed 32.17%. The derived share for the direct effect ranges from about 29.61% to 29.83%, which includes the printed 29.72%.

Under the kernel's rule that a cell is flagged only when the derived and printed values differ by more than twice the half-unit, the Table 4 learning-burnout d of 0.315 would be flagged against the derived 0.1355. The text value 0.135 and the printed t of 2.072 agree with the derived value, so the cell is treated as a single-cell discrepancy and is not counted as a finding. The grade F values recomputed from summary statistics agree within rounding and do not change any significance decision.

## Falsification Checks & Alternative Explanations

The primary alternative explanation for the Table 4 d cell is a transcription or typesetting discrepancy in a single cell. Two independent routes support this: the text reports 0.135, and the printed t and the cell means and SDs give a d near 0.135. A different pooling method for d would not produce 0.315, because the means differ by only 0.112 and the pooled SD is about 0.83.

A second alternative is that the bootstrap p values differ from normal-theory p values by design. The paper uses percentile bootstrap intervals with bias correction, which can yield p values that differ from a z-based approximation. The printed confidence intervals for each indirect effect exclude zero, which is the same significance decision the printed p values report under either approach.

A third alternative for the total-effect gap is a latent-variable structural model. The CFA results in Table 2 suggest that latent constructs may have been modelled, and measurement error in latent constructs would lower the observed correlations relative to the structural coefficients. The paper does not state which specification was used, so the gap is reported rather than counted.

The t-test and ANOVA checks used the methods statement that independent-samples t-tests and one-way ANOVAs were conducted on the four key variables. The t-test checks assume pooled-variance t tests with df 940. Welch-corrected df give the same t values to two decimals and the same p-value decisions, so the pooled-variance assumption does not change any verdict. The grade F checks assume a standard one-way ANOVA with df 3 and 938.

The conservation checks use the printed sample size of 942 valid responses, as stated in the Methods. The subgroup counts in Table 4 sum to that N for both gender and grade, so the subgroup totals reconcile to N 942 without any missing-data adjustment.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the five checks listed above and only the printed values in Tables 2 through 6 and the Results text. The raw questionnaire data, the scale item responses and any supplement were not available; the precheck found no supplement files. The bootstrap p values, the full SEM coefficient set (including per-path a and b coefficients), the CFI and TLI values, and the SRMR values were not recomputable from printed numbers alone and were not checked. Harman's single-factor test was not recomputed.

Figure 2 was not used as a source of values. The verdict does not assess the causal interpretation, the choice of mediators, the sampling strategy, or the cross-sectional design. Those are outside a deterministic recomputation and are noted only as scope limits.

The single-cell Cohen's d discrepancy and the total-effect gap are disclosed for the reader and are not counted in the verdict. Neither changes any significance decision, and neither was resolved by the printed data.

# Audit Report: A hippocampus to prefrontal cortex neural pathway inhibits food motivation through glucagon-like peptide-1 signaling.

- Work ID: `psyc-pmc5668211`
- Track: `psych-behavior`
- DOI: `10.1038/mp.2017.91`
- PMCID: `PMC5668211`
- Journal: Molecular psychiatry

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5668211 (`pmc_pmc5668211`, SHA-256 `0ceec0422ad8f07f545622cf0c83eb49d92f988d8540edd0cf9afdacb4be2553`). The article is a 2018 research report by Hsu and colleagues at the University of Southern California. It uses male Sprague-Dawley rats in seven experiments: knockdown of GLP-1 receptor mRNA in the ventral CA1 with an AAV shRNA, anterograde and retrograde tracing, chemogenetic disconnection with inhibitory DREADDs, NMDA and AMPA/kainate receptor blockade in the medial prefrontal cortex, and a differential-reinforcement-of-low-rates (DRL) impulsivity task.

The cached XML contains no table elements, so every statistic audited here is an in-text ANOVA result with printed numerator and denominator degrees of freedom (df1, df2) and a printed p value. Six figures are cited. Their images were not read, and no value was taken from a figure. Supplementary Materials were not retrieved, so the stereotaxic, histology, and qPCR protocols are not verified. The design statements in the Methods and Results (group sizes and within-subjects designs) were used as the basis for the degrees-of-freedom checks.

## Audited Claims & Verbatim Quotes

Thirteen F statements appear in the Results text. Each was extracted with the verified quote tool and is listed below with its status. Eight are sealed as kernel checks. Five are not sealed, for the reasons given in the next section.

| # | Printed statement | Subject | Status |
|---|---|---|---|
| 1 | F(1,16)=8, p<0.01 | qPCR GLP-1R mRNA knockdown | Sealed, MINOR_NHST_DRIFT |
| 2 | F(1,10)=4.5, p<0.07 | Meal size | Sealed, reproduces |
| 3 | F(1,10)=4.7, p<0.07 | Meal frequency | Sealed, reproduces |
| 4 | F(1,10)=6.3, p<0.05 | Inter-meal interval | Sealed, reproduces |
| 5 | F(2,26)=4.39, p<0.05 | FR1 main effect of group | Not sealed |
| 6 | F(3,18)=5.5, p<0.05 | CNO-pretreated control-virus food intake | Sealed, reproduces |
| 7 | F(3,18)=4.2, p<0.07 | CNO-pretreated control-virus body weight | Sealed, reproduces |
| 8 | F(3,27)>4.4, p<0.01 | hM4Di main effect | Not sealed |
| 9 | F(1,10)=12.6, p<0.01 | mPFC pNR2B signal | Sealed, reproduces |
| 10 | F(3,30)=9.8, p<0.01 | AP-5 drug main effect | Sealed, reproduces |
| 11 | F(3,18)=6.3 | CNQX drug main effect (no p printed) | Not sealed |
| 12 | F(3,30)=6.3, p<0.01 | DRL test drug main effect | Not sealed |
| 13 | F(9,108)=11.9, p<0.01 | DRL day effect | Not sealed |

The knockdown statement reads, in part, "(~50%) reduction of GLP-1R mRNA compared to either CTRL AAV or aCSF controls ( Figure 1C , F(1,16)=8, p<0.01)". The Data analysis section states that all experiments except the GLP-1R qPCR analyses met parametric assumptions and were analyzed with repeated-measures or one-way ANOVA followed by Fisher least significant difference tests. The qPCR group sizes are not stated in the text.

Group sizes stated in the text are: Experiment 1 operant analysis, knockdown n=10, control AAV n=11, aCSF n=9; meal-pattern subset, knockdown n=6 and control AAV n=6; NR2B, exendin-4 n=6 and vehicle n=6; AP-5 experiment n=11; CNQX experiment n=9; DRL experiment n=10; control-virus cohort of the chemogenetic experiment n=7; hM4Di cohort n=10.

## Deterministic Forensic Verification

The precheck scanner reported 11 candidate nhst statements. A manual pass found 13 F statements, including one with no printed p and one with a lower-bound F. Each sealed row was recomputed with the nhst kernel as an F test with two tails, using the printed df, the printed p operator, and the printed decimals of the F value (the rounding half-unit is applied to F). The recomputation uses the F distribution (SciPy) and the same rounding rule as the kernel; the kernel result for each row is given in the sealed bundle.

Sealed rows (8 checks run, 8 sealed):

- Row 1, F(1,16)=8, p<0.01. At F = 8 the recomputed p is 0.0121. Over the printed-rounding interval F in [7.5, 8.5], p ranges from 0.0101 to 0.0146. The printed p is an upper bound of 0.01, so the check fails. Verdict MINOR_NHST_DRIFT. The decision at alpha 0.05 is unchanged. Sealed as a finding with severity tier 3.
- Row 2, F(1,10)=4.5, p<0.07. Recomputed p = 0.0599 (0.0587 to 0.0611). Consistent.
- Row 3, F(1,10)=4.7, p<0.07. Recomputed p = 0.0554 (0.0543 to 0.0565). Consistent.
- Row 4, F(1,10)=6.3, p<0.05. Recomputed p = 0.0309 (0.0304 to 0.0314). Consistent.
- Row 9, F(1,10)=12.6, p<0.01. Recomputed p = 0.0053 (0.0052 to 0.0053). Consistent.
- Row 6, F(3,18)=5.5, p<0.05. Recomputed p = 0.0073 (0.0071 to 0.0076). Consistent.
- Row 7, F(3,18)=4.2, p<0.07. Recomputed p = 0.0204 (0.0195 to 0.0212). Consistent.
- Row 10, F(3,30)=9.8, p<0.01. Recomputed p = 0.00012 (0.00011 to 0.00012). Consistent.

Degrees-of-freedom checks by hand, for the rows that were sealed:

- The meal-pattern comparisons (n=6 and n=6, between groups) give 12 - 2 = 10 error df, which matches the printed df2 = 10.
- The NR2B comparison (n=6 and n=6) gives 10 error df, which matches.
- The AP-5 experiment (n=11, four treatments within subjects) gives (4 - 1) x (11 - 1) = 30, which matches.
- The control-virus cohort (n=7, four treatments within subjects) gives 3 x 6 = 18, which matches both printed F(3,18) values.

Rows not sealed:

- Row 5, F(2,26)=4.39, p<0.05 (FR1 group main effect). The p reproduces at the printed df: 0.0228 at df2 = 26 and 0.0223 at df2 = 27, both below 0.05. The stated group sizes are 10, 11 and 9, which sum to 30. A one-way between-groups test on 30 animals has 27 error df, not 26. The sum cannot be bound as one kernel value, because the binding accepts two operands and the total is not printed. This row is not sealed, and the discrepancy is listed here and in the examination inventory.
- Row 8, F(3,27)>4.4, p<0.01 (hM4Di). The F value is a lower bound, so the printed p cannot be recomputed. The printed df2 = 27 matches four treatments within 10 subjects.
- Row 11, F(3,18)=6.3 (CNQX). No p value is printed for this main effect; only post hoc comparisons carry p < 0.05. With the stated n=9 in a within-subjects design, the error df is 3 x 8 = 24, not 18. Printed df2 = 18 would correspond to 7 subjects. The kernel's df check models between-subjects designs only, so this row is not sealed.
- Row 12, F(3,30)=6.3, p<0.01 (DRL drug effect). The p reproduces at the printed df (0.0019). The stated design is within-subjects with n=10 over four tests, which gives 3 x 9 = 27 error df. The printed 30 would correspond to 11 subjects. The kernel cannot express within-subjects df, so this row is not sealed.
- Row 13, F(9,108)=11.9, p<0.01 (DRL day effect). The p reproduces at the printed df (7.4e-13). The stated design is within-subjects with n=10 over ten days, which gives 9 x 9 = 81 error df. The printed 108 would correspond to 13 subjects. The kernel cannot express within-subjects df, so this row is not sealed.

Text-level observations, not kernel checks (no tables are printed):

- Experiment 1 group sizes differ between sections. The Methods give control AAV n=11 and aCSF n=10. The Results give control AAV n=10 and aCSF n=10. The operant analysis gives control AAV n=11 and aCSF n=9. The paper says one animal was omitted for injection-site placement and one knockdown animal was removed as an outlier, but does not state which group each animal belonged to.
- The knockdown magnitude is given as about 50% in the Results and about 40% in the Discussion. Neither is a printed value that can be recomputed.

Counts: 13 F statements read, 8 kernel checks run and sealed (one MINOR_NHST_DRIFT finding and seven REPRODUCED_CLEAN checks), 5 statements not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The one sealed defect is the printed p < 0.01 for the qPCR knockdown comparison. The printed F of 8 with the printed denominator df of 16 gives p = 0.0121 (computed). Over the rounding interval of the printed F, p is no lower than 0.0101. A value of F at or above 8.53 would be needed at df 16 to give p below 0.01 (computed). Alternatively, at F = 8.5, a denominator df of 17 or more would give p below 0.01 (computed). The paper prints df 16 and states no qPCR group sizes, so the printed df is used for the sealed check. Under either adjustment the decision at alpha 0.05 is unchanged. The derived values are computed from the printed F and df. No printed value was adjusted.

For the statements that were not sealed, the counterfactual is the df the stated design would give. For FR1 it is 27 instead of 26. For the DRL day effect it is 81 instead of 108. For the DRL drug effect it is 27 instead of 30. For CNQX it is 24 instead of 18. For the four rows that print a p value, the design df gives the same decision at the printed threshold: 0.0223 for FR1 (below 0.05), 0.0022 for the DRL drug effect (below 0.01), and 9.9e-12 for the DRL day effect (below 0.01). CNQX prints no p value.

## Falsification Checks & Alternative Explanations

For the sealed finding, the required falsification fields were checked. The model is stated as a one-way or repeated-measures ANOVA, and the text names no covariate, so no adjusted model is in evidence (model_adjustment_checked). The F statistic is two-sided by construction, and tails were verified as two (tailedness_verified). The methods quote is the Data analysis sentence that excludes the qPCR analyses from the stated test assumptions. The paper does not state which test was used for the qPCR comparison beyond the printed F. A non-parametric test would not produce a printed F, so the F reading is taken as the test.

Alternative explanations considered for the qPCR row: rounding of the printed F (ruled out, the drift persists over the full rounding interval); one-sided testing (not applicable to an F test); a different denominator df (a df of 17 or more would clear the check, but the paper prints 16 and gives no qPCR sample sizes, so this alternative is not supported by the text); and a covariate (no covariate is named).

For the clean rows, the statistics are omnibus main effects and interactions as printed. No post hoc correction is stated for the F values, so none was applied. The clean rows reproduce at the printed df, and the df values match the stated designs.

For the five rows that were not sealed, the alternatives that could explain the printed df are missing animals, an unreported covariate, a mixed model with unstated structure, or group sizes different from those stated. Each is possible, and the text does not state which applies. The rows are therefore reported as unsealed with their arithmetic, not as established findings.

## Limitations & Scope of Verdict

This audit covers the in-text F statistics in the cached JATS XML. The article prints no tables. Figure values were not read, and the Supplementary Materials were not retrieved. The verdict is FINDING_CONFIRMED on the basis of one sealed defect: a printed p below 0.01 for a qPCR F(1,16)=8 that recalculates to 0.0101 to 0.0146 over the printed rounding interval, with the significance decision at alpha 0.05 unchanged. The defect is classed as tier 3 and does not bear on the paper's central pathway claims, which rest on the behavioral and tracing results.

The verdict does not evaluate the experimental design, the choice of animal model, or the biological interpretation. Four F statements (rows 5, 11, 12 and 13) have degrees of freedom that do not match the stated group sizes or designs, and those rows are listed as unsealed. Row 8 is unsealed only because its F value is printed as a lower bound. Resolving them requires the raw analysis or the authors' clarification of the sample sizes. The Experiment 1 group-count inconsistency also requires the authors' clarification.

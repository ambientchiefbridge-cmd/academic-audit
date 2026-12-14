# Audit Report: Nicotine exposure of male mice produces behavioral impairment in multiple generations of descendants.

- Work ID: `psyc-pmc6191076`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.2006497`
- PMCID: `PMC6191076`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

The target is a mouse study of paternal nicotine exposure. Male C57BL/6 mice received nicotine in drinking water for 12 weeks and were bred with drug-naive females to produce an F1 generation, and F1 mice were bred again to produce an F2 generation. The paper reports behavioral tests (locomotor activity, object-based attention, Y-maze spontaneous alternation, Barnes maze learning and reversal), striatal and frontal monoamine content, dopamine receptor mRNA, and sperm DNA methylation. The DOI and PMCID are listed above. The cached full text was analysed from the PMC JATS record, and no ClinicalTrials.gov record applies to this paper.

The cached full text contains one table (Table 1, litter metrics and developmental milestones). Table 1 gives means with a plus-minus term and does not print group sizes, so it was not used for any recomputation. The recomputations below use the F and t statistics printed in the Results, their degrees of freedom, and the group sizes printed in the figure legends. Figures were not read numerically, and the supplementary data files were not examined.

## Audited Claims & Verbatim Quotes

Three groups of claims were audited.

First, the body-weight paragraph in the Results, which reports a treatment by time interaction with the printed statistic "F [4, 40] = 18.0; p > 0.05" and a time effect with the printed statistic "F [4, 40] = 0.79; p < 0.0001". These two statements were recomputed but are not entered as checks, because the printed decisions match the two F values once they are exchanged (see the falsification section).

Second, six F tests with printed degrees of freedom and printed p values from the locomotor, Y-maze, attention, dopamine receptor, noradrenaline, and Barnes maze results. Examples are "F [1, 50] = 13.68; p < 0.001" for paternal treatment on locomotor activity and "F [1, 34] = 16.78; p < 0.001" for paternal treatment on nose-poke errors during reversal. These six were entered as REPRODUCED_CLEAN checks chk-3 to chk-8 and form the basis of the verdict.

Third, twenty-one Bonferroni post hoc t statistics with printed degrees of freedom and printed significance levels. Each was recomputed as a two-tailed p value, and all twenty-one agree with their printed significance levels. The Figure 1 legend states the analysis design as "Data were analyzed by two-way ANOVA. When main effect or interaction was significant, the ANOVA was followed by Bonferroni post hoc test," and that sentence is the methods quote used for every F check.

## Deterministic Forensic Verification

Method. Each F statistic was converted to an upper-tail p value with the F survival function, using the printed numerator and denominator degrees of freedom, and compared with the printed p value at the printed number of decimals. Each post hoc t statistic was converted to a two-tailed p value with its printed degrees of freedom. Printed values are labelled P and derived values are labelled D.

Body-weight interaction (P: F [4, 40] = 18.0; p > 0.05). The recomputed p is 1.6 x 10^-8 (D). The printed statement that the interaction is not significant does not match this value under the printed degrees of freedom when read literally.

Body-weight time effect (P: F [4, 40] = 0.79; p < 0.0001). The recomputed p is 0.539 (D). The printed statement that the time effect is significant at p < 0.0001 does not match this value when read literally.

Exchange of the two printed F values. When the two printed F values are exchanged, the printed p values are reproduced: F = 0.79 gives p = 0.539 (greater than 0.05), matching the interaction statement, and F = 18.0 gives p below 0.0001, matching the time statement (D). This pattern indicates that the two F values were exchanged in transcription, while the printed decisions and the narrative (no interaction, weight gain over time) are internally consistent with the exchanged values.

Six F tests reproduced. The recomputed p values are 0.00054 for F(1, 50) = 13.68 (printed p < 0.001), 0.411 for F(1, 41) = 0.6889 (printed p > 0.05), 0.0045 for F(1, 35) = 9.23 (printed p < 0.01), 0.00038 for F(1, 11) = 25.33 (printed p < 0.001), 0.0081 for F(1, 20) = 8.638 (printed p < 0.01), and 0.00025 for F(1, 34) = 16.78 (printed p < 0.001). All six agree with the printed decisions and levels.

Post hoc tests. The twenty-one post hoc two-tailed p values agree with their printed levels. For example, the male locomotor t of 2.730 with 50 degrees of freedom gives p = 0.0087 (D, printed p < 0.05), and the male dopamine t of 3.542 with 20 degrees of freedom gives p = 0.0021 (D, printed p < 0.01). The female D5 t of 3.205 with 11 degrees of freedom gives p = 0.0084 (D, printed p < 0.05).

Design sample sizes against error degrees of freedom. The figure legends print group sizes that sum to totals from which the error degrees of freedom of a two-way design follow as N minus 4. For the locomotor test, the legend sizes 18, 12, 13, and 11 sum to 54 (D), giving 50, which matches the printed F(1, 50). For the Y-maze, the sizes 12, 13, 10, and 10 sum to 45 (D), giving 41, which matches F(1, 41). For the Barnes maze, the sizes 8, 11, 8, and 11 sum to 38 (D), giving 34, which matches F(1, 34). For the dopamine tissue content, the sizes 6, 6, 6, and 6 sum to 24 (D), giving 20, which matches F(1, 20). The object-based attention legend sizes 8, 7, 9, and 7 sum to 31 (D), which gives 27, not the printed 35. That mismatch is discussed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: printed F statistics and degrees of freedom enter the kernel, the recomputed p is compared with the printed decision, and any reported decision that is contradicted is listed in the report. No value in this bundle was read from a figure image.

Sensitivity of the body-weight discrepancy to degrees-of-freedom correction. A repeated-measures correction, such as Greenhouse-Geisser, reduces both degrees of freedom by a factor epsilon between 0.25 and 1.0, which increases the p value. For the interaction, the recomputed p ranges from 1.6 x 10^-8 at epsilon 1.0 to 0.0017 at epsilon 0.25 (D). Every value in that range is below 0.05, so the printed statement of no significant interaction is not produced by any admissible correction. For the time effect, the recomputed p ranges from 0.395 at epsilon 0.25 to 0.539 at epsilon 1.0 (D). Every value in that range is far above 0.0001, so the printed statement of significance at p < 0.0001 is not produced by any admissible correction.

Sensitivity of the locomotor sex effect. The text prints F(1, 450) = 12.63 with p < 0.001. The other statistics of the same two-way analysis use 50 error degrees of freedom. With 50, the recomputed p is 0.00084, and with 450 it is 0.00042 (D). The printed decision is the same under both values.

Sensitivity of the attention test. If the error degrees of freedom were 27, which is what the printed legend sizes imply, the recomputed p for the treatment effect F(1, 27) = 9.23 is 0.0052 (D), compared with 0.0045 at the printed df of 35 (D). The printed decision of p < 0.01 is unchanged.

## Falsification Checks & Alternative Explanations

Alternative explanations were considered for each discrepancy that was not counted.

1. Body-weight statements. The most direct explanation for the two statements is a transposition of the two printed F values, since the printed p values agree with the exchanged statistics, and the text describes body weight rising over time in both groups with no treatment difference. Under that reading the reported decisions are correct and only the labels of two numbers are swapped, which is a transcription-level error with no effect on any conclusion. Because this benign explanation cannot be excluded, the two statements are recorded as a discrepancy and are not counted as a finding. The repeated-measures correction was checked and does not change the literal decisions.

2. Locomotor sex statistic printed with degrees of freedom 450. The value 450 is impossible for 54 mice, since the error degrees of freedom cannot exceed 50. The same analysis prints 50 for the treatment and interaction statistics and for the post hoc tests, so this is a single printed value that the other cells contradict. It is recorded as a typographical error and not counted. The decision is unchanged.

3. Attention test degrees of freedom. The printed error degrees of freedom of 35 for all four attention statistics imply 39 mice, while the legend sizes sum to 31. The mismatch would be resolved if eight analysed mice were not shown in the legend. The paper does not describe such a difference, and no exclusion language was found in the full text. Because the mismatch would disappear under an exclusion the paper does not disclose, it is recorded and not counted, and it is flagged for the orchestrator as an open question.

4. Identical statistics for DOPAC and 3-MT. The striatal DOPAC and 3-MT analyses print the same F value of 7.949, the same male post hoc t of 2.722, and the same female post hoc t of 1.265. Two different analytes can share statistics only if the data or the analysis are shared, and the supplementary data needed to test this were not examined. It is recorded and not counted.

5. The paper's use of "p < 0.05" for a t of 3.06 with 20 degrees of freedom, where the recomputed p is 0.0062. This statement is true, since 0.0062 is below 0.05, and it is looser than the recomputed value. It is not a decision discrepancy and was not counted.

No other discrepancy was found in the printed F, t, or group-size statistics.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on six F tests whose recomputed p values agree with the printed p values and decisions at the printed degrees of freedom, and on the twenty-one post hoc t statistics that were recomputed but not sealed. No raw data were available, so none of the values was confirmed against the source records. The exchanged body-weight F values, the locomotor degrees of freedom printed as 450, the attention degrees of freedom of 35 against legend sizes summing to 31, and the identical DOPAC and 3-MT statistics are recorded above as discrepancies that were not counted; a reader with access to the S1 Data file could resolve the last two. The verdict does not depend on the figure images, the supplementary data files, the qPCR and methylation values, or the Table 1 means.

The following were not checked or were checked only for design consistency: the Table 1 litter means (no group sizes are printed), the qPCR results with ranges of group sizes, the sperm methylation tests (described only in the figure legends), the cotinine and sperm count values (no test statistics), the supplementary tables, and the figures. The verdict makes no claim about the study design, the choice of behavioural tests, or the biological interpretation of the findings.

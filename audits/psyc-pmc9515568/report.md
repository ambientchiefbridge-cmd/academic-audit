# Audit Report: Personal space increases during the COVID-19 pandemic in response to real and virtual humans.

- Work ID: `psyc-pmc9515568`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2022.952998`
- PMCID: `PMC9515568`
- Journal: Frontiers in psychology (2022)

## Target Work & Canonical Source Anchors

The target is a psychology study of personal space size, measured with a stop-distance procedure using real confederates and immersive virtual avatars. The canonical source is the PMC JATS XML record `pmc_pmc9515568`, cached in the repository as `PMC9515568_fullText.xml`. The paper reports two cohorts. Cohort 1 has 249 college students assessed in three groups, namely 178 from 2017 to 2019, 38 in early 2020 and 33 after March 2020. Cohort 2 has 19 adults assessed before the pandemic, of whom 12 returned during the pandemic. The paper contains one table of personal space means and four percent-change values, together with several inferential statistics reported as t, r and F values with degrees of freedom and p values.

This audit recomputes the inferential statistics that the paper prints, using the degrees of freedom implied by the printed sample sizes, and it recomputes the sex composition percentages from the printed group sizes. It does not recompute the power-law fits, the Kolmogorov-Smirnov statistics from the bootstrap procedure, the correlations with self-report questionnaires, or any statistic that requires individual-level data, which were not available in the cached bundle. No value in this report was read off a figure image. The three figures in the paper were not used.

Every number below is one of three kinds. Printed values are copied from the paper. Derived values are computed by the audit from printed counts or printed statistics. Computed values are p values, rounding bounds and feasibility results produced by the deterministic verifiers in `tools/forensics/stat_consistency.py` and by the scipy t and F distributions.

## Audited Claims & Verbatim Quotes

The Cohort 1 claim is that the group assessed during the pandemic had larger personal space than the early-2020 group, with the printed statistic "t (69) = -3.076, p = 0.003," where 69 equals 38 plus 33 minus 2. The same paragraph reports a second comparison, "t (209) = -3.238, p < 0.001," against the 178 pre-pandemic participants. The Cohort 2 claims are the four paired comparisons of personal space size before and during the pandemic, printed as "t (11) = 5.732, d = 1.655, p < 0.001" for real passive trials and "t (11) = 3.863, d = 1.115, p = 0.003" for real active trials. The Cohort 2 correlation between real and virtual personal space at baseline is printed as "r (17) = 0.625, p = 0.004" for passive trials. The sex composition is printed as "65.1% female" for all 249 participants, "65.2% female" for the 178, "68.4% female" for the 38 and "60.6% female" for the 33 in Cohort 1, and "47% female" for the 19 and "42% female" for the 12 in Cohort 2.

The falsification anchor used in the verified checks is the Methods sentence for the Cohort 1 analysis, "A one-way ANOVA was used to test for differences among the three groups in the size of personal space," together with the Cohort 2 sentence "Repeated-measure ANOVAs (modality x time) and paired samples t-tests were used," and the Spearman sentence, "Because some of the Cohort 2 personal space measurements and the self-report questionnaire data were not normally distributed, Spearman's correlations were used." The Methods therefore name the test families, and the checks below test the printed values against those families.

## Deterministic Forensic Verification

Six checks were run and all six returned REPRODUCED_CLEAN.

Check one is the Cohort 1 pandemic-versus-early-2020 comparison, t = -3.076 at df = 69. The two-tailed p is 0.00301, which prints as 0.003. Check two is the paired real-passive comparison, t = 5.732 at df = 11. The two-tailed p is 0.00013, which satisfies the printed inequality p < 0.001. Check three is the paired real-active comparison, t = 3.863 at df = 11, with a two-tailed p of 0.00264, which prints as 0.003. Check four is the baseline correlation r = 0.625 at n = 19, df = 17, with a two-tailed p of 0.00422, which prints as 0.004.

Check five is a contingency test of the Cohort 1 sex composition. The three group shares, 65.2% of 178, 68.4% of 38 and 60.6% of 33, are each reproduced by a single integer count (116, 26 and 20). Those counts sum to 162, and 162 of 249 is 65.06%, which prints as 65.1%. The male counts used in the table (62, 12 and 13) are derived by subtraction from the group sizes and are not printed. Check six is a GRIM-type test of the Cohort 2 baseline share, 47% of 19, which is reproduced by 9 of 19 (47.37%). The follow-up share of 42% of 12 is also reproduced by 5 of 12 (41.67%, which prints as 42%); it was computed but not counted as a separate check.

Several printed values were computed as well and are reported here for transparency, but they were not used as checks. The four percent-change values in Table 1 are reproduced from the printed means: passive real (124.5 - 78.8) / 78.8 = 58.0%, active real (99.0 - 62.0) / 62.0 = 59.7%, passive virtual (125.1 - 93.1) / 93.1 = 34.4%, and active virtual (96.9 - 72.6) / 72.6 = 33.5%. The paired effect sizes d are equal to t divided by the square root of 12 to three decimals: 5.732 / 3.4641 = 1.655, 3.863 / 3.4641 = 1.115, 2.918 / 3.4641 = 0.842 and 3.082 / 3.4641 = 0.890.

Several items were observed but not counted toward the verdict. First, the Cohort 1 one-way ANOVA is printed as F (246,248) = 5.698, p = 0.004. A one-way ANOVA over three groups with 249 participants has numerator degrees of freedom 2 and denominator degrees of freedom 246. With F (2,246) = 5.698 the p value is 0.00381, which prints as 0.004. With the printed degrees of freedom the p value is about 1e-38. The label appears to be a transcription error, and the F test was not counted.

Second, the second Cohort 1 comparison is printed as t (209) = -3.238, p < 0.001. The two-tailed p for t = 3.238 at df = 209 is 0.0014. The printed inequality is therefore not reproduced under a strict reading, although the verifier's three-decimal rounding treats it as consistent. This was not counted.

Third, the correlation between social distancing and personal space is printed as r (41) = 0.358, p = 0.019. At r = 0.358 the p value is 0.0184, which prints as 0.018. The printed p of 0.019 is reproduced only when r lies between 0.3575 and about 0.35777, and that range is consistent with rounding r to three decimals. This is treated as consistent within rounding and was not counted.

Fourth, the perceived-risk correlation is printed as r = -0.030, p = 0.927 without a stated sample size. Under the t approximation the printed p is reproduced only with df = 10 (n = 12). At r = -0.030 the p value is 0.926 for df = 10, 0.903 for df = 17 (n = 19), and 0.849 for df = 41 (n = 43). The sample size is therefore implied to be 12 but is not stated. This was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verified checks are consistent with the printed degrees of freedom and printed statistics, and each recomputed p value falls in the printed rounding interval. The sensitivity of the p values to rounding is small. For check one, rounding t to plus or minus 0.0005 moves p between 0.00300 and 0.00301. For check three, the range is 0.002637 to 0.002642. For check four, rounding r to plus or minus 0.0005 moves p between 0.00418 and 0.00426, and all of those print as 0.004. The threshold for check two is that any t at or above 4.437 at df = 11 would satisfy p < 0.001, so the printed inequality is robust to rounding.

The sex-composition checks are more discriminating than the p values. For Cohort 1, the printed 65.2% of 178 is reproduced only by 116. The neighbouring counts give 64.6% (115) and 65.7% (117). The printed 68.4% of 38 is reproduced only by 26, with 65.8% (25) and 71.1% (27) as neighbours, and the printed 60.6% of 33 only by 20, with 57.6% (19) and 63.6% (21) as neighbours. The three counts sum to 162, and 162 of 249 is 65.06%, which prints as 65.1%. A change of one participant in any group would move the group's printed percentage to a different value, so the integer structure is tight.

The degrees-of-freedom check on the two Cohort 2 paired tests is also tight. Under the paired design the df equals n minus one, and 12 minus one is 11, which matches the printed df for both the real-passive and real-active comparisons. The three-group ANOVA degrees of freedom are not tight in the same way, because the printed numerator df does not match the group count, as described above.

## Falsification Checks & Alternative Explanations

The main alternative to the verified checks is that the printed p values were computed with a different test family than the one named in the Methods. For the paired comparisons, an independent-samples test would use df = 22 rather than 11 and is not the test named in the Methods, so the paired interpretation was tested by the d_z identity, and the printed d values match t divided by the square root of 12 to three decimals. For the correlations, the Methods state that Spearman correlations were used. The verifier assumes a t approximation for the p value of r. A Spearman p value computed by permutation or exact methods could differ from the t approximation, and it was not recomputed. The reported r(17) and r(10) values are therefore consistent with the t approximation but were not checked against an exact Spearman test.

A second alternative is that the Cohort 1 group comparisons used Welch rather than Student tests. The printed df of 69 and 209 equal n1 plus n2 minus 2 for the two comparisons, which is the Student form. The Welch form would give non-integer df, and none is printed. The printed df therefore support the Student form.

A third alternative for the discrepancies is transcription error. The ANOVA degrees of freedom are the clearest candidate, since F (246,248) has numerator df that do not match three groups. The p < 0.001 inequality at df = 209 is a second candidate, and the perceived-risk correlation with no sample size is a third. None of these changes the qualitative direction of the reported comparisons, since each recomputed p value remains below 0.05 where the paper reports significance, and the perceived-risk correlation is reported as non-significant, with a printed p that is reproduced only under n = 12.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on six checks. It states that the printed t, r and percentage values are arithmetically consistent with the printed sample sizes and the stated test families. It does not state that the analyses were appropriate, that the power-law fits or the Kolmogorov-Smirnov statistics are correct, or that the causal interpretation of the pandemic effect is warranted. The study design uses a small Cohort 2 (n = 12 paired), and the verified paired checks rest on that sample alone.

The Spearman-based correlation checks rely on a t approximation for the p value. An exact Spearman calculation was not run, so those two checks are scoped to the t approximation. The degrees of freedom on the ANOVA and the sample size for the perceived-risk correlation are not printed in the form the audit would need, and those items are reported above and not counted. No individual-level data were available in the cached bundle, so the Cohort 1 sex composition check depends on printed counts only.

The discrepancies listed above are noted for human review. The ANOVA degrees-of-freedom label and the p less than 0.001 inequality are the two that a reader may want to correct in an erratum. This report does not infer why the printed values differ from the recomputed values and does not characterise the authors' intent. The report is a deterministic recomputation of printed numbers and makes no claim about the reliability of the measurement procedure.

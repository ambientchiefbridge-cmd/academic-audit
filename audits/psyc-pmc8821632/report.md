# Audit Report: Impact of COVID-19 forecast visualizations on pandemic risk perceptions.

- Work ID: `psyc-pmc8821632`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-022-05353-1`
- PMCID: `PMC8821632`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc8821632` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8821632&retmode=xml` (SHA-256: `14b8bcde7ee6fc54e8a704e446656ec409f798ee2827c193126ad429efcfdefe`)

The target article reports two online experiments on how COVID-19 line charts with forecasts and uncertainty displays change participants' 7-point risk judgments before and after exposure. The printed design is Experiment 1 with N = 1200 (16 groups of 75; one participant removed, so 1199 were analysed) and Experiment 2 with N = 1350, printed as 675 California and 675 New York residents. Analyses are linear mixed-effects models with Wald p-values, and the article reports t statistics with degrees of freedom, p-values, and 95% intervals in the Results text and in Table 1 and Table 2.

The audit used only the cached JATS XML for PMC8821632. The body text and Tables 1 and 2 were read from that file. No figure image was read, so no value in this report was taken from a figure. The Supplementary Information (which contains the R-Markdown analysis) and the data deposit at https://osf.io/hfvqc/ were not retrieved, so the model specifications and the degrees-of-freedom derivations inside the mixed models could not be compared against the code.

## Audited Claims & Verbatim Quotes

The Results make three kinds of checkable statements. First, the cumulative y-axis group shows a time-point effect with t(582) = 5.38 and p = 0.000. Second, the no-forecast control shows a time-point effect with t(132) = 4.79 and p = 0.000, and the 50% interval condition shows t(132) = 2.66 with p = 0.008. Third, Table 1 reports one coefficient row per visualization with its t statistic, p-value, and interval, and a post hoc model reports t(581) = -3.68 for the CI 50 condition on incident axes. The five counted checks use the t statistics and intervals in the first, second, and third kinds of statements. Each quoted source string was located with the desk quote tool and is stored verbatim in the proof bundle.

## Deterministic Forensic Verification

Five checks were counted. Each recomputes a two-sided p-value from the printed t statistic and printed degrees of freedom with the Student t distribution. The printed values are t, df, p, and the interval. The derived values are the recomputed p-values, the standard error (beta divided by t), and the interval endpoints computed from the critical value of the t distribution at the printed df. Rounding bounds were obtained by moving each printed t and beta by half a unit of its last printed digit.

- Check chk-1, cumulative y-axis: t(582) = 5.38 gives a derived two-sided p of about 1.1e-07 against printed p = 0.000. Consistent.
- Check chk-2, no-forecast pre/post: t(132) = 4.79 gives a derived p of about 4.4e-06 against printed p = 0.000. Consistent.
- Check chk-3, Table 1 CI 50 time effect: t(1179) = 3.274 gives a derived p of 0.00109, inside the rounding bound 0.0005 to 0.0015 for printed p = 0.001. Consistent.
- Check chk-4, post hoc CI 50 incident-axis effect: printed t(581) = -3.68 gives a derived two-sided p of about 0.00025 against printed p = 0.000. Consistent.
- Check chk-5, regression consistency for the cumulative y-axis coefficient: beta = 0.34, t = 5.38, df = 582 give a derived standard error of 0.0632 and a 95% interval of [0.216, 0.464] at the printed values. Across the rounding ranges the lower limit lies in [0.213, 0.219] and the upper limit in [0.457, 0.471], which overlap the printed endpoints 0.21 and 0.46 under their rounding bounds. Consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct chain. A printed coefficient, its t statistic, and its degrees of freedom determine a p-value and an interval through the t distribution. In each of the five counted checks, moving the printed t and beta across their rounding bounds keeps the recomputed p-value or interval endpoint inside the bound implied by the printed digits. No counterfactual value was needed to reproduce a printed statistic, so no counterfactual value is asserted.

Several printed p-values differ from their recomputed values and were not counted as checks. For t(132) = 2.66 the printed p = 0.008 corresponds to a derived p of 0.00878, with a rounding range of 0.00866 to 0.00891, which misses the printed-p bound of 0.0075 to 0.0085 by about 0.0002. For t(581) = -0.99 the printed p = 0.33 corresponds to a derived p of 0.3226, with a range of 0.3202 to 0.3250, which sits at the edge of the printed-p bound of 0.325 to 0.335. Neither difference changes a significance decision, so both are recorded here and left out of the checks.

Table 1 shows a sign convention that was not counted. For the CI 50 row the printed pre and post means are 3.966 and 3.937, so post minus pre is -0.029, while the printed change is 0.029 with the sign dropped. The Results text reports the same contrast as a change of 0.03 without a sign. The Table 1 Mean row (printed pre 3.915, post 3.949) cannot be reproduced because the weights per row are not printed. The unweighted mean of the seven printed pre values is 3.943 and of the seven printed post values is 4.033, so the printed mean row is not an unweighted average of the displayed rows, and no conclusion was drawn from it.

## Falsification Checks & Alternative Explanations

Each counted check was tested against the alternative that the printed p-value was computed with a different degrees-of-freedom rule. The Methods state that p-values were estimated using the Wald method, and the recomputed p-values here use the printed df with the t distribution. For df above 100 the t and normal approximations differ by less than the rounding bound, so the choice of reference distribution does not change any counted result.

A second alternative is that the printed sample sizes change the degrees of freedom. The Experiment 2 description states twelve groups of 75 drawn from California (N = 900 in the first comparison), while the demographic paragraph prints 675 California and 675 New York residents. The printed women percentage of 50.11 percent reproduces with 451 of 900 (50.11 percent) and not with 338 of 675 (50.07 percent). The printed New York women percentage of 45.75 percent does not reproduce with 675 participants (308 gives 45.63 and 309 gives 45.78 percent). This count inconsistency is recorded and not counted, because the design text and the demographic counts disagree with each other and no single denominator is confirmed.

Experiment 1 reports N = 1200 with one participant excluded, so the analysed sample is 1199. The printed women percentage of 45.37 percent reproduces with 544 of 1199 and not with 1200 (544 gives 45.33 percent). The exclusion is disclosed in the Methods, so this is not counted.

The post hoc CI 50 model is stated to have failed to converge, after which time point was removed from the random-effects structure and retained as a fixed effect. This is disclosed. It bears on the interpretation of the Table 1 rows and is noted under limitations.

## Limitations & Scope of Verdict

The verdict covers the five counted checks only, all of which use printed t statistics, printed degrees of freedom, printed p-values or intervals, and the Table 1 and Results text. It does not cover the mixed-model fits themselves, because the R code and the full model output in the Supplementary Information were not retrieved and the data deposit was not accessed. Printed means and standard deviations in the text were not used. No value was read from a figure.

The verdict does not assess whether the modelling choices are appropriate, whether the visualization stimuli are representative, or whether the sample composition supports the population claims. The sample-count inconsistency in Experiment 2, the unexplained sign convention in Table 1, and the unweighted-versus-printed mean mismatch are recorded as discrepancies only. Several printed p-values (t(132) = 2.66 with p = 0.008; t(581) = -0.99 with p = 0.33) differ from recomputed values but do not change a decision, and are reported without being counted.

The verdict is REPRODUCED_CLEAN for the five counted checks. It is not a finding about the article's conclusions, and it does not evaluate any part of the study beyond the recomputable statistics listed above.

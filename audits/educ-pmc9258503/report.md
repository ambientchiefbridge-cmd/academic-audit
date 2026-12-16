# Differential Predictive Effect of Self-Regulation Behavior and the Combination of Self- vs. External Regulation Behavior on Executive Dysfunctions and Emotion Regulation Difficulties, in University Students

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC9258503/) published in Frontiers in psychology (2022, [DOI 10.3389/fpsyg.2022.876292](https://doi.org/10.3389/fpsyg.2022.876292)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The paper emphasizes a five-level combination of personal and external regulation. I checked the stated model probability bounds and independently reconstructed each combined row of Tables 12 and 13. The headers identify group sizes of 19, 70, 107, 80 and 9, which add to 285. Together they identify a testable partition without borrowing counts from another model.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Executive factors across five groups. The article gives “F (32,1104) = 3.765; p < 0.001,”. The following 12 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- General regulation model. F(6, 280) = 13.144, reported p <0.001, calculated p 4.1512e-13. Compatible.
- Executive functions model 1. F(4, 282) = 17.976, reported p <0.001, calculated p 3.6666e-13. Compatible.
- Emotion difficulty model 1. F(4, 293) = 16.595, reported p <0.001, calculated p 2.8546e-12. Compatible.
- Executive functions model 2. F(6, 274) = 17.273, reported p <0.001, calculated p 6.1354e-17. Compatible.
- Emotion difficulty model 2. F(6, 280) = 6.122, reported p <0.001, calculated p 4.8006e-06. Compatible.
- Regulation across EF levels. F(2, 284) = 24.065, reported p <0.001, calculated p 2.2154e-10. Compatible.
- Matrix equality before Table 9. F(42, 159347) = 1.526, reported p <0.716, calculated p 0.015655. Compatible.
- Regulation types across EF levels. F(2, 284) = 7.124, reported p <0.001, calculated p 0.00095762. Compatible.
- Emotion difficulties by EF level. F(2, 278) = 35.202, reported p <0.001, calculated p 2.3587e-14. Compatible.
- Regulation group separation. F(8, 566) = 49.846, reported p <0.001, calculated p 7.8917e-61. Compatible.
- Matrix equality before Table 11. F(12, 6272.902) = 7.44, reported p <0.10, calculated p 8.7268e-14. Compatible.
- Executive factors across five groups. F(32, 1104) = 3.765, reported p <0.001, calculated p 1.9553e-11. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

I weighted each group mean by its stated size and divided by 285. For the pooled spread I combined the within-group sum of squared deviations with the between-group term about the weighted mean. I used sample standard deviations, allowing rounding at the coarsest precision in each row and an additional tolerance for the spread. Four rows pass at these tolerances. In Table 12 the inhibition row is sensitive to this choice. Pooling its five groups gives a standard deviation of 0.70346. Even with rounding, the lower bound is about 0.7028, just above the largest value that would round to 0.702. This gap falls within the additional tolerance of about 0.014. Counting only rounding would flag a fourteenth row. Neither choice alters the direction of the main comparisons.

I checked every row under the sample sizes as printed. The ranges below are the rounding ranges for standard deviation before the additional two percent tolerance. This is an internal table check, conditional on unadjusted summaries and no unreported row-specific missingness.

- Table 12 EF total. The five cells imply a mean of 2.19941 against 2.206 printed. The reconstructed SD range is 0.5887 to 0.59, versus 0.584. Outside tolerance for the mean.
- Table 12 D1. COGNITIVE. The five cells imply a mean of 2.19741 against 2.197 printed. The reconstructed SD range is 0.6134 to 0.6146, versus 0.655. Outside tolerance for the pooled spread.
- Table 12 D2. EMOTION. The five cells imply a mean of 2.20026 against 2.214 printed. The reconstructed SD range is 0.6155 to 0.6167, versus 0.594. Outside tolerance for the mean, the pooled spread.
- Table 12 F1. INHIBITING. The five cells imply a mean of 1.87611 against 1.876 printed. The reconstructed SD range is 0.7028 to 0.7041, versus 0.702. Compatible at the stated tolerances.
- Table 12 F2. FLEXIBILITY. The five cells imply a mean of 2.49115 against 2.491 printed. The reconstructed SD range is 0.702 to 0.7031, versus 0.703. Compatible at the stated tolerances.
- Table 12 F3. MONITORING. The five cells imply a mean of 2.24939 against 2.274 printed. The reconstructed SD range is 0.7759 to 0.7771, versus 0.786. Outside tolerance for the mean.
- Table 12 F4. INITIATING. The five cells imply a mean of 2.15160 against 2.151 printed. The reconstructed SD range is 0.7243 to 0.7256, versus 0.725. Compatible at the stated tolerances.
- Table 12 F5. MEMORY. The five cells imply a mean of 2.19725 against 2.203 printed. The reconstructed SD range is 0.7503 to 0.7516, versus 0.746. Outside tolerance for the mean.
- Table 12 F6. PLANNING. The five cells imply a mean of 2.24315 against 2.270 printed. The reconstructed SD range is 0.7584 to 0.7625, versus 0.766. Outside tolerance for the mean.
- Table 12 F7. ORGANIZATION. The five cells imply a mean of 2.19253 against 2.193 printed. The reconstructed SD range is 0.9773 to 0.9786, versus 0.899. Outside tolerance for the pooled spread.
- Table 12 F8. MONITORING. The five cells imply a mean of 2.17001 against 2.170 printed. The reconstructed SD range is 0.6485 to 0.6498, versus 0.649. Compatible at the stated tolerances.
- Table 13 ERD. The five cells imply a mean of 2.52321 against 2.526 printed. The reconstructed SD range is 0.72 to 0.7212, versus 0.770. Outside tolerance for the mean, the pooled spread.
- Table 13 F1. CLARITY. The five cells imply a mean of 2.41778 against 2.421 printed. The reconstructed SD range is 0.8256 to 0.8335, versus 1.02. Outside tolerance for the mean, the pooled spread.
- Table 13 F2. STRATEGIES. The five cells imply a mean of 2.47950 against 2.483 printed. The reconstructed SD range is 0.8212 to 0.8308, versus 0.826. Outside tolerance for the mean.
- Table 13 F3. ACCEPTANCE. The five cells imply a mean of 2.49209 against 2.494 printed. The reconstructed SD range is 0.9692 to 0.9791, versus 0.976. Outside tolerance for the mean.
- Table 13 F4. IMPULSE. The five cells imply a mean of 2.26029 against 2.264 printed. The reconstructed SD range is 0.9046 to 0.9143, versus 0.910. Outside tolerance for the mean.
- Table 13 F5. GOALS. The five cells imply a mean of 2.96661 against 2.967 printed. The reconstructed SD range is 0.9255 to 0.9354, versus 0.969. Outside tolerance for the pooled spread.
- Residual degrees of freedom for the total ERD comparison. The same F of 8.719 has 280 residual degrees of freedom in the table and 286 in the text. Five levels and 285 observations imply 280. Different analysis samples would require different labels.

## Counterfactual Mechanism & Sensitivity Analysis

Using those summaries as independent groups gives approximate F values of 26.76 for executive difficulties and 8.14 for emotion regulation difficulties. These differ from 25.006 and 8.719 in print, yet both remain comfortably significant with four and 280 degrees of freedom. This sensitivity calculation assumes ordinary unadjusted group means. Only nine people appear at the last level.

The published five-level summaries do not all reconcile. Both total scores still fall across the five groups and the approximate omnibus tests remain significant. Exact magnitudes need the original data.

## Falsification Checks & Alternative Explanations

The paper describes several kinds of models and screens for missing values. I retained the degrees of freedom for each reported analysis. I used the common group counts only for the two tables that explicitly assign them to the five levels. Neither table indicates different weights by row. Adjusted means, different valid samples or an erroneous heading could explain a failure of direct pooling. The first Box test bound of 0.716 is compatible but too loose to support the accompanying nonsignificance statement at 0.05. The nominal probability is below 0.05. A stricter convention for this assumption check could change that reading. I did not infer an equality from the inequality.

## Limitations & Scope of Verdict

Tables 12 and 13 supply the exhaustive row comparisons below. The untested material includes individual post hoc comparisons and the bootstrap paths in Table 7. The work does not reconstruct individual allocations, the structural model or supplemental questionnaires. Several bootstrap bounds in Table 7 have unusual ordering or apparent missing decimal points. These are separate transcription questions and should be checked against the formatted output before interpreting the indirect effects.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

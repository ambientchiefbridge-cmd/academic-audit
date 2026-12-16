# Task-based interpretation flexibility predicts real-world emotion regulation variability.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13061998/) published in Scientific Reports (2026, [DOI 10.1038/s41598-026-47441-6](https://doi.org/10.1038/s41598-026-47441-6)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The analysis links performance on a scenario task to a 14-day diary. The final sample included 90 participants who met a diary completion threshold of at least half the surveys. Two distinct comparisons are relevant. The first concerns differences between people in typical strategy use. The second concerns changes within a person across days.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Increment from both flexibility indices. The article gives “(ΔR² = 0.25, F (2, 86) = 15.52, p < .001),”. The following 12 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Difficulty score in initial model. t(88) = -2.61, reported p =.011, calculated p 0.010641. Compatible.
- Increment from both flexibility indices. F(2, 86) = 15.52, reported p <.001, calculated p 1.7582e-06. Compatible.
- Positive information flexibility. t(86) = 2.95, reported p =.004, calculated p 0.0040929. Compatible.
- Negative information flexibility. t(86) = 2.97, reported p =.004, calculated p 0.003859. Compatible.
- Adjusted difficulty score. t(86) = -1.48, reported p =.143, calculated p 0.14253. Compatible.
- Positive flexibility and negative affect. t(87) = -2.93, reported p =.004, calculated p 0.0043282. Compatible.
- Negative flexibility and negative affect. t(87) = -2.66, reported p =.009, calculated p 0.0093023. Compatible.
- Negative flexibility and positive affect. t(87) = -2.34, reported p =.022, calculated p 0.021573. Compatible.
- Daily variability and negative affect. t(1035) = -3.32, reported p <.001, calculated p 0.00093159. Compatible.
- Daily variability and positive affect. t(1035) = 0.83, reported p =.409, calculated p 0.40673. Compatible.
- Average variability and positive affect. t(88) = -2.75, reported p =.007, calculated p 0.0072328. Compatible.
- Average variability and negative affect. t(88) = -4.16, reported p <.001, calculated p 7.3815e-05. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The initial model estimates one slope and an intercept, giving 88 residual degrees of freedom with 90 people. Adding the two flexibility measures leaves 86. The reported joint F uses exactly that denominator, and the reported t tests for both added slopes remain below 0.01. After the addition the difficulty score ceases to clear 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

Removing both flexibility terms returns the comparison to the initial model. Retaining just one would require a different joint test. Daily positive affect provides another useful contrast. The t statistic of 0.83 gives a probability well above 0.05 despite the much larger diary-level denominator. That result can coexist with an association between people who differ in average variability.

The reported evidence for additional variation associated with flexibility checks out. The day-level result for positive affect remains inconclusive. These associations cannot demonstrate an intervention effect.

## Falsification Checks & Alternative Explanations

The paper specifies hierarchical regression for variability across strategies and a maximum likelihood multilevel analysis for repeated diary entries. I kept the reported degrees of freedom specific to each model. Substituting the number of days for the number of people in the baseline analysis would give an incorrect reference distribution.

## Limitations & Scope of Verdict

Table 1 gives descriptive statistics and correlations. Recovering repeated-occasion dependencies requires the underlying diary structure, so I used the fitted tests in the results section directly. I did not reconstruct individual diaries, impute skipped entries or test how a different completion threshold affects the sample. The article links to an OSF preregistration and data deposit. The current check concerns reported tests only. It leaves agreement with that plan and any transfer to a training program open.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

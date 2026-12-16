# Social Support, Isolation, Loneliness, and Health Among Older Adults in the PRISM Randomized Controlled Trial.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC8525598/) published in Frontiers in psychology (2021, [DOI 10.3389/fpsyg.2021.728658](https://doi.org/10.3389/fpsyg.2021.728658)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The paper distinguishes loneliness from social isolation in older adults and compares network associations across two age groups. I checked the model-fit statistics, the tests of equality for paths to cognition, and the regression blocks for the two social outcomes. A small fit-test probability signals departure from the restricted model. Its meaning differs from a small probability for a regression slope.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Isolation limitations. The article gives “t (245) = -2.76, p < 0.001,”. The following 23 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Depression model fit. chi2(8) = 11.00, reported p =0.20, calculated p 0.2017. Compatible.
- Depression subgroup fit. chi2(44) = 68.97, reported p <0.01, calculated p 0.0094616. Compatible.
- Health model fit. chi2(8) = 11.46, reported p =0.18, calculated p 0.17697. Compatible.
- Health subgroup fit. chi2(44) = 63.86, reported p =0.02, calculated p 0.026708. Outside rounding (0.026682 to 0.026734).
- Cognition model fit. chi2(20) = 25.91, reported p =0.17, calculated p 0.1688. Compatible.
- Cognition subgroup fit. chi2(69) = 93.37, reported p =0.03, calculated p 0.027045. Compatible.
- Network path across age groups. chi2(1) = 3.98, reported p =0.03, calculated p 0.046044. Outside rounding (0.045907 to 0.04618).
- Isolation path across age groups. chi2(1) = 6.81, reported p =0.01, calculated p 0.0090649. Compatible.
- Joint path comparison. chi2(2) = 10.94, reported p =0.004, calculated p 0.0042112. Compatible.
- Loneliness full model. F(10, 242) = 20.23, reported p <0.001, calculated p 5.1249e-27. Compatible.
- Loneliness personal factors. F(5, 247) = 1.33, reported p =0.25, calculated p 0.25198. Compatible.
- Loneliness health block. F(2, 245) = 19.18, reported p <0.001, calculated p 1.8255e-08. Compatible.
- Loneliness limitations. t(245) = 4.23, reported p <0.001, calculated p 3.3035e-05. Compatible.
- Loneliness environment block. F(3, 242) = 44.02, reported p <0.001, calculated p 9.7296e-23. Compatible.
- Loneliness network size. t(242) = −4.85, reported p <0.001, calculated p 2.211e-06. Compatible.
- Loneliness valued activities. t(242) = −8.34, reported p <0.001, calculated p 5.6631e-15. Compatible.
- Isolation full model. F(10, 242) = 12.53, reported p <0.001, calculated p 1.6602e-17. Compatible.
- Isolation personal factors. F(5, 247) = 1.42, reported p =0.22, calculated p 0.21752. Compatible.
- Isolation health block. F(2, 245) = 8.91, reported p <0.001, calculated p 0.00018395. Compatible.
- Isolation limitations. t(245) = −2.76, reported p <0.001, calculated p 0.0062169. Outside rounding (0.0061253 to 0.0063098).
- Isolation environment block. F(3, 242) = 30.25, reported p <0.001, calculated p 1.2109e-16. Compatible.
- Isolation network size. t(242) = 3.56, reported p <0.001, calculated p 0.00044633. Compatible.
- Isolation valued activities. t(242) = 7.05, reported p <0.001, calculated p 1.8599e-11. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. For chi-square tests I used the upper tail with the stated degrees of freedom. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The health subgroup fit uses 44 degrees of freedom. Its statistic of 63.86 gives about 0.027. For the difference in paths from network size to cognition, the one-degree test gives about 0.046. Both are below 0.05. The remaining discrepancy occurs in the health block for isolation, where the t statistic has 245 degrees of freedom.

## Counterfactual Mechanism & Sensitivity Analysis

For the limitations coefficient a directional test would halve the two-sided probability to roughly 0.0031. That is still over three times the stated upper bound. In contrast, the F value of 1.42 for the personal block is compatible with 0.22 after accounting for the two printed decimal places.

The limitations coefficient remains below 0.01 and both chi-square results remain below 0.05. The link between functional limitations and social isolation retains support at these thresholds.

## Falsification Checks & Alternative Explanations

The paper uses structural equation models and age-group comparisons for the first analyses and sequential regressions for the later outcomes. A test of equality of regression paths is different from testing whether one group coefficient is zero. I used the chi-square statistics as reported, without recomputing them by subtracting fit values across groups. The two regression sequences report full models and blocks of additional predictors. The limitation coefficient is a signed t test. Even a one-sided tail would exceed the printed bound here, and correction for extra comparisons would only increase the probability. The isolation paragraph also uses the term loneliness when describing the environmental predictors. I assigned the numbers by the model heading and retained the printed signs without resolving that terminology from participant records.

## Limitations & Scope of Verdict

Tables 3 through 5 and 7 through 8 provide the model context. I used the statistics stated in the results text. I did not independently reconstruct the covariance matrices, the fitted coefficients or the outcome coding from the tables. This is a secondary statistical check. It does not refit the structural models, reconstruct the handling of missing items, compare historical registry versions or establish an effect of a proposed intervention.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

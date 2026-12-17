# Children's neurodevelopment of reading is affected by China's language input system in the information era

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7125128/) published in NPJ science of learning (2020, [DOI 10.1038/s41539-020-0062-0](https://doi.org/10.1038/s41539-020-0062-0)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study compares children who use a phonetic input system more or less often. I checked three initial comparisons, both character fluency tests and the accuracy and response time contrasts for all four scanner tasks. I kept the behavioral outcomes distinct from the imaging comparisons.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Single-character fluency. The article gives “t (32) = -2.06, p = 0.048)”. The following 13 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Character recognition. t(43) = −2.23, reported p =0.031, calculated p 0.03102. Compatible.
- Time on electronic devices. t(43) = 4.96, reported p <0.001, calculated p 1.1538e-05. Compatible.
- Time spent typing pinyin. t(43) = 6.36, reported p <0.001, calculated p 1.0943e-07. Compatible.
- Single-character fluency. t(32) = −2.06, reported p =0.048, calculated p 0.047609. Compatible.
- Two-character word fluency. t(32) = −3.22, reported p =0.003, calculated p 0.0029383. Compatible.
- Reading comprehension, accuracy. t(40) = −0.83, reported p =0.412, calculated p 0.41147. Compatible.
- Reading comprehension, response time. t(40) = 0.079, reported p =0.937, calculated p 0.93743. Compatible.
- Orthographic judgment, accuracy. t(39) = 1.08, reported p =0.285, calculated p 0.28678. Compatible.
- Orthographic judgment, response time. t(39) = −1.97, reported p =0.056, calculated p 0.055969. Compatible.
- Homophone judgment, accuracy. t(39) = 0.66, reported p =0.516, calculated p 0.51313. Compatible.
- Homophone judgment, response time. t(39) = −0.79, reported p =0.433, calculated p 0.43431. Compatible.
- Font-size judgment, accuracy. t(39) = −0.55, reported p =0.585, calculated p 0.58546. Compatible.
- Font-size judgment, response time. t(39) = −1.45, reported p =0.155, calculated p 0.15505. Compatible.

## Deterministic Forensic Verification

For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The group sizes sum to 45, giving 43 residual degrees of freedom in an ordinary two-group comparison. The paper reports that 17 children from each group returned for the fluency assessment. This gives 32 degrees of freedom. Removing three children from the original cohort for reading comprehension gives 42 observations. A further missing-response exclusion in the other tasks accounts for the lower denominator in those comparisons.

## Counterfactual Mechanism & Sensitivity Analysis

The single-character result is close to 0.05. At the smallest magnitude compatible with the printed statistic, 2.055, it still falls below that threshold. If one instead treated the two fluency tests as a family with a Bonferroni cutoff of 0.025, only the two-character test would cross it. This sensitivity calculation is separate from the reported analysis.

The reading comparisons fit the printed statistics. Grouping children by their usual typing habits does not isolate a causal effect of typing on reading or brain development.

## Falsification Checks & Alternative Explanations

The typing groups contain 22 and 23 children at entry. The paper reports follow-up testing for 34 and different exclusions for the scanner tasks. I retained each stated denominator. I did not transfer the permutation correction for maps of brain activity to these behavioral tests. The correlation notation is consistent with sample sizes. For r of 0.477 and 0.405 in 42 children the two-sided probabilities are about 0.0014 and 0.0078. For 0.367 in 41 children the result is 0.0183. These match the reported rounding. Reading the parenthetical counts as residual degrees of freedom would ignore the documented task exclusions.

## Limitations & Scope of Verdict

The imaging coordinate tables give peak values for selected regions. These are outside the group score comparison. I did not infer exact values from the plotted group averages. I did not reconstruct image registration, the regional maps, structural differences, covariate regressions or supplementary data. The behavioral evidence alone cannot establish a change in brain structure.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

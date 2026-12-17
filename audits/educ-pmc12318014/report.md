# The neurocognitive mechanism underlying math avoidance among math anxious people

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC12318014/) published in NPJ science of learning (2025, [DOI 10.1038/s41539-025-00343-0](https://doi.org/10.1038/s41539-025-00343-0)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The experiment asks whether people with high math anxiety turn down difficult problems more often. I checked all seven numerical z comparisons in the behavioral choice paragraph, the five estimates reported on a linear coefficient scale there, and the six group comparisons in the participant description.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Difficulty by group. The article gives “B = 1.74, SE = 0.37, z = 4.69, p < 0.001).”. The following 13 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Task difficulty. z = 10.83, reported p <0.001, calculated p 2.4816e-27. Compatible.
- Reward amount. z = -10.16, reported p <0.001, calculated p 2.9908e-24. Compatible.
- Difficulty by group. z = 4.69, reported p <0.001, calculated p 2.7321e-06. Compatible.
- Group at low difficulty. z = 1.10, reported p =0.272, calculated p 0.27133. Compatible.
- Group at high difficulty. z = 3.02, reported p =0.003, calculated p 0.0025277. Compatible.
- Difficulty by reward. z = 3.63, reported p <0.001, calculated p 0.00028342. Compatible.
- Reward contrast across difficulties. z = 4.45, reported p <0.001, calculated p 8.587e-06. Compatible.
- Initial general anxiety. t(64) = 1.53, reported p =0.13, calculated p 0.13094. Compatible.
- Initial calculation. t(64) = 0.06, reported p =0.95, calculated p 0.95234. Compatible.
- Final math anxiety. t(59) = 22.24, reported p <.001, calculated p 2.2581e-30. Compatible.
- Final calculation. t(59) = 0.15, reported p =0.88, calculated p 0.88128. Compatible.
- Final trait anxiety. t(59) = 1.81, reported p =0.08, calculated p 0.07539. Compatible.
- Final state anxiety. t(59) = 1.08, reported p =0.28, calculated p 0.28454. Compatible.

## Deterministic Forensic Verification

For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. For z statistics I used a two-sided standard normal reference. The direction of the coefficient matters for its interpretation even though changing the sign leaves this probability unchanged. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The difference by difficulty is supported by a large positive interaction statistic. The group contrast at high difficulty gives about 0.00253. The low difficulty result is compatible with the printed value once rounding is allowed. The sign problem concerns the general reward effect. The absence of a significant reward by group term is described without a numerical statistic, so I could not test that statement.

For the following checks I used the normal reference for the signed z statistic. Small standard errors with only two decimal places allow substantial variation in the quotient.

- Task difficulty coefficient. The printed coefficient 2.84 divided by 0.26 gives 10.923. The printed z of 10.83 is compatible after rounding.
- Reward amount coefficient. The printed coefficient 0.35 divided by 0.03 gives 11.667. The printed z of -10.16 is incompatible even after rounding both inputs.
- Difficulty by group coefficient. The printed coefficient 1.74 divided by 0.37 gives 4.7027. The printed z of 4.69 is compatible after rounding.
- Difficulty by reward coefficient. The printed coefficient 0.13 divided by 0.04 gives 3.25. The printed z of 3.63 is compatible after rounding.
- Reward contrast across difficulties coefficient. The printed coefficient 0.11 divided by 0.02 gives 5.5. The printed z of 4.45 is compatible after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

A reward estimate from 0.345 to 0.355 divided by a positive error between 0.025 and 0.035 gives a positive statistic of roughly 9.86 to 14.20. Replacing the minus sign on the reported statistic would make its magnitude possible. Reversing the sign of the coefficient would also restore agreement but change the interpretation. A different coding of the outcome should affect both signs for the same term.

The reward coefficient and its signed test conflict. Either sign gives the same two-sided probability. The evidence for the group difference by difficulty remains, independent of that sign.

## Falsification Checks & Alternative Explanations

The choice model uses a participant intercept. I used its signed z values on the original coefficient scale and checked significance separately. The two post hoc odds ratios are exponentiated and cannot be divided by their own standard errors to recover the reported z values. I did not use them as raw slopes. The final trait and state comparisons yield about 0.07539 and 0.28454. Their two-decimal reported values agree with rounding.

## Limitations & Scope of Verdict

The comparison uses the results in prose. Five exclusions reduce 66 participants to 61, so the two groups of t statistics correctly use different residual degrees of freedom. I did not infer probabilities for supporting figures. I did not refit the decision model, the mediation models or the classifier on individual choices or images. Their validation and uncertainty remain separate questions.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

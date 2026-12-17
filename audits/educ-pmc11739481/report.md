# Effects of described demonstrator ability on brain and behavior when learning from others

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11739481/) published in NPJ science of learning (2025, [DOI 10.1038/s41539-024-00292-0](https://doi.org/10.1038/s41539-024-00292-0)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study asked whether a description of another person as more or less capable changes what the observer learns. It separates ratings of the demonstrator from the quality of the choices and from the tendency to imitate. I checked reported rating and choice statistics and the three t comparisons of fitted learning parameters.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Description by demonstrator choice. The article gives “β = 0.71, SE = 0.22, Z = 3.30, p < 0.001)”. The following 6 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Demonstrator rating. z = 4.10, reported p <=0.001, calculated p 4.1315e-05. Compatible.
- Change over trials. z = 2.93, reported p =0.003, calculated p 0.0033896. Compatible.
- Description by demonstrator choice. z = 3.30, reported p <0.001, calculated p 0.00096685. Compatible.
- Copying parameter for lower rated example. t(37) = −2.62, reported p =0.013, calculated p 0.012678. Compatible.
- Outcome learners, rate difference. t(16.00) = −0.7, reported p =0.49, calculated p 0.49398. Compatible.
- Mixed learners, copying difference. t(18) = 2.57, reported p =0.019, calculated p 0.019276. Compatible.

## Deterministic Forensic Verification

For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. For z statistics I used a two-sided standard normal reference. The direction of the coefficient matters for its interpretation even though changing the sign leaves this probability unchanged. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The interaction in the later choice model is just below the 0.001 threshold at the reported z. The rating statistic is also consistent with the stated upper bound. The negative parameter for the lower rated demonstrator yields about 0.01268, and the contrast within the mixed strategy subgroup yields about 0.01928. Both values round to the probabilities in print.

I checked the coefficient and error arithmetic independently from the probabilities.

- Demonstrator rating coefficient. The printed coefficient 2.32 divided by 0.57 gives 4.0702. The printed z of 4.10 is compatible after rounding.
- Change over trials coefficient. The printed coefficient 0.93 divided by 0.32 gives 2.9062. The printed z of 2.93 is compatible after rounding.
- Description by demonstrator choice coefficient. The printed coefficient 0.71 divided by 0.22 gives 3.2273. The printed z of 3.30 is compatible after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The reported estimate of 0.71 divided by 0.22 is about 3.23. Allowing the numerator to approach 0.715 and the denominator to approach 0.215 makes a score near 3.30 possible. Treating rounded coefficients as exact would give misleading precision. The post hoc copying contrast cannot replace the original test of choice optimality.

The statistics for ratings and copying agree with their probabilities. They concern different aspects of observational learning from the overall optimality of the participants’ choices.

## Falsification Checks & Alternative Explanations

The ordinal rating model and the model of trial choices report z statistics. I retained the printed sign and used a two-sided probability. For the copying-rate analyses I used t and the indicated degrees of freedom for each subgroup. The rating sample omits a participant with missing ratings. Two screening leads involving the copying parameters result from comparing unrounded probabilities with rounded equalities. Both are compatible.

## Limitations & Scope of Verdict

The table of brain regions and the supplement are outside the selected comparisons. The main description effect on optimality has a probability of 0.996 in the prose without a paired statistic there. I cannot verify that number or infer equivalence from it. I did not fit the competing reinforcement learning models or attempt to reproduce activity maps. Selection of a subgroup based on a fitted model can affect later uncertainty and is outside this arithmetic check.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

# Instructor-learner body coupling reflects instruction and learning

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC9240028/) published in NPJ science of learning (2022, [DOI 10.1038/s41539-022-00131-0](https://doi.org/10.1038/s41539-022-00131-0)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The article compares guided scaffolding with explanation, with or without personalization. I examined the two video coding checks, then checked the coefficient arithmetic behind the reported differences in learning, amount of movement and coupling between instructor and learner. These address different questions. Talking longer need not imply that the two people move together.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Instructor speech duration. The article gives “t 11 = 3.18, p = 0.009),”. The following 2 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Instructor speech duration. t(11) = 3.18, reported p =0.009, calculated p 0.0087612. Compatible.
- Total speech duration. t(11) = 0.39, reported p =0.70, calculated p 0.70398. Compatible.

## Deterministic Forensic Verification

For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The speaking time comparison for instructors gives about 0.00876. The total speaking time for both partners gives about 0.704. The second comparison is insufficient to demonstrate that talking times were equivalent. In the learning model the printed ratio of 5.48 to 2.20 is close to the boundary for a statistic printed as 2.48. Allowing both inputs to round resolves this apparent gap.

The following tests compare each coefficient and its own standard error with the signed statistic, allowing all three numbers to round.

- Learning, approach. The printed coefficient 5.48 divided by 2.20 gives 2.4909. The printed t of 2.48 is compatible after rounding.
- Learning, personalization. The printed coefficient 1.20 divided by 2.20 gives 0.54545. The printed t of 0.54 is compatible after rounding.
- Learning, interaction. The printed coefficient −3.13 divided by 3.12 gives -1.0032. The printed t of −1.01 is compatible after rounding.
- Movement of the pair, interaction. The printed coefficient −0.01 divided by 0.07 gives -0.14286. The printed t of −0.17 is compatible after rounding.
- Instructor movement, approach. The printed coefficient −0.20 divided by 0.07 gives -2.8571. The printed t of −2.68 is compatible after rounding.
- Instructor movement, personalization. The printed coefficient 0.21 divided by 0.12 gives 1.75. The printed t of 1.74 is compatible after rounding.
- Instructor movement, interaction. The printed coefficient −0.02 divided by 0.10 gives -0.2. The printed t of −0.19 is compatible after rounding.
- Overall coupling, approach. The printed coefficient 0.02 divided by 0.01 gives 2. The printed t of 2.25 is compatible after rounding.
- Overall coupling, personalization. The printed coefficient 0.01 divided by 0.01 gives 1. The printed t of 0.77 is compatible after rounding.
- Overall coupling, interaction. The printed coefficient 0.01 divided by 0.01 gives 1. The printed t of 0.43 is compatible after rounding.
- Approach adjusting for instructor motion. The printed coefficient 0.02 divided by 0.01 gives 2. The printed t of 2.29 is compatible after rounding.
- Motion by approach. The printed coefficient 0.04 divided by 0.02 gives 2. The printed t of 2.09 is compatible after rounding.
- Learner leads, approach. The printed coefficient 0.02 divided by 0.01 gives 2. The printed t of 2.11 is compatible after rounding.
- Learner leads, personalization. The printed coefficient 0.01 divided by 0.01 gives 1. The printed t of 1.08 is compatible after rounding.
- Learner leads, interaction. The printed coefficient 0.00004 divided by 0.01 gives 0.004. The printed t of 0.03 is incompatible even after rounding both inputs.
- Instructor leads, approach. The printed coefficient 0.02 divided by 0.01 gives 2. The printed t of 1.89 is compatible after rounding.
- Instructor leads, personalization. The printed coefficient 0.003 divided by 0.01 gives 0.3. The printed t of 0.34 is compatible after rounding.
- Instructor leads, interaction. The printed coefficient 0.01 divided by 0.01 gives 1. The printed t of 0.72 is compatible after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The learner-leading interaction is different. At the most favorable ends of the rounding intervals, 0.000045 divided by 0.005 gives only 0.009. A statistic printed as 0.03 requires at least 0.025. Either value remains close to zero and neither supports a strong interaction. The underlying output could identify whether the numerator or another displayed value needs revision.

The discrepancy involves the exploratory learner-leading interaction with personalization. It remains near zero. The approach coefficients for learning and for overall coupling are compatible with rounding.

## Falsification Checks & Alternative Explanations

The mixed models report a signed coefficient, a standard error and a t ratio together. I treated these as being on the same scale. I checked the ratio without imputing residual degrees of freedom. The talk-duration comparisons give their own degrees of freedom and use an ordinary two-sided test.

## Limitations & Scope of Verdict

I checked estimates with all three numerical inputs in the article text. I did not infer missing terms from summary bounds, figures or supplementary plots. The audit does not rerun motion extraction, surrogate pairing, the prediction models or lag selection. The video analysis does not by itself explain variation in learning. I did not reconstruct mixed-model probabilities without their residual degrees of freedom.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

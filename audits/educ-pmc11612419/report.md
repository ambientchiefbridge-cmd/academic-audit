# Structured interaction between teacher and student in the flipped classroom enhances learning and interbrain synchrony

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11612419/) published in NPJ science of learning (2024, [DOI 10.1038/s41539-024-00286-y](https://doi.org/10.1038/s41539-024-00286-y)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The article compares structured interaction in a flipped lesson with spontaneous discussion after a conventional or video lecture. I checked the score changes across conditions, four ratings, the rank comparison of how much interaction occurred and the separate comparison of test difficulty. The change across conditions is the relevant comparison for differential learning. A general improvement across all students would not be enough.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Test phase by teaching condition. The article gives “F (2,61) = 7.74, p = 0.0010,”. The following 9 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Change across tests. F(1, 61) = 126.83, reported p <0.001, calculated p 1.5568e-16. Compatible.
- Teaching condition. F(2, 61) = 4.75, reported p =0.012, calculated p 0.0121. Compatible.
- Test phase by teaching condition. F(2, 61) = 7.74, reported p =0.0010, calculated p 0.0010101. Compatible.
- Likability, teacher. F(2, 61) = 0.38, reported p =0.69, calculated p 0.68547. Compatible.
- Likability, student. F(2, 61) = 1.42, reported p =0.25, calculated p 0.24959. Compatible.
- Attractiveness, teacher. F(2, 61) = 0.23, reported p =0.80, calculated p 0.79522. Compatible.
- Attractiveness, student. F(2, 61) = 0.76, reported p =0.47, calculated p 0.47204. Compatible.
- Amount of interaction. chi2(2) = 18.95, reported p <0.001, calculated p 7.6747e-05. Compatible.
- Pilot comparison of test difficulty. t(11) = −0.95, reported p =0.36, calculated p 0.36252. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. For chi-square tests I used the upper tail with the stated degrees of freedom. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The rank comparison uses the large-sample chi-square reference for two degrees of freedom. For the key interaction the reconstructed interval runs from about 0.001006 to 0.001014. Both ends would print as 0.0010. Two teacher ratings near rounding boundaries also have compatible intervals. Keeping all four digits in the interaction probability matters when reading the screening results.

## Counterfactual Mechanism & Sensitivity Analysis

Even at the least favorable end of the rounding range, the interaction remains below 0.01. Treating the reported equality as a strict upper limit of 0.001 would give a different answer. The paper prints an equality. The comparison of pilot scores is much less precise and cannot show that both tests are equally difficult.

Scores changed differently across the three conditions. Describing exactly which conditions differed requires the simple contrasts, and the score analysis alone cannot identify a neural mechanism.

## Falsification Checks & Alternative Explanations

The paper reports Bonferroni adjustments for simple contrasts and false discovery rate adjustments for channel analyses. The three omnibus learning tests precede those contrasts. None is labelled as an adjusted probability. The separate exercise about test difficulty uses twelve other participants. Seven screening leads for signals compare unadjusted reference probabilities against explicitly adjusted values. Recovering the latter would require the full set of channel tests. The other three leads, including the interaction, resolve at the printed precision.

## Limitations & Scope of Verdict

The calculation focuses on the behavioral results in the text. It does not verify the individual item scores, supplementary table or adjusted pairwise comparisons. I did not rerun the signal processing, resampling, channel selection or multiple-testing corrections. The results for a single channel also depend on the removal of dyads with poor signals.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

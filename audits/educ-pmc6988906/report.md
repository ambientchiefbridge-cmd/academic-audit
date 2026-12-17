# Are scientists biased against Christians? Exploring real and perceived bias against Christians in academic biology

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6988906/) published in PLoS ONE (2020, [DOI 10.1371/journal.pone.0226826](https://doi.org/10.1371/journal.pone.0226826)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The first study asks students about perceived bias in science. The next two examine how faculty evaluate applications. I compared the overall religion effect in the survey, the three condition tests using identical applications in Study 2, and all six tests of whether ratings depend jointly on affiliation and condition.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Student perceptions by affiliation. The article gives “their religious affiliation ( F (6,606) = 5.35, p < .001). Students who identified”. The following 10 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Student perceptions by affiliation. F(6, 606) = 5.35, reported p <.001, calculated p 2.1434e-05. Compatible.
- Study 2 condition, hireability. F(2, 491) = .805, reported p =.45, calculated p 0.44768. Compatible.
- Study 2 condition, competence. F(2, 491) = .775, reported p =.46, calculated p 0.46127. Compatible.
- Study 2 condition, likeability. F(2, 491) = .715, reported p =.49, calculated p 0.4897. Compatible.
- Study 2 interaction, hireability. F(5, 222) = 1.80, reported p =.17, calculated p 0.11388. Outside rounding (0.11288 to 0.11489).
- Study 2 interaction, competence. F(5, 222) = 4.28, reported p =.02, calculated p 0.00097769. Outside rounding (0.00096801 to 0.00098748).
- Study 2 interaction, likeability. F(5, 222) = 4.41, reported p =.01, calculated p 0.00075458. Outside rounding (0.00074709 to 0.00076214).
- Study 3 interaction, hireability. F(3, 111) = .86, reported p =.34, calculated p 0.46421. Outside rounding (0.4616 to 0.46683).
- Study 3 interaction, competence. F(3, 111) = .00, reported p =.98, calculated p 1. Outside rounding (0.99951 to 1).
- Study 3 interaction, likeability. F(3, 111) = 5.41, reported p =.02, calculated p 0.0016419. Outside rounding (0.0016317 to 0.0016521).

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

In Study 2 the authors describe two groups of faculty and three versions of an application. That design has six cells. Five degrees of freedom can describe differences among all six means. An ordinary two-factor interaction alone would have two. In Study 3 the corresponding design has four cells and an ordinary interaction would have one degree of freedom. In both cases the results label the larger number as the numerator for the interaction.

## Counterfactual Mechanism & Sensitivity Analysis

Keeping the residual degrees of freedom and substituting two in Study 2 gives about 0.168, 0.0150 and 0.0132. All three round to the reported values. One in Study 3 gives about 0.356 for hireability and 0.0218 for likeability. The former still misses 0.34. A very small positive statistic could round to 0.00 and yield a probability of 0.98 with one degree of freedom. Actual output would settle whether labels or calculations need editing.

The printed interaction tests need clarification. None changes its significance decision at 0.05. The three main comparisons in Study 2 and the affiliation comparison in Study 1 agree with print.

## Falsification Checks & Alternative Explanations

The paper separates the overall tests from the subsequent paired contrasts. The quoted Tukey comparisons apply to the latter. I used the printed degrees of freedom for the omnibus tests and considered a different choice of degrees of freedom for the interaction terms.

## Limitations & Scope of Verdict

I did not re-score the perception scale, test the descriptive survey percentages or estimate confidence intervals from the supporting material. The three main Study 2 tests do not demonstrate equivalence between conditions. The independent comparisons in Study 3 use unequal variance tests without their exact residual degrees of freedom in the passage. I did not assume a common variance or reconstruct individual applications from those contrasts.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

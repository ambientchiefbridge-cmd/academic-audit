# Alcohol and Native Language: Alcohol Use as a Coping Strategy for Intersectional Microaggressions Among Sexual and Gender Minoritized Latine Youth.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13215679/) published in Journal of psychoactive drugs (2026, [DOI 10.1080/02791072.2026.2661582](https://doi.org/10.1080/02791072.2026.2661582)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The article asks whether an indirect association via distress differs by native language. I checked overall and incremental tests, matched the interaction coefficient across the results and Table 2, and substituted the stated language codes into the two slopes. An overall test of model fit cannot identify which group has the larger indirect association.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Interaction increment for distress. The article gives “psychological distress ( ΔR 2 = .016, F (1, 3115) = 4.95, p < .05) and alcohol use (”. The following 6 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Model 4, distress. F(1, 3117) = 227.30, reported p <.001, calculated p 1.2477e-49. Compatible.
- Model 4, coping. F(2, 3116) = 38.50, reported p <.001, calculated p 3.0403e-17. Compatible.
- Model 59, distress. F(3, 3115) = 83.58, reported p <.001, calculated p 5.2421e-52. Compatible.
- Model 59, coping. F(5, 3113) = 59.10, reported p <.001, calculated p 5.957e-59. Compatible.
- Interaction increment for distress. F(1, 3115) = 4.95, reported p <.05, calculated p 0.026162. Compatible.
- Interaction increment for coping. F(1, 3112) = 47.87, reported p <.001, calculated p 5.5062e-12. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

Table 2 gives the two base slopes as 0.168 and 0.224. The changes per unit of the moderator are positive, 0.078 and 0.157. Under the stated coding, zero represents Spanish and one represents English. Multiplying the slopes at zero gives 0.037632. At one the product becomes 0.246 times 0.381, or 0.093726. The reported conditional values are instead 0.038 for Spanish and 0.017 for English.

The following checks concern the language interactions. The containment and cross-section entries for the distress interaction describe one interval problem from two perspectives.

- Distress by language, Model 59. The printed estimate 0.157 falls outside the endpoints 0.112 and 0.0212. With the estimate fixed, an enclosing interval would have to extend at least to that value.
- Exposure by language predicting distress. The printed estimate 0.078 lies between the endpoints 0.009 and 0.146.
- Exposure by language predicting coping. The printed estimate −0.012 lies between the endpoints −0.053 and 0.029.
- Same interaction in Table 2 and the results. The coefficient and lower limit match within rounding. The upper limits 0.0212 and 0.21 remain separated even if one allows a full hundredth of rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Swapping just the group labels exchanges the two products but cannot recover 0.017. Reversing both interaction signs would give a second product of 0.090 times 0.067, or about 0.006. The prose gives an upper endpoint of 0.21 for the second interaction, which would accommodate the coefficient. Even correcting that endpoint leaves the coding question open.

The positive interaction signs and stated coding do not reproduce the claimed ordering of language groups. The direction needs the actual coding and fitted output. The overall association survives.

## Falsification Checks & Alternative Explanations

The paper distinguishes the fitted equations from the resampling intervals for conditional effects. The six F tests concern either full equations or incremental predictors. The product calculation below uses the unstandardized coefficients and binary moderator coding exactly as specified. It does not treat a bootstrap interval as a symmetric normal interval. The language variable is labelled Spanish with a comparison footnote in Table 2. That label may indicate a reference group different from the methods. Without the analysis syntax the arithmetic gives a conditional contradiction, not evidence for the opposite group ordering.

## Limitations & Scope of Verdict

The scope covers the moderator rows and the reported model tests in Table 2. It does not extend to the full descriptive table or all main effect coefficients. The data dictionary, fitted model output and bootstrap draws are needed to resolve the discrepancy. The analysis cannot determine the true ordering from the text alone. I did not reconstruct the supplemental correlation matrix or make a causal comparison between language groups.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

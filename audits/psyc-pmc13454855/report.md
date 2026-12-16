# An intersectional approach for the effects of school bullying & cyberbullying on beliefs about the future among Latine LGBTQ+ youth in the United States.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13454855/) published in Journal of research on adolescence : the official journal of the Society for Research on Adolescence (2026, [DOI 10.1111/jora.70247](https://doi.org/10.1111/jora.70247)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study examined school and online bullying separately. Its exploratory model asks whether the associations with stigma, distress and future beliefs differ with caregiver acceptance. The first two outcomes are important for the proposed buffering interpretation. They should not be conflated with the last equation for future beliefs.

## Audited Claims & Verbatim Quotes

The central comparison checked here is School interaction, stigma. The article gives “= 56.48, p < .0001 Interaction Δ 2 0.003, F (1,1691) = 4.61, p < .05 0.003, F (1,1689) = 6.64,”. The following 11 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- School model, stigma. F(4, 1691) = 42.22, reported p <.0001, calculated p 8.6446e-34. Compatible.
- School model, distress. F(6, 1689) = 67.65, reported p <.001, calculated p 1.391e-75. Compatible.
- School model, future beliefs. F(8, 1687) = 56.48, reported p <.0001, calculated p 1.1209e-81. Compatible.
- School interaction, stigma. F(1, 1691) = 4.61, reported p <.05, calculated p 0.031928. Compatible.
- School interaction, distress. F(1, 1689) = 6.64, reported p <.05, calculated p 0.010056. Compatible.
- Cyber model, stigma. F(4, 1691) = 41.56, reported p <.0001, calculated p 2.8326e-33. Compatible.
- Cyber model, distress. F(6, 1689) = 58.02, reported p <.001, calculated p 1.9626e-65. Compatible.
- Cyber model, future beliefs. F(8, 1687) = 60.72, reported p <.0001, calculated p 2.2853e-87. Compatible.
- Cyber interaction, stigma. F(1, 1691) = 4.51, reported p <.05, calculated p 0.033842. Compatible.
- Cyber interaction, distress. F(1, 1689) = 9.67, reported p <.01, calculated p 0.0019043. Compatible.
- Cyber interaction, future beliefs. F(1, 1687) = 0.51, reported p =.58, calculated p 0.47524. Outside rounding (0.47308 to 0.47741).

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The final interaction statistic is 0.51 on one and 1,687 degrees of freedom. Its square root gives a t magnitude near 0.714. Both approaches put the two-sided equivalent near 0.475. The reported probability of 0.58 would require a substantially smaller statistic. The caregiver main effect in the same outcome column is also just outside its listed upper limit.

I checked containment without imposing symmetry on the reported intervals. A failed containment check is a diagnostic for inspecting the original output.

- School by caregiver, stigma. The printed estimate −0.050 lies between the endpoints −0.095 and −0.005.
- School by caregiver, distress. The printed estimate −0.064 lies between the endpoints −0.121 and −0.008.
- School by caregiver, future beliefs. The printed estimate 0.014 lies between the endpoints −0.025 and 0.053.
- Cyber by caregiver, stigma. The printed estimate −0.046 lies between the endpoints −0.098 and −0.004.
- Cyber by caregiver, distress. The printed estimate −0.086 lies between the endpoints −0.140 and −0.032.
- Cyber by caregiver, future beliefs. The printed estimate 0.010 lies between the endpoints −0.026 and 0.046.
- Cyber caregiver main effect, future beliefs. The printed estimate 0.052 falls outside the endpoints −0.153 and 0.049. With the estimate fixed, an enclosing interval would have to extend at least to that value.

## Counterfactual Mechanism & Sensitivity Analysis

For the positive caregiver main effect, changing just the sign would put the coefficient near the midpoint of the printed bounds, but there is no basis for choosing that repair. A bootstrap interval can exclude its point estimate. Here the separation is a literal feature of the printed table. It does not establish an error in the underlying observations.

The mismatches concern the future-beliefs outcome. The caregiver interactions for stigma and distress still meet their stated bounds, although the precision of the estimates needs confirmation.

## Falsification Checks & Alternative Explanations

The methods describe exploratory moderation using PROCESS Model 92. Table 2 lists an overall model row and a separate interaction change row. I kept the three outcomes separate. The p value beside the last interaction belongs to that increment and cannot be inferred from the overall regression. The paper used resampling, so I have not assumed that the interval width must equal a fixed multiple of the standard error. One school-model denominator appears as three comma-separated fields in the interaction row. I left its intended degrees of freedom unresolved. For the cyberbullying stigma interaction the separated decimal in the probability bound matches the five percent notation in the table note.

## Limitations & Scope of Verdict

I checked the interaction probabilities and key coefficient intervals in Table 2. I did not reproduce the covariate selection or the supplemental item-level correlations. The original output is needed to resolve signs, conditional effects and the missing-data calculations. No student responses or bootstrap draws were reconstructed. The cross-sectional associations do not establish the temporal order of the proposed mechanisms.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

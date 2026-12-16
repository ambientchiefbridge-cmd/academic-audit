# A Small Randomized Controlled Pilot Trial Comparing Mobile and Traditional Pain Coping Skills Training Protocols for Cancer Patients with Pain.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC5116348/) published in Pain research and treatment (2016, [DOI 10.1155/2016/2473629](https://doi.org/10.1155/2016/2473629)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The trial compared mobile and in-person pain coping skills training. I distinguished the time required to complete four sessions, differences between the delivery groups and changes across visits. The abstract describes improvement and the main text calls the pooled severity effect significant. These statements give an independent way to understand the direction of the numerical discrepancy.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Time effect on pain severity. The article gives “F (1,19) = 6.43; p = 0.20),”. The following 8 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Time to complete the four sessions. t(19) = 2.76, reported p =0.01, calculated p 0.012462. Compatible.
- Between arms, catastrophizing. F(1, 20) = 14.23, reported p =0.001, calculated p 0.0011975. Compatible.
- Between arms, physical disability. F(1, 21) = 13.59, reported p =0.001, calculated p 0.0013715. Compatible.
- Time effect on pain severity. F(1, 19) = 6.43, reported p =0.20, calculated p 0.020159. Outside rounding (0.020117 to 0.020201).
- Time effect on catastrophizing. F(1, 20) = 25.93, reported p <0.001, calculated p 5.563e-05. Compatible.
- Time effect on self-efficacy. F(1, 21) = 6.44, reported p =0.02, calculated p 0.019148. Compatible.
- Time effect on physical symptoms. F(1, 20) = 4.72, reported p =0.04, calculated p 0.042008. Compatible.
- Time effect on physical disability. F(1, 21) = 5.16, reported p =0.03, calculated p 0.033749. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The reported full-group pain intensity in Table 3 fell from 4.19 to 2.68, a difference of 1.51 points. That provides directional context. The probability calculation itself uses the F ratio because the paired covariance cannot be recovered from the two marginal standard deviations. The completion-time comparison covers 21 people who attended all four sessions.

## Counterfactual Mechanism & Sensitivity Analysis

Reading 0.20 literally would place the severity result above 0.05. Moving the decimal one place to 0.020 makes it agree with the F distribution at the reported precision. This is one possible reconciliation and does not establish how the original number arose. Varying the printed F within half of its last decimal place cannot restore 0.20.

Correcting the numeric entry supports the stated time effect. It cannot establish equivalence between delivery methods or demonstrate benefit against an untreated control.

## Falsification Checks & Alternative Explanations

The authors describe repeated measures analysis of variance. The time test pools the intervention arms and has one numerator degree of freedom. Its upper-tail probability equals that from a two-sided t with the same error degrees of freedom and magnitude equal to the square root of the F ratio. Other screening leads use a fixed numerical tolerance. At the precision printed for each statistic and probability, the remaining seven comparisons admit compatible values. The between-group findings need to be distinguished from treatment-by-time interactions.

## Limitations & Scope of Verdict

Table 3 summarizes 23 observations overall. Outcome-specific residual degrees of freedom vary between 19 and 21. I kept each outcome paired with its own printed value. The small pilot does not supply an equivalence margin for this check. I did not inspect patient records, recreate missing follow-ups or fit an alternative model. The result is a statement about the numerical evidence in this report.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

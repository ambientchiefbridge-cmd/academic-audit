# Mnemonic-trained brain tuning to a regular odd-even pattern subserves digit memory in children

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC10421878/) published in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00177-8](https://doi.org/10.1038/s41539-023-00177-8)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study asks whether a digit-image strategy changes how children encode alternating items. Of 41 recruited children, 16 trained and 17 control participants entered the reported EEG analysis. The question about a change over time requires comparing the odd-even difference across sessions. It is distinct from asking whether two digit positions differ after training.

## Audited Claims & Verbatim Quotes

The central comparison checked here is P200 position by session. The article gives “F (1, 15) = 3.79, p < 0.05,”. The following 11 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Memory discrimination by group and session. F(1, 31) = 15.46, reported p <0.001, calculated p 0.00044125. Compatible.
- P200 session. F(1, 15) = 2.29, reported p =0.15, calculated p 0.15099. Compatible.
- P200 digit position. F(1, 15) = 8.74, reported p <0.01, calculated p 0.0098061. Compatible.
- P200 position by area. F(8, 120) = 3.79, reported p <0.05, calculated p 0.0005366. Compatible.
- P200 position by session. F(1, 15) = 3.79, reported p <0.05, calculated p 0.070535. Outside rounding (0.070369 to 0.070701).
- Theta session. F(1, 15) = 2.16, reported p =0.14, calculated p 0.16231. Outside rounding (0.16185 to 0.16276).
- Theta position. F(1, 15) = 5.40, reported p <0.05, calculated p 0.034594. Compatible.
- Theta area by position. F(2, 30) = 3.82, reported p <0.05, calculated p 0.033272. Compatible.
- Theta area by position by session. F(2, 30) = 6.92, reported p <0.05, calculated p 0.0033788. Compatible.
- Post-training theta area by position. F(2, 30) = 14.43, reported p <0.01, calculated p 4.0693e-05. Compatible.
- Age difference between groups. t(31) = 0.08, reported p =0.93, calculated p 0.93675. Compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The two P200 interactions share the number 3.79 but use different reference distributions. Position by area uses eight and 120 degrees of freedom. Position by session uses one and 15, consistent with sixteen children contributing a within-child contrast. In the theta analysis the printed session probability of 0.14 also differs from the implied 0.162, with the same decision.

## Counterfactual Mechanism & Sensitivity Analysis

An F statistic above roughly 4.54 would be needed for the one-by-fifteen test at five percent. Even the upper rounding endpoint of 3.795 falls short. Treating the area test as though it were the session test would produce a different answer because it tests a different hypothesis.

The P200 position-by-session test misses the 0.05 threshold, weakening evidence that training changed the P200 pattern. The memory interaction and the three-way theta result survive.

## Falsification Checks & Alternative Explanations

The methods specify Bonferroni adjustment of alpha for post hoc pairs. The training interaction is an omnibus test with one numerator degree of freedom. A stricter cutoff cannot turn an upper-tail probability above 0.05 into one below it. The age test and the P200 session main effect both admit the reported probabilities once statistic rounding is allowed. For the Fisher comparisons of correlations the reported values fit a directional alternative. The tail choice is insufficiently explicit for a separate discrepancy.

## Limitations & Scope of Verdict

Table 1 describes transfer to other tasks. Its means and standard errors cannot reconstruct the paired covariance in the EEG task. The group assignment followed interest in training. Neither self-selection nor the choice of EEG electrodes can be resolved with these summaries. I did not reconstruct the waveforms, supplementary controls or correlations from individual records.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

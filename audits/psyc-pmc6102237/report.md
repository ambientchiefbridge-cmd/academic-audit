# Cognitive effects of transcranial direct current stimulation combined with working memory training in fibromyalgia: a randomized clinical trial.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6102237/) published in Scientific reports (2018, [DOI 10.1038/s41598-018-30127-z](https://doi.org/10.1038/s41598-018-30127-z)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study examined cognitive outcomes in fibromyalgia after working memory training with active or sham stimulation. Its interpretation includes a possible dependence on the level of a biological marker. The report gives two multivariate tests together. One concerns the treatment comparison and the other concerns the interaction with an adjusted marker index. The latter is the focus of this check.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Treatment by adjusted BDNF index. The article gives “F(9, 24) = 2.52; P = 0.005;”. The following 2 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Treatment across cognitive scores. F(9, 24) = 2.80, reported p =0.021, calculated p 0.02121. Compatible.
- Treatment by adjusted BDNF index. F(9, 24) = 2.52, reported p =0.005, calculated p 0.034162. Outside rounding (0.033869 to 0.034457).

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The larger F value of 2.80 and the smaller value of 2.52 have identical printed degrees of freedom. With that reference fixed, the larger statistic must have the smaller upper-tail probability. The text instead attaches 0.021 to 2.80 and 0.005 to 2.52. The calculations put the probabilities in their expected order.

## Counterfactual Mechanism & Sensitivity Analysis

At the conventional five percent cutoff both omnibus results are still significant. With a one percent criterion the printed interaction would pass and the reconstructed interaction would fail. The first comparison has a compatible probability even at the displayed precision. A different transformation of the multivariate statistic would require the corresponding degrees of freedom and output.

The interaction probability rises from 0.005 to about 0.034. It still clears 0.05 but misses 0.01. The main treatment test remains consistent. The outcome-specific interaction requires separate evidence.

## Falsification Checks & Alternative Explanations

The methods describe a multivariate analysis of covariance using changes relative to baseline. They then describe Bonferroni adjustment and univariate follow-ups. A multiplicity adjustment cannot make the observed upper tail smaller. I retained the nine numerator and 24 denominator degrees of freedom printed beside each omnibus statistic. The text also reports Wilks statistics. This comparison conditions on the F transformation printed beside each one. It does not establish whether the statistic, transformation or associated probability was copied incorrectly.

## Limitations & Scope of Verdict

Tables 3 and 4 present follow-up models on individual cognitive scores. Combining those univariate results without the covariance matrix would not recover the multivariate interaction. The numerical audit takes the printed F values as its starting point. I did not reconstruct the marker adjustment, refit the multivariate covariance structure or examine supplemental participant data. The two tests do not identify a particular memory subscale or establish a benefit for any individual.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

# The visual word form area (VWFA) is part of both language and attention circuitry.

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6898452/) published in Nature communications (2019, [DOI 10.1038/s41467-019-13634-z](https://doi.org/10.1038/s41467-019-13634-z)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The article studies connectivity of the visual word form area with language and frontoparietal attention regions. I examined both reported paired contrasts. Structural connectivity was estimated with tractography and functional connectivity was summarized independently. In each case the reported result concerns the relative strength of links to the two networks. It is possible for this comparison to be large even if individual differences in connectivity predict little variation in test scores.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Structural connectivity contrast. The article gives “t (312) = -30.54, p < 0.001).”. The following 2 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Structural connectivity contrast. t(312) = −30.54, reported p <0.001, calculated p 9.4449e-96. Compatible.
- Functional connectivity contrast. t(312) = −25.03, reported p <0.001, calculated p 1.3486e-76. Compatible.

## Deterministic Forensic Verification

For t statistics I doubled the upper tail beyond the absolute value, which tests departures in either direction. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The two negative t values reflect the sign of the underlying subtraction. Reversing the subtraction would reverse the statistic without affecting its two-sided significance. The prose states that mean connectivity is greater with the attention network. The sign alone cannot identify that ordering unless the subtraction convention is known. I therefore checked the magnitude and probability together.

## Counterfactual Mechanism & Sensitivity Analysis

For 312 degrees of freedom a two-sided probability of 0.001 corresponds to an absolute t a little above 3.3. Both reported magnitudes exceed 25. Moving either statistic to the least extreme value allowed by its displayed precision leaves a wide margin. Even accounting for these two tests as a family would leave both well below 0.001.

The two mean network contrasts satisfy the reported bounds. The separate claim of behavioral double dissociation depends on predictive models that these two tests do not evaluate.

## Falsification Checks & Alternative Explanations

The methods specify paired samples. Each participant contributes a network average to each side of the contrast. With 313 participants the paired comparison has 312 degrees of freedom. Counting every region or link as an independent person would change both the sample interpretation and the reference distribution. Several nearby numbers use a superscript two on R to denote changes in explained variance. They are model increments with corrected probabilities, so interpreting them as a Pearson correlation with two degrees of freedom would test an unrelated quantity.

## Limitations & Scope of Verdict

The paired statistics appear in the main results. The article points to supplementary tables for additional comparisons. No participant-level standard deviations of the paired differences were reconstructed from those tables. The analysis does not rerun tractography, select regions, repeat the functional preprocessing or estimate predictive performance from held-out individuals. Supplementary model comparisons and the broader behavioral dissociation remain outside this verification.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

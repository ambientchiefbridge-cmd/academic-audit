# Predictors of academic efficacy and dropout intention in university students: Can engagement suppress burnout?

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7595383/) published in PloS one (2020, [DOI 10.1371/journal.pone.0239816](https://doi.org/10.1371/journal.pone.0239816)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The study relates burnout and engagement to academic performance and the intention to leave university. I checked the four global model statistics, the twelve marked measurement comparisons in Table 3 and all twelve reported changes in degrees of freedom in Table 4. The country and region sample sizes in Table 1 also add to the stated 4,061.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Interaction model. The article gives “different countries and regions (χ 2 (2126) = 11723.1, p < .001, CFI = .910, TLI = .903,”. The following 16 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Burnout model. chi2(1120) = 7512.0, reported p <.001, calculated p under 1e-300. Compatible.
- Engagement model. chi2(941) = 6347.7, reported p <.001, calculated p under 1e-300. Compatible.
- Joint model. chi2(2189) = 11824.4, reported p <.001, calculated p under 1e-300. Compatible.
- Interaction model. chi2(2126) = 11723.1, reported p <.001, calculated p under 1e-300. Compatible.
- Burnout loadings. chi2(84) = 251.5, reported p <.001, calculated p 1.2937e-18. Compatible.
- Burnout intercepts. chi2(84) = 1390.2, reported p <.001, calculated p 1.4053e-235. Compatible.
- Engagement loadings. chi2(56) = 115.7, reported p <.001, calculated p 4.8235e-06. Compatible.
- Engagement intercepts. chi2(56) = 661.17, reported p <.001, calculated p 2.8138e-104. Compatible.
- Social Support loadings. chi2(70) = 526.9, reported p <.001, calculated p 3.009e-71. Compatible.
- Social Support intercepts. chi2(70) = 1314.0, reported p <.001, calculated p 1.0438e-228. Compatible.
- Positive Coping loadings. chi2(28) = 123.5, reported p <.001, calculated p 5.8442e-14. Compatible.
- Positive Coping intercepts. chi2(28) = 217.25, reported p <.001, calculated p 3.5672e-31. Compatible.
- Negative Coping loadings. chi2(28) = 151.45, reported p <.001, calculated p 6.7499e-19. Compatible.
- Negative Coping intercepts. chi2(28) = 490.7, reported p <.001, calculated p 5.5249e-86. Compatible.
- Burnout*Engagement loadings. chi2(84) = 251.2, reported p <.001, calculated p 1.4321e-18. Compatible.
- Burnout*Engagement intercepts. chi2(84) = 1390.2, reported p <.001, calculated p 1.4053e-235. Compatible.

## Deterministic Forensic Verification

For chi-square tests I used the upper tail with the stated degrees of freedom. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The star key of Table 3 gives a bound of 0.001. I compared the reported change statistics with their own degrees of freedom. For the very large global statistics the upper-tail probability is below floating point resolution, sufficient for this bound. A small probability in an exact-fit test is evidence against exact fit. It is not evidence for a particular regression path.

For Table 4 I subtracted successive model totals within each section. Each line below concerns degrees of freedom.

- Gender loadings change in df. 4288 minus 4244 gives 44, compared with 44 in the change column.
- Gender intercepts change in df. 4332 minus 4288 gives 44, compared with 44 in the change column.
- Gender means change in df. 4351 minus 4332 gives 19, compared with 19 in the change column.
- Gender regressions change in df. 4364 minus 4351 gives 13, compared with 13 in the change column.
- Gender structural change in df. 4400 minus 4364 gives 36, compared with 45 in the change column.
- Area of Study loadings change in df. 8620 minus 8488 gives 132, compared with 132 in the change column.
- Area of Study intercepts change in df. 8752 minus 8620 gives 132, compared with 132 in the change column.
- Area of Study means change in df. 8809 minus 8752 gives 57, compared with 57 in the change column.
- Area of Study regressions change in df. 8848 minus 8809 gives 39, compared with 39 in the change column.
- Area of Study structural change in df. 8956 minus 8848 gives 108, compared with 108 in the change column.
- County/region loadings change in df. 17284 minus 16976 gives 308, compared with 308 in the change column.
- County/region intercepts change in df. 17592 minus 17284 gives 308, compared with 308 in the change column.

## Counterfactual Mechanism & Sensitivity Analysis

The gender comparison would reconcile if the last change were 36. Alternatively, a change of 45 with 4,364 as the previous value would imply a last total of 4,409. The row before the regressions model has 4,351 degrees of freedom, so the change from that baseline would be 49. Switching baselines therefore requires a separate explanation.

A single change in model degrees of freedom is inconsistent. The authors base their group comparisons on changes in fit indices. The discrepancy does not reverse their burnout and engagement conclusions.

## Falsification Checks & Alternative Explanations

The methods specify robust estimation and scaled statistics. I used the reported chi-square values themselves. I did not obtain a new probability by subtracting two scaled tests. The change in model degrees of freedom is a separate arithmetic comparison and is unaffected by scaling. The repeated symbols for squared multiple correlations in the model descriptions are variance summaries, not Pearson correlations paired with two degrees of freedom.

## Limitations & Scope of Verdict

The last gender comparison marks 52 with three stars. Table 4 gives no separate star key in the archived text. The robust difference test output would be needed to interpret this annotation. I did not assign an exact probability to it. I did not reproduce the latent scores, the country-specific path estimates, the mediation effects or the linked appendices. An intention to leave is distinct from an observed departure.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.

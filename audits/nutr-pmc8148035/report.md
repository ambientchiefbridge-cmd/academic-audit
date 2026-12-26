## Target Work & Canonical Source Anchors

The target is Conti et al., "Trans-ancestry genome-wide association meta-analysis of prostate cancer identifies new susceptibility loci and informs genetic risk prediction," Nature Genetics, 2021 (DOI 10.1038/s41588-020-00748-0; PubMed Central PMC8148035). The audit used the full text of the PMC version, including its two tables and the printed figure legends. Supplementary files were not retrieved, so the audit's anchors are the main text and the printed tables only.

Prior scrutiny was recorded from public indexes without reading its contents. Crossref and PubMed list a notice titled "Publisher Correction" (DOI 10.1038/s41588-021-00786-2) dated 2021-01-20. A PubPeer thread with one comment exists for the article, with last activity on 2026-09-06. The notice page returned a server error during the audit, and the PubPeer thread was not opened. The audit therefore makes no statement about what either source says, and the correction is recorded only as a publicly listed notice. Whether it changed the 49.5% figure is unknown; the finding applies to the PMC full text as retrieved.

## Audited Claims & Verbatim Quotes

Four groups of claims were examined. The first is Table 2, which reports odds ratios with 95% confidence intervals for genetic risk score (GRS) categories in four discovery and two replication groups. Fifty-two cells with confidence-interval widths above 0.05 were checked as odds ratios with a log-scale midpoint test. Two cells with narrower intervals were not sealed, because a midpoint test cannot separate them at two-decimal precision.

The second group is the text's percentages built from printed counts. The Results report 188 of 269 variants (69.9%) with larger effects in younger men, 71 variants (26.4%) with odds ratios above 1.10, 36 of 86 novel variants (41.9%) overlapping an eQTL signal, and 85,554 of 107,247 European-ancestry cases (79.8%). The figure legend reports 31 of 269 variants (11.5%) at P below 0.05. Each was run as a contingency check against the printed denominator.

The third group is the text's relative risks with intervals: 2.18 [95% CI 2.14-2.22] for African ancestry and 0.97 [95% CI 0.94-1.00] for Hispanic ancestry. The fourth is a text claim, "133 of the 269 lead variants (49.5%)" overlapping a significant eQTL signal, is the one discrepancy found. Its verbatim text is "We observed overlap with a significant eQTL signal for 133 of the 269 lead variants (49.5%) in one or more prostate tissue datasets."

## Deterministic Forensic Verification

Sixty checks were run. Fifty-nine reproduced within rounding: 52 Table 2 odds ratios, 2 text relative risks, and 5 count-percentage claims (188 of 269, 31 of 269, 71 of 269, 36 of 86, and 85,554 of 107,247). Each reproduced check records the printed inputs, the derived value, and the rounding interval used. One check failed, described next.

One check failed. 133 of 269 is 49.44%, which rounds to 49.4, not the printed 49.5. The kernel tested whether any integer denominator reproduces 49.5 from the count 133. None does: a denominator between about 268.4 and 268.97 would be needed, and no integer lies there. The alternative denominators 268 (49.6) and 270 (49.3) also fail to reproduce the printed value. The discrepancy is recorded as a finding with the severity tier for minor rounding. It is a one-digit difference in a single text percentage.

Two narrow cells in Table 2 (European discovery, 0-10% and 10-20% categories) and one narrow text interval (0.73, 0.71-0.76) are listed as inconclusive. The Table 1 counts reconcile by addition but carry no percentages, so they are listed as untested rather than as passes.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the chain the audit followed: printed counts and denominators are checked for percentage consistency, odds ratios and their limits are checked for log-scale midpoint consistency, and the one failing percentage is traced to its printed inputs. The diagram is at diagrams/mechanism.svg.

For the failing percentage, the sensitivity question is whether a different reading of the inputs would change the result. If the count were 133 and the denominator 269, the printed value would have to be 49.4. If the denominator were 268, the value would be 49.6. Neither reading yields 49.5, so the discrepancy is not an ambiguity in the paper's inputs. A transcription slip in the final digit is a possible explanation; the audit cannot determine it from the paper alone.

The Table 2 midpoint test was run with half-unit tolerance on the ratio and on both limits. The East Asian 70-80% odds ratio is printed as 1.8 with one decimal while its limits carry two, so that check uses one-decimal rounding; the midpoint of 1.42 and 2.39 is 1.84, which rounds to 1.8. Every wide cell's geometric midpoint falls within a rounding interval that overlaps the printed ratio. A ratio whose rounding interval did not overlap the midpoint interval would be flagged; none was.

## Falsification Checks & Alternative Explanations

Each count-percentage check was tested against alternative integer denominators to see whether another denominator would reproduce the printed value. For the 49.5% claim, the test found no integer denominator, which rules out a denominator typo in the paper's favor. For the other percentages, the printed denominator reproduced the printed value at the stated decimal, so no alternative was needed.

Ancestry-specific counts for the novel variants sum to 38 (32 European, 1 African, 5 East Asian), while the printed total is 36. This is consistent with "at least one ancestry" if some variants were significant in more than one group. The overlap explanation is recorded as explained, not as a discrepancy.

The abstract and Results report odds ratios of 5.06, 3.74, 11.65, 3.53 and 7.05. Each is identical to a printed Table 2 cell, so these are explained by identity rather than tested separately.

The methods section states that statistical tests were two-sided and that logistic regression adjusted for principal components, age and sub-study. No alternative interval method is disclosed in the main text, so the log-scale midpoint test was applied to the printed intervals.

## Limitations & Scope of Verdict

The verdict covers the main text, the two printed tables, and the printed figure legends. The supplementary tables were not retrieved, so the age-stratified results, the study-level inputs, and the interaction analyses are unavailable to this audit. Figure values exist only as plotted points and were not extracted. The FRR percentages (33.6, 38.5, 42.6, 43.2) and the 12.8-17.1% range are derived from rounded inputs and were not reproduced.

The prior-scrutiny entry records only public listings. Neither the correction notice nor the PubPeer comment was read, so nothing in this report should be read as a statement about their content.

The single sealed discrepancy is a one-digit rounding issue in a text percentage. It does not affect any estimate, odds ratio, or interval in the paper, and the headline impact is recorded as does_not_affect_headline.

![Mechanism diagram](diagrams/mechanism.svg)

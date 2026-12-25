# One confidence interval in the untreated group excludes its printed effect size

## Target Work & Canonical Source Anchors

Ramig and colleagues compared two intensive speech treatments with an untreated group in [a randomized trial of people with Parkinson’s disease](https://doi.org/10.1002/mds.27460). The question here concerns a single cell in [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261685/#mds27460-tbl-0003). Does the interval printed for the untreated group’s seven-month change on the Happy speech task include the standardized change beside it?

The archived article identifies this table as mds27460-tbl-0003. The source snapshot records the article and [trial registration](https://clinicaltrials.gov/study/NCT00123084). The calculation uses the printed article alone. It requires no assumption about participants who missed follow-up.

## Audited Claims & Verbatim Quotes

In the section headed “Change From Baseline to 7 Months”, the untreated column reads “UNTXPD (N = 20)”. The row labeled “Happy” pairs a mean change of −0.8 dB with a standard deviation of 2.5 dB. The bracketed entries give Cohen’s d of −0.34 and a 95% confidence interval from −0.18 to +0.77. Footnotes a and b identify the estimate and interval as measures of change within the same group. The three columns farther right compare different groups.

## Deterministic Forensic Verification

The lower endpoint exceeds the estimate by 0.16 standardized units. The proof uses the verifier’s point containment check. Its input field named beta holds the printed Cohen’s d solely for the comparison of three numbers. No regression coefficient, standard error, test statistic or fitted model is inferred.

![On a common scale, the untreated estimate lies 0.16 below the lower endpoint. The other two estimates lie inside their intervals.](diagrams/mechanism.svg)

As a check on column placement, the other two within-group estimates in this row fall inside their printed limits. The voice group has 1.00 within 0.50 to 1.50. The articulation group has −0.30 within −0.77 to 0.19. Across six tasks, two visits and six estimates per task and visit, the untreated Happy entry is the sole exception among 72 pairs. The attached proof checks the three within-group entries in this row. The wider screen is descriptive.

## Counterfactual Mechanism & Sensitivity Analysis

Even allowing half a unit in the last decimal place for both numbers, the highest plausible estimate is −0.335 and the lowest plausible lower endpoint is −0.185. They remain at least 0.15 apart. Holding the estimate and upper limit fixed, the lower endpoint would need to move down by at least 0.16 at printed precision to include the estimate. That boundary illustrates the size of the gap. It does not identify the correct limit.

Any such downward adjustment alone would preserve the interval’s inclusion of zero. It would also leave the printed seven-month Happy mean changes untouched. The voice group gained 1.9 dB and the untreated group lost 0.8 dB, a difference of 2.7 dB. Their separate between-group effect size is 1.20 with limits of 0.51 and 1.84. Changing the displayed within-group interval alone would leave that comparison intact.

## Falsification Checks & Alternative Explanations

The archived manuscript, published XML and [typeset PDF on page 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC6261685/pdf/#page=10) agree on the signs and order of the fields. At this visit the untreated group contributes 20 participants, compared with 22 at baseline. Using the printed change and its standard deviation gives −0.8 divided by 2.5, or −0.32. Multiplying by 20/19 gives approximately −0.337, which rounds to the reported −0.34. This is a numerical illustration. The paper does not specify that adjustment.

Some interval methods can exclude a point estimate. The methods identify Cohen’s d but do not give the exact interval algorithm. Conventional paired noncentral t calculations also fail to reproduce many other printed limits. Those differences are insufficient evidence of additional errors. A transcription issue or a different estimation procedure remains possible.

## Limitations & Scope of Verdict

The finding establishes only that the displayed estimate falls outside the displayed interval. The authors’ original output would help distinguish an unusual interval procedure from a reporting error. This audit supplies no replacement endpoints and does not reconstruct the repeated-measures model.

The registry describes a broader project that included questionnaire respondents and communication partners. Its final recording was scheduled six months after treatment, consistent with seven months from baseline after one month of therapy. Separate reports address [intelligibility](https://pmc.ncbi.nlm.nih.gov/articles/PMC7327886/) and [brain imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC8996348/). The audit draws no finding about outcome selection or enrollment.

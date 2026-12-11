# Audit Report: The dynamics of men's cooperation and social status in a small-scale society.

- Work ID: `appl-pmc6710581`
- Track: `applied-econ`
- DOI: `10.1098/rspb.2019.1367`
- PMCID: `PMC6710581`
- Journal: Proceedings. Biological sciences

## Target Work & Canonical Source Anchors

The target is a 2019 article by von Rueden, Redhead, O'Gorman, Kaplan and Gurven that reports a three-wave longitudinal social network analysis of men in one Tsimane village in Bolivia. The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 hash in `source_snapshot.json`. The study records nominations of food sharing or labour assistance among adult men over the previous six months, with waves in 2009, 2014 and 2017. Status is a combined peer-rating score. The analysed sample is restricted to men present in at least two waves.

The coefficient table is Table 1, a network-behaviour coevolutionary stochastic actor-oriented model (SAOM). The article reports, for each parameter, a point estimate (beta), a standard error, a two-sided p-value, and an odds ratio with a 95% interval. Of the 24 rows that carry an odds ratio, 6 report p-values below 0.001 and 18 report a numeric p-value. The text states the analysed sample sizes as 60, 74 and 70 men, which the audit reads as printed values in the table header. Their mean is 68, matching the printed "ave. n = 68" in the Methods. The full-population sizes of 72, 78 and 89 have a mean of 79.67, which is consistent with the printed "ave. n = 80" in the Introduction.

## Audited Claims & Verbatim Quotes

The audit checks the internal consistency of the printed Table 1 for four rows that the Results text interprets directly. The first is the status in-degree row, quoted as "status in-degree 0.06 0.03 0.038 1.06 (1.00, 1.13)". The second is the status out-degree row, quoted as "status out-degree 0.11 0.05 0.013 1.12 (1.02, 1.22)". The third is the status average alter row, quoted as "status average alter 0.19 0.09 0.037 1.20 (1.01, 1.43)". The fourth is the log age similarity row, quoted as "log age similarity -0.53 0.24 0.029 0.59 (0.36, 0.95)". The Results text describes the first two as status increasing the odds of being nominated and of nominating others, the third as the network-influence effect, and the fourth as a 41% lower likelihood of partnerships between men of similar age.

The Methods sentence on the analysis restriction is quoted as "Our analysis was necessarily restricted to those men present in at least two time waves (ave. n = 68)". The convergence statement is quoted as "The model had good convergence, with an overall maximum convergence t-ratio of 0.13 and individual parameter t-ratios less than 0.10". The Figure 2 caption, which prints an average degree and a density for each wave, is quoted as "( a ) 2009 ( n = 60; ave. degree = 7.80; density = 0.087)" and is read from the caption text, not from the image.

## Deterministic Forensic Verification

Four `regression_consistency` checks were run with the printed beta, standard error and p-value of each row. Each check recomputes z = beta / SE and the two-sided normal p-value. The rounding box for each printed value is taken as plus or minus 0.005 for two-decimal values, so the implied p-value is a range rather than a point. Those four checks returned the following results.

The status in-degree row gives z = 2.000 and p = 0.0455 from the printed values. The printed p of 0.038 lies inside the rounding-derived range of 0.009 to 0.116. The status out-degree row gives z = 2.200 and p = 0.028, with a rounding range of 0.011 to 0.056 that contains the printed 0.013. The status average alter row gives z = 2.111 and p = 0.035, with a rounding range of 0.022 to 0.052 that contains the printed 0.037. The log age similarity row gives z = -2.208 and p = 0.027, with a rounding range of 0.023 to 0.032 that contains the printed 0.029.

Beyond these four checks, a wider pass was run on the whole table. For all 24 odds ratios, exp(beta) was compared with the printed odds ratio, and exp(beta minus or plus 1.96 SE) was compared with both printed interval endpoints, using the rounding box of beta and SE. All 24 odds ratios and all 48 interval endpoints fall inside their rounding-derived ranges. For the 18 rows with a numeric p-value, the printed p falls inside the rounding-derived range in every case. For the 6 rows printed as below 0.001, the derived |z| values are between 4.75 and 14.3, which is consistent with the printed threshold.

Values in this section are classified as follows. The beta, SE, p-value, odds ratio and interval endpoints are printed in the article. The z values, two-sided p-values, exponentiated odds ratios, rounding ranges and thresholds are derived by the audit from those printed values. No figure image was used to obtain any number in this section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarises the mechanism the article proposes and the parameter rows that the audit tests. Status and cooperation ties are treated as co-evolving quantities. Under the model, a higher average status among a man's cooperation partners is associated with a rise in his own status, which is the network-influence effect.

For sensitivity, the audit computed the coefficient size at which each row would cross a two-sided p of 0.05, holding the printed SE fixed. For the status in-degree row (SE 0.03), that threshold is beta of 0.059, against a printed beta of 0.06. For the status out-degree row (SE 0.05), it is 0.098, against a printed 0.11. For the status average alter row (SE 0.09), it is 0.176, against a printed 0.19. For the log age similarity row (SE 0.24), it is an absolute beta of 0.470, against a printed 0.53. These thresholds are derived values. They show that the status in-degree estimate sits close to the 0.05 boundary at its printed SE, which is the reason its p-value is the least separated from 0.05 among the four rows.

The counterfactual question for each row is therefore which printed value would have produced a different verdict at the 0.05 level. In each case the printed estimate is on the side of the threshold reported by the article. No alternative value is asserted as the true value.

## Falsification Checks & Alternative Explanations

The principal alternative to a rounding explanation is that the printed p-values were computed by a test other than the Wald z-test implied by beta and SE. The audit cannot rule this out from the article text alone, because the estimation output that produced the table was not retrieved and the supplementary material was not available. The four checks tested the z-test consistency only, and the 18 numeric p-values all fall inside the z-test rounding ranges, which is the reason the audit regards the Wald interpretation as consistent with the printed table.

A second alternative is that the odds ratios were computed from unrounded coefficients that differ from the printed ones by more than rounding. The 24 odds ratios and 48 interval endpoints all fall inside the rounding ranges, so this alternative is not needed to explain the printed values.

A third alternative concerns the Figure 2 caption. The printed average degree and density for each wave do not reproduce under the standard directed-network density definition, density = average degree / (n - 1). For 2009, 7.80 / 59 = 0.132, against a printed 0.087. For 2014, 3.39 / 73 = 0.046, against a printed 0.044. For 2017, 6.02 / 69 = 0.087, against a printed 0.072. The caption does not state the basis for these values. This gap is reported as a discrepancy and is not counted as a defect, because the basis could differ from the standard definition and the adjacency matrices were not available to the audit.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and applies only to the internal arithmetic of the printed Table 1 and the Methods statements listed above. The audit did not re-estimate the SAOM, did not access the data repository named in the article (github.com/danielRedhead/dynamics-cooperation-status-analysis), and did not access the electronic supplementary material. It therefore makes no claim that the coefficients would reproduce from the underlying network data.

The rounding ranges are wide for small standard errors printed to two decimals, so the p-value checks confirm consistency within those ranges rather than a precise match. The article's substantive interpretations, including the network-influence conclusion and the cross-sectional ERGM results reported in the supplement, are outside the scope of these checks. The cross-sectional coefficients from the second community were not available in the main text and were not tested.

No finding is asserted. The Figure 2 density discrepancy is reported for review and is not a verdict-bearing defect.

# Audit Report: Comparative Effectiveness Research of Disease-Modifying Therapies for the Management of Multiple Sclerosis: Analysis of a Large Health Insurance Claims Database.

- Work ID: `appl-pmc5447557`
- Track: `applied-econ`
- DOI: `10.1007/s40120-017-0064-x`
- PMCID: `PMC5447557`
- Journal: Neurology and therapy

## Target Work & Canonical Source Anchors

- `pmc_pmc5447557` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5447557&retmode=xml` (SHA-256: `2b47aa4ef5e03c8b143b6aaecf2170d0f972664c9e95ae44b2d98b582dc9cd03`)

The target is a retrospective comparative-effectiveness study published in 2017 in Neurology and Therapy. It uses de-identified US commercial insurance claims (Truven MarketScan, claims from 2012 to 2014) and compares relapse rates after starting one of five disease-modifying therapies for relapsing multiple sclerosis in 2013: dimethyl fumarate (DMF, n = 3352), interferon beta (IFN-beta, n = 884), glatiramer acetate (GA, n = 1057), teriflunomide (n = 500) and fingolimod (n = 579). The printed total is N = 6372. The primary estimates are adjusted incidence rate ratios (IRRs) relative to DMF from Poisson and negative binomial regression. The paper states that the funder was Biogen and that the claims data are not publicly available.

The canonical anchor is the JATS XML of the article as cached from PubMed Central. The article's supplementary file (Supplementary material 1, DOCX) is listed by the article but was not downloaded, so Tables S1 to S4 were not examined. The three result figures (Figures 2 to 4) were not retrieved, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The paper prints one table (Table 1, baseline characteristics by cohort), four result figures, and numerical results in the abstract and the Results text. The audited claims are the following.

1. Cohort size and cohort shares. The Results state: "A total of 6372 patients with MS meeting the inclusion criteria were identified" and "Of this cohort, 52.6% of patients initiated DMF, 13.9% initiated IFNβ, 16.6% initiated GA, 7.8% initiated teriflunomide, and 9.1% initiated fingolimod." The Table 1 column headers print n = 3352, 884, 1057, 500 and 579.
2. Adjusted IRRs with 95% confidence intervals, Poisson model, as printed in the abstract and Results: IFN-beta 1.27 (1.10–1.46), GA 1.34 (1.17–1.53), teriflunomide 1.23 (1.05–1.45), fingolimod 1.03 (0.88–1.21).
3. Adjusted IRRs, negative binomial model, as printed in the Results: fingolimod 1.02 (0.85–1.23), IFN-beta 1.28 (1.08–1.51), GA 1.32 (1.13–1.55), teriflunomide 1.21 (1.00–1.47).
4. Table 1 mean (SD) age and Charlson index by cohort, with the printed significance flags against DMF. The Results text repeats the age range "43.5 (10.4) years for GA to 49.6 (8.9) years for teriflunomide", which matches the table.
5. Unadjusted annualized relapse rate (ARR) reductions: "0.129 (30.4%) reduction" for DMF and "0.135 (30.5%) reduction" for fingolimod in the year after initiation.

Each printed value in claims 1 to 3 was taken from the cached XML with the verification tool, so the quotes match the source text. The en dashes in the confidence intervals are the source characters.

## Deterministic Forensic Verification

Nine checks were run and all nine were sealed as passing (REPRODUCED_CLEAN). Each check is a recomputation from printed values only. Printed values are the cohort sizes, the cohort percentages and the IRRs with their intervals. Derived values are marked as computed below.

**Check 1, cohort shares (contingency, one row).** The five printed cohort sizes sum to 6372 (computed: 3352 + 884 + 1057 + 500 + 579 = 6372), which is the printed total. Each printed share is reproduced at one decimal:

- DMF: 3352 / 6372 = 52.61% (computed), printed 52.6%; the count window that prints this share is 3349 to 3354 (computed).
- IFN-beta: 884 / 6372 = 13.87% (computed), printed 13.9%; the count window that prints this share is 883 to 888 (computed).
- GA: 1057 / 6372 = 16.59% (computed), printed 16.6%; the count window that prints this share is 1055 to 1060 (computed).
- teriflunomide: 500 / 6372 = 7.85% (computed), printed 7.8%; the count window that prints this share is 494 to 500 (computed).
- fingolimod: 579 / 6372 = 9.09% (computed), printed 9.1%; the count window that prints this share is 577 to 583 (computed).

**Checks 2 to 9, adjusted IRR interval midpoints (log-ratio midpoint).** For a Wald-type interval on the log scale, the ratio should equal the geometric mean of its limits to the printed precision. The geometric midpoints are:

- Poisson, IFN-beta: 1.27 (1.10–1.46); geometric midpoint 1.2673 (computed), rounds to 1.27, difference from printed -0.0027 (computed), tolerance 0.005.
- Poisson, GA: 1.34 (1.17–1.53); geometric midpoint 1.3379 (computed), rounds to 1.34, difference from printed -0.0021 (computed), tolerance 0.005.
- Poisson, teriflunomide: 1.23 (1.05–1.45); geometric midpoint 1.2339 (computed), rounds to 1.23, difference from printed 0.0039 (computed), tolerance 0.005.
- Poisson, fingolimod: 1.03 (0.88–1.21); geometric midpoint 1.0319 (computed), rounds to 1.03, difference from printed 0.0019 (computed), tolerance 0.005.
- negative binomial, fingolimod: 1.02 (0.85–1.23); geometric midpoint 1.0225 (computed), rounds to 1.02, difference from printed 0.0025 (computed), tolerance 0.005.
- negative binomial, IFN-beta: 1.28 (1.08–1.51); geometric midpoint 1.2770 (computed), rounds to 1.28, difference from printed -0.0030 (computed), tolerance 0.005.
- negative binomial, GA: 1.32 (1.13–1.55); geometric midpoint 1.3234 (computed), rounds to 1.32, difference from printed 0.0034 (computed), tolerance 0.005.
- negative binomial, teriflunomide: 1.21 (1.00–1.47); geometric midpoint 1.2124 (computed), rounds to 1.21, difference from printed 0.0024 (computed), tolerance 0.005.

All eight midpoints lie within the half-unit tolerance of the printed ratio. The paper does not name the interval method, so a pass here assumes a symmetric log-scale interval. These checks test internal consistency of each interval with its ratio only; the paper prints no p values for these ratios, so no p value was tested.

**Table 1 values not sealed.** The region, prior-relapse, MS-symptom, sex and prior-DMT percentages were not sealed. No counts are printed for these rows, and at the cohort sizes shown (500 to 3352) a one-decimal percentage is consistent with many integer counts, so no kernel check can test it. The percentages in each block were summed. The region rows sum to 100.0 (DMF), 99.9 (IFN-beta), 100.0 (GA), 100.0 (teriflunomide) and 100.1 (fingolimod), and the prior-relapse rows sum to 99.9, 100.1, 100.0, 100.0 and 100.0 (all computed). These sums are within the rounding allowance of one-decimal values across three to five categories.

**Table 1 age flags, recomputed by hand and not sealed.** Welch t statistics for each cohort against DMF, from the printed means, SDs and cohort sizes (computed): IFN-beta -7.75, GA -8.86, teriflunomide 6.72, fingolimod -6.42. All four exceed 6 in absolute value, consistent with the printed significance flags. The paper names Student t tests, not Welch tests, and prints no p value that a named test would reproduce, so this was not sealed.

**Unadjusted ARR reductions, not sealed.** The pre-period ARR for DMF and fingolimod is not printed in the text. Combining each printed reduction with its printed percentage gives an implied pre-period ARR of 0.424 for DMF and 0.443 for fingolimod, and implied post-period values of 0.295 and 0.308 (all computed). These are consistent with the printed post-period range (0.30 for DMF) and the printed pre-period range (0.31 to 0.44), but the figure images that show the pre- and post-period values were not retrieved, so no check was sealed.

**Relapse distribution against ARR, not sealed.** The printed prior-relapse percentages give a lower bound on the pre-period ARR, when the "2 or more" category is counted as 2 (computed): DMF 0.384, IFN-beta 0.353, GA 0.288, teriflunomide 0.362 and fingolimod 0.411. The printed pre-period ARRs (0.31 for GA, 0.44 for fingolimod) are not below these bounds. This is a bound, not a test.

**Rows near a threshold.**

- Negative binomial, teriflunomide, 1.21 (1.00–1.47). The lower limit is printed as 1.00, so the interval touches 1. The implied Wald p value is 0.052 (computed), with a range of 0.043 to 0.063 over the half-unit rounding of the three printed values (computed). The text describes the negative binomial results as "similar" to the Poisson results, while the Poisson teriflunomide interval (1.05–1.45, implied p 0.012, range 0.009 to 0.016, computed) excludes 1. This is a comparison of two models rather than a failed check.
- Poisson, fingolimod, 1.03 (0.88–1.21). The implied Wald p value is 0.72 (computed; range 0.66 to 0.77). It is far from the threshold; it is listed because the Discussion treats the fingolimod ratio as a comparator result.

Counts of rows: 9 rows run (1 contingency check covering five cohort rows, 8 IRR midpoint checks), 9 sealed, 0 failures sealed as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two inputs that were recomputed (cohort sizes and printed shares; printed IRRs and intervals) and the check that each feeds.

For the cohort shares, the printed one-decimal values reproduce from the printed cohort sizes over the printed total. Each share pins the cohort count to a window of about 6 to 7 patients, given the total of 6372 (computed in Check 1). A count outside its window would print a different share, so the reported counts and the total are consistent with each other. The paper prints no alternative total, and none of the claims in the text depends on another denominator.

For the IRRs, the midpoint test has a tolerance of 0.005 on the printed ratio. The largest deviation among the eight checks is 0.0039 for the Poisson teriflunomide ratio (computed). Had the interval been asymmetric (for example, a profile-likelihood interval), the geometric midpoint would not reproduce the ratio; the paper does not state the interval method, so this possibility was not excluded by the check. The check passes under the symmetric assumption, and no printed value is contradicted under either reading.

What value would have reproduced a printed figure is not applicable here, because no printed value failed a check.

## Falsification Checks & Alternative Explanations

Each sealed check carried its required falsification field, a methods quote. For the cohort-share check, the quote is "Percentages were presented for categorical measures and mean and standard deviation (SD) for continuous measures". For the IRR midpoint checks, the quote is "The adjusted incidence rate ratios (IRRs) for relapse relative to the DMF cohort are presented with the associated 95% confidence interval (CI)".

Alternative explanations considered for the passing checks:

- A different cohort total for the shares. The paper prints one total (6372) in the abstract, the Methods description of the cohort and the Results. No alternative denominator is printed, so none was substituted.
- An asymmetric interval (profile likelihood or bootstrap) for the IRRs. The paper does not state the interval method. If it were asymmetric, the midpoint check would be expected to deviate, and none deviates by more than the tolerance, so the symmetric reading is consistent with every printed IRR.
- A different model for the intervals in the negative binomial rows. The negative binomial IRRs were checked with the same midpoint rule, and all four pass.
- Rounding. Each midpoint deviation is within half a unit of the second decimal, so rounding alone accounts for the deviations.

Alternative explanations that could not be tested from the printed values:

- The paper's statement that fingolimod is superior to teriflunomide (Discussion) is not tested. The paper reports every comparator only against DMF, and no fingolimod-versus-teriflunomide contrast is printed. The printed ratios (fingolimod 1.03, teriflunomide 1.23, both relative to DMF) do not by themselves give that contrast without a covariance term, which is not printed.
- The statement that the negative binomial estimates are "similar" to the Poisson estimates rests on the printed intervals. The teriflunomide negative binomial interval touches 1.00 (see the rows near a threshold above). Whether that difference matters to the conclusion is an interpretive question and is not a kernel check.
- The claim that relapse rates were higher for IFN-beta and GA relative to DMF is consistent with the printed ratios, but the paper's interpretation that differences reflect treatment effectiveness depends on adjustment for variables that claims data do not contain, as the paper itself notes. That is outside what a recomputation can test.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the nine checks listed above. It covers the cohort sizes and shares, and the eight adjusted IRRs with their intervals, as printed in the abstract and Results. It does not cover Table 1 percentages (not testable from printed values), the Table 1 p values (no test statistics printed), the adherence and age subgroup results (printed only in Table S4 and Figure 4), the sensitivity analyses (described as data not shown), the unadjusted ARR figures (Figure 2), or any claim in the Discussion beyond the printed IRRs.

The supplementary material (Supplementary material 1, DOCX) was not downloaded, so Tables S1 to S4 were not examined. The result figures were not retrieved. Claims that rely on either source are recorded in the examination inventory as unavailable.

The paper states that its claims data are licensed from a third party and are not publicly available, so the underlying patient-level data were not examined and no rerun of the regressions was possible. The reported IRRs were not refitted.

The paper's limitations are stated in its own Discussion: claims data lack disability, MS severity and imaging information, and relapses are identified by a claims algorithm with a published positive predictive value of 67.3%. Those limitations bear on the interpretation of the IRRs and are outside the scope of this verdict, which concerns only whether the printed numbers are internally consistent.

# Audit Report: The Relationship Between Social Vulnerability and COVID-19 Incidence Among Louisiana Census Tracts

- Work ID: `nutr-pmc7856141`
- Track: `nutrition-epi`
- DOI: `10.3389/fpubh.2020.617976`
- PMCID: `PMC7856141`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc7856141` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7856141&retmode=xml` (SHA-256: `17fac7bd0dc0f08e4c6c3c2f89af802d9e38a9bfd5c890c80b9e642413f811ca`)

The target study is a cross-sectional analysis of 1,105 Louisiana census tracts. The outcome is COVID-19 cumulative incidence from March 9 to August 24, 2020, modelled with negative binomial regression and reported as relative risks (RR) with 95% confidence intervals. The exposure is the CDC Social Vulnerability Index (SVI), overall and by four subthemes. The cached source contains two tables: Table 1 (descriptive statistics) and Table 2 (crude and adjusted relative risks). No supplementary files were in the cached source, and supplements were not retrieved.

## Audited Claims & Verbatim Quotes

Three Results-text statements disagree with Table 2 at the level of confidence limits. Each is quoted verbatim from the cached JATS source.

1. Results, subtheme 3 (crude): "had the strongest relationship with COVID-19 incidence (cRR: 1.60, 95% CI: 1.48-1.74)". Table 2, crude column, Theme 3 row: "Theme 3- Minority & Language 1.60 (1.48-1.70)".
2. Results, subtheme 3 (adjusted): "(aRR: 1.36, 95% CI: 1.12-1.49) after adjusting for the other SVI subthemes and population density". Table 2, Model 2 column, Theme 3 row: "1.36 (1.24-1.49)".
3. Results, subtheme 2 (adjusted): "(aRR: 1.24, 95% CI: 1.12-1.26; aRR: 1.21, 95% CI: 1.10-1.32, respectively)". Table 2, Model 2 column, Theme 2 row: "1.24 (1.12-1.36)".

The abstract states the overall adjusted RR as "adjusted RR: 1.52, 95% CI: 1.41-1.65". Table 2 Model 1 gives 1.52 (1.41-1.65), which matches.

## Deterministic Forensic Verification

Every estimate quoted in the Results text with a confidence interval was compared with its Table 2 cell using the matched-claim comparison. That comparison requires identical endpoint, period, population, adjustment, scale and unit, and tolerates two half-units at the printed precision (0.01 in total for two decimals). Eight text-to-table pairs were compared. Five match: the overall crude and adjusted estimates, the population density crude estimate, and the Model 2 estimates for subtheme 1 (0.97, 0.87-1.09) and subtheme 4 (1.21, 1.10-1.32). Three do not match on at least one limit: subtheme 3 crude (upper limit 1.74 in text, 1.70 in table), subtheme 3 adjusted (lower limit 1.12 in text, 1.24 in table), and subtheme 2 adjusted (upper limit 1.26 in text, 1.36 in table).

The subtheme 3 adjusted lower limit is the one sealed check (chk-1). It binds the point estimate and the lower limit on both sides. The other two mismatches each depend on an upper limit. In this source, every upper limit in those ranges follows a hyphen, and the binding rule cannot bind a number in that position, so those rows are listed unsealed as "hyphen range, cannot be bound". They were still evaluated: the subtheme 3 crude upper-limit comparison and the subtheme 2 adjusted upper-limit comparison both fail the matched tolerance.

The 13 printed estimates in Table 2 were also tested for log-scale symmetry about the printed point estimate, using the ratio-interval kernel with ratio kind RR. All 13 table cells pass the kernel. The two text intervals with an upper limit after a hyphen (subtheme 3 adjusted 1.36 (1.12-1.49) and subtheme 2 adjusted 1.24 (1.12-1.26)) return RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY when evaluated on their own. Both are listed unsealed for the same binding reason.

Rows run: 8 text-to-table comparisons, 13 table cells for the log-scale test, and 2 text intervals for the log-scale test. Rows sealed: 1 (chk-1). Rows listed unsealed with a kernel result that fails: 4 (subtheme 3 crude matched, subtheme 2 adjusted matched, and the two text log-scale tests). Rows near a threshold: the Table 2 subtheme 3 crude cell (kernel asymmetry z 0.245, but the strict printed-precision ranges do not overlap: midpoint 1.581-1.591 against estimate 1.595-1.605), and the Table 2 Model 2 density cell (kernel z 0.666; midpoint range 1.0440-1.0450 touches the estimate's lower bound). The kernel passes both, so neither is sealed. They are inconclusive in the examination inventory.

Descriptive statistics in the Results text were compared with Table 1 by reading. The mean cumulative incidence (26.1, SD 11.3), poverty (21.4%, SD 12.8), income ($26,643, SD $12,280), age 65 and older (15.1%, SD 5.2) and minority share (45.1%, SD 28.9) agree. Tract-level data are not printed, so these means and SDs cannot be recomputed. The exclusion arithmetic (1,105 analysed, 43 excluded, so 1,148 in total) gives 96.25% for the analysed share, which rounds to the printed 96.3%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed text and table values were used as given. Derived values are computed from them: the difference between each pair of limits, the log-scale midpoint of each interval (square root of lower times upper), and the standard error on the log scale implied by a 95% interval (the difference of the log limits divided by 3.92). Rounding bounds were applied to each printed number by plus or minus half a unit in its last printed decimal.

For the sealed check (chk-1), the table's own Model 2 interval implies a 95% lower limit of 1.24 (1.36 times exp of minus 1.96 times 0.04685, which equals 1.241), matching the table. A lower limit of 1.12 would require a z value of 4.14 for the same estimate, which is not a 95% interval. The text's interval has a log-scale midpoint of 1.292 (rounding range 1.287 to 1.297), which does not reach the printed estimate's range (1.355 to 1.365).

For the subtheme 3 crude upper limit (unsealed), the text's 1.74 corresponds to a z value of 2.37 on the table's own log-scale standard error, which is about 98% coverage; the paper states 95%. For the subtheme 2 adjusted upper limit (unsealed), the table's interval implies a 95% upper limit of 1.37 (1.366 before rounding). The text's 1.26 would correspond to a z value of 0.32, or about 25% coverage.

The paper does not establish which printed value is correct. Each text limit is inconsistent either with the table at the stated 95% level or with the text's own point estimate. Matching the table requires the text to read 1.70, 1.24 and 1.36 in the three places; matching the text requires the table to read 1.74, 1.12 and 1.26. The overall adjusted estimate that headlines the abstract is not affected.

## Falsification Checks & Alternative Explanations

The sealed check was rerun under the alternatives the paper does not rule out: a different interval level, a different adjustment or model, and rounding. A different level cannot reproduce the printed limit in the sealed check at a standard coverage, as shown above. The Model 1 column contains no subtheme terms, so it cannot be the source of the subtheme values. The matched tolerance (0.01 in total) is far smaller than the lower-limit gap (0.12).

The log-scale checks were also rerun with the asymmetric-interval flag set. With that flag, the kernel returns REPRODUCED_CLEAN for both text intervals. The paper does not disclose an asymmetric method; the Methods describe Wald-type 95% intervals from negative binomial regression; and the Table 2 cells from the same models pass the symmetric test. The rerun is recorded as a sensitivity result only. Those two checks are unsealed for binding reasons, not on the strength of this rerun.

No alternative was found that clears the sealed check. Benign explanations considered and set aside: a different denominator (not applicable to ratio intervals), a footnote explaining a subgroup (none applies to these estimates), and unstated degrees of freedom (not applicable to these interval comparisons). Table 1 contains no interval estimates, so it cannot explain the text-to-table differences.

## Limitations & Scope of Verdict

This audit is limited to the printed values in the cached JATS full text and the two printed tables. Tract-level counts, regression output and supplementary material were not available, so the table cells cannot be recomputed from data. Only their internal consistency, their agreement with the text and their interval arithmetic were tested. The descriptive statistics in Table 1 cannot be recomputed. External figures in the introduction and discussion (case counts, mortality rates, a population change, and a literature estimate of an adjusted RR) were not checked against external sources.

The verdict is FINDING_CONFIRMED on one sealed check at tier 2, which does not affect the headline overall estimate. Three further mismatches in the Results text are documented above and are unsealed because their source positions cannot be bound (hyphen range, cannot be bound). The findings concern printed values only. They do not establish the cause of any difference.

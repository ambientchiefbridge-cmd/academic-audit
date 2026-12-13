# Audit Report: Divergent effects of brief contemplative practices in response to an acute stressor: A randomized controlled trial of brief breath awareness, loving-kindness, gratitude or an attention control practice.

- Work ID: `psyc-pmc6291192`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0207765`
- PMCID: `PMC6291192`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2018 randomized controlled trial in PLOS ONE comparing four brief practices (breath awareness, loving-kindness, gratitude, and an attention control practice) in relation to an acute cold-pressor stressor. The canonical sources are the PMC JATS XML record (`pmc_pmc6291192`, SHA-256 recorded in `source_snapshot.json`) and the ClinicalTrials.gov record NCT02214264 (`ctgov_nct02214264`). The audit used only the cached JATS full text and the Table 1 text that the JATS file carries.

The Power analyses paragraph prints a final sample of N = 156. The planned sample was 350, and the study states that an unanticipated problem reduced the study duration by about 30 percent. The Table 1 header prints group sizes of n = 42 (loving-kindness), n = 34 (breath awareness), n = 41 (gratitude), and n = 39 (control). The sum of these printed group sizes is 156, which is derived and agrees with the printed total. No figure image was read for any value in this report. Every number below is either printed in the article text or table, or derived by the audit from printed values.

The study describes a data deposit on the Open Science Framework. No supplementary file was retrieved, and no value from the deposit is used here.

## Audited Claims & Verbatim Quotes

Two claims were selected for deterministic recomputation because each one is stated with enough printed values to recompute it without assumptions beyond the printed ones.

The first claim is the test-retest reliability statement in the Methods. The printed text reads "Test-retest reliability in this sample was high, r(155) = .856, p < .001." The printed statistic, degrees of freedom, and bound are all in the same sentence.

The second claim is the time-donation result in the Results. The printed text states that loving-kindness participants were the most likely to donate time (73.81%) and that gratitude participants were the least likely (51.22%). The text also prints breath awareness at 70.59% and control at 56.41%, and it prints odds ratios of 2.68, 2.29, and 2.25 for three comparisons.

## Deterministic Forensic Verification

Check chk-1 applies the `nhst` kernel to the printed correlation r = .856 with 155 degrees of freedom and the printed bound p < .001. The two-tailed p value derived from r and df is about 3e-46. This is derived, not printed. The derived value satisfies the printed bound, so the check reproduces.

Check chk-2 applies the `contingency` kernel to four printed percentages. The donor counts are derived, not printed: for each group, the derived count is the integer that reproduces the printed percentage for the printed group size. The derived counts are 31 of 42 (loving-kindness, 73.81%), 24 of 34 (breath awareness, 70.59%), 21 of 41 (gratitude, 51.22%), and 22 of 39 (control, 56.41%). Each derived percentage rounds to its printed value at two decimals. The derived non-donor counts (11, 10, 20, and 17) complete the rows.

The same derived counts give the odds ratios that the text prints. The loving-kindness versus gratitude odds ratio is derived as 2.684, which rounds to the printed 2.68, and its derived Wald 95 percent interval is about 1.069 to 6.741, which rounds to the printed 1.07 to 6.74. The breath awareness versus gratitude odds ratio is derived as 2.286, which rounds to the printed 2.29, with a derived interval of about 0.876 to 5.962 (printed 0.88 to 5.96). The combined comparison of loving-kindness and breath awareness against gratitude and control is derived as 2.254, which rounds to the printed 2.25, with a derived interval of about 1.156 to 4.394 (printed 1.16 to 4.39). The printed p values attached to these odds ratios are labeled as corrected, and they were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the two checks connect printed group sizes, printed percentages, and derived counts. The percentage check is sensitive to the count. For the loving-kindness group, a count of 30 would give 71.43 percent and a count of 32 would give 76.19 percent. Neither value is printed, so the derived count of 31 is the only integer consistent with the printed 73.81 percent at the printed denominator of 42. The same reasoning fixes the other three counts. The rounding window for a printed value of 73.81 is from 73.805 to 73.815, and the derived value 73.8095 falls inside that window.

For the odds ratios, the printed point estimate of 2.68 has a rounding window from 2.675 to 2.685. The derived value of 2.684 falls inside that window, but close to its upper edge, so the reproduction depends on the derived counts being exactly right. The counts were fixed by the printed percentages, so this dependence does not add a free parameter.

For the correlation check, the rounding bound on the printed statistic is not the binding constraint. The derived p value is many orders of magnitude below 0.001, so the printed bound holds for any plausible rounding of r between .8555 and .8565.

The sensitivity analysis therefore finds that the printed values of both checks are internally consistent under the derived counts. No alternative denominator was tested because the printed group sizes and the printed percentages agree at the printed denominators.

## Falsification Checks & Alternative Explanations

Two alternative explanations were considered for the reproduction, and neither changes the verdict. The first is that the printed percentages were computed on a denominator other than the printed group sizes. The check used the printed group sizes, and every printed percentage matched that denominator, so the alternative was not needed to explain any value. The second is that a different sample was used for the donation outcome. The printed text does not state a different denominator for that outcome, so the audit did not assume one.

The methods statement "All tests were two-tailed" is the methods quote for chk-1. The quote used for chk-2 is a Results sentence that names the chi-square tests for the donation comparison, because the paper does not print a separate methods sentence for that test. The exact form of the test (for example, whether a continuity correction was used) is not stated, so the audit does not claim a specific chi-square p value for that comparison.

Several other printed statistics were recomputed and are not counted as findings. They are listed here as discrepancies that the audit saw but did not count.

First, the uncorrected t-test p values in the text drift from their exact values by small amounts. For example, the printed t(75) = 1.46, p = .147 has an exact two-tailed p of about .148, and the printed t(74) = 2.51, p = .013 has an exact p of about .014. Most of the drifts are under 0.2 of a percentage point, and some are larger, such as the printed t(69) = 1.91, p = .056 with an exact p of about .060. In every such case both the printed and exact values fall on the same side of .05, so none changes a significance decision. The drift could reflect a degrees-of-freedom convention that the paper does not state, so it is not counted.

Second, the printed t(63) = 2.46, p = .06 has an exact two-tailed p of about .017, which would be significant at .05. The same sentence is marked as corrected, and the paper states that a false discovery rate correction was applied to the post-hoc tests. The full family of tests for that correction is not reported, so the corrected p cannot be recomputed. This value is not counted.

Third, the three printed chi-square statistics are each labeled with 155 degrees of freedom (chi-square(155) = 1.97, p = .579; chi-square(155) = 2.94, p = .401; chi-square(155) = 4.43, p = .218). Evaluated at 3 degrees of freedom, the same statistics give p values of about .579, .401, and .219, which agree with the printed values to within 0.1 of a percentage point. The printed df of 155 is also the df of the test-retest correlation. The printed p values are therefore consistent with a different df than the one printed. The paper does not rule out that alternative, but the printed df is repeated in all three cells, so it is not treated as a single-cell typo and it is not counted as a finding.

Fourth, the printed sentence that 55 participants (33.3%) reported meditation practice once a week or more does not match the printed final sample. Fifty-five of 156 is 35.3 percent. The printed 58.33 percent for the 91 participants without prior experience matches 156 as the denominator, so the 33.3 percent value is a single-cell discrepancy that the text contradicts. It is not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two substantive checks: the printed test-retest correlation and the printed time-donation percentages with their odds ratios. Both checks reproduce from printed values, and the verdict is limited to those values.

The audit did not reproduce the corrected p values, the full false discovery rate family, or the mixed-model or regression results, because their model specifications and complete output are not printed in the article. The audit did not read the figure images, so no value was taken from a figure. The audit did not retrieve the Open Science Framework deposit, so the raw data were not used. The Table 1 means and standard deviations were not checked with GRIM or GRIMMER because the paper does not state the item structure of each measure.

The discrepancies listed above are reported for transparency and are not findings. They do not establish that any analysis was performed incorrectly, and they do not affect the two checks that carry the verdict. The verdict describes only the reproduction of the printed values, and it makes no claim about the study design, the choice of analyses, or the interpretation of results.

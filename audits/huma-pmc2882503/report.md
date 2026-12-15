# Audit Report: “Some,” and possibly all, scalar inferences are not delayed: Evidence for immediate pragmatic enrichment

- Work ID: `huma-pmc2882503`
- Track: `humanities`
- DOI: `10.1016/j.cognition.2010.03.014`
- PMCID: `PMC2882503`
- Journal: Cognition

## Target Work & Canonical Source Anchors

- `pmc_pmc2882503` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2882503&retmode=xml` (SHA-256: `c0454b44ab013e32eeac209c63e149e8fd512ae4351697c1b25da9ed6554fb43`)

The article reports eye-tracking experiments on the timing of scalar implicatures for the quantifiers "some of" and "all of" in spoken commands. The participant analysis has 23 error degrees of freedom and the item analysis has 31, and the Table 3 header and the Results text both use these values. The article has three tables and six figure images. The figure images were not used for any value in this report. Table 1 and Table 2 report durations with standard errors in parentheses and do not print sample sizes, so no test statistic in them could be recomputed. The sealed checks cover only the F statistics in Table 3 and in the Results text that carry a printed p value.

## Audited Claims & Verbatim Quotes

The audited claims are the F statistics and p values in Table 3 and in the Results text. Table 3 reports, for each 100 ms window from 0 to 600 ms after quantifier onset, a main effect of condition, a main effect of interval, and an interaction, each by participants (F(1,23)) and by items (F(1,31)). The Results text reports statistics such as "F(1,31)=3.1, p=.09" and "F1(1,23)=7.75" with an inequality p value. Each statistic was located with the verbatim-quote tool, and the source locator for each sealed check is stored in proof.json. The paper states that its duration comparisons are two-tailed ("Two-tailed comparisons between the Alla and Summa conditions revealed that the interval between the onset of the quantifier and noun"), and the methods sentence used as the falsification anchor is "Target proportions were submitted to a series of 2 × 2 ANOVAs", located verbatim in the JATS XML. The paper does not state a tail convention for Table 3 or for the convergence tests.

## Deterministic Forensic Verification

I sealed 42 checks of kernel type `nhst` with `test_type` F, `tails` 2, the printed F as `stat`, the printed degrees of freedom as `df1` and `df2`, and the printed p as `reported_p` with the printed precision as `p_decimals` (2 for two-decimal p values, 3 for p<.001 values, 1 for p=.7). The 42 checks are 8 Table 3 interaction cells, 16 Table 3 main-effect star cells, and 18 text statistics. All 42 returned REPRODUCED_CLEAN from the kernel at the two-tailed p, and each was re-checked at review against a strict comparison (computed p below the printed bound, or within half a printed unit of a printed equality). A 43rd text check, F1(1,23)=7.75 printed p < .01, was removed at review: its two-tailed p is 0.0106, which is not below .01, and it stays above .01 across the F rounding interval 7.745 to 7.755; its one-tailed p is 0.0053.

I also computed a larger set outside the kernel and did not seal it. For all 66 F statements in the text that carry a printed p, I compared the printed p with the two-tailed value and with half of it, which is the one-tailed value for a 1-df F test. For 47 statements the two-tailed value agrees with the printed p and either the one-tailed value also agrees or the test has more than 1 numerator df, so no one-tailed alternative applies (most are p<.001 or clearly non-significant). For 4 statements only the two-tailed value agrees, and for 13 statements only the one-tailed value agrees. Two statements, F1(1,23)=1.76 with p=.098 and F2(1,31)=2.13 with p=.078, match neither at the point estimate but lie close to the one-tailed value (0.099 and 0.077 computed).

Table 3 was checked cell by cell. Of the 14 interaction cells, all 14 fall inside the printed-F rounding box under the two-tailed test, because each F is printed to two decimals. The kernel treats the printed F as exact, so 8 of them reproduce at the point estimate and were sealed, while the other 6 reproduce only within F rounding and were not sealed. Of the 21 star cells in the main-effect rows, 16 are significant at the printed level under the two-tailed test and were sealed. The remaining 5 are discussed below. Of the 7 cells that print a numeric p in the main-effect rows, all 7 match only the one-tailed value.

Tables 1 and 2 contain standard errors without sample sizes, so no statistic was computed from them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question for the non-sealed cells is whether a different tail convention would reproduce the printed values. For the 7 numeric main-effect cells the one-tailed values are 0.091, 0.055, 0.056, 0.093, 0.084, 0.057 and 0.073, against printed values of .09, .06, .06, .09, .08, .06 and .07. The two-tailed values for the same cells are 0.182, 0.110, 0.112, 0.186, 0.169, 0.114 and 0.145. No counterfactual value of the printed F, degrees of freedom, or p was derived, because the sealed cells reproduce without any change.

For the star cells that are significant only under the one-tailed value, the two-tailed p values are 0.069 and 0.083 for participants at 500 ms and 600 ms (F = 3.64 and 3.29), and 0.099, 0.058 and 0.067 for items at 0 ms, 200 ms and 500 ms (F = 2.90, 3.87 and 3.61). Under the two-tailed test these five cells would not carry a significance star. The paper does not state the tail convention for Table 3, so this is recorded as a discrepancy and not as a finding.

For the text statements that are significant only under the one-tailed value, the two-tailed p values are 0.090 for F1(1,23)=3.13 (printed p<.05), 0.081 for F1(1,23)=3.33 (printed p<.05), 0.057 for F2(1,31)=3.9 (printed p<.05), 0.016 for F2(1,31)=6.52 (printed p<.01), 0.019 for F2(1,31)=6.1 (printed p<.01), and 0.0106 for F1(1,23)=7.75 (printed p<.01). The first three sit in the convergence comparisons for Early-Summa and Late-Summa, and under the two-tailed test they would not reach .05. The F2(1,31)=6.52 statement sits in the Nunna convergence comparison, the F2(1,31)=6.1 statement sits in the naturalness judgment analysis, and the F1(1,23)=7.75 statement sits in the 500-600 ms convergence comparison. For these three, the printed .01 level fails under the two-tailed test, while the .05 decision is unchanged.

## Falsification Checks & Alternative Explanations

The falsification anchor for every sealed check is the methods sentence "Target proportions were submitted to a series of 2 × 2 ANOVAs". Under the two-tailed F test, the sealed statistics reproduce, so the simplest explanation for the sealed set is that the printed F and p values use the standard F test. For the 13 one-tailed-only text statistics and the 12 one-tailed-only Table 3 cells, the alternative explanation is that the authors reported one-tailed p values for some comparisons without saying so. The paper's one explicit statement on tails concerns the duration comparisons, and those reproduce under the two-tailed test. The tail convention for Table 3 and the convergence tests is not stated, so the one-tailed explanation cannot be excluded from the text. Under the audit rules a p that matches under a different scheme the paper does not rule out is not a finding, and these rows are not counted.

A second alternative is rounding of the F value. Because the printed F values in Table 3 have two decimals, the F value itself carries a rounding interval, and some cells sit at the edge of the point-estimate tolerance. The six interaction cells that reproduce only inside the F rounding box are: participants at 300 ms (F .05, printed p .82, computed .825) and 600 ms (F .02, printed p .90, computed .889), and items at 0 ms (F .60, printed p .45, computed .444), 200 ms (F .10, printed p .76, computed .754), 300 ms (F .11, printed p .75, computed .742) and 500 ms (F .32, printed p .57, computed .576). None of these is a finding.

Other discrepancies are not counted. Several statements print "p < 05" or "p&lt;05" without the decimal point (F1(1,23)=5.73, F2(1,31)=6.7 and F1(2,114)=3.6); these were read as p<.05. The Results text states that "all Fs<.6" for the Table 3 interactions, but the items 0 ms interaction is printed as F = .60, so that claim sits at the rounding boundary. The statement F2(1,31)=4.01 with p = .05 is consistent with the two-tailed value (computed 0.054), and it is listed here only because it sits at the threshold.

## Limitations & Scope of Verdict

The verdict covers the 42 sealed checks: 8 Table 3 interaction cells, 16 Table 3 main-effect star cells, and 18 text F statistics with a printed p. The verdict does not cover the 6 interaction cells that reproduce only within F rounding, the 13 one-tailed-only text statistics, the 7 numeric one-tailed main-effect cells, or the 5 star cells that are significant only one-tailed; those are reported above and not counted. The verdict does not cover Table 1 or Table 2, which print standard errors without sample sizes. The verdict does not evaluate the interpretation of the convergence results or the theoretical claims. I am unsure whether the one-tailed pattern should be treated as a reporting discrepancy rather than as a scheme the paper does not rule out; I followed the audit rule and did not count it. The figure images and the appendix survey were not used.

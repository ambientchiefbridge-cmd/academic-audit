# Intuitive Biological Thinking in US Community College Students

![Mechanism of the audited statistics](diagrams/mechanism.svg)

This audit covers the printed statistics in the Results of the article by Chen and colleagues in CBE Life Sciences Education (DOI 10.1187/cbe.25-06-0136, PMC13854134). The article reports a survey-style study of intuitive biological thinking among community college biology students, with teleological, essentialist, and anthropocentric construals as the outcome families. The paper contains no tables. The checks below cover the printed test statistics that carry a degree-of-freedom term and a p-value.

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC13854134 (source id pmc_pmc13854134), retrieved from NCBI eutils and recorded in source_snapshot.json with SHA-256 842b517fbda6060143d3fe94019e02dbe00b3edbed43ca9c64453fa068649a05. The study sample is 132 students (Spring 2019, n = 55; Spring 2023, n = 17; Fall 2023, n = 60), recruited from biology classes at one urban community college in the northeastern United States. Precheck found no tables, eleven figures, one supplement file, no trial registration identifiers, and no duplicated panels in the figure scan. The article was published in 2026, and the precheck records the stratum as community_added.

## Audited Claims & Verbatim Quotes

The Results report a Kruskal-Wallis test of the trait-type effect on essentialist responses, with the verbatim statement "Participants’ tendency to attribute children's traits to their birth parents varied by trait type (Kruskal-Wallis test: H (4) = 244.266, p < 0.001)." This is checked as chk-1.

The Results report two chi-square goodness-of-fit tests of response patterns against a uniform distribution. For internal change scenarios the verbatim statement is "distribution of response patterns differed from a null uniform distribution ( X 2 (2132) = 27.86, p < 0.001)," checked as chk-2. For external change scenarios it is "distribution of response patterns also differed from a null uniform distribution ( X 2 ( 2132) = 9.96, p = 0.007)," checked as chk-3.

The exploratory comparison of word counts reports "(M = 55.4, n = 152; t (191.1) = -3.55, p < 0.001)," checked as chk-4.

Three further claims were checked by arithmetic and not submitted as tool checks: the sample sizes "( n = 55)," "( n = 17)," and "( n = 60)," which the text states sum to the total of 132; the sex shares of 65 %, 33 %, and 2 %, which sum to 100 %; and the response-level counts for the word-count comparisons (103 + 152, 39 + 216, 86 + 169, and 42 + 213), each of which sums to 255.

## Deterministic Forensic Verification

Each of the four checks recomputes the two-tailed p-value from the printed statistic and the printed degrees of freedom, using the nhst kernel.

chk-1 (Kruskal-Wallis H with 4 degrees of freedom). The chi-square approximation gives p = 1.1 × 10⁻⁵¹. The printed claim is p < 0.001. Verdict: REPRODUCED_CLEAN.

chk-2 (chi-square goodness of fit, 2 degrees of freedom, X² = 27.86). The recomputed p-value is 8.9 × 10⁻⁷. The printed claim is p < 0.001. Verdict: REPRODUCED_CLEAN.

chk-3 (chi-square goodness of fit, 2 degrees of freedom, X² = 9.96). The recomputed p-value is 0.00686 to 0.00689 across the rounding interval of the printed statistic (half-unit bound 0.005). The printed p = 0.007 is consistent with that interval. Verdict: REPRODUCED_CLEAN.

chk-4 (two-sided t, 191.1 degrees of freedom, t = 3.55). The recomputed p-value is 0.000476 to 0.000494 across the rounding interval of the printed statistic (half-unit bound 0.005). The printed p < 0.001 is consistent with that interval. Verdict: REPRODUCED_CLEAN.

One further arithmetic check reproduced a printed statistic. The printed percentages for the categorical goodness-of-fit test (65 %, 28 %, and 7 %) admit integer counts of 84, 37, and 9 out of 130. Those counts give a chi-square of 66.29 with 2 degrees of freedom, which matches the printed X²(2130) = 66.29. At 132 responses, the integer counts consistent with the same rounded percentages give a chi-square of 69.05, which does not match. The printed statistic therefore corresponds to 130 responses, not to the 132 stated for the sample.

Values in this report are classified as follows. Printed values are the statistics, degrees of freedom, p-values, sample sizes, percentages, and response counts. Derived values are the recomputed p-values, the rounding bounds, the integer count solution, and the sums. No value was read off a figure image; the figure scan produced no duplication leads for this paper.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows which printed statistics feed each claim. Two sensitivity points were computed.

For the categorical goodness-of-fit test, the printed statistic matches an analysis of 130 responses and does not match 132. Because the paper gives no exclusion rule for that test, the difference is recorded as a discrepancy below rather than as a finding.

For the Spearman correlation of the common-ancestor task (rho = 0.27, printed p = 0.004), the recomputed p-value is 0.0017 if the correlation used all 132 students, and the printed p = 0.004 corresponds to a sample of about 110 to 115. The paper does not state the sample size for that correlation, so this discrepancy is not counted.

## Falsification Checks & Alternative Explanations

The notation "X 2 (2132)" and "X 2 (2130)" is read here as degrees of freedom 2 with N = 132 or N = 130. The chi-square p-values reproduce under the df = 2 reading, and the 130 reading is the one that reproduces the categorical statistic exactly. If the parentheses were read differently, chk-2 and chk-3 would need to be redone.

The t statistics are reported with non-integer degrees of freedom (191.1 and 53.2), which suggests a Welch-type test. The Methods do not name the test variant. The printed p-values are consistent with a two-tailed test at those degrees of freedom. A one-tailed reading would halve each p-value and would still fall below 0.001 for chk-4.

The following items were observed and not counted.

1. Spearman rho = 0.27 with p = 0.004 for the common-ancestor task. The sample size is not stated for correlations, and p = 0.004 matches n of about 110 to 115 rather than 132. This is an undisclosed exclusion and is not counted.
2. Wilcoxon W = 8 reported with p < 0.0001 and r = 0.086. Under the usual r = |Z| / √N, a p-value below 0.0001 requires r of at least about 0.086 at N near 2,050, so the printed r cannot be reconciled with the printed p at these sample sizes. The other two effect sizes in the same paragraph are 0.85 and 0.87, so this is treated as a probable single-cell typo and is not counted.
3. Wilcoxon W = 4726.5 with p < 0.0001 and r = 0.2 for the identity-change comparison. Under r = |Z| / √N, p below 0.0001 requires N of at least about 379, and at N = 132 or 264 the same r gives p of about 0.02 or 0.001. The test variant and the sample size for that comparison are not stated, so this is not counted.
4. The McNemar statistic is printed as X²(3, N = 136) = 10.11 with p = 0.018. A McNemar test on a 2 × 2 table has 1 degree of freedom, which would give p = 0.0015. The printed p matches the printed 3 degrees of freedom, and the sample of 136 differs from 132 with no exclusion rule stated, so this is not counted.

## Limitations & Scope of Verdict

The verdict covers only the four test statistics listed in the verification section and the arithmetic checks described above. The Wilcoxon statistics, the Spearman correlations, the logistic regression, the binomial and one-sample tests, and the effect sizes were not reproduced, because the sample sizes or test variants they depend on are not stated. For the logistic regression, the point estimate B = -0.02 with SE = 0.005 gives p of about 6 × 10⁻⁵, but the rounding bounds on B and SE span p from about 10⁻⁸ to 0.006, so that check was not made. The interrater reliability (Cohen's kappa = 0.67) and the coding scheme cannot be recomputed from the text. The eleven figures were not read for values, and the supplement was not examined. The verdict makes no statement about the validity of the instrument, the sample, or the interpretation of construal categories.

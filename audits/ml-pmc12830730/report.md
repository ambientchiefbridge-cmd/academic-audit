# Audit Report: Hierarchical linguistic predictions and cross-level information updating during narrative comprehension.


- Work ID: `ml-pmc12830730`
- Track: `ml-compbio`
- DOI: `10.1038/s42003-025-09377-x`
- PMCID: `PMC12830730`
- Journal: Communications biology


## Target Work & Canonical Source Anchors

This audit covers a 2025 Communications Biology report of brain recordings taken while listeners heard three narrative stories, with word-level and sentence-level predictions compared between a forward and a backward story condition. Six participants were excluded for head motion and one for falling asleep, leaving 31 participants with valid data. Perception ratings were collected from an independent validation cohort of 21 people. The canonical source is the PMC JATS XML. The paper has no table bodies in the cached XML, so every test examined here is a statistic printed in the Results text, together with the Methods sentence on test conventions.

- `pmc_pmc12830730` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12830730&retmode=xml` (SHA-256: `e08bf54d7f65ffef46c1474fa4729bf3f841b9650cbbea6b221fcb6b6ecd5f3c`)

## Audited Claims & Verbatim Quotes

Twenty reported test statistics were checked. Each one gives a test statistic, its degrees of freedom and a p value, which the audit recomputed from the printed statistic and degrees of freedom. The quoted sentences are the source for each check:

- Perception ratings: "F (2, 90) = 0.203, p = 0.817" for clarity, "F (2, 90) = 0.594, p = 0.554" for familiarity and "F (2, 90) = 3.000, p = 0.055" for complexity, reported as one-way ANOVAs.
- Comprehension scores: "H (2) = 5.524, p = 0.063" from a Kruskal-Wallis test across the three stories.
- Forward versus backward paired comparisons: "t (92) = 0.990, p = 0.325" and "t (92) = 0.787, p = 0.433" for the backward condition, and four paired tests with p below 0.001 at 92, 185 and 999 degrees of freedom.
- Two-sample comparisons against a randomized dataset: "t (1998) = 128.800, p < 0.001" and "t (1998) = 170.788, p < 0.001".
- Story ratings in the validation cohort: "t (20) = 10.02, p < 0.05", "t (20) = 6.09, p < 0.05" and "t (20) = 9.60, p < 0.05".

The Methods state the conventions used for these tests: "All statistical tests without further explanation were two-tailed with a threshold of p < 0.05." They also state that a one-sample t-test was performed "against the scale midpoint (i.e., 3.5)".

## Deterministic Forensic Verification

Twenty exact analytical p values were recomputed from the printed statistics and degrees of freedom, using two-tailed t, F and chi-square distributions. All twenty reproduce at the printed precision and the printed decision. The F values give p = 0.8167, 0.5543 and 0.0548 against printed 0.817, 0.554 and 0.055. The Kruskal-Wallis statistic gives p = 0.0632 against printed 0.063, using the chi-square approximation with two degrees of freedom. The paired t values give p = 0.3248 for t (92) = 0.990 and p = 0.4333 for t (92) = 0.787, against printed 0.325 and 0.433. The remaining t tests with printed p below 0.001 give values far below 0.001, and the validation-cohort t values with printed p below 0.05 give values below 0.05 (about 3e-9, 6e-6 and 6e-9). Every printed statistic and degree of freedom was bound to its printed token in the quoted sentence. Nothing was read from a figure image.

The degrees of freedom are consistent with the printed sample sizes. The ANOVA df2 of 90 corresponds to 93 story-level ratings (31 participants by 3 stories) less 3 groups. The t (20) tests match the 21-person validation cohort. The paired tests at 92 degrees of freedom match 93 pairs. The two-sample tests at 1998 degrees of freedom match two groups of 1000.

The ANOVA treats the three stories as independent groups even though the same participants rated each story; the text does not discuss that repeated structure. Because the test is named and the df are consistent, this is recorded as a Methods observation and not as a check failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed statistics feed the recomputed p values and where the unsealed items sit. The sensitivity of each sealed p value to the choice of tail or correction was tested against the Methods convention. Two-tailed p values reproduce every printed value. A one-tailed reading would halve each p and would not reproduce the printed 0.325 or 0.433, so the two-tailed reading is the one the paper uses. The Methods also mention FDR correction for multiple comparisons; the printed p values for these statistics match unadjusted p values, so no correction is evident in the reported values.

For the one-sample story ratings the sensitivity is different. The printed t values depend on the midpoint, which the Methods state as 3.5. With the midpoint of 3.5, the printed means, SDs and n = 21 give t (20) of 12.98, 8.19 and 13.23 for stories 1 to 3, against printed 10.02, 6.09 and 9.60. With a midpoint of 4, the first two values are 10.05 and 6.07, close to the printed values, and the third is 10.37. The printed p values (below 0.05) and the decisions are the same under every midpoint tried, so the story-level conclusion is not changed, but the printed t values do not follow from the printed means and standard deviations under the stated test.

## Falsification Checks & Alternative Explanations

Alternative explanations for the sealed matches were examined. A p value could match by coincidence when the statistic is wrong, but each of the twenty matches the printed p to the printed decimal, and the matches span F, chi-square and t distributions with different degrees of freedom, so coincidence is unlikely across the set. A different degrees-of-freedom convention could also change a p. The df printed in each test agree with the printed sample sizes, as described above.

Items not sealed, with the reason for each:

1. Story-rating t values (t (20) = 10.02, 6.09 and 9.60) under the stated one-sample midpoint of 3.5 give 12.98, 8.19 and 13.23. Under a midpoint of 4 they give 10.05, 6.07 and 10.37. No kernel check takes a one-sample t from a printed mean and SD, and the derived t cannot be bound to a printed token, so the arithmetic is reported here rather than sealed.
2. Paired effect sizes. For the forward and backward word-level tests, t (999) = 19.18 and t (999) = -18.264 both print d = 0.876. The two t values differ, and no effect-size formula is printed. For paired tests d and t depend on the standard deviation of the difference, which is not printed, so no deterministic conflict is shown. The printed d values also do not equal t divided by the square root of the pair count (for t (92) = 0.990, t / sqrt(93) = 0.103, against d = 0.137). No effect-size formula is stated, so these d values are not sealed.
3. Null-model accuracy. The word model accuracy of 50.132 ± 3.458% (p = 0.351) and sentence model accuracy of 49.812 ± 4.719% (p = 0.503) are one-sample tests against chance. The degrees of freedom and the number of resamples or participants are not stated, so the p values cannot be recomputed.
4. Kruskal-Wallis is sealed through its chi-square approximation. The Wilcoxon signed-rank statistic T (31) = 496.000 (p < 0.001) has no kernel form. A normal approximation with 32 pairs gives z = 4.34, consistent with the printed p, but that is not a sealed check.
5. Permutation and brain-region p values (TPJ, mPFC, precuneus) depend on null distributions that are not in the cached text.

## Limitations & Scope of Verdict

The verdict covers the twenty printed Results statistics that the kernel can recompute from a printed statistic and degrees of freedom. It does not assess the neural recordings, the prediction models, the preprocessing, the choice of the forward and backward conditions, or the supplementary results, which were not downloaded. The REPRODUCED_CLEAN verdict means that the sealed tests reproduce; it does not clear the story-rating arithmetic, the null-model accuracy tests or the effect sizes listed above, which the report states separately.

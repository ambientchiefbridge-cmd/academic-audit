# Audit report: educ-ej1092119

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The audited work is "Undergraduates' Perceived Knowledge, Self-Efficacy, and Interest in Social Science Research" by Stefanie S. Boswell, published in the Journal of Effective Teaching, Vol. 13, No. 2 (2013), pages 48 to 57. No DOI or PMCID is recorded for it. The canonical source is the cached publisher PDF (10 pages, identifier pdf_educ-ej1092119). Its title and author on the first page match the work's stored title and author, so the document is the intended paper. The PDF text was read as running text; the two tables were read from their printed layout and were not rendered as images. Figures were not read for values, so every number below is printed in the paper or was derived from printed numbers.

## Audited Claims & Verbatim Quotes

The study followed 33 undergraduates in a semester-long research methods course. It reports pre and post means and repeated-measures F tests for four variables (Table 2), and Pearson correlations among the variables at Time 1 and Time 2 (Table 1). The main statements checked are the following.

Perceived knowledge and research self-efficacy increased over the semester, and learning interest and career interest did not. The Results state that "perceived knowledge and research self-efficacy significantly increased over time; however, neither interest in learning about research nor interest in performing research-related tasks in one's career changed over time."

At Time 1, perceived knowledge was correlated with learning interest, "( r = .52, p = .01)", with career interest, "( r = .40, p = .05)", and with research self-efficacy, "( r = .50, p = .01)". At Time 2, perceived knowledge was correlated with learning interest, "( r = .47, p = .01)", and with research self-efficacy, "( r = .66, p = .01)".

The sample is described as "Participants ( n = 33)".

## Deterministic Forensic Verification

Nine rows were run and all nine were sealed as reproduced. Each row is a printed test statistic recomputed from the printed statistic and degrees of freedom.

Repeated-measures F tests, Table 2, with degrees of freedom F(1, 32) (the error df 32 equals n minus 1 for a 33-person within-subject design). Derived p values: perceived knowledge F = 80.50, p = 3.0 × 10⁻¹⁰ (printed below 0.001, reproduces); research self-efficacy F = 37.70, p = 7.2 × 10⁻⁷ (printed below 0.001, reproduces); learning interest F = 0.03, p = 0.8636 (printed 0.86, reproduces); career interest F = 0.02, p = 0.8884 (printed 0.89, reproduces).

Pearson correlations, Table 1 and Results, tested with degrees of freedom 31 (n = 33 minus 2). Derived two-tailed p values: r = .52, p = 0.0019 (below the printed threshold .01); r = .50, p = 0.0031 (below .01); r = .40, p = 0.0211 (below .05); r = .47, p = 0.0058 (printed .01, which equals this value rounded to two decimals); r = .66, p = 0.00003 (below .01). Every correlation reproduces under the reading described next.

Reading of the correlation labels. The Table 1 footnote defines "* p = .05; ** p = .01" as asterisk thresholds, and the Results repeat those labels after each coefficient. For four of the five coefficients the printed p is not the exact value at n = 33 (for example r = .66 has exact p near 3 × 10⁻⁵, not .01). The labels were therefore tested as upper bounds, with the operator "<". Only r = .47 is tested as an exact value, and it matches at the printed precision.

Rows run: 9 kernel rows, 9 sealed, 9 passed. Recomputed by hand and consistent, not sealed: the non-significant and starred Time 1 and Time 2 correlations in Table 1 (r = .27, .28, .26, .13, .32, .63 and .62), whose derived two-tailed p values at n = 33 are 0.07 to 0.47 for the non-significant ones and below 0.001 for the two starred ones; the participant composition percentages; and the partial eta-squared values in Table 2, which equal F divided by (F + 32) to two decimals.

Not sealed, with the reason for each: the Table 2 observed power values (the software and effect-size convention are not stated); the Table 2 pre and post means (no standard deviations or repeated-measures cell counts are printed, so they cannot be tested against the F values); and the G*Power minimum of 24 participants (the effect size and test family are not printed).

## Counterfactual Mechanism & Sensitivity Analysis

The sample size enters every check through the degrees of freedom, so the sensitivity analysis asks which n would change a verdict. The printed threshold labels for r = .52 (p below .01) and r = .40 (p below .05) remain true for every n from 24 and from 25 upward, respectively. For r = .47 with printed p = .01, the exact p is 0.0058 at n = 33 and 0.0134 at n = 27; the printed value is consistent for n from 27 to 34 and fails only at n = 35 and above. The two significant F values remain below .001 for any error df from 6 upward. The two non-significant F values remain non-significant for any error df from 10 to 32 (p 0.87 at df 10 and 0.86 at df 32 for F = 0.03).

## Falsification Checks & Alternative Explanations

The main alternative to the reading above is that the correlation p values are exact and mis-printed. That reading is contradicted for r = .66, whose exact two-tailed p is 0.00003, and for r = .52, whose exact p is 0.0019; neither rounds to the printed .01 under exact reporting. The second alternative is a different N for the correlations, because the paper does not print an N for each correlation. The derived df of 31 assumes all 33 participants contributed to each correlation, which is consistent with the repeated-measures df of 32 but is not stated. If the pairwise N were lower for some correlations, the r = .47 result would move, and the paper would need to state the pairwise N.

For the repeated-measures tests, the alternative that a sphericity correction applies does not arise: each F has one numerator degree of freedom, so no correction is needed. The one-tailed alternative is not relevant to F tests.

The methods sentence and the Table 1 note both use p labels without naming a correction for multiple comparisons. No correction is named, and the uncorrected reading is used. A Bonferroni or similar correction would only raise the p values. Applied across the six Time 1 correlations, the r = .40 result (exact p 0.0211) would become 0.127 and exceed .05; the paper names no correction, so this is recorded as a sensitivity result, not a finding.

## Limitations & Scope of Verdict

This verdict covers the printed F and r statistics, the sample size, and the participant percentages, as derived from the cached PDF. The data were not retrieved, so no reanalysis of individual scores was done. The PDF tables were read as running text, so their layout was checked by reading, not by rendering. The Table 2 means, the observed power values and the power analysis were not testable from the printed numbers. The sample is a single class of 33 students with no control group, as the paper itself states. The verdict does not assess whether the study design supports causal conclusions, which the paper also says it does not. The verdict is REPRODUCED_CLEAN on nine sealed rows, all of which reproduce under the stated reading of the correlation labels.

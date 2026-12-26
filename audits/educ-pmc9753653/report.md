# Audit Report: Gains in Scientific Identity, Scientific Self-Efficacy, and Career Intent Distinguish Course-Based Research Participants

- Work ID: `educ-pmc9753653`
- Track: `education-policy`
- DOI: `10.1128/jmbe.00051-22`
- PMCID: `PMC9753653`
- Journal: as listed in the work metadata

## Target Work & Canonical Source Anchors

- `pmc_pmc9753653` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9753653&retmode=xml` (SHA-256 as recorded in the source snapshot)

The article reports a quasi-experimental comparison of students in six course-based undergraduate research experiences (CUREs) with students in a standard 3000-level zoology course, at one urban university. The Methods state 182 participants: 75 in the CURE group and 107 in the control group. Pre- and post-test surveys measured scientific self-efficacy, scientific identity, value orientation, mentorship and career intent. The paper reports five tables: participant counts by CURE (Table 1), demographics (Table 2), factor loadings (Table 3), correlations (Table 4) and multiple regressions (Table 5). No supplementary file was present in the cached source. No retraction or expression of concern was found.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 5 regression rows for both groups, the Table 4 correlation star levels in both groups, the overall age summary in the Methods against Table 2, and the regression model degrees of freedom stated in the Results. Quotations are taken from the cached JATS XML and attached to the relevant check in `proof.json`. The examination inventory lists every claim the audit examined, with its status and the reason for any status other than pass. The primary claim, that scientific identity is the only significant predictor of career intent, reproduces from the printed Table 5 statistics for both groups.

## Deterministic Forensic Verification

The audit ran 13 sealed checks. Four reproduce (three Table 5 regression rows, and one correlation star at the rounding threshold). Nine are sealed as discrepancies: five Table 5 p values, three correlation star levels and the overall age summary. The three regression rows that reproduce are the substantive checks supporting the REPRODUCED_CLEAN minimum. The correlation star at p = 0.05 is recorded as a pass within rounding and is not used as a substantive check.

For each regression row the kernel recomputes the two-sided p from the printed t over its rounding bounds, using the printed model residual df (67 for the CURE model, 101 for the control model). For each correlation the kernel recomputes the two-sided p from the printed r at the printed group n, and compares it with the printed star threshold. The age summary is tested with the weighted-mean conservation mode, using the printed group n of 75 and 107, the group means and SDs, and the overall n, mean and SD.

Table 1 counts sum to 75 and the demographics for the control group reproduce at n = 107. These were checked by hand and are listed as explained rather than sealed, because they are count-only or are not separately substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All counts, group sizes, means, SDs, betas, SEs, t values, p values, r values and star levels are printed in the paper. Every p value in this section is derived from those printed numbers and is marked as derived.

Regression rows. For the CURE self-efficacy row, t = 0.07 gives a two-sided p of 0.940 to 0.948 across the rounding of t (derived), against the printed 0.93. For the CURE value orientation row, t = 0.14 gives 0.885 to 0.893 (derived), against the printed 0.88. For the CURE mentorship row, t = 1.24 gives 0.218 to 0.221 (derived), against the printed 0.21. For the control self-efficacy row, t = -0.36 gives 0.716 to 0.723 (derived), against the printed 0.71. For the control mentorship row, t = -0.12 gives 0.901 to 0.909 (derived), against the printed 0.89. In all five rows the predictor is non-significant under both values, so the stated conclusion does not change.

Correlations. For the CURE pre-test correlation between career intent and scientific identity (r = 0.29), the two-tailed p at n = 75 is 0.0116 (derived; 0.0102 to 0.0132 over rounding), which earns one star, not the two printed. For the CURE post-test correlation between career intent and value orientation (r = 0.26), p is 0.0243 (derived), again one star. For the control post-test correlation between career intent and self-efficacy (r = 0.21), p is 0.0299 at n = 107 (derived), again one star. The control correlation of 0.19 with one star has p of 0.050 at n = 107 (derived; 0.044 to 0.056), which is at the threshold and reproduces within rounding.

Age summary. The group means weighted by n = 75 and n = 107 give an overall mean of 22.82 (derived), against the printed 22.6. The allowed rounding gap is 0.10, so the gap of 0.22 is outside it. The pooled SD from the group SDs is 4.37 (derived), against the printed 4.0. The mismatch holds for any experimental n from 72 to 75, which the Table 2 percentages allow: the weighted mean then stays between 22.80 and 22.82 (derived).

## Falsification Checks & Alternative Explanations

The paper states that students enrolled in both course types were excluded from the analysis, but it prints no count for those students. The printed model df and the t tests point to smaller groups than the printed n. The CURE model F(4, 67) implies 72 CURE students, the control model F(4, 101) implies 106 control students, and the independent t tests with df 177 imply 72 CURE students. The experimental-group demographic percentages in Table 2 fit a denominator of 72 for every block. Because the exclusion is stated without a count, the shortfall is not sealed; the affected rows are listed as inconclusive in the inventory.

The table note does not say whether the correlation tests are one-tailed or two-tailed. The unstarred control correlations of 0.18 have a one-tailed p of 0.032 at n = 107, so the stars follow two-tailed tests. Two of the three failing stars (r = 0.26 and r = 0.21) also fail one-tailed, at p = 0.012 and 0.015.

Also not sealed, with reasons:

- Table 2 experimental-group percentages: at n = 75, several printed values (74%, 26%, 22%, 38%, 90%) cannot be produced. A single denominator of 72 fits all experimental blocks, which is probably the analysed sample. The denominator is not stated, so the block is not sealed.
- Within-group pre and post means in the text (for example career intent 6.94 pre, against 6.91 in Table 4) differ from Table 4 by up to 0.03. The dependent t tests use 73 pairs, but the sample behind Table 4 is not stated.
- Model fit in the CURE group: R2 = 0.27 with 4 and 67 df gives F between 6.04 and 6.35 over the rounding of R2, against the printed 6.45. No kernel check relates a multi-predictor F to R2, so this is recorded only. The control model reproduces (12.17 to 12.73, printed 12.47).
- Scale reliability: the text gives alpha = 0.87 for scientific identity and Table 3 gives 0.83. Neither place says whether the value is for the pre-test or the post-test, so they may be different quantities.
- Career intent gain in the CURE group: 6.94 to 7.51 is a gain of 0.57 with 73 pairs, while the between-group comparison prints a mean gain of 0.49 with 72 students. The two samples differ by one student, so the values are not one quantity.
- Effect sizes: the d values (0.82, 0.79 and 2.31) do not follow from the printed means, SDs and t values under a single standard formula. The formula is not stated, so the values are not sealed.
- Table 3 loadings and alphas cannot be recomputed from printed values.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML of the article, including its tables, text and abstract. No supplementary file was present. The residual df, correlation n and pair-level samples are not printed, so the derived p values use the printed group n (75 and 107) and the printed model df. The verdict is FINDING_CONFIRMED on nine discrepancies. Each of these is a small difference between printed statistics, and none alters a stated significance conclusion. The headline impact of every sealed discrepancy is marked as not affecting the headline.

The verdict does not assess the validity of the scales, the quasi-experimental design, the choice of comparison group, the causal reading of the group contrasts, or the policy and curricular conclusions. The unsealed items, which concern the analysed sample size and the effect-size formula, could change some of the derived values if the paper stated them, and the authors would be the source for that information.

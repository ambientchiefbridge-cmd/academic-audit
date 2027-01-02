# Audit Report: Oral somatosensatory acuity is related to particle size perception in chocolate.

- Work ID: `appl-pmc6520395`
- Track: `applied-econ`
- DOI: `10.1038/s41598-019-43944-7`
- PMCID: `PMC6520395`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a 2019 Scientific Reports article by Breen, Etter, Ziegler and Hayes on whether oral point-pressure sensitivity on the tongue relates to the ability to perceive particle size in dark chocolate. The canonical source is the PMC JATS XML, `pmc_pmc6520395` (`jats_xml`), retrieved from the NCBI eutils efetch endpoint with SHA-256 `5d7443de74d9f3c79d3f35ee6307be1bd8f5200e64d589912ecedfacb02843ec`.

The article reports four tables and three figures. Experiment 1a (50 participants, 13 men and 37 women) and Experiment 1b (60 participants, 18 men and 42 women) measured just noticeable differences in melted chocolate. Experiment 2 measured Von Frey Hair detection and discrimination thresholds in 51 participants (10 men and 41 women), of whom 44 (7 men and 37 women) returned to evaluate two commercial chocolates. The participant totals add up: 50 + 10 = 60, 13 + 37 = 50, 18 + 42 = 60, 10 + 41 = 51 and 7 + 37 = 44.

The main inferential claim concerns the midline (centre) of the tongue tip. Participants were split into high-sensitivity (PPHigh, n = 20) and low-sensitivity (PPLow, n = 24) groups, and the text reports that 17 of 20 PPHigh and 12 of 24 PPLow participants identified the grittier commercial chocolate. The paper gives this comparison a chi-square value of 0.0246, and the audit tested that value.

The article was published in 2019 and is open access under a CC BY 4.0 licence. Its supplementary material, including Tables S2 and S3 on D(4,3) particle sizes, was not downloaded and is not part of this verdict.

## Audited Claims & Verbatim Quotes

Claim 1 (primary result, Results section, midline comparison). The quote reads: "there was evidence of a relationship between pressure point discrimination ability at the midline of the tongue tip, and perception of particles in chocolate (chi-square = 0.0246). That is, 85% (17/20) of the individuals in the PPHigh group correctly identified the chocolate with the larger particle size as being grittier, while the individuals in the PPLow group performed exactly at the level expected by chance (50%; 12 of 24 correct)." This is the source locator of `chk-1`.

Claim 2 (abstract). The abstract reads: "17 of 20 of more acute individuals correctly identified the grittier chocolate versus 12 of 24 less acute individuals." This is the additional locator of `chk-1`. The counts match Claim 1.

Claim 3 (commercial chocolates, Results section). The quote reads: "Across all participants, two-thirds were able to discriminate between the two commercial chocolates. They systematically identified the Scharffen Berger sample as being 'more gritty' than the Chocolove sample: 44 of 67 responses (p = 0.0093, one tail)." This claim was not sealed. See the verification section.

Claim 4 (Weber fractions, Results section). The quote reads: "The empirically determined Weber Fractions (K) for series 4, 3, 2 and 1 were 0.20, 0.12, 0.15, and 0.19, respectively, with an overall mean of 0.17." The Table 2 values reproduce these figures.

Claim 5 (statistical methods). The Methods state: "Potential relationships between the groups were assessed via chi-square analysis." The Results section uses the same method for the midline comparison, so the named test for `chk-1` is the chi-square test.

Claim 6 (abstract, particle sizes). The abstract describes "two solid commercial chocolates (with particle sizes of 19 and 26 μm; i.e., just above the JND)". The Results give "a D 90 particle size of 25.20 μm versus 19.70 μm for the Chocolove sample". These are the locators of `chk-2` and `chk-3`.

## Deterministic Forensic Verification

Verification used the repository's contingency kernel on the 2 x 2 table [[17, 3], [12, 12]]. The incorrect counts 3 and 12 are derived from the printed totals 20 and 24, and each derived cell is bound as a difference of two printed numbers.

Row totals and percentages reproduce. The row totals 20 and 24 equal the printed group sizes. The percentages 85% (17/20 = 85.0%) and 50% (12/24 = 50.0%) reproduce at zero decimals.

The printed p value does not reproduce under the named test. The kernel recomputed the uncorrected chi-square p-value as 0.01474 (chi-square 5.9476), which does not round to the printed 0.0246. The Yates-corrected p-value is 0.03406, which also does not match. Under both chi-square variants the check returns `contingency_p_mismatch` with no decision flip, because both values are below 0.05 as is the printed value. The verdict code is CONTINGENCY_MARGIN_IMPOSSIBILITY. The check is sealed as `chk-1` with severity tier 2 and `headline_finding_impact` set to `does_not_affect_headline`.

The kernel rerun with the two-sided Fisher exact test returns p = 0.02461635, which rounds to the printed 0.0246. The paper does not name Fisher's test, and the printed value is labelled chi-square. The Fisher match is therefore recorded as an explanation of the printed figure, not as a clearance of the check. The clearing rule applies only to genuine non-findings, and this case is not one of them.

The particle sizes of the two commercial chocolates were compared between the abstract and the Results. The finer chocolate is 19 in the abstract and 19.70 in the Results, a gap of 0.70 (`chk-2`). The coarser one is 26 in the abstract and 25.20 in the Results, a gap of 0.80 (`chk-3`). Rounding allows 0.505. The Results values round to 20 and 25. Both comparisons fail and both are sealed at tier 2. They do not affect the headline: the sizes differ by 7 micrometers in the abstract and 5.50 in the Results, and both exceed the just noticeable difference of about 5 micrometers.

Rows run: 2 particle-size comparisons, both failing, and 1 contingency check covering 5 kernel comparisons (2 percentage rows, 2 row totals and 1 printed p). 4 of the 5 comparisons pass. The 1 comparison that fails is the printed p. Three checks are sealed (`chk-1`, `chk-2` and `chk-3`), and all three fail.

The remaining claims were not sealed. Each is listed with its reason in the Falsification section: the commercial-chocolate binomial p, the 67 responses against 44 participants, the Table 3 and Table 4 group means, the paired t-test and F-test p values, the lateral-edge p values and the Weber fractions. Weber fractions were recomputed by hand and agree with the printed values, but a ratio without a printed confidence interval has no kernel type, so they are not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is a single chain. The printed counts for the midline groups enter the contingency kernel. The kernel computes the uncorrected and Yates-corrected chi-square values, and the printed figure is compared with each p value.

Derived values from the printed counts: the uncorrected Pearson chi-square is 5.9476 (p = 0.01474), the Yates-corrected chi-square is 4.4919 (p = 0.03406), the likelihood-ratio G statistic is 6.2846 (p = 0.01218), and the two-sided Fisher exact p is 0.02462. These values are computed by the kernel and by a separate calculation, and they agree with each other.

Printed values and derived values are kept apart here. The counts 17, 20, 12 and 24 and the percentages 85% and 50% are printed. The incorrect counts 3 and 12 are derived by subtraction. The p value 0.0246 is printed. All other figures are derived.

Sensitivity to rounding: the printed p of 0.0246 has four decimals, so its half-unit tolerance is 0.00005. The uncorrected p of 0.01474 lies 0.0099 from the printed value, and the Yates p of 0.03406 lies 0.0095 from it. Neither is within rounding of 0.0246. Only the Fisher exact p lies within rounding.

What value would reproduce the printed figure: a p of 0.0246 is reproduced by the two-sided Fisher exact test on these counts. A chi-square statistic of 0.0246 is not reproduced by any variant: with these fixed counts the uncorrected chi-square is 5.9476 and the Yates-corrected value is 4.4919. The printed p is therefore most likely the Fisher exact p reported under a chi-square label.

Significance is not affected. Every computed p value for this comparison is below 0.05: 0.0147 uncorrected, 0.0341 Yates, 0.0122 likelihood-ratio and 0.0246 Fisher. The direction and significance of the reported midline relationship are unchanged, so `headline_finding_impact` is `does_not_affect_headline`.

## Falsification Checks & Alternative Explanations

The falsification fields were checked against the article's footnotes and Methods. Table 1 gives particle sizes. Table 2 gives JNDs. Table 3 gives geometric means, standard errors and ranges, and its footnote states that the values are geometric means. Table 4 gives geometric means for PPHigh and PPLow groups. None of these gives a different count, denominator or test for the midline comparison.

The Methods state the missing-data situation: discrimination thresholds were obtained from 47 of the 51 participants because of a testing error. The 20 and 24 participants in the chi-square comparison sum to 44, which equals the number of participants who returned for the commercial chocolate task. The article does not state that these 44 are the same people as the 47 discrimination participants, so the missing-data quote is recorded as the only available statement.

Benign alternatives considered. A different test (Fisher exact) reproduces the printed value. A Yates correction gives a different p. The likelihood-ratio test gives a different p. A different denominator does not apply, since the counts are printed. None of these alternatives clears the check under the clearing rule, because the paper names a chi-square test and the Fisher match is not a listed non-finding. The check is sealed on that basis, and the Fisher coincidence is disclosed here.

For the particle sizes, a different measure was considered. The abstract does not name the measure. The Discussion repeats "19 μm and 26 μm" for the same two products and says they are roughly the same sizes as two experimental samples, whose Table 1 D90 values are 19.3 and 26.5. D90 is therefore the measure in both places. The Discussion words that comparison as rough; the abstract states the sizes without such wording.

Discrepancies not sealed, with reasons:

1. Commercial chocolates: "44 of 67 responses (p = 0.0093, one tail)". The article reports 67 responses but only 44 participants returned for this task. The text does not explain the difference. The test producing p = 0.0093 is not named. The exact one-tail binomial p for 44 of 67 at chance is 0.00697, and the two-tail value is 0.01393. Neither equals 0.0093. Because the test is unstated and the count is unexplained, the result is not deterministic and is listed as untested.
2. Discussion: "(80% correct, and 66% correct, respectively)". The 66% matches 44 of 67 (65.7%) or 29 of 44 (65.9%). No printed count gives 80% for the Experiment 1 chocolates, so this figure is untested.
3. Table 3 and Table 4 group means. Table 3 gives a geometric mean of 0.22 for the centre discrimination thresholds, with n = 47. Table 4 gives 0.0321 (PPHigh) and 0.957 (PPLow). The group sizes for the threshold split are not printed. Combining the chi-square group sizes (20 and 24) with Table 4 gives a geometric mean of about 0.20 on 44 participants, which does not test the 47-participant value. The three unaccounted participants make the comparison inconclusive.
4. Paired t-test and F-test p values for detection and discrimination thresholds (for example p = 0.07, 0.11 and all p's < 0.004). No test statistics, degrees of freedom or paired n are printed, so none of these can be recomputed.
5. Lateral-edge chi-square results, "p's > 0.20". No counts are printed for the right or left groups, so the tests cannot be recomputed.
6. Table 1 and Table 2 reference values for Series 1: Table 1 prints a constant reference of 26.4 um and a blind reference of 26.5 um, while Table 2 uses 26.5 um. The difference of 0.1 um equals the sum of the two half-units of the printed precision, so it is inside tolerance.
7. The experimental-pair difference of 7.2 um (26.5 minus 19.3) and the commercial-pair difference of 5.5 um (25.20 minus 19.70) reproduce from the printed values.

Alternative explanations for the midline result. The article's Limitations section notes that melted and solid chocolate were used in the two experiments and that sex effects were not tested. These points concern generalisation and do not change the arithmetic of the printed midline counts.

## Limitations & Scope of Verdict

This verdict covers one printed statistic with its printed counts, and two particle sizes printed in the abstract. It does not judge the experimental design, the sensory procedure, the choice of thresholds or the interpretation of the midline relationship as a physiological mechanism. The audit used the JATS XML text and tables. Figure 2 and Figure 3 were not read numerically, and no proportions were taken from them.

The supplementary material was not downloaded. The verdict does not cover Supplementary Tables S2 and S3 or the representative particle-size output mentioned in the Methods.

Because the paper names a chi-square test, the audit compared the printed value with the uncorrected and Yates-corrected chi-square p values. The Fisher exact p reproduces the printed 0.0246 and is disclosed above. Whether the authors intended Fisher's test is not known from the text, and this report does not infer it.

The verdict is limited to the arithmetic of the printed midline counts and statistic, and to the two particle sizes. Under every test computed the reported midline relationship remains significant at 0.05. The verdict therefore concerns the accuracy of the reported statistic, not the conclusion of the study.

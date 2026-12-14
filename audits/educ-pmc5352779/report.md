# Audit Report: Early literacy and comprehension skills in children learning English as an additional language and monolingual children with language weaknesses

- Work ID: `educ-pmc5352779`
- Track: `education-policy`
- DOI: `10.1007/s11145-016-9699-8`
- PMCID: `PMC5352779`
- Journal: Reading and writing

## Target Work & Canonical Source Anchors

- `pmc_pmc5352779` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5352779&retmode=xml` (SHA-256: `f618a245ce4680cd127ab155b65b55052289b5566833f178c6deedf85b538298`)

The target is a longitudinal study of 160 children selected from the Reception classes of 10 primary schools in South Yorkshire. The Methods state that 80 children were monolingual English-speaking with language weaknesses (ML) and 80 were learning English as an additional language (EAL). The children were randomly allocated to an oral language intervention or a waiting control, with 40 ML and 40 EAL in each arm. Table 1 prints the sample sizes at time 1 as 80 per group, at time 2 as 73 ML and 71 EAL, and the reading comprehension sample in the Table 1 and Table 2 footnotes as 65 ML and 64 EAL. The paper reports a two-group structural equation model fitted in Mplus 7.4 with full information maximum likelihood.

The precheck found three printed tables, one figure, a single funding group (Nuffield Foundation), and 23 printed test statistics with p values. None of the 23 was flagged by the deterministic p-value recomputation. No supplement files, clinical trial identifiers, or retractions were found. No figure image was read, so no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The sample and group assignment are stated in the Methods: "80 children (44 male) were monolingual English-speaking (ML) and 80 children (50 male) were learning EAL." The two groups were compared at the initial test phase, and the text reports "the two groups did not differ in age, t(158) = 0.63, p = .53." The same passage reports "t(158) = -1.03, p = .305" for nonverbal IQ. The phonological and language comparisons include "YARC Sound Isolation), t(153.65) = -1.30, p = .195" and "t(158) = -1.28, p = .202" in the same run of results.

The results section reports a subset of group differences with their tests. The three checked statements are "Sentence Structure, t(158) = 1.98, p = .049" among the oral language measures, "t(137.86) = -1.98, p = .050" for early word reading, and "t(142) = 2.07, p = .041" for CELF-4 UK Sentence Structure at time 2. The structural equation fit statement is "Δχ2(4) = 1.259, p = .868." The Methods do not name the test used for the group comparisons, and the Results state that "we provide means and standard deviations for measures of language, literacy, and phonological skills at t1 and t2 in Table 1 along with Cohen's d calculated using the pooled standard deviation."

## Deterministic Forensic Verification

Five nhst checks were run and sealed. Each recomputes a two-tailed p value from a printed test statistic and its printed degrees of freedom, and compares it with the printed p value at its printed precision.

chk-1, t(158) = 0.63, printed p = .53. The derived two-tailed p is 0.5296, which rounds to .530 and matches the printed .53. Degrees of freedom 158 equal 160 minus 2, consistent with the 80 and 80 sample. The kernel verdict is REPRODUCED_CLEAN.

chk-2, t(158) = 1.98, printed p = .049. The derived p is 0.04944, which rounds to .049. The kernel verdict is REPRODUCED_CLEAN.

chk-3, t(137.86) = -1.98, printed p = .050. The derived p is 0.04969, which rounds to .050. The non-integer degrees of freedom are not stated as a Welch correction in the text, and the check reports the p value under the stated df only. The kernel verdict is REPRODUCED_CLEAN.

chk-4, t(142) = 2.07, printed p = .041. The derived p is 0.04026, which rounds to .040 at three decimals. The printed statistic is itself rounded, so the t value can lie between 2.065 and 2.075. Over that interval the derived p runs from 0.0398 to 0.0407, which overlaps the printed interval of .0405 to .0415. The printed value is therefore within rounding bounds. Degrees of freedom 142 equal 144 minus 2, consistent with the time 2 sample of 73 ML and 71 EAL. The kernel verdict is REPRODUCED_CLEAN.

chk-5, chi-square difference Δχ2(4) = 1.259, printed p = .868. The derived upper-tail p is 0.8683, which rounds to .868. The kernel verdict is REPRODUCED_CLEAN.

Discrepancies that were not counted as findings. Table 1 reports Cohen's d "calculated using the pooled standard deviation." I recomputed d from the printed means, standard deviations, and group sizes of 80 at time 1 and 73 and 71 at time 2. Most printed values reproduce within rounding. Three do not. The age row at time 1 prints d as 0.01, but the printed means 55.51 (3.34) and 55.18 (3.47) give a pooled standard deviation of 3.406 and d of 0.097. The text reports t(158) = 0.63 for the same comparison, and a t value near 0.6 is consistent with d near 0.10, so the printed 0.01 looks like a single-cell error contradicted by the text. The WPPSI Block Design row at time 1 prints d as 0.16, but the printed means 20.13 (2.87) and 20.79 (4.09) give d of 0.187 in absolute value. The CELF Expressive Vocabulary row at time 2 prints d as 0.52, but the printed means 20.55 (7.16) and 16.68 (8.52) give d of 0.492. No kernel check type in this bundle recomputes standardized mean differences, so these three cells were not counted.

The sign convention for d is not stated. Several rows print a positive d where the ML mean is lower than the EAL mean (for example YARC Sound Isolation), so the printed d appears to be an absolute value.

The percentages in the text describing the EAL group do not reproduce from the group size. The text states that "In the EAL group, 13.75 % of children were reported to have Urdu as their first language (n = 22), and 10 % were reported to be Punjabi speakers (n = 16)." Twenty-two children out of the 80 EAL children is 27.5 percent, and 16 of 80 is 20 percent. The printed percentages equal 22 and 16 divided by 160, the full sample. The paper does not say which denominator it intends. This wording discrepancy was not counted.

The significance stars in Table 3 were not recomputed. The table prints correlations and stars but not the sample size for each cell, so a deterministic p value for each correlation cannot be recomputed from the printed content.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The value that would reproduce each uncounted d cell is stated here, derived from the printed means and sample sizes. For the CELF Expressive Vocabulary time 2 cell, printed d of 0.52 requires a pooled standard deviation between 7.37 and 7.52 for the observed mean difference of 3.87, while the printed standard deviations give 7.86. For the WPPSI Block Design time 1 cell, printed d of 0.16 requires a mean difference of about 0.565 for the printed pooled standard deviation of 3.533, while the printed means differ by 0.66. For the age cell, printed d of 0.01 requires a mean difference of about 0.034 for the printed pooled standard deviation of 3.406, while the printed means differ by 0.33.

For the five checked statistics, the sensitivity analysis is the rounding bound on the printed statistic. For chk-4 the interval of 2.065 to 2.075 is the only source of variation that matters, and the printed p of .041 lies inside the range it produces.

Values in this report are of three kinds. Printed values are the sample sizes, means, standard deviations, t statistics, degrees of freedom, p values, and percentages quoted above. Derived values are the recomputed p values, pooled standard deviations, Cohen's d values, percentages, and the rounding ranges, all computed in this audit. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the three uncounted d cells is a difference in the sample used for the standardized mean difference, such as a complete-case subset or a pooled standard deviation computed from a different sample. The paper does not state its sample for Table 1 d, and the complete-case n values are not printed. A transcription error in one printed cell is a second explanation, and the age cell is the one most consistent with that explanation because the text reports a statistic that implies a larger d. Neither explanation is established by the printed material.

The alternative that the t tests used Welch's correction is plausible. Several printed degrees of freedom are non-integer (153.65, 137.86, 143.77, 154.34, 148.84, 111.70, 112.44, 131.33), which is the pattern a Welch-type test produces. The recomputed p values in chk-3 and chk-4 use the printed non-integer df directly, and they agree with the printed p values. The Methods do not state the test family, so this is an inference from the printed df and is not counted as a finding.

The alternative that p values were corrected for multiple comparisons is not tested here. The paper reports many t tests across measures, but the Methods do not describe a correction, and the text does not describe any adjusted p value. No adjusted p value is recomputed in this audit, and no finding is asserted.

## Limitations & Scope of Verdict

The audit covers the printed numbers in the JATS XML: the five test statistics checked, the Table 1 means and standard deviations used for the Cohen's d recomputation, the time 2 sample sizes, and the EAL percentages in the text. It does not reproduce the structural equation model, because the covariance matrix was not printed and the model was fitted with full information maximum likelihood on missing data. It does not check the Table 3 correlation stars, because per-cell sample sizes are not printed. The figures were not read.

The verdict is REPRODUCED_CLEAN, resting on five nhst checks that all reproduce their printed p values within rounding bounds. Three Cohen's d cells and one percentage denominator are listed as discrepancies and are not counted as findings. The verdict does not assert that those discrepancies are errors, and it does not characterize the authors' intent. It reports what the printed numbers do and do not reproduce.

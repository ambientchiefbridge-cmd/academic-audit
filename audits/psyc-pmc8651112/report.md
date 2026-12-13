# Audit Report: Nurses and physicians attitudes towards factors related to hospitalized patient safety.

- Work ID: `psyc-pmc8651112`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0260926`
- PMCID: `PMC8651112`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC8651112, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 digest recorded in the source snapshot (`04b488690776cd10363ee83e76b64be426ce697933cc76e88afaa0ee8de683ed`). The article is a cross-sectional survey of Polish nurses and physicians who completed the Polish adaptation of the Safety Attitudes Questionnaire short form (SAQ-SF). The Methods state that 1,133 questionnaires were analysed, including 606 from nurses and 527 from physicians. The publisher metadata in the XML lists a received date of 2021-06-21, an accepted date of 2021-11-19 and a published date of 2021-12-07. These dates are printed values read from the source record and were not recomputed.

The study contains four tables and no figures. Table 1 reports unit type, gender, patient age group and seniority by profession with categorical p-values. Table 2 reports SAQ-SF subscale means and standard deviations for each subgroup, with one-way F statistics and p-values. Table 3 reports the number and percentage of respondents scoring 75 or more on each of six subscales, by profession, with p-values. Table 4 compiles results from prior studies and contains no statistics that could be recomputed from the paper.

## Audited Claims & Verbatim Quotes

Twelve printed statistics were selected for recomputation because they can be recomputed from the printed counts or from the printed F statistics and degrees of freedom. Eight are F-tests in Table 2: six professional-group comparisons (teamwork climate, safety climate, job satisfaction, stress recognition, perception of management and work conditions), one gender comparison for teamwork climate, and one seniority comparison for stress recognition. Four are categorical p-values: the teamwork climate, safety climate and perception of management rows of Table 3, and the age-group row of Table 1.

The verbatim source locators for each check were produced with the `quote` command and are stored in `proof.json`. The quoted table cells include, for example, the printed cell `F(1,1131) = 19.6, p<0.001` from Table 2 and the printed row `≥ 75 116 19.1 134 25.4 0.013` from Table 3. The Methods sentence `the one-way ANOVA analysis was performed` is used as the methods quote for the F-test checks, and the sentence `The statistical significance level was set at α = 0.05` is used for the categorical checks.

The Methods do not name the test used for the categorical p-values in Tables 1 and 3. This report therefore treats the test as unknown and evaluates three variants: Pearson chi-square without continuity correction, Pearson chi-square with Yates continuity correction, and Fisher exact test. Only the Yates-corrected variant reproduced the printed values in the teamwork climate, safety climate and age-group rows. The perception of management row reproduces under all three variants.

## Deterministic Forensic Verification

The F-test checks used the `nhst` kernel with the printed F statistic, numerator and denominator degrees of freedom, and printed p-value. The kernel reproduced all eight printed p-values. Recomputed upper-tail p-values were 1.05e-05 for F(1,1131) = 19.6, 0.009874 for F(1,1131) = 6.68, 2e-08 for F(1,1131) = 31.9, 0.0 at the reported precision for F(1,1131) = 48.4, 5e-08 for F(1,1131) = 30.1, 2.14e-06 for F(1,1131) = 22.7, 8.15e-06 for F(1,1064) = 20.1, and 0.002071 for F(4,1094) = 4.24. Each of these agrees with the printed p-value at the printed precision.

The stated sample sizes were also checked against the degrees of freedom. The professional-group rows use N = 1133 and two groups, which gives df2 = 1131 as printed. The gender row uses 743 women and 323 men, which sum to 1066 and give df2 = 1064. The seniority row uses 69, 177, 180, 230 and 443 respondents, which sum to 1099 and give df2 = 1094 with five groups. All three subgroup totals match the printed denominators.

The four categorical checks used the `contingency` kernel. For the teamwork climate row of Table 3 (nurses 116 of 606 and physicians 134 of 527 at or above 75 points), the Yates-corrected chi-square p-value is 0.013408, which rounds to the printed 0.013. The uncorrected chi-square p-value is 0.010941 and the Fisher exact p-value is 0.011939, and neither rounds to 0.013. For the safety climate row (133 of 606 and 148 of 527), the Yates p-value is 0.020526 (printed 0.021), against uncorrected 0.017053 and Fisher 0.019004. For the perception of management row (76 of 606 and 106 of 527), all three variants round to the printed 0.001, so that row does not separate the variants. For the age-group row of Table 1 (509 and 13 nurses, 447 and 3 physicians), the Yates p-value is 0.048221 (printed 0.048), while the Fisher p-value is 0.039899 and the uncorrected p-value is 0.025868.

As a derived check outside the kernel, the one-way ANOVA F-statistics for the professional-group comparison were reconstructed from the printed subscale means and standard deviations for nurses (n = 606) and physicians (n = 527). The point reconstructions were 19.513, 6.664, 31.910, 48.417, 30.138 and 22.672. Propagating the printed two-decimal rounding of every mean and standard deviation over all 16 corner combinations gives intervals of [19.412, 19.614], [6.610, 6.719], [31.812, 32.009], [48.291, 48.544], [30.040, 30.237] and [22.590, 22.755]. The printed F values 19.6, 6.68, 31.9, 48.4, 30.1 and 22.7 lie inside these intervals.

A second derived check compared subgroup-weighted means for two partitions that both sum to N = 1133, professional group and unit type. The weighted means across the six subscales agree to within 0.01 for every subscale (for example 64.64 by profession and 64.65 by unit type for safety climate). This is a consistency observation derived from printed values, not a kernel verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram summarises the procedure. Printed values were taken from Tables 1 to 3 and the Methods. The p-values were recomputed under each candidate test variant, and each was compared with the printed p-value at the printed number of decimals.

For the Table 3 teamwork climate row, the printed value 0.013 corresponds to the rounding interval from 0.0125 up to but not including 0.0135. Only the Yates-corrected value (0.013408) falls inside that interval. If the uncorrected Pearson test had been reported, the printed value would have been 0.011 instead. This means the printed value is sensitive to the choice of continuity correction at the third decimal place. The same holds for the safety climate row, where the Yates value 0.020526 sits just above the lower rounding bound of 0.0205, and for the age-group row of Table 1.

For the F-tests, a one-decimal printed F value carries a half-unit rounding bound of 0.05 and a two-decimal value a bound of 0.005. For the printed F values of 19.6, 31.9, 48.4, 30.1 and 22.7, the admissible p-value stays below 0.001 across the full rounding bound. For the printed F of 6.68, the admissible p-value range is 0.009847 to 0.009902, which rounds to the printed 0.01. For the printed F of 4.24 with df 4 and 1094, the admissible range is 0.002053 to 0.002090, which rounds to the printed 0.002.

Three further F-test rows in Table 2 for unit type and patient group have printed F values of 0, 0.01 and 0.03 with p-values of 0.976, 0.935 and 0.854. These are the rows that the point-estimate precheck flagged as MINOR_NHST_DRIFT. At the printed precision, the admissible F range for the first row is 0 to 0.5, which gives a p-value range of 0.480 to 1.000 and contains 0.976. The F range for 0.01 is 0.005 to 0.015 and gives p from 0.903 to 0.944, which contains 0.935. The F range for 0.03 is 0.025 to 0.035 and gives p from 0.852 to 0.874, which contains 0.854. These rows are therefore consistent with the printed rounding and were not counted as discrepancies.

## Falsification Checks & Alternative Explanations

Each of the twelve checks carries a methods quote. The F-test checks reproduce under the assumption that each reported F is an ordinary one-way ANOVA on the stated subgroup sizes. The Methods describe a MANOVA followed by one-way ANOVAs, which supports that reading. The Methods also describe regression models standardised for profession, ward and experience. Those models would produce different degrees of freedom and different F values, so the reproduction is consistent with the unadjusted one-way reading but does not establish that it is the model used.

The categorical checks reproduce only under the Yates-corrected variant for the teamwork climate, safety climate and age-group rows. The Methods do not name the test, so the reproduction identifies a variant that matches, not the test the authors reported using. A different test that happens to produce the same p-values to three decimals cannot be excluded from the printed data alone.

Two Table 1 percentages were recomputed against different denominators than the printed group sizes. The gender row for nurses reports 553 women as 95.34 percent, which equals 553 divided by 580, the sum of the printed nurse gender counts. Divided by the printed N of 606 it would be 91.25 percent. The physician gender row reports 190 women as 39.09 percent, which equals 190 divided by 486, while 527 would give 36.05 percent. The age-group row for nurses reports 509 as 97.51 percent, which equals 509 divided by 522, while 606 would give 83.99 percent. These percentages are internally consistent with the printed counts, and the printed counts are consistent with the printed subgroup totals in Table 2. The source of the lower denominators is not stated in the paper, and the table has no missing-data footnote. This is recorded as a discrepancy and was not counted as a defect.

The Methods state a Bonferroni-adjusted threshold of p < 0.008 for the six subscale ANOVAs. Two printed p-values in Table 2, 0.01 for the professional-group safety climate comparison and 0.011 for the gender safety climate comparison, lie above that threshold. The Results text describes differences as significant at p < 0.05 in some places. This observation concerns how the text interprets the printed values and was not evaluated further.

## Limitations & Scope of Verdict

The verdict covers twelve recomputed statistics drawn from Tables 1 to 3 and the Methods text of the JATS record. Table 4, which compiles external studies, was not recomputed. The six supplementary entries listed by the precheck were not opened, and no raw survey data were available, so no item-level or scale-level recomputation was possible.

The categorical checks depend on an inferred test variant, as described above. The F-test checks depend on the reading of each F as a one-way ANOVA on the stated subgroup sizes. Both dependencies are recorded in the falsification fields, and neither is a finding of the audit.

The verdict is REPRODUCED_CLEAN. It reports that the printed statistics that could be recomputed reproduce at their printed precision under the stated readings. It does not assess the validity of the survey design, the sampling frame, the response-rate calculation or the interpretation of the results.

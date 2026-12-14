# Audit Report: Advancing Research to Eliminate Mental Illness Stigma: The Design and Evaluation of a Single-Arm Intervention Among University Students in Singapore

- Work ID: `educ-pmc7283943`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01151`
- PMCID: `PMC7283943`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc7283943` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7283943&retmode=xml` (SHA-256: `bf7b241d36c77d15b66106ef98c11205304c1eed81c59bba605c7cd826375df8`)

The target is a single-arm educational and contact-based anti-stigma intervention on depression, delivered to university students in Singapore and published in Frontiers in Psychology (DOI `10.3389/fpsyg.2020.01151`). The Results section states that the pre-intervention sample consisted of 390 students aged 18 to 31 years, and that 326 students completed the 3-month follow-up assessments, a retention rate of 83.6 percent. The outcomes were the weak-not-sick and dangerous/unpredictable subscales of the Depression Stigma Scale, the Social Distance scale, and a depression knowledge score, each measured before the intervention, after it, and at 3 months. The analysis used linear mixed models, first unconditional (Table 2) and then covariate-adjusted (Table 3). The canonical source is the PMC JATS XML snapshot listed above. Table 1 (baseline characteristics), Table 2 (unconditional scores and Cohen's d), and Table 3 (covariate-adjusted coefficients with 95 percent confidence intervals) are the three tables in the record. The figures were not read for numeric values.

## Audited Claims & Verbatim Quotes

The audit tested three classes of printed statements. The first is the 95 percent confidence intervals and p-values in Table 3 for three coefficients. The second is the count and percentage blocks in Table 1, which are checked against the stated sample of 390. The third is the Cohen's d values in Table 2, which were recomputed from the printed means and standard deviations under the pooled-SD definition the table footnote states.

The methods sentence that governs the model choice reads: "Linear mixed models were used to assess the effects of the intervention and to account for missing data, individual heterogeneity and repeated measurements on the same individuals over time." The Results sentence that fixes the sample reads: "The pre-intervention sample consisted of 390 students from a university in Singapore aged 18-31 years." The Table 3 row for the weak-not-sick time coefficient reads "Time 1.1 (0.3-1.9) 0.008", and the text reports the same coefficient as "(β = 1.1, p-value = 0.008)". The dangerous/unpredictable time coefficient in Table 3 reads "-1.9 (-3.4 to -0.4) 0.013". The interaction between time and family or friends with mental illness for social distance reads "Time × Family or friends with mental illness 0.6 (0.2-1.0) 0.005".

## Deterministic Forensic Verification

Seven checks were run and all seven reproduce within the stated rounding.

Three regression checks (`regression_consistency`) test whether each printed p-value is consistent with the printed coefficient and interval under a normal approximation. For the weak-not-sick time term, the derived standard error is 0.408 and the derived two-sided p is 0.0070, against a printed 0.008. For the dangerous/unpredictable time term, the derived standard error is 0.765 and the derived p is 0.0130, against a printed 0.013. For the time-by-family interaction on social distance, the derived standard error is 0.204 and the derived p is 0.0033, against a printed 0.005. Each derived value is computed by this audit from the printed interval. Across the rounding range of the printed beta and interval ends, the derived p-values span 0.0027 to 0.0155, 0.0084 to 0.0193, and 0.0003 to 0.0166, respectively, and each printed p lies inside its span.

Four Table 1 checks (`supplement_conservation`, denominator mode) test whether the count rows sum to the stated sample of 390 and whether the printed percentages reproduce under that denominator. The gender rows (235 and 155) sum to 390, and the derived percentages 60.26 and 39.74 print as 60.3 and 39.7. The ethnicity rows (323, 12, 37, 18) sum to 390, with derived percentages 82.82, 3.08, 9.49 and 4.62, which print as 82.8, 3.1, 9.5 and 4.6. The year-of-study rows (130, 97, 79, 84) sum to 390, with derived percentages 33.33, 24.87, 20.26 and 21.54, which print as 33.3, 24.9, 20.3 and 21.5. The close friends or family rows (166 and 224) sum to 390, with derived percentages 42.56 and 57.44, which print as 42.6 and 57.4.

Table 2 Cohen's d values were recomputed by this audit as the difference in means divided by the pooled SD of the two time points. For dangerous/unpredictable, pre to post gives -0.593 against a printed 0.60. For social distance, pre to post gives -0.535 against a printed 0.54. For depression knowledge, pre to post gives 1.081 against a printed 1.09, and pre to 3 months gives 0.750 against a printed 0.75. For weak-not-sick, pre to post gives -0.136 against a printed 0.10. The rounding range of the printed means and SDs for that comparison spans 0.089 to 0.186, so the printed value lies inside it. These Cohen's d checks are reported as derived values and were not entered as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that would produce a mismatch is a printed p-value that is inconsistent with its printed interval, or a count row whose denominator differs from the stated sample. Neither occurred for the seven checked rows. For each regression row, the counterfactual is the p-value that would be implied if the printed interval were the true interval and the printed beta were the true center; those derived values lie within the stated rounding of the printed p-values. For each of the four Table 1 blocks that sum to 390, the counterfactual is a denominator other than 390; the printed percentages reproduce under 390 and the audit did not test other denominators for these blocks.

The sensitivity analysis is limited to rounding. Every value labeled derived above was computed by this audit from printed numbers, and no value was read off a figure image.

Several discrepancies were seen but not counted. The first is that the weak-not-sick time coefficient is positive (+1.1) in the covariate-adjusted model, while the unadjusted means in Table 2 fall from 4.5 to 4.2. The text reports the adjusted direction explicitly, so the difference is between models and not an internal contradiction. The second is that the text gives p = 0.038 for social distance from post-intervention to 3 months, while Table 2 prints 0.042. Both values fall below 0.05, so the decision is unchanged. The third is that the depression knowledge row of Table 2 prints 0.875 in the post-to-3-month p-value position. The printed 0.75 in the effect-size position equals the derived pre-to-3-month d, and the text describes the comparison as significant, so the 0.875 appears to be a single-cell alignment error. The fourth is that the text describes d = 0.75 as the comparison "at the 3-month follow-up compared to post-intervention", while the derived post-to-3-month d is 0.27 and the derived pre-to-3-month d is 0.75.

## Falsification Checks & Alternative Explanations

The alternative explanation for a matching p-value is a different model than the one printed, such as covariate-adjusted versus unadjusted, or a different tail or df. The three regression checks use only the printed coefficient, interval and p-value of each row, so they test internal consistency of each row and do not test which covariates were included. The methods sentence quoted above confirms that the linear mixed model accounts for repeated measures, which is the model family behind the printed p-values.

The alternative explanation for the Table 1 denominators is that some rows were drawn from different numbers of respondents. Two rows in Table 1 do not sum to 390 and were not counted. The course-of-study rows (STEM 228, non-STEM 160) sum to 388. The STEM percentage 58.5 reproduces under 390 (derived 58.46), but the non-STEM percentage 41.2 reproduces only under 388 (derived 41.24; under 390 it would be 41.03, which prints as 41.0). The past-experience rows (yes 86, no 301) sum to 387, and the printed 22.2 and 77.8 reproduce under 387 (derived 22.22 and 77.78) but not under 390 (derived 22.05 and 77.18). The Results text does not state the number of missing responses for these two variables. Under the audit rules, a mismatch that disappears only under a denominator the paper does not disclose is reported here and is not a finding. The four rows that do sum to 390 were checked as substantive conservation checks above.

The alternative explanation for the depression knowledge p-value of 0.875 is a typesetting shift of the effect-size and p-value columns. This is consistent with the printed 0.75 appearing in the effect-size position, and the audit did not count it as a finding.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and covers seven checks: three regression consistency checks on Table 3 and four denominator conservation checks on Table 1. The checks are arithmetic checks on printed values. They do not test whether the model was specified correctly, whether the random-effects structure matches the design, or whether the outcome measures are valid. No raw data, supplementary data, or analysis code were available, and the audit did not attempt to obtain them. The Table 2 and Table 3 p-values were not recomputed from raw data. The Cohen's d values were checked from printed summary statistics only, with the pooled-SD definition taken from the table footnote. Figures were not read for numeric values.

The reference-list citation check returned an HTTP 429 error during precheck, so citation integrity was not evaluated. The discrepancies listed under the counterfactual section were not counted and do not change the verdict. The verdict applies to the printed numbers in this PMC record and not to any later version of the article.

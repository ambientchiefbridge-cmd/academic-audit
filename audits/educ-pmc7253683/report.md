# Audit Report: The Early Elementary School Abbreviated Math Anxiety Scale (the EES-AMAS): A New Adapted Version of the AMAS to Measure Math Anxiety in Young Children

- Work ID: `educ-pmc7253683`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01014`
- PMCID: `PMC7253683`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc7253683` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7253683&retmode=xml` (SHA-256: `317e5f1ed02a3d65d3f7faf485a14cf4432c2273bf735c91d2f29db23e2eae83`)

The paper reports two studies of a 9-item pictorial math anxiety scale for six- and seven-year-old pupils. Study 1 uses one Italian sample of 150 children (two grades) to test a two-factor confirmatory model, measurement invariance across genders, gender differences, and a correlation with a math test. Study 2 uses 223 pupils from Forli (Italy, n = 103 derived from the printed df) and Belfast (UK, n = 120 derived from the printed df) to test language invariance, group means, gender differences in Table 7, and correlations with math performance, teacher ratings, a longer scale (CMAQ-R) and a single state-anxiety item. The JATS XML was cached and hashed as listed above. The supplementary tables were not retrieved.

## Audited Claims & Verbatim Quotes

The primary claim is that the scale has a two-factor structure, is invariant across genders and languages, and shows no gender difference in math anxiety. The quotes below are taken from the cached JATS source.

- Table 7 (Study 2), gender t-tests: "EES-AMAS Italy 20.73 (7.72) 21.44 (7.86) -0.456(101) 0.650 4.30 UK 21.12 (6.54) 20.11 (6.65) 0.839 (118) 0.403 3.74".
- Study 1 validity: "there was a negative correlation between MA and math achievement (-0.21; p < 0.01)".
- Study 1 fit: "SBχ 2 = 41.67, df 26, p < 0.05, SBχ 2 /df 1.6".
- Study 2 text, group means: "Learning: Mean Italian = 10.9, SD Italian = 4.7; Mean British = 9.1, SD British = 3.5; Evaluation: Mean Italian = 10.9".
- Table 7, Italian learning row: "Learning anxiety Italy 9.87 (4.59) 10.44 (4.98) -0.595(101) 0.553 4.03".
- Study 2 participants: "The participants were 223 early elementary school students (mean age = 6.7 years; SD = 0.6; 47% female) 46% attending primary school in Forlì".

- Study 2 text, invariance: "Model 2 - Model 3 = 1.40, p = 0.703"; Table 5 prints 0.704 for the same step.

The Study 2 learning sentence is the claim that gives the main discrepancy. The Italian sex-specific learning means in Table 7 are the printed values for the same Study 2 Italian sample, so the overall learning mean must fall between them.

## Deterministic Forensic Verification

Row counts. Table 7 has 10 gender t-tests (5 measures in 2 countries); each was run and each was sealed, and all 10 reproduce. The Study 1 correlation and the Study 1 fit statistic were run and sealed; both reproduce. The Study 2 Table 7 subgroup means were run as weighted-mean conservation checks on the sibling variables (see the list below). Table 6 has 20 correlation cells with significance stars; they were recomputed but not sealed, because the sample size per correlation is not printed. Table 3 and Table 5 contain 6 chi-square differences; all 6 were run from the printed scaled difference and its df, and all 6 reproduce. The text repeats these p-values, and one of them (0.703) does not reproduce. Table 2 has 9 items and Table 4 has 18 item rows; these have no kernel mode for item-level statistics. In total 20 checks were sealed, of which 18 reproduce and 2 are discrepancies.

Sealed checks. Each Table 7 t-test was recomputed as a two-sided p from the printed t and df and compared with the printed p; the Study 1 r-test used df = 150 - 2 = 148 and gave p = 0.0099, consistent with the printed bound p < 0.01; the Study 1 chi-square fit gave p = 0.0265, consistent with p < 0.05.

Weighted-mean conservation on the Table 7 sibling variables. The sex-specific means were combined with the sex counts derived from the printed df (Italy 103 = 101 + 2; UK 120 = 118 + 2) and the printed female percentages.
- Italian EES-AMAS total: implied 21.01 against printed 21.01. Reproduces.
- Italian teacher rating: implied 3.54 against printed 3.54. Reproduces.
- Italian evaluation (text 10.9): implied 10.91 against 10.9. Reproduces.
- Italian learning (text 10.9): implied 10.10 against 10.9. Discrepancy, sealed as the finding.
- Italian math test: the df of 98 implies n = 100, so missing cases exist but are not stated. The implied mean is 21.80 with a 60/40 split and 21.83 with a 61/39 split. Inconclusive, not sealed.
- UK EES-AMAS total: implied 20.60 against 20.59. Reproduces within the allowance.
- UK teacher rating: implied 3.52 against 3.52. Reproduces.
- UK learning (text 9.1): implied 9.08 against 9.1. Reproduces.
- UK evaluation (text 11.5): implied 11.54 against 11.5. Reproduces.
- UK math test: implied 22.49 with 58 male and 62 female, against printed 22.47. Gap 0.024, above the 0.01 allowance at two decimals. The split is not printed; 57 male and 63 female gives 22.48. Not sealed as a finding, because the result depends on an unprinted count.

The main sealed finding, chk-learning-italy-mean, is the Italian learning mean. The printed sex-specific means are 9.87 (male) and 10.44 (female), and the printed overall value in the text is 10.9. Any integer split of the Italian sample gives an overall mean between 9.87 and 10.44, so the printed 10.9 cannot be reproduced under any split. The kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. The discrepancy is recorded with severity tier2_table_arithmetic.

The second sealed finding, chk-dchi2-text-structural, is a third-decimal difference. The text gives 1.40 with p = 0.703; 1.40 on 3 df, with bounds 1.395 to 1.405, gives p from 0.7044 to 0.7067. Table 5 prints 0.704, which is within rounding of that range. The text value is about 0.001 too low. It does not change the non-significant result.

Numbers derived rather than printed: the Italian and UK sample sizes (103 and 120), the sex counts (62 and 41 for Italy, 58 and 62 for UK), the Study 1 learning and evaluation means (11.09 and 10.68, from the Table 2 item means), and the Study 2 total-sample mean age (6.79). The printed values are the t statistics, df, p values, means, SDs, correlations, chi-square values and the sentences quoted above.

Bayes factors. Recomputing the JZS Bayes factor (Cauchy prior with r = 0.707, as stated in the text) from the printed t values and the derived sex counts reproduces the printed BF01 values for the Italian EES-AMAS (4.30), Learning (4.03), Evaluation (4.65), the UK EES-AMAS and Evaluation (3.74), and the Study 2 total score (6.23). The Italian teacher rating gives 4.23 against 4.22 printed and the UK teacher rating 5.12 against 5.11. These are not kernel checks and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single text value that cannot be an average of the two printed sex-specific values. The sex counts are not printed, so the check was run against every integer split of the Italian sample. The overall mean of any split lies between the two group means, so the printed 10.9 falls outside the range of every split. The bound is 9.87 at the lower end and 10.44 at the upper end; the printed value exceeds the upper end by 0.46, which is far larger than any rounding of the printed values (at most 0.005 on each of the three printed means).

Rounding bounds. The Italian learning total is printed at one decimal (10.9, interval 10.85 to 10.95). The kernel allowance for the weighted-mean check at one decimal is 0.10; the gap from the implied 10.10 is 0.80, eight times that allowance. Using two decimals for the total (10.90) does not change the outcome.

Counterfactual values. Holding the printed female mean at 10.44, the printed overall 10.9 would require a male learning mean of about 11.20 (derived: (10.9 x 103 - 41 x 10.44) / 62), instead of the printed 9.87. No such value is printed. The printed evaluation mean in the same sentence is also 10.9; a transcription from that value is one possible explanation, which the source does not establish.

The UK math test sensitivity is recorded for transparency: with 62 female pupils the implied mean is 22.49 against 22.47; with 63 female it is 22.48. Neither the Italian math test nor the UK math test forms a sealed finding.

## Falsification Checks & Alternative Explanations

Alternative denominators. No missing data are disclosed for the Study 2 Italian sample. The subgroup counts are derived, and the conclusion does not depend on them: any split of the sample gives an overall mean between 9.87 and 10.44.

Alternative sample. The Study 1 Italian learning mean (11.09, derived from the printed item means) is also not 10.9. The Study 2 Table 7 data are the only Study 2 source for the sex-specific learning means.

Alternative averaging scheme. Averaging the two printed sex means with equal weights gives 10.16, still outside the rounding of 10.9. The subscale scores are sums over five items: the Italian learning item means in Table 4 add to 10.09 (derived), which agrees with the Table 7 derived value of 10.10 and not with 10.9.

Transcription. The learning and evaluation values in the same sentence are both 10.9. A copy from one to the other is consistent with the data, but the source does not show which value is correct, so no cause is assigned.

Items not sealed, with reasons.
- Scaling of the chi-square differences (Tables 3 and 5): the paper names the Satorra-Bentler scaled difference test, but every printed difference equals the plain subtraction of the two printed SBχ 2 values, and the scaling factors are not printed. The p-values were checked against the printed differences and sealed; whether the differences themselves were scaled cannot be recomputed.
- Table 6 correlation stars: the sample size for each correlation is not printed. With N = 103 (Italy) and N = 120 (UK), every printed star level reproduces; no sealed check was made on derived N.
- UK subscale totals in Table 7: the male total 21.12 against the sum of the subscale means 9.28 and 11.86 (21.14), and the female total 20.11 against 8.89 and 11.24 (20.13). Each gap is 0.02, which exceeds the 0.015 combined rounding of three printed values. No kernel mode tests a total mean against subscale means, so this is reported without a sealed check. No missing data are disclosed for this sample.
- UK math test mean in Table 6 (22.47): see the split-dependence above.
- Italian math test mean in Table 6 (21.83): the df of 98 indicates missing cases that are not stated.
- Study 2 mean age: the derived weighted mean is 6.79 against the printed 6.7. The gap of 0.09 is inside the two-half-unit allowance at one decimal (0.10), so it was not sealed. The derived pooled SD of about 0.68 against the printed 0.6 was not sealed for the same reason, because the kernel tolerance for SD at one decimal is wider than the gap.
- Italian item means (Table 4 total 20.99) against Table 6 (21.01), and UK item means (20.62) against Table 6 (20.59): both within the summed rounding.

Near-threshold rows. The Italian EES-AMAS t-test p = 0.650 is at the upper edge of rounding (the computed p at the printed t is 0.6494). The Study 1 Bayes factor is printed as 3.70 and then described as 3.71 times more likely. The Study 2 Italian SD is printed as 7.7 for a value that is 7.75 in Table 6. The text states that all UK item-corrected correlations are above 0.30 and the printed UK value for the first item is 0.30; the Study 1 statement "above 0.32" has the same boundary in Table 2 (0.32 for item 2). These differences are at the rounding bound and were not sealed.

Labels. The text labels the Study 1 and Study 2 invariance steps as "Model 4 - Model 5" where the table gives "Model 3 - Model 4". The Study 2 text labels the UK evaluation SD as "SD female". These are labelling points without numeric effect.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached JATS XML: the three tables with gender and language statistics (Tables 3, 5 and 7), the Study 1 validity and fit statements, and the Study 2 group means in the text. The data are described as available on request and were not retrieved; the supplementary tables (including Supplementary Table S1 and the supplementary figures) were not retrieved, and no item-level data were available. The sample sizes per sex are derived from printed degrees of freedom and rounded percentages, and the sealed finding does not depend on them. The Satorra-Bentler scaled differences and the correlation sample sizes are not reproducible from printed values.

The verdict rests on the printed text of one overall learning mean. It also covers one text p-value that differs in the third decimal. It does not state why either printed value differs from the table. It does not estimate what the authors intended, and it does not bear on the gender-difference tests, which use the printed sex-specific values and reproduce. The headline impact is recorded as unclear, because the paper gives no printed test of the Italy-UK learning difference that the 10.9 value enters.

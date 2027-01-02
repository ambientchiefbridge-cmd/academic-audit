# Audit Report: Factors associated with healthy aging in Latin American populations.

- Work ID: `ml-pmc10504086`
- Track: `ml-compbio`
- DOI: `10.1038/s41591-023-02495-1`
- PMCID: `PMC10504086`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

This 2023 report examines risk factors for cognition and functional ability in older adults from Latin American countries, with longitudinal comparison samples from Costa Rica and China. The canonical source is the PubMed Central JATS record:

- `pmc_pmc10504086` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10504086&retmode=xml` (SHA-256: `4f0ea2eb86edfa6e57811d75d7b20f66802ce1f87e977754f739fa0f5e4d4a77`)

The article reports a cross-sectional sample of 31,680 participants from Chile, Uruguay, Ecuador and Colombia, and a longitudinal population of 9,258 participants from Costa Rica and China. The Abstract and Results give a total of 44,394, while the Figure 1 legend gives 40,938. The supplementary files were not retrieved, so every check below uses the main text, Tables 1 to 4 and the Figure 1 legend only. Sums described as derived were computed from printed values in this audit and do not appear in the article.

## Audited Claims & Verbatim Quotes

Ten count comparisons, five mean ages, two F tests, 21 coefficient P values and eight coefficients were audited, 46 sealed checks in all. Each sealed check records its verbatim source locator in the proof.

1. Country counts in the Methods: "Chile (2016, n = 1,301; females = 689", "Uruguay (2011, n = 1,450; females = 798", "Ecuador (2012, n = 5,235; females = 1,530", and "Colombia (2015, n = 23,694; females = 1,357". Each is compared with the female row of the same country in Table 1.
2. The pooled female count in the Methods, "female = 16,074", compared with the four female rows of Table 1.
3. The total sample: the Abstract reports "n = 44,394 participants" and the Figure 1 legend reports "total n = 40,938 participants".
4. The longitudinal samples: "Costa Rican Study on Longevity and Healthy Aging (CRELES), n = 5,694" and "Chinese Longitudinal Healthy Longevity Survey Series, n = 3,564", compared with the longitudinal rows of Table 1, and "The final population from both the Costa Rica and China datasets totaled 9,258 participants".

The Methods also state "Thus, we collected 28,109 participants with complete values in the variables of the analyses". This figure is a complete-case count for the cognition model and was used as the exclusion statement in the falsification checks.

5. The t statistics and P values of Tables 2 to 4. The Table 2 footnote states: "The two-sided P value of a Student’s t-test was calculated for the β estimates of the regression."
6. The model F statistics, for example "F 1, 5,694 = 3.95, P < 0.00001", and the mean ages in the Methods, for example "mean age = 70.09" for Ecuador.

## Deterministic Forensic Verification

Forty-six checks are sealed, and every one returned a mismatch. Nine of them compare printed counts with Table 1 or the Figure 1 legend. Five of these nine used the matched consistency mode: four country checks set the text female count against the Table 1 female count for the same country, sex, endpoint and sample, with the printed country n as context, and one compared the two printed totals. The results are as follows.

- Chile: text 689, Table 1 855, gap 166. The printed n of 1,301 equals 855 + 446 (derived), so the text value implies 612 males, against 446 in Table 1.
- Uruguay: text 798, Table 1 920, gap 122. The printed n of 1,450 equals 920 + 530 (derived), so the text value implies 652 males, against 530 in Table 1.
- Ecuador: text 1,530, Table 1 2,767, gap 1,237. The printed n of 5,235 equals 2,767 + 2,468 (derived), so the text value implies 3,705 males, against 2,468 in Table 1.
- Colombia: text 1,357, Table 1 13,582, gap 12,225. The printed n of 23,694 equals 13,582 + 10,112 (derived), so the text value implies 22,337 males, against 10,112 in Table 1.
- Total sample: the Abstract and Results give 44,394 and the Figure 1 legend gives 40,938, a gap of 3,456. The legend total equals the printed components 31,680 + 9,258 (derived).

Four supplement-conservation checks used the denominator conservation mode, with the printed total as the main sample size and the Table 1 rows as the subgroup counts. For the pooled female count, the four female rows sum to 18,124 (derived) against the text value of 16,074, a gap of 2,050. For the Costa Rica longitudinal sample, the female and male rows sum to 1,751 (derived) against 5,694. For the China longitudinal sample, the rows sum to 4,287 (derived) against 3,564, a difference of 723. Across both longitudinal samples, the four rows sum to 6,038 (derived) against 9,258, a gap of 3,220.

Each of these nine is sealed as a finding with a tier 2 table-arithmetic severity.

### Regression t statistics against P values

The table footnotes say the P values come from two-sided Student's t-tests on the coefficients, and Tables 2 to 4 print t and P for every row. The residual degrees of freedom are the ones printed with each model's F statistic. Seventeen printed bounds fail, and all are sealed:

| Table | Model | Coefficient | t | Printed P | Recomputed P | Crosses 0.05 |
|---|---|---|---|---|---|---|
| 2 | LA-LMIC cognition | age | -3.74 | < 0.0001 | 0.00018 | no |
| 2 | LA-HIC functional ability | hypertension | 2.35 | < 0.01 | 0.019 | no |
| 3 | China cognition | sex | 2.66 | < 0.0001 | 0.0079 | no |
| 4 | Costa Rica functional ability | sex | 1.09 | < 0.05 | 0.28 | yes |
| 4 | Costa Rica functional ability | education | 3.01 | < 0.0001 | 0.0026 | no |
| 4 | Costa Rica functional ability | diabetes | 1.94 | < 0.0001 | 0.052 | yes |
| 4 | Costa Rica functional ability | hypertension | 3.08 | < 0.00001 | 0.0021 | no |
| 4 | Costa Rica functional ability | heart disease | 2.16 | < 0.00001 | 0.031 | no |
| 4 | Costa Rica functional ability | mental health symptoms | 3.99 | < 0.00001 | 6.7e-05 | no |
| 4 | Costa Rica functional ability | physical activity | 1.87 | < 0.0001 | 0.062 | yes |
| 4 | Costa Rica functional ability | alcohol consumption | 1.12 | < 0.05 | 0.26 | yes |
| 4 | China functional ability | sex | 3.02 | < 0.0001 | 0.0025 | no |
| 4 | China functional ability | diabetes | 1.31 | < 0.01 | 0.19 | yes |
| 4 | China functional ability | hypertension | 1.88 | < 0.0001 | 0.06 | yes |
| 4 | China functional ability | heart disease | 1.36 | < 0.01 | 0.17 | yes |
| 4 | China functional ability | mental health symptoms | 1.91 | < 0.00001 | 0.056 | yes |
| 4 | China functional ability | physical activity | 3.96 | < 0.00001 | 7.6e-05 | no |

No degrees of freedom can rescue these rows: a smaller df gives a larger P, and the normal limit at the largest t that rounds to the printed value is still above each bound. The other numeric P bounds in Tables 2 to 4 agree with their t.

For four Costa Rica and China cognition coefficients the table P agrees with its t but the Results text prints a stricter bound that does not. These are also sealed: Costa Rica sex (text P < 0.00001, t = 2.66, P = 0.0078), Costa Rica mental health symptoms (text P < 0.001, t = 2.10, P = 0.036), China mental health symptoms (text P < 0.00001, t = 2.19, P = 0.029) and China physical activity (text P < 0.00001, t = 2.73, P = 0.0064). For the functional ability models the text repeats bounds already covered by the Table 4 checks.

### Model F statistics

Two of the ten printed F tests fail. F(1, 5,694) = 3.95 gives P = 0.047 and F(1, 5,694) = 5.67 gives P = 0.017, both printed as P < 0.00001. The tables list 13 predictors. With 13 numerator df the same F values give P = 1.9e-06 and 2.0e-10, which meet the bound, so a misprinted numerator df is the likely cause. Both models remain significant either way. The other eight F values (565.61, 866.71, 535.21, 28.82, 974.02, 44.85, 22.78 and 28.7) meet their printed bounds with the printed df.

### Mean ages and female counts

Table 1 gives mean age by sex and country. Weighted by the printed n, the rows give 71.58 for Chile (Methods: 71.83), 70.94 for Uruguay (70.75) and 71.39 for Ecuador (70.09). The Ecuador value lies below both sex means, 71.48 and 71.3. The pooled mean printed as 70.81 is 70.95 from the eight table rows and 70.72 from the four country means in the same sentence. These five checks are sealed. Separately, the four country female counts in the Methods sentence sum to 4,374 (derived), against the 16,074 printed in that same sentence, which is sealed as a tenth count check.

### Coefficients in the text against the tables

Eight coefficients differ between the Results text and the table it cites, beyond rounding, and are sealed:

| Model | Coefficient | Text | Table |
|---|---|---|---|
| LA-HIC cognition | sex | 0.18 | -0.18 (Table 2) |
| LA-HIC functional ability | physical activity | 0.87 | -0.87 (Table 2) |
| LA-LMIC functional ability | education | -0.08 | 0.08 (Table 2) |
| LA-LMIC functional ability | SES | 0.27 | 0.04 (Table 2) |
| Costa Rica cognition | mental health symptoms | 0.18 | 0.16 (Table 3) |
| China cognition | mental health symptoms | -0.85 | 0.85 (Table 3) |
| Costa Rica functional ability | alcohol consumption | 0.15 | 0.13 (Table 4) |
| China functional ability | physical activity | 0.065 | 0.65 (Table 4) |

Four of these differ only in sign. The LA-LMIC text lists SES twice, as 0.27 and as 0.04; the second matches the table. The China value of 0.065 looks like a misplaced digit in 0.65.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison that each count check performed: a printed value from the text, a printed value from Table 1 or the legend, and the arithmetic that links them. Counts are integers, so no rounding bound applies to any of the gaps.

For the country female counts, a different sample definition would have to remove exactly the stated gap from the Table 1 female row while leaving the male row and the printed country n unchanged. Table 1 already sums exactly to the printed country n, so a smaller female count in the text would require the male row, or the country n, to be stated differently. The text female counts do not match the male rows either. For example, the Chile text value of 689 matches neither 855 nor 446, so relabelling the sex rows does not reconcile the values.

For the P values, the Methods say the t-tests were obtained "by assessing the mean of k = 10 iterations". When the ten t values share a sign, the mean of their P values is never below the P of the mean t, so averaging moves P in the wrong direction to explain the gap. If the iterations differed in sign, or if the P values came from a different calculation than the printed t, the rows could arise another way, but the paper does not describe one. A Bonferroni correction would raise the P values.

For the total sample, the Figure 1 legend is the sum of its two printed components. A total of 44,394 would require 3,456 participants beyond those components, and the paper does not describe such a group.

For the longitudinal samples, the two countries move in opposite directions. The Costa Rica table rows are 3,943 below the Methods figure, while the China table rows are 723 above it. A single attrition or exclusion rule applied to both countries cannot produce both differences, and the paper states no separate rule for either.

The Methods state that 28,109 participants had complete values for the cognition model and 27,991 for functional ability. These totals do not identify per-country or per-sex exclusions, so they cannot account for the female gaps, which range from 122 to 12,225 people.

## Falsification Checks & Alternative Explanations

Each matched check records the matched context and the alternatives tested. The same country labels, survey years and sex categories appear in the text and in Table 1, so the two values describe the same endpoint in the same sample.

Complete-case exclusion was tested first. The Methods give complete-case totals of 28,109 and 27,991 but no exclusion counts by country or sex. An exclusion confined to females that left the male rows and the country n unchanged would be a new claim that the paper does not make, so this alternative does not reconcile the printed values.

A swap of the sex labels was tested next. The text female values match neither the Table 1 female rows nor the male rows for the same country, so a swap does not reconcile the values.

A rounding explanation was considered and rejected, because every compared quantity is an integer count.

A different population definition was tested against the Methods, which describe each country's figures as the cross-sectional analyses of participants. The text and table describe the same population, so this alternative is not supported by the article.

The supplement checks record that the supplementary files were not retrieved. The declared missing count is entered as 0 because the paper prints no excluded or missing count for any sex row or longitudinal row. If the supplementary files contain such counts, the supplement checks would need to be rerun against them.

Transcription error in the source was considered and cannot be tested from the printed text alone. The discrepancies are reported as findings of the printed values, not as a judgement of how they arose.

## Limitations & Scope of Verdict

This verdict covers the internal consistency of printed sample sizes, sex-specific counts and subgroup denominators. It also covers the agreement of each printed t, F and P, the mean ages, and the coefficients printed in both text and tables. The regressions themselves were not rerun because no individual-level data were available.

The following items were checked or considered but not sealed:

- Cognition model F statistic: the text reports F(1, 28,109) = 565.61 with R-squared 0.22. The printed P agrees with this F. An R-squared of 0.22 with this F implies about 14 numerator df (derived), not the printed 1, but the R-squared is an average over folds, so the F statistic cannot be reconstructed. Status: inconclusive.
- Cognition model MSE and RMSE: the text reports MSE 4.94 and RMSE 2.42. The square root of 4.94 is 2.22 (derived), so the pair does not match as a direct relationship, but the paper does not state whether the values are averages over folds or repetitions, and no kernel mode covers these statistics. Status: inconclusive.
- Table 2 sex term: the LA-HIC cognition row prints t = -1.99 as NS. With the printed model df of 2,340 this gives P = 0.047, and the Results text prints P < 0.05 for the same term. NS is not a number, so no kernel check can bind it. Status: inconclusive.
- Table 3 and 4 rows printed NS with a large t: the Table 3 intercepts (t = 7.53 and 10.32), Costa Rica falls (t = 3.29) and the Table 4 China intercept (t = 2.01) all give P below 0.05. They are unsealed for the same reason.
- Coefficients inside rounding tolerance: Costa Rica diabetes (0.35 and 0.34), Costa Rica physical activity (0.27 and 0.28) and LA-LMIC alcohol consumption for cognition (0.08, and 0.1 printed to one decimal).
- Colombia mean age: the Methods print 70.79 and the table rows give 70.82 (derived). The female mean is printed as 70.8, so the gap is inside rounding.
- Mann-Whitney comparisons between countries: no U statistic or ranks are printed. Status: untested.
- Extended Data Tables 1 to 8 and the Supplementary Information were not retrieved. Status: unavailable.
- Longitudinal attrition: the paper gives 9,258 as the final population, while the longitudinal rows of Table 1 sum to 6,038 (derived). The paper does not describe a wave-2 subset that could account for the difference, so the gap is reported as a finding without an identified cause.

Eight rows printed as significant in the longitudinal functional ability models do not reach 0.05 on their own t statistics, and the sample counts conflict. Whether the main conclusions change cannot be decided without the data, so the headline effect is recorded as unclear.

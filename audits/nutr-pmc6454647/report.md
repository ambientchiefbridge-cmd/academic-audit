# Audit Report: Sleep disturbances in HIV-infected patients associated with depression and high risk of obstructive sleep apnea.

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The audited work is the PubMed Central article PMC6454647 (JATS full text, cached locally). It reports a cross-sectional study of 176 people with HIV, with sleep measured by the Pittsburgh Sleep Quality Index (PSQI), the Insomnia Symptoms Questionnaire (ISQ), and the Epworth Sleepiness Scale (ESS), and depression measured by PHQ-9. The printed evidence used here is Table 1 (demographics and sleep groups, with column denominators n = 129, 44, 92, 84, 68, 108 for PSQI poor and good, ISQ insomnia and no insomnia, and ESS excess and normal sleepiness), Table 2 (OSA risk and PHQ-9 groups with column denominators n = 176, 36, 67, 73, 45, 39, 92), and the Results and Discussion text. The supplementary tables were not in the local cache and were not fetched. Every quoted locator in the bundle is a verified JATS passage from the PMC6454647 source, and every numeric input is bound to a printed token in one of those passages.

## Audited Claims & Verbatim Quotes

The audit tested six groups of printed content: the two-group p-values for binary rows in Table 1 (35 comparisons), the category counts and percentages in Tables 1 and 2, the group totals of the viral load row, the final-model odds ratios in Table 3, the cohort description in Table 4, and percentages in the text that have a printed count.

The text claims include "was 82% and 81%" from the sensitivity sentence and "82.9% vs 18.2%" from the matched PSQI proportion, "31 (17%) of 176" from the Results, "(44%)" for women screening positive in the Discussion, "(20% vs 29%)" for viral load by insomnia status, "(91% vs 82% vs 69%)" for any psychiatric diagnosis by PHQ-9 group, "(84% vs 80% vs 58%)" for previous depression diagnosis, and "(30% vs 2%" for large neck circumference. The Table 4 row for this study prints "44% male, 75% Black, 12% Hispanic". The viral load ESS p-value cell is blank in the source, so no p-value was tested there.

## Deterministic Forensic Verification

The bundle contains 81 checks. 62 reproduce and 19 are recorded as discrepancies: nine ESS p-values, two viral load totals, one Table 4 percentage and seven text figures.

ESS p-values. 35 two-group p-values were run and 26 reproduce. All nine failures are in the ESS column. The table footnote names the Yates-corrected chi-square and Fisher exact tests, and the Yates value is the sealed one.

- body mass index 30: printed 0.48, Yates 0.246, Fisher 0.210, uncorrected 0.188.
- large neck circumference: printed 0.25, Yates 0.043, Fisher 0.039, uncorrected 0.027. Crosses 0.05.
- diabetes: printed 0.043, Yates 1.000, Fisher 1.000, uncorrected 0.957. Crosses 0.05.
- dyslipidemia: printed 1.00, Yates 0.149, Fisher 0.144, uncorrected 0.108.
- lung disease: printed 0.15, Yates 1.000, Fisher 1.000, uncorrected 1.000.
- depression: printed 1.00, Yates 0.013, Fisher 0.011, uncorrected 0.008. Crosses 0.05.
- any psychiatric condition: printed 0.013, Yates 0.144, Fisher 0.139, uncorrected 0.100. Crosses 0.05.
- sleep apnea: printed 0.14, Yates 0.675, Fisher 0.621, uncorrected 0.504.
- any sleep medication: printed 0.67, Yates 0.379, Fisher 0.314, uncorrected 0.294.

Viral load totals. Table 2 prints 51 of all 176 patients above 20 copies/mL. The three OSA groups cover all 176 patients, but their counts are 3, 9 and 8, which sum to 20. In Table 1 the PSQI groups print 15 and 5, also 20. Three patients were excluded from the PSQI columns, so the PSQI total could reach at most 23. The ISQ split (18 + 33), the ESS split (17 + 34) and the PHQ-9 split (13 + 13 + 25) each sum to 51.

Table 4. The row for this study prints 12% Hispanic. Table 2 prints 34 of 176 (19.3%), and the Results print 34 (19%).

Text figures. Seven do not match the printed tables.

- PSQI sensitivity 82%, against the printed 82.9% for the same group.
- "31 (17%) of 176": 31/176 is 17.6%, which rounds to 18.
- 44% of women screening positive for OSA: 50 of 98 women had medium or high risk (51.0%), and 16 of 98 had high risk (16.3%). The 44% equals 16/36, the share of the high-risk group who are women.
- 29% above 20 copies/mL without insomnia: Table 1 prints 33 of 84 (39.3%). The 29% equals the whole-cohort figure, 51/176.
- 69% with any psychiatric diagnosis in the lowest PHQ-9 group: 63/92 is 68.48%, which rounds to 68.
- 80% with a previous depression diagnosis in the moderate PHQ-9 group: 31/39 is 79.49%, which rounds to 79.
- 30% with large neck circumference among poor sleepers: 38/129 is 29.46%, which rounds to 29.

Clean results. The printed percentages in all race, HIV risk, insurance and sex blocks reproduce. Every tested PSQI and ISQ p-value reproduces. The two final-model odds ratios in Table 3 (6.60 for Black race and 4.98 for body mass index) agree with their intervals and p-values.

## Counterfactual Mechanism & Sensitivity Analysis

The ESS failures follow a pattern. Each printed value from large neck circumference down to any sleep medication equals the recomputed value for the row directly above it. Large neck circumference prints 0.25, and the body mass index row recomputes to 0.246. Diabetes prints 0.043, and the neck row recomputes to 0.043. Depression prints 1.00, and the lung disease row recomputes to 1.000. Any psychiatric condition prints 0.013, and the depression row recomputes to 0.013. This holds for nine rows in a row, eight of them failures. The ninth is hypertension, which passes only because it and the diabetes row above it both give 1.00. The viral load row, one line above the first affected row, has the blank cell. The printed body mass index value of 0.48 would then belong to viral load, but the viral load counts give 0.452 with the Yates correction, so that one step does not match exactly.

A one-row displacement of the printed column would explain eight of the nine failures. The Results text fits the recomputed values: it lists neck circumference and depression as associated with excessive sleepiness, and those are the two rows whose recomputed values fall below 0.05 while the printed values do not.

For viral load, the PSQI and OSA columns both sum to 20 while the other columns sum to 51. Table 3 uses a second cut-off of 200 copies/mL. The paper does not say whether the 20 patients reflect that cut-off, so this remains a possibility and not a result. The printed p-value of 0.80 for the OSA row agrees with the counts 3, 9 and 8.

## Falsification Checks & Alternative Explanations

Test choice was checked for the ESS column. None of the three two-by-two tests reproduces any of the nine printed values. The stated ESS cut-off also differs between the Methods (greater than 11) and the Results (greater than 10). A different cut-off would change the group sizes, but the printed counts and percentages all use 68 and 108.

Category lists were checked for completeness. In many columns the listed race, HIV risk and insurance categories sum to 1 to 5 fewer than the column n. This is not a contradiction. The percentages use the full column n, the table does not call the lists exhaustive, and Table 3 refers to "All other HIV risk categories" and "Public/none/other" insurance. The unlisted number is also the same however the cohort is split: 1 for race, 5 for HIV risk and 3 for insurance across the ISQ, ESS, OSA and PHQ-9 groupings. These blocks are therefore sealed on their percentages, which all reproduce.

The viral load totals differ from those lists. A patient above 20 copies/mL must fall in exactly one of the three OSA groups, and in every other binary row of Table 2 the three OSA counts sum to the all-patients count.

Rounding was checked for the text figures. The 69%, 80% and 30% figures each match a second rounding of the one-decimal table value (68.5, 79.5 and 29.5), and the 82% and 17% figures match truncation. These five are last-digit differences. The 44% and 29% figures are not rounding differences.

The abstract gives 73% for poor sleep quality and the Results give 75%. Both follow from 129 patients, over 176 and over the 173 with PSQI data, so the figures agree with the stated exclusion.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 4 and the Abstract, Results and Discussion text named above. The Table 2 trend-test p-values were recomputed outside the kernel. The binary rows agree, with body mass index by PHQ-9 matching the chi-square test instead. They carry no sealed check. All 30 odds ratios in Table 3 were run through the interval check, and the two final-model rows are sealed. The regressions themselves need patient-level data. The p-values for race, HIV risk, insurance and the continuous variables were not recomputed. The supplementary tables were not available, and Figure 1 was not read.

The specificity figures of 81% and 61% are complements of the printed 18.2% and 38.1%, which give 81.8% and 61.9%. The complement counts are not printed, so these two were not sealed.

FINDING_CONFIRMED rests on the 19 discrepancies listed above. None changes the prevalence of poor sleep quality or insomnia, or the final regression model. The audit does not establish why any printed value differs from the recomputed value.

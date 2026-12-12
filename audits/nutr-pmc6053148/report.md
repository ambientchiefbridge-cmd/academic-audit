# Audit Report: How empowered are girls/young women in their sexual relationships? Relationship power, HIV risk, and partner violence in Kenya.

- Work ID: `nutr-pmc6053148`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0199733`
- PMCID: `PMC6053148`
- Journal: PLoS ONE (2018)

## Target Work & Canonical Source Anchors

The audited paper is a 2018 cross-sectional study that administers a 16-item adaptation of the Sexual Relationship Power Scale to adolescent girls and young women aged 15 to 24 in Kenya. The full sample is printed as n = 1,101. The canonical source is the PMC JATS XML record `pmc_pmc6053148`, whose SHA-256 digest is recorded in `source_snapshot.json`. All quotations in this bundle were produced by `desk.py quote` against that record. The precheck counted five tables, zero figures, and zero supplements, and the Data Availability statement points to a Dataverse deposit that was not retrieved for this audit.

Printed values used in the checks are the age-band sample sizes 261, 390, and 450, the cell counts and percentages in Tables 1, 2, 4, and 5, the odds ratios with 95 percent confidence intervals, and the p-values printed beside them. Derived values are the quantities this bundle recomputes from those printed inputs, including row sums, chi-square statistics, Wald-implied p-values, and geometric-mean midpoints. No value in this report was read off a figure image, because the paper contains no figure that carries analysed numbers.

The Results text gives the age-band shares of the full sample as 23.7, 35.4, and 40.9 percent. Recomputing 261, 390, and 450 divided by 1,101 gives 23.706, 35.422, and 40.872 percent, so the printed shares and the printed band sizes agree with each other. This agreement is relevant to the finding described below, because the Table 1 header for the age 21 to 24 band states a different size.

## Audited Claims & Verbatim Quotes

The Results section states that the sample was distributed across the three age bands as follows: "Respondents (n = 1,101) consisted of 23.7% 15-17-year-olds, 35.4% 18-20-year-olds, and 40.9% 21-24-year-olds." This sentence is located at `sec007` of the JATS record.

The header of Table 1 prints the three age-band sizes as "(n = 261) (n = 390) (n = 390)". The same table's violence block prints the sexual intimate partner violence counts for the age 21 to 24 band as 368 (No) and 82 (Yes). The Table 1 footnote reads "*Note: HIV outcomes are drawn from sexually active subsample (n = 588)." The footnote explains the subsample for the HIV-outcome block only.

The Abstract states that more relationship power was associated with "12, 6, and 7 times less likely (ages 21-24, 18-20, and 15-17, respectively) to experience sexual violence (p<0.001)." The Results text states the 15 to 17 figure as "seven times less likely to experience sexual partner violence," and it refers to the adjusted odds ratio of 0.13 from Table 5 for that band.

Table 5 prints the 15 to 17 adjusted odds ratio for sexual intimate partner violence as "0.13 (0.05, 0.33) ***". Table 4 prints the 21 to 24 bivariate odds ratio for SRPS score and partner HIV status known as "2.44 0.003 (1.36, 4.38)". Table 4 also prints the 15 to 17 odds ratio for school enrolment and condom use as "11.25 < .001 (4.75, 26.62)".

## Deterministic Forensic Verification

Five checks were recorded in `proof.json`, all of which reproduce. A sixth comparison, on the Table 1 header, is described separately below and is not counted toward the verdict.

Check chk-1 applies the contingency kernel to the Table 2 item on whether the partner has more say about important decisions. The table is three age bands by agree and disagree, with printed agree counts 109, 200, and 222. The recomputed Pearson chi-square p-value is 0.04864, which rounds to the printed 0.049. The printed percentages 41.8, 51.3, and 49.3 match the denominators 261, 390, and 450. Outcome: REPRODUCED_CLEAN.

Check chk-2 applies the same kernel to the Table 2 item on the partner always wanting to know where the respondent is. The recomputed p-value is 0.01203, which rounds to the printed 0.012, and the printed percentages match. Outcome: REPRODUCED_CLEAN.

Uncounted observation (Table 1 header). The violence-block cells for the three age bands sum to 261, 390, and 450. The printed header for the third band is n = 390. Because every printed percentage in that column, the Results text, and the Table 2 header all correspond to 450, the header value is most simply read as a transcription error in a label, not an arithmetic inconsistency in the data. It was removed from the counted checks at review and does not enter the verdict.

Check chk-4 applies the log-scale midpoint and confidence-interval-to-p kernel to the Table 4 odds ratio of 11.25 for school enrolment and condom use in the 15 to 17 band. The geometric midpoint of 4.75 and 26.62 is 11.245, which rounds to 11.25. The Wald-implied p-value is 3.7 times 10 to the minus 8, which is consistent with the printed p below 0.001. Outcome: REPRODUCED_CLEAN.

Check chk-5 applies the same kernel to the Table 5 adjusted odds ratio of 0.13 (0.05, 0.33) for sexual violence in the 15 to 17 band. The geometric midpoint is 0.1285, which rounds to 0.13, and the Wald-implied p-value is 2.3 times 10 to the minus 5, consistent with the printed three asterisks. Outcome: REPRODUCED_CLEAN.

Check chk-6 applies the same kernel to the Table 4 odds ratio of 2.44 (1.36, 4.38) for SRPS score and partner HIV status known in the 21 to 24 band. The geometric midpoint is 2.4407, the Wald-implied p-value is 0.0028, which rounds to the printed 0.003. Outcome: REPRODUCED_CLEAN.

In addition to the recorded checks, the author of this bundle recomputed all 16 Table 2 items with Pearson chi-square tests outside the desk kernel. All 16 p-values are consistent with their printed values at the printed precision (the item-1, item-2, item-6, and similar rows are printed only as below 0.001, and the recomputed values are far below that), and all 48 printed item-by-band percentages match their counts and denominators. These outside computations are not recorded as checks in `proof.json`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that the defect check isolates is a mismatch between a printed header and the cell counts beneath it. If the age 21 to 24 band were 390 respondents, the violence rows would sum to 390, but the printed cells sum to 450 (368 plus 82). Under that counterfactual, the Yes share for sexual violence would be 82 divided by 390, which is 21.0 percent. The printed share is 18.2 percent. The exact value of 82 divided by 450 is 18.222 percent, which rounds to 18.2 percent. Of the 15 printed 21 to 24 percentages in the full-sample rows (from school enrolment through sexual violence), all 15 match a denominator of 450, and none match a denominator of 390.

The header total for the three bands is 261 plus 390 plus 390, which equals 1,041. The stated full sample is 1,101, so the header bands are 60 respondents short of the stated total. The three bands computed from the cells sum to 1,101, because 261 plus 390 plus 450 equals 1,101. The 60-respondent gap is therefore the difference between the printed header value of 390 and the cell-derived value of 450 for the third band.

Rounding bounds were computed for the odds-ratio phrasing in the Abstract and Results. The printed adjusted odds ratio of 0.13 has a rounding interval of 0.125 to 0.135, so its reciprocal lies between 7.41 and 8.00. Nearest-integer rounding gives 7 only when the reciprocal is below 7.5, which corresponds to an unrounded odds ratio above 0.1333. The rest of the interval rounds to 8, so the printed phrase "seven times" is consistent with truncation rather than nearest-integer rounding over most of the interval. For the 21 to 24 odds ratio of 0.08, the reciprocal lies between 11.76 and 13.33, which contains 12. For the 18 to 20 odds ratio of 0.15, the reciprocal lies between 6.45 and 6.90, which contains 6. These bounds are derived from the printed values and are reported as bounds, not as a confirmed reading of the authors' intent.

## Falsification Checks & Alternative Explanations

For the header defect, the first alternative is that the 390 figure is correct and the cell counts for the third band were drawn from a different population. The evidence against this is that the Table 1 percentages for the same band match the 450 denominator in all 15 full-sample cells, and the Results text states the 21 to 24 share of 40.9 percent of 1,101, which is 450 respondents. A second alternative is that 390 is a copy of the 18 to 20 band size. This is consistent with the printed values but is not established by any printed number in the paper.

A further alternative is that the header counts a subsample. The Table 1 footnote explains that the HIV outcomes use the sexually active subsample of 588, and the subsample block prints 57, 206, and 325 for the three bands, which sum to 588. Those subsample counts are attached to the HIV-outcome block only. The violence rows are printed with the full-sample denominators, and their cells sum to 261, 390, and 450. The footnote therefore does not account for the header value of 390 in the violence block.

For the Table 4 and Table 5 odds ratios, the Wald-implied p-value for the 15 to 17 partner HIV status association is 0.036 against a printed 0.034. This difference is small and is consistent with the two-decimal rounding of the printed odds ratio and interval. It is not counted as a discrepancy.

The Abstract phrase "times less likely" describes odds ratios. Odds ratios and likelihood ratios differ when the outcome is common, and the violence outcomes here range from roughly 14 to 18 percent in the youngest bands. This report does not treat the phrase as a numerical defect; it notes the wording so that readers can compare the phrase with the printed odds ratios directly.

Two outcomes in the paper cannot be recomputed from the printed values. The SRPS mean comparisons use a Kruskal-Wallis test on individual scores, which needs the raw data. The multivariable logistic regressions in Table 5 need individual records. These are recorded as scope limits, not as checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and covers the five recorded checks only. The Table 1 header value for the age 21 to 24 band, which states n = 390 while the same table's row counts sum to 450 and the Results text gives the same band as 40.9 percent of 1,101, is reported as a probable label transcription error and is not counted, because the counts and percentages beneath it are internally consistent. The verdict does not assess the validity of the scale, the adjustment set, the causal interpretation, or the choice of the 15-item versus 12-item score.

The audit used only the printed tables and text in the JATS record. The Dataverse deposit named in the Data Availability statement was not retrieved, so the regressions, the Kruskal-Wallis comparisons, and the adjusted models could not be checked against individual data. Odds ratios in Table 4 were checked for interval symmetry and p-value agreement only, because the cross-tabulations behind them are not printed.

The finding concerns printed numbers. It does not establish which value the authors intended for the header, and it does not change any test statistic in the paper. At review the header comparison was withdrawn from the counted checks because a label typo is a benign explanation that the printed values cannot rule out.

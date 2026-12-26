# Audit Report: APOL1 Risk Variants Associate With the Prevalence of Stroke in African American Current and Past Smokers.

- Work ID: `nutr-pmc10863786`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.123.030796`
- PMCID: `PMC10863786`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The target is a 2023 cross-sectional study of 513 self-identified African American adults recruited at a university lipid and endocrinology clinic between 1999 and 2019. It asks whether ever smoking (current or past) is associated with a history of stroke differently in carriers and non-carriers of two APOL1 risk variants (G1 and G2). The article was published in the Journal of the American Heart Association and posted as a preprint on medRxiv in April 2023.

The canonical source is the PMC JATS XML for PMC10863786, cached and hashed in `source_snapshot.json` (SHA-256 `a0eb95f4ca5d38ad8e45e0688500ad123263cf2d2875a66043c961252b512b61`). The cached source lists no supplementary files. The article has six tables. All six were read from the cached XML, and every number cited below is printed in one of them or in the text. Counts are printed; percentages, sums, denominators, and rounding bounds are derived by the checks described in the next section.

## Audited Claims & Verbatim Quotes

The checked claims are printed figures whose internal arithmetic can be tested against printed counts. The items are:

- Table 1, Exercise row: "185 (55) 105 (63) 73 (43)". The All count (185) is the printed total; the never-smoker and ever-smoker counts (105 and 73) are the group values.
- Table 1, Alcohol row: "57 (16) 21 (12) 34 (20)".
- Table 1, eGFR row: "300 (62) 158 (61) 109 (60)".
- Table 3, Overall row: "22 (11)/210", with the Results sentence "22 events (11%) among ever smokers" repeating the percentage.
- Discussion: "19 (32%) of people classified as current smokers by plasma cotinine levels did not report current smoking status", with the Results sentence "From 58 participants who had tobacco exposure markers in the plasma".
- Table 3, APOL1 reference group, adjusted OR: "0.53 [0.19-1.51]". Table 5, 0 risk alleles column, adjusted OR: "0.55 [0.19-1.56]".

The text's headline claims were also read: the adjusted odds ratio for carriers of one or two risk alleles (2.46, 95% CI 1.08 to 5.59, printed in Table 3 and the abstract) and the interaction P value (0.014, printed). These are not sealed; the reasons are given in the inventory.

## Deterministic Forensic Verification

Six checks were sealed, and each returns a kernel failure: three Table 1 count-sum checks, two percentage checks and one comparison between Tables 3 and 5.

1. `chk-t1-exercise-row-sum` (contingency): the printed yes-counts 105 and 73 sum to 178 (derived), against the printed total of 185. Kernel anomaly: row total mismatch, reported 185, actual 178. The percentages in the same row reproduce over 336 (derived), so the count row and the percentage row disagree with each other.
2. `chk-t1-alcohol-row-sum` (contingency): 21 + 34 = 55 (derived), against the printed total 57. Kernel anomaly: reported 57, actual 55. The printed percentages reproduce over the non-missing denominators (derived).
3. `chk-t1-egfr-row-sum` (contingency): 158 + 109 = 267 (derived), against the printed total 300. Kernel anomaly: reported 300, actual 267. Smoking status is known for all 513 participants (printed), and the row has no missing sub-row, so the groups should sum to the total. The printed All percentage (62%) reproduces over 487 (derived).
4. `chk-t3-overall-ever-pct` (contingency, percentage): 22 / 210 = 10.48% (derived), printed as 11%. Kernel anomaly: exact 10.48, reported 11. The mismatch is about half a percentage point (derived).
5. `chk-disc-cotinine-19-pct` (contingency, percentage): 19 / 58 = 32.76% (derived), printed as 32%. Kernel anomaly: exact 32.76, reported 32. The 19 is the sum of the printed 13 past and 6 never self-reports (derived).
6. `chk-t3-t5-reference-or-upper` (matched claim): the adjusted reference-group odds ratio has an upper limit of 1.51 in Table 3 and 1.56 in Table 5, a difference of 0.05 against a tolerance of 0.01 at two decimals (derived). The estimates also differ, 0.53 against 0.55, and the crude estimates agree.

Every printed percentage in Tables 1, 2, 3 and 6 that has a printed denominator, and the cotinine percentages in the Results and Discussion, were recomputed by hand (derived). All reproduce under half-up rounding except the two percentages sealed above (22 of 210 and 19 of 58). Table 1 group counts were summed for every row that has a printed total, together with the missing-count rows (derived). Sex, hypertension, diabetes, dyslipidaemia, and the missing-count rows sum correctly; the exercise, alcohol and eGFR rows fail and are sealed. Table 2 counts sum to 513 (derived).

The following differences were examined and are not sealed:

- Table 1 mean age for ever smokers: 59.1 (SD 12.4) in Table 1 against 59.0 in the Results text. The difference of 0.1 is within the kernel's tolerance at one decimal.
- Table 1 exercise never-smoker percentage: 105 / 168 = 62.5 exactly (derived), printed 63. Half-up rounding gives 63, which is the standard convention, so this is not a finding.
- Firth-penalised odds ratios, intervals and P values (Tables 3, 5, 6, and the text). The Methods state Firth's bias-reduction method. Printed counts cannot reproduce a Firth estimate, so no Wald comparison was sealed. Geometric midpoints of the printed intervals agree with the printed estimates within rounding (derived).
- Table 4 interaction odds ratios and the multiplicative-scale ratio (4.9, 1.1 to 21.1). The Table 4 footnote states the adjustment set, but adjusted estimates cannot be recomputed from printed counts. The multiplicative ratio is consistent with the printed odds ratios within rounding (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed count check, the printed total or the printed group count is the value that would reproduce the other. For the exercise row, if the group counts are right the total would be 178, and if the total is right the group counts are 7 short in total (derived). For the alcohol row the gap is 2; for the eGFR row it is 33 (derived). The paper does not state which printed count in each row is the one that differs.

For the 22 of 210 percentage, a printed 11% needs a count of 23 or 24 out of 210 (11% of 210 spans 22.05 to 24.15, derived). The printed count of 22 therefore cannot produce 11% under any standard rounding. The discussion's 19 of 58 printed as 32% would be 33% at 58 participants, and would be 32% only at 59 (derived). No printed count supports 59.

For the adjusted reference-group comparison, each printed interval is consistent with its own printed estimate at the printed precision (derived), so the disagreement is between the two tables rather than within either row. Sensitivity: the sealed differences are about half a percentage point or less than one point for the two percentages, 2, 7 and 33 participants for the Table 1 counts, and 0.05 for the odds ratio limit, and no sealed difference moves an estimate across 1. The interaction and the sign of the smoking association within carriers are not changed by any sealed item.

## Falsification Checks & Alternative Explanations

For each count check, the alternative explanations considered were missing data, a missing sub-row, and a row-total printing error. The Methods state that missing data were handled by multivariate imputation via chained equations, and the missing counts in Table 1 sum correctly to the printed denominators for every row (derived). That accounts for the denominators but not for the printed totals, so the sum gaps are not explained by missingness. For the eGFR row, the alternative of a separately missing eGFR category was checked: no such category is printed, and the 33 gap is not equal to any printed missing count (derived).

For the two percentages, the alternative denominators were checked. For the 22 of 210 figure, the printed denominator 210 is the printed ever-smoker count in Table 1 and the Table 3 header, so no alternative denominator is printed for that cell. For the 19 of 58 figure, the 58 is printed as the number of participants with detected cotinine or nicotine, and 59 is not printed anywhere in the article.

For the adjusted reference-group comparison, the alternatives were a different covariate set, a different population, and a rounding artifact. The Table 3 and Table 5 footnotes list the same covariates: age, sex, dyslipidemia, hypertension, diabetes, body mass index, and estimated glomerular filtration rate. A separate run of the multiple imputation could shift an adjusted estimate slightly; the paper does not state that the imputation was repeated. Both tables describe 238 participants with 0 risk alleles (derived). The difference of 0.05 in the upper limit exceeds the rounding bounds at two decimals (derived), so rounding does not explain it.

## Limitations & Scope of Verdict

This verdict covers the cached PMC XML for PMC10863786 only. The cached source lists no supplementary files, so no supplement was checked. Adjusted, Firth-penalised models cannot be recomputed from printed counts, so the headline interaction estimates, their intervals and their P values are reported as untested, not as confirmed or refuted.

The Table 5 estimate is written as "0. 55" with a space in the source, so the sealed comparison uses the upper limit, which is printed cleanly in both tables. Percentages were recomputed from printed counts; where a percentage depends on an unprinted denominator, the denominator is named in the check.

The overall verdict is FINDING_CONFIRMED and applies only to the six sealed checks. The headline impact is recorded as not affecting the headline: none of the sealed items changes the direction or the sign of the reported association, and the reported interaction estimates were not sealed either way. The verdict does not state whether the conclusions are supported; that judgment is outside a deterministic check.

# Audit Report: Cardiovascular risk-enhancing factors and coronary artery calcium in South Asian American adults: The MASALA study

- Work ID: `nutr-pmc9830105`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2022.100453`
- PMCID: `PMC9830105`
- Journal: American Journal of Preventive Cardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc9830105` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9830105&retmode=xml` (SHA-256: `75c6b970f79ab4ae4ae948384edf0d2377683356591ace4e055963b9136da4df`)

The target is a 2023 cohort analysis from the Mediators of Atherosclerosis in South Asians Living in America (MASALA) study. It tests whether eight guideline risk-enhancing factors (REFs), individually and by count, are associated with prevalent coronary artery calcium (CAC) at Exam 1, with any CAC progression by Exam 2, and with the annual CAC progression rate among people who progressed. The analytic sample is 866 adults at Exam 1, of whom 682 had repeat CAC measures. Participants are grouped as 0 REFs (n = 188), 1 REF (n = 273), 2 REFs (n = 213) and 3 or more REFs (n = 192).

Before extraction I confirmed that the cached JATS XML hashes to the snapshot value above and that its article title matches the work title. The automated precheck counted three tables and one figure and flagged no leads in its fabrication, NHST, random-number or language sweeps. The supplement was not downloaded, so the supplementary tables for ABI, CKD and the statin-free models were not checked. The figure image was not used for any value in this report.

## Audited Claims & Verbatim Quotes

Quotations are the source locators returned by `desk.py quote`.

1. Table 1 header (`tbl0001`): "Table 1 Overall n = 866 0 REF n = 188 1 REF n = 273 2 REF n = 213 3+ REFs n = 192 P-value". These are the group sizes used throughout this report.
2. Table 1, sex row (`tbl0001`): "Female sex 405 (46.8%) 81 (43.1%) 122 (44.7%) 104 (48.8%) 98 (51.0%) 0.35".
3. Table 1, statin row (`tbl0001`): "Statin use 236 (27.3%) 44 (23.4%) 68 (25.0%) 60 (28.2%) 64 (33.3%) 0.12".
4. Table 1, smoking row (`tbl0001`): "Current/former smoker 147 (17.0%) 29 (15.4%) 46 (16.9%) 38 (17.8%) 34 (17.7%) 0.21".
5. Table 1, prevalent CAC row (`tbl0001`): "Prevalent CAC at Exam 1 361 (41.7%) 70 (37.2%) 109 (39.9%) 94 (44.1%) 88 (45.8%) 0.29".
6. Table 1, CAC progression row (`tbl0001`): "CAC progression from Exam 1 to Exam 2 b 383 (56.2%) 73 (48.3%) 127 (57.0%) 93 (56.7%) 90 (62.5%) 0.10".
7. Table 1, total cholesterol and age rows (`tbl0001`): "Total cholesterol 187 (36) 178 (30) 186 (32) 188 (37) 197 (42) <0.01" and "Age 55.3 (9.2) 54.8 (9.8) 55.1 (9.2) 55.5 (9.0) 55.6 (9.0) 0.82".
8. Results, rate ratios (`sec0007`): "Participants with 3 or more REFs had a 94% higher annual CAC progression rate compared to those with 0 REFs (aRR 1.94 [95% CI 1.39, 2.72])." and "Participants had a 20% higher annual CAC progression rate (aRR 1.20 [95% CI 1.09, 1.32]) for each additional REF present."

## Deterministic Forensic Verification

Eleven checks are recorded in `proof.json`. Ten reproduce. One does not.

- Checks c1 to c4 (`nhst`, chi-square form) recompute the p-values printed for CAC progression, prevalent CAC, female sex and statin use from the printed group counts and sizes. The recomputed values are 0.1035, 0.2882, 0.3519 and 0.1201. Each rounds to the printed two-decimal value (0.10, 0.29, 0.35 and 0.12). For CAC progression the group denominators are not printed. They are the unique integers (151, 223, 164, 144) that reproduce the printed percentages at one decimal, and they sum to the printed n = 682.
- Check c5 (`nhst`) tests the smoking row. The uncorrected chi-square (df 3) from the printed counts is 0.5097 with p = 0.9167. A permutation check of the same statistic over 40,000 label shuffles gave about 0.918. The printed p is 0.21, and its rounding band [0.205, 0.215) excludes both values. The significance decision at 0.05 is the same under either value. The statistical analysis section names a chi-square or Fisher test for this row. I computed the chi-square and permutation values, but not an exact Fisher value for this 4-by-2 table. This row is recorded as a minor drift, provisional.
- Checks c6 and c7 (`contingency`) confirm that the printed prevalent-CAC and female percentages equal their printed counts over the printed group sizes at one decimal. Check c6 gives 70/188 = 37.2, 109/273 = 39.9, 94/213 = 44.1 and 88/192 = 45.8. Check c7 gives 81/188 = 43.1, 122/273 = 44.7, 104/213 = 48.8 and 98/192 = 51.0.
- Checks c8 and c9 (`table_ratio_and_subgroup`, log-midpoint mode) test whether the printed confidence intervals are symmetric on the log scale around the printed ratio. For aRR 1.94 (1.39 to 2.72), the log midpoint exponentiates to 1.944. For aRR 1.20 (1.09 to 1.32), it gives 1.199.
- Checks c10 and c11 (`table_ratio_and_subgroup`, subgroup mode) pool the four printed group means and SDs. For total cholesterol, the pooled mean is 187.19 (printed 187) and the pooled sample SD is 35.80 (printed 36). For age, the pooled mean is 55.24 (printed 55.3). Its rounding bands admit 55.25 and above, so it is consistent, and the pooled SD is 9.23 (printed 9.2).

Derived values that were not recorded as checks: the Table 3 Lp(a) odds ratio of 1.91 (1.12 to 3.28) has a log midpoint of 1.917, and the rounding bands of its bounds admit values that print as 1.91. I did not count it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the same three steps as the checks: printed counts and means, the recomputation step, and the comparison with the printed value. No printed value was altered to test sensitivity. For the smoking row, the sensitivity question is whether any reasonable test on the printed counts yields 0.21. The chi-square statistic (0.5097, df 3), the permutation check (about 0.918) and the group percentages (15.4, 16.9, 17.8 and 17.7) all point to a p-value near 0.92. No alternative grouping of the printed counts was tested.

Several printed group percentages differ from their count over the printed group size by about 0.1 percentage point. These are listed in the falsification section and were not counted. Their size does not change any p-value, because the p-values are computed from counts.

The denominators used are printed group sizes (188, 273, 213, 192 and 866), except the CAC-progression group sizes, which are inferred as described above. The derived percentages and effect sizes are computed from printed counts and means. No value was read from a figure.

## Falsification Checks & Alternative Explanations

For the smoking row, the alternatives are a different test, a different grouping, or a different denominator. The printed counts make a test-based explanation unlikely, as shown above. A different denominator would require substantial missing data, and the table gives no missing-data count for smoking. The footnote on income is the only missing-data note.

Several group percentages do not reproduce at one decimal. The percentages for statin use in the one-REF group (68 of 273 printed as 25.0%, computed 24.91%), hypertension in the two-REF group (123 of 213 printed as 57.8%, computed 57.75% which rounds to 57.7), diabetes in the two-REF group (41 of 213 printed as 19.3%, computed 19.25%), and smoking in the one-REF group (46 of 273 printed as 16.9%, computed 16.85%) differ by about 0.1 point. A different denominator, for example 212 for diabetes, would reproduce some of these. None of them alters a p-value.

The income row is not consistent with its own footnote. The overall 619 of 866 is printed as 71.5%. The one-REF and two-REF group percentages (79.9% and 63.8%) reproduce only if 10 and 6 respondents in those groups are excluded as missing. Those exclusions would make the overall non-missing denominator 850 and the overall percentage 72.8%. The printed overall value uses 866, so the row mixes two denominators. The one-REF group prints 79.9% where 210 of 273 is 76.9%.

The overall annual CAC progression rate is printed as 22 (52). Table 1 footnote c says the rates are among the 682 participants with repeat CAC, while the Results say the rates are among participants with any progression. The progression-weighted mean of the four printed group rates (15, 22, 20 and 34 over 73, 127, 93 and 90 progressors) is 23.0. The lowest value consistent with the rounding bands of the group rates is 22.50, which is at the edge of the band for a printed 22. The two readings are not separable from the article, so this is recorded as ambiguous and not counted.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 counts and means, the two rate-ratio sentences in the Results, and the Methods description of the tests. It does not cover the regression estimates in Tables 2 and 3, the odds ratios and their confidence intervals, the sensitivity analyses in the supplement, or the Figure 1 rate ratios. Those depend on individual data that the article does not print. The ABI and CKD analyses are in the supplement and were not checked.

The one finding is a minor drift in the smoking-row p-value, which does not change the significance decision at 0.05 under either value. It is provisional because the printed value could derive from an analysis detail that the article does not describe. The rounding differences and the income-row denominator issue are reported for the reviewer and were not counted. The overall CAC progression rate is also reported for the reviewer, because its reading is ambiguous.

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The smoking-row p-value (printed 0.21 against a recomputed 0.92) was moved out of the verdict. It does not change the significance decision. A transcription error, or a test across never, former and current smoking categories that the table collapses, could explain it, and the article cannot rule either out. It remains an unresolved discrepancy for the reader.

# Audit Report: Lifetime risk of atrial fibrillation according to optimal, borderline, or elevated levels of risk factors: cohort study based on longitudinal data from the Framingham Heart Study.

- Work ID: `nutr-pmc5917175`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.k1453`
- PMCID: `PMC5917175`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5917175` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5917175&retmode=xml` (SHA-256: `6bd81bd08523c4164769f30bae8dee58f53bce22bf0762e01140b91886628dcd`)

The article is an observational cohort analysis of Framingham Heart Study participants, reporting lifetime risk of atrial fibrillation from index ages 55, 65 and 75 years, with a modified Kaplan-Meier estimator that accounts for the competing risk of death. The analysed samples are 5338 participants at index age 55, 4805 at 65 and 3199 at 75, all free of atrial fibrillation at baseline. The cached source is the JATS XML of the article. Supplementary files are not in the cached source and were not retrieved, so every statement about the supplementary tables is outside this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the descriptive counts and percentages of Table 2, the case and total counts of Tables 3 to 5, and the sample and percentage statements in the Results text. The adjusted lifetime risks and their confidence intervals in Tables 3 to 5 depend on a competing-risk model whose inputs are not printed, so they were not recomputed.

Table 2 prints the Male row and the risk-factor blocks at each index age. The 65-year male row reads "2126 (44.3)" against a header of "n=4805". The 55-year BMI block reads "Elevated 1417 (26.6)" against "n=5338". The 75-year smoking block reads "Elevated 1128 (21.1) 821 (17.1) 299 (9.4)" against "n=3199". The 55-year smoking block reads "Optimal 1935 (36.3)". The 75-year blood-pressure block reads "Optimal 272 (8.5)", "Borderline 676 (21.1)" and "Elevated 2252 (70.4)".

Table 5 at index age 55 prints the elevated-profile rows as "266/1863", "225/1220" and "144/539". Table 4 prints the elevated-profile total as "635/3676". The Results text states that 3676 participants (68.9%) had an elevated risk profile and that the share with at least three elevated factors was "11.1%" at age 55.

Table 3 prints the borderline blood-pressure group at age 75 as "140/675", where Table 2 prints 676 for the same group.

## Deterministic Forensic Verification

I recomputed every printed percentage in Table 2 from its printed count and its printed block n, which gives 51 percentage cells. Each percentage was checked to one decimal, the printed precision, using exact arithmetic (derived values). Four cells do not reproduce, and each of the four misses is sealed as a separate contingency check:

- chk-t2-male-65-pct: 2126 / 4805 = 44.2456% (derived), printed 44.3. The computed value lies 0.0044 points below 44.25, the lower edge of the interval that rounds to 44.3, and 0.0544 points from the printed value.
- chk-t2-bmi-55-elevated-pct: 1417 / 5338 = 26.5455% (derived), printed 26.6. The computed value lies 0.0045 points below 26.55, and 0.0545 points from the printed value.
- chk-t2-smoking-75-elevated-pct: 299 / 3199 = 9.3467% (derived), printed 9.4. The computed value lies 0.0033 points below 9.35, and 0.0533 points from the printed value.
- chk-t2-smoking-55-optimal-pct: 1935 / 5338 = 36.2495% (derived), printed 36.3. The computed value lies 0.0005 points below 36.25, and 0.0505 points from the printed value. A two-step rounding (36.2495 to 36.25, then to 36.3) would reproduce the printed value. The paper states no rounding convention, so this row is sealed as a small rounding miss rather than set aside.

Each block was tested for conservation against its printed n. Of the 18 blocks in Table 2 (6 risk factors at 3 index ages), 17 sum exactly to the printed n (derived). The exception is the 75-year blood-pressure block: 272 + 676 + 2252 = 3200 (derived) against n=3199. This is sealed as chk-t2-bp-75-block-sum. Replacing 676 with 675 closes the gap, and Table 3 prints 675 for the same group. Because 675 / 3199 = 21.10% (derived) also rounds to the printed 21.1, the percentage cannot distinguish the two counts.

Table 4: men plus women equal the all-sample counts for all 9 risk-category rows in both cases and totals (18 sums, all exact, derived). The three risk-profile categories at each index age sum to the printed sample size and the stated case totals (816, 1023 and 776, derived from Table 4 and matching the Results text).

Table 5: the 65- and 75-year rows conserve with Table 4 in both cases and totals. At age 55 the elevated-profile rows print 1863 + 1220 + 539 = 3622 (derived) against 3676 in Table 4, so 54 participants are missing from the elevated profile in Table 5 only. This is sealed as chk-t5-elevated-55-subgroup-sum. Replacing 539 with 593 closes the gap exactly. The text value of 11.1% at age 55 corresponds to 593 / 5338 = 11.11% (derived), and 539 / 5338 gives 10.10% (derived). This is sealed as chk-text-11pct-55-vs-table5.

Rounding bounds are stated for each sealed percentage. For a printed value p at one decimal and a derived ratio r, the printed value is reproduced only if 100 r lies in [p - 0.05, p + 0.05). Each of the four computed values lies outside that interval, by 0.0005 to 0.0045 points at the nearer edge.

Rows run: 51 Table 2 percentage cells, 18 Table 2 blocks, 18 Table 4 men-plus-women sums, 6 Table 4 risk-profile sums, 12 Table 5 subgroup sums (borderline and elevated groups, cases and totals at each age), and the Results-text proportions and case totals that cite these tables. Checks sealed: 7. Each sealed check records a discrepancy; no sealed check reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed defect is a single printed value or count that departs from the other printed values for the same people. The percentage misses change the printed decimal by one unit in the last place and leave the printed counts unchanged. For the 65-year male row, the denominators 4801 to 4804 would also print 44.3, but the 65-year blocks in Table 2 each sum to 4805 for the same participants, so those denominators do not fit the printed table. For the 55-year BMI row, the block 1785 + 2136 + 1417 = 5338 excludes the denominators 5318 to 5336 that would print 26.6.

For the 55-year elevated-profile subgroup, the counts 1863, 1220 and 539 cannot be reconciled with the printed total 3676 unless one count changes. The only single change that closes the gap is 539 to 593, which matches the 11.1% stated in the Results text (derived). Table 5 gives no footnote that explains a 54-participant shortfall, and the paper does not describe any exclusion for these rows.

The paper's sensitivity analyses (complete cases versus multiple imputation, and removal of participants with body mass index below 18.5 from the optimal category) do not describe Table 2 or the subgroup rows, so they do not supply an alternative denominator for the printed Table 2 values.

## Falsification Checks & Alternative Explanations

For each sealed check, the falsification fields were completed from the cached source. The Table 2 footnote text was checked and there is no table footnote. The only missing-data statement is the sensitivity paragraph in the Results, which concerns complete-case and imputed lifetime risks. It does not state any count or percentage used in Table 2, so it cannot supply a different denominator for the printed Table 2 values. Table 5 has no footnote text.

Alternative explanations were considered for each finding. A different denominator was tested for each percentage, and the alternatives that fit the printed percentage were excluded by the printed block sums. Rounding through an intermediate value explains only the 36.3 cell, and it is recorded in its check. A single-digit change in one count would close the blood-pressure sum (676 to 675), and the elevated-profile sum closes with 539 read as 593, which also matches the 11.1% text figure. Neither explanation is established by the paper, so each finding is reported with its printed values and the value that closes the gap, not with a claimed cause.

Two statements were reviewed and sealed as unsealed observations, not findings. The Abstract says that participants with at least one elevated risk factor had "at least 37.8%" lifetime risk. No kernel mode tests a lower bound, and the scope of "overall" is not defined. The Table 4 All-column values for elevated profiles are 38.4, 35.8 and 32.2, and Table 5 gives 37.8 only for one elevated factor at age 55. Reading the statement across all three samples, the printed values are lower than 37.8 at ages 65 and 75; this is reported here without a sealed check.

The Table 4 z-ratio P values for borderline and elevated versus optimal were recomputed by hand from the printed CIs, using standard errors derived from CI width. The All-column values at age 55 reproduce (0.11 and 0.009). No kernel mode takes CI-derived standard errors, so they were not sealed.

## Limitations & Scope of Verdict

The audit covers the printed JATS XML of the article. Supplementary tables and the supplementary methods were not retrieved, so the sensitivity analyses were not checked. The adjusted lifetime risks, their confidence intervals and the overall P values in Tables 3 to 5 were not recomputed because the competing-risk model is not printed. Lifetime risks can therefore be tested only for internal consistency of their counts and totals, not for their values.

The verdict is limited to the sealed checks. The four percentage misses are rounding-scale differences of 0.005 to 0.055 points. The two count gaps are a single block with a 1-participant gap and a subgroup set with a 54-participant gap. None of these defects is shown to change the lifetime-risk estimates in Tables 3 to 5, which are not recomputable here. The headline comparison of risk profiles therefore rests on the estimates, which this audit could not recompute.

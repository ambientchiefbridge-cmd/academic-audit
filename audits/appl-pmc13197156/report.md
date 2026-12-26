# Audit Report: Effectiveness of a Blended Intervention to Promote Physical Activity Among Office Employees: Randomized Controlled Trial

- Work ID: `appl-pmc13197156`
- Track: `applied-econ`
- DOI: `10.2196/80249`
- PMCID: `PMC13197156`
- Journal: Journal of Medical Internet Research

## Target Work & Canonical Source Anchors

The source is the full-text JATS XML for PMC13197156, a three-arm randomized trial comparing a blended intervention (web-based program plus interactive workshops) with a web-based program alone and a control group, among 141 office employees randomized to three arms of 47 each. The primary outcome is accelerometer-measured moderate-to-vigorous physical activity (MVPA) at baseline (T1), post-intervention (T2) and follow-up (T3), analysed with generalized linear mixed models. The anchors used are the JATS full text (`pmc_pmc13197156`, `jats_xml`), with its Table 1 (baseline characteristics), Table 3 (ITT and sensitivity estimates), the abstract, and the Methods section. The paper's supplementary files were not retrieved, so no supplementary table is part of this audit.

## Audited Claims & Verbatim Quotes

The claims tested are the printed statistics in Table 1 and Table 3, and the abstract's baseline-comparability statement.

Table 1 gives the age row as "Age (y), mean (SD) 32.05 (9.22) 33.15 (7.77) 32.14 (10.27) 30.57 (9.38)", with arm sizes printed as n = 47 for each arm and n = 141 in total. The Results text repeats the overall value: "mean age 32.05, SD 9.22 y".

The Table 3 rows that carry the main claim read, for the change from baseline to postintervention, "Blended versus control 0.247 (0.013 to 0.480) 0.119 2.080 (327) .04" and "Blended versus web-based 0.287 (0.062 to 0.512) 0.114 2.515 (327) .01"; and for the change from baseline to follow-up, "Blended versus control 0.373 (0.139 to 0.607) 0.119 3.137 (327) .002" and "Blended versus web-based 0.368 (0.138 to 0.597) 0.117 3.149 (327) .002". The footnote says that between-group rows report coefficients for the group by time interaction.

The Table 1 sex rows read "Male 66 (46.8) 19 (40.4) 27 (57.4) 20 (42.6)" and "Female 75 (53.2) 28 (59.6) 20 (42.6) 27 (57.4)". The abstract says the groups had "comparable baseline characteristics, except for sex ( P=. 002)". The Methods name chi-square tests for retention and engagement, and name no test for baseline comparisons.

## Deterministic Forensic Verification

Five checks are sealed. One fails and four pass.

The failing check is the Table 1 age row. The three arm means are 33.15, 32.14 and 30.57, with equal arm sizes of 47. Their weighted mean is 31.95 (derived), but the printed overall mean is 32.05. The gap of 0.097 is larger than the rounding of the printed means can explain. The printed total SD of 9.22 lies slightly above the 9.19 to 9.20 that the arm values imply (derived), which is inside the 2% tolerance used for SDs.

The four passing checks are the blended-versus-control and blended-versus-web rows at both time points. In each, the estimate, standard error, t statistic, degrees of freedom, 95% confidence interval and P value agree.

These items were recomputed by hand and reproduce: the Table 1 percentages for sex, education, job, marital status and salary; the Table 4 retention and engagement percentages, with chi-square statistics of 3.615 (P = .164) and 0.115 (P = .944); and the other between-group rows of Table 3.

Unsealed discrepancy: the sex comparison. The abstract reports P = .002 for a baseline difference in sex. The Table 1 counts (19, 27 and 20 men; 28, 20 and 27 women) give a Pearson chi-square of 3.247 on 2 degrees of freedom and P = 0.197. The likelihood-ratio P is 0.197 and the exact Freeman-Halton P is 0.239. None is near .002. The source prints the value as "( P=. 002)" with a space inside the number, so it cannot be bound to a numeric input and no check could be sealed. The gap is large and is reported here for readers to weigh.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the age check, the counterfactual is an unequal arm size or a different arm mean. All three arms are printed as n = 47, so no alternative split applies. Moving each printed arm mean across its full plus or minus 0.005 rounding range moves the weighted mean only between 31.948 and 31.958 (derived), far from 32.05. The arm means would have to rise by about 0.1 on average to give the printed total. A single arm mean higher by about 0.29 would also close the gap, as would an overall mean printed as 31.95. The paper does not show which value is off.

For the sex comparison, a P value of .002 on 2 degrees of freedom needs a chi-square of about 12.4 (derived), nearly four times the value from the printed counts.

## Falsification Checks & Alternative Explanations

Age. Rounding is not sufficient, as shown above. Missing ages are not a stated explanation: Table 1 prints no missing-data note, and the text says all 141 participants completed the baseline assessment. The overall mean appears both in Table 1 and in the Results text, so a slip in the table alone is unlikely.

Within-group P values in Table 3. Three printed P values are higher than the unadjusted two-sided P from the printed t statistic on 327 degrees of freedom: control at postintervention (t = 2.901, printed .006, unadjusted 0.0040), web-based at follow-up (t = 3.162, printed .003, unadjusted 0.0017) and control at follow-up (t = 2.965, printed .006, unadjusted 0.0033). A step-down Sidak adjustment for the two within-arm comparisons gives 0.0065, 0.0034 and 0.0065 (derived), which round to the printed values. The same rule leaves the web-based postintervention value at 0.0093, printed .009, and the blended values below .001, as printed. The printed intervals agree with this reading. The follow-up intervals for all three arms are about 2.24 standard errors wide on each side, close to the critical value of 2.25 for a two-comparison adjustment, while the between-group intervals are about 1.97 standard errors wide. The adjustment is not described in the Methods or in the Table 3 footnote, but it accounts for every within-group row, so these rows are not findings.

Sex. The Methods do not name the test behind the abstract's P value. No standard test of the printed counts comes close to it. A misplaced or dropped digit is possible, and the paper does not allow it to be confirmed.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in Table 1, Table 3, Table 4 and the abstract's baseline statement as found in the cached full text. The Table 2 activity means are non-integer minutes, so integer reconstruction tests do not apply. The individual-level trial data, the statistical analysis plan and the supplementary files were not available, so the cause of the age mismatch cannot be established. The sealed finding is a descriptive value. It does not change the trial's main comparisons, which reproduce from the printed numbers, and the headline-impact field is recorded as does_not_affect_headline.

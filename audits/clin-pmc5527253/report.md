# Audit Report: Effectiveness of Digital Medicines to Improve Clinical Outcomes in Patients with Uncontrolled Hypertension and Type 2 Diabetes: Prospective, Open-Label, Cluster-Randomized Pilot Clinical Trial.

- Work ID: `clin-pmc5527253`
- Track: `clinical-trials`
- DOI: `10.2196/jmir.7833`
- PMCID: `PMC5527253`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc5527253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5527253&retmode=xml` (SHA-256: `66f4e9bc0a486d6b2bcee14f3f5de8b2755d98b560057a8cf88f63fbf17601ee`)
- `ctgov_nct02827630` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02827630` (SHA-256: `ced1fdeafdf2e2d8b25172ff539a7304a4b741d9d56804f10886204191d07b6a`)

The article reports a 12-week, open-label, cluster-randomized pilot of a digital medicine offering (DMO) in adults with uncontrolled hypertension and type 2 diabetes. The abstract and Results state 118 enrolled participants, 109 in the modified intention-to-treat analysis (40 in the 4-week DMO arm, 40 in the 12-week DMO arm and 29 in usual care). The registry record NCT02827630 lists an actual enrollment of 118 and a week-4 change in systolic blood pressure as its primary outcome, which matches the article. The two audited sources are the full-text JATS XML and the cached ClinicalTrials.gov record. No supplementary files were available for this article, so the audit is limited to the printed tables, figures' captions and text. Figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit covered the abstract, the Results text, Tables 2 to 7 and the Methods statements on analysis. Quotes below are the verbatim source strings bound to each check.

- Table 2 (demographics, N = 109): the female row is printed as "Female, n (%) 21 (53) 24 (60) 45 (56) 10 (35)"; the Hispanic row is printed as "Hispanic ethnicity (includes all races), n (%) 22 (55) 15 (38) 37 (46) 14 (45)".
- Abstract: "Hispanic: 45.9%, 50/109" and "female: 49.5%, 54/109".
- Results: "minorities (52.3%, 57/109 Hispanics)".
- Results, Primary Outcome: "mean -9.1, SE 2.9, 95% CI -14.8 to -3.3 mm Hg".
- Table 3, SBP week 4: "-12.7 (2.8) -21.8 (1.5) -9.1 (2.9); (-14.0, -3.3)". The abstract repeats "mean difference -9.1, 95% CI -14.0 to -3.3 mm Hg".
- Table 2, FPG: "182.8 (9.9) 165.0 (8.5)"; Table 3, FPG baseline: "165.0 (13.6) 182.8 (9.9)".
- Results, Diabetes: "usual care: mean 0.28%, SE 0.35%"; Table 3, HbA1c week 12: "0.26 (0.35)".
- Results, Diabetes: "difference from 4-week DMO 0.98%, 95% CI -1.72 to -0.24".
- Adjusted DBP differences at week 12: "-1.2 (3.4); (-7.2, 4.8)" in Table 3; "2.0 (4.0); (-4.6, 8.6)" and "-5.9 (4.1); (-13.3, 1.5)" in Table 4.
- Table 5, LDL-C week 12, baseline 70 mg/dL or higher: "-19.2 (8.9); (-36.4, -2.0)".
- Table 7 (satisfaction survey, N = 75): thirteen count and percentage pairs, for example "It was easy to use the iPad 67 (89)".

## Deterministic Forensic Verification

Twenty-four checks were sealed. Their results, by check, are:

- chk-1 (contingency, Table 2, six rows across four columns, 24 cells): all 24 percentages reproduce. Clean.
- chk-2 (contingency, Table 2 female row, 4 cells): 3 of 4 reproduce. The usual-care cell prints 35%, and 10/29 = 34.48%. Finding.
- chk-3 (contingency, Table 2 Hispanic row, 4 cells): 3 of 4 reproduce. The usual-care cell prints 45%, and 14/29 = 48.28%. Finding.
- chk-4 (flow sum, Hispanic arms 22 + 15 + 14 = 51 against the abstract's 50): mismatch. Finding.
- chk-5 (flow sum, Hispanic arms 22 + 15 + 14 = 51 against the Results text's 57): mismatch. Finding.
- chk-6 (flow sum, female arms 21 + 24 + 10 = 55 against the abstract's 54): mismatch. Finding.
- chk-7 (matched comparison, week-4 SBP lower limit: Results text -14.8, Table 3 -14.0): mismatch by 0.8 against a tolerance of 0.1. Finding.
- chk-8 to chk-13 (regression consistency, six SBP rows): each printed interval is compared with estimate +/- 1.96 x SE. The allowance is 0.198, which is the half-unit rounding of the estimate and the limit (0.05 each) plus 1.96 times that of the SE (0.05). All six agree. Clean.
- chk-14 (Table 3, SBP week 4, -9.1, SE 2.9, interval -14.0 to -3.3): the computed lower limit is -14.78, a gap of 0.78. Finding. This is the same printed limit that differs from the Results text in chk-7.
- chk-17 (Table 3, adjusted DBP week 12, combined DMO): computed -7.86 to 5.46, printed -7.2 to 4.8. Finding.
- chk-18 (Table 4, adjusted DBP week 12, 4-week DMO): computed -5.84 to 9.84, printed -4.6 to 8.6. Finding.
- chk-19 (Table 4, adjusted DBP week 12, 12-week DMO): computed -13.94 to 2.14, printed -13.3 to 1.5. Finding.
- chk-20 (Table 5, LDL-C week 12, baseline 70 mg/dL or higher): computed -36.64 to -1.76, printed -36.4 to -2.0. Finding.
- chk-21 (Results, HbA1c difference from 4-week DMO): the printed 0.98 is outside its own interval, -1.72 to -0.24. Table 4 prints -0.98. Finding.
- chk-22 (matched comparison, usual-care HbA1c change at week 12): 0.28 in the text, 0.26 in Table 3, against an allowance of 0.01. Finding.
- chk-23 (matched comparison, SE of usual-care baseline FPG): 8.5 in Table 2, 13.6 in Table 3, against an allowance of 0.1. Finding.
- chk-24 (Table 3, proportion at BP goal, week 4: 47.9, SE 15.0, interval 18.5 to 77.3): computed 18.5 to 77.3. Clean.
- chk-15 (contingency, ten percentages from the abstract, Results and Hypertension text, each against its printed count and n): all ten reproduce. Clean.
- chk-16 (contingency, Table 7, thirteen percentages against n = 75): all thirteen reproduce. Clean.

Percentage cells run: 55 (24 + 4 + 4 + 10 + 13). Two failed, both in the usual-care column of Table 2. Flow sums run: three, and all three failed. Matched comparisons run: three, and all three failed. Estimate and interval checks sealed: thirteen, of which seven passed and six failed. Checks that passed: ten (chk-1, chk-8 to chk-13, chk-15, chk-16 and chk-24). Checks that failed: fourteen (chk-2 to chk-7, chk-14 and chk-17 to chk-23).

Every row of Tables 3 to 6 that prints an estimate, an SE and an interval was compared with estimate +/- 1.96 x SE, allowing for the decimals printed. Six rows fall outside that allowance. Five have intervals narrower than the SE allows and are sealed (chk-14 and chk-17 to chk-20). The sixth, FPG at week 4 in Table 3 (-22.7, SE 22.0, interval -66.7 to 21.4), is wider: 1.96 x SE gives -65.8 to 20.4. A t reference with about 60 df or fewer gives the printed width, and the paper does not state a df, so that row is not sealed.

The "Difference" columns of Tables 3 and 4 were not sealed. The Methods state: "Differences between groups were calculated using a mixed-effects regression model" (with covariates and cluster-adjusted standard errors). The table below compares each printed difference with the plain difference between the printed arm change and the printed usual-care change. Those plain differences are not what the model estimates, and the model's weights and per-cell n values are not printed, so the gaps are not deterministic and are listed here without a verdict. All 14 listed cells fall outside the half-unit tolerance on a plain recomputation; the sealed interval checks use only printed intervals and SEs, not this comparison.

| Cell | Usual care change | Arm change | Arm minus usual (recomputed) | Printed difference | Printed value within half-unit tolerance |
|---|---|---|---|---|---|
| Table 3 SBP week 12, combined DMO | -15.2 | -20.9 | -5.7 | -4.6 | no |
| Table 3 DBP week 4, combined DMO | -5.9 | -9.0 | -3.1 | -3.4 | no |
| Table 3 DBP week 12, combined DMO | -5.8 | -8.6 | -2.8 | -2.4 | no |
| Table 3 FPG week 12, combined DMO | 14.9 | -4.9 | -19.8 | -16.2 | no |
| Table 3 HbA1c week 12, combined DMO | 0.26 | -0.19 | -0.45 | -0.48 | no |
| Table 4 SBP week 12, 4-week DMO | -15.2 | -17.2 | -2.0 | -1.1 | no |
| Table 4 DBP week 4, 12-week DMO | -5.9 | -7.8 | -1.9 | -2.1 | no |
| Table 4 DBP week 12, 4-week DMO | -5.8 | -7.9 | -2.1 | -1.8 | no |
| Table 4 DBP week 12, 12-week DMO | -5.8 | -9.2 | -3.4 | -3.1 | no |
| Table 4 FPG week 4, 4-week DMO | 13.4 | 4.7 | -8.7 | -10.3 | no |
| Table 4 FPG week 4, 12-week DMO | 13.4 | -22.8 | -36.2 | -38.7 | no |
| Table 4 FPG week 12, 4-week DMO | 14.9 | 20.9 | 6.0 | 6.8 | no |
| Table 4 FPG week 12, 12-week DMO | 14.9 | -28.9 | -43.8 | -44.6 | no |
| Table 4 HbA1c week 12, 4-week DMO | 0.26 | -0.32 | -0.58 | -0.65 | no |

The combined DMO column was also compared with the two DMO arms. Most rows agree with the mean of the arms. Three do not: FPG change at week 4 (arm means give -9.05, printed -9.4), FPG change at week 12 (-4.0, printed -4.9) and HbA1c change for baseline 8% or higher (-0.52 using n = 26 and 24, printed -0.50). The number of participants with a laboratory value at each follow-up visit is not printed, so the weights are unstated and these rows are not sealed.

Two further items were read and not sealed. The abstract gives the age mean as 58.7 with its SD left blank ("SD years"). The Table 2 arm means pool to 58.8 for 109 participants, which is within two half-units of 58.7, so no finding is made. The Results give the usual-care week-4 BP-goal denominator as 27 (9/27), although they also say three usual-care participants missed week 4. 9/27 = 33.3% matches the printed value, while 9/26 and 9/29 do not, so the denominator is taken as printed; the reason for 27 is not stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 2 usual-care cells. Usual care has 29 participants. The printed 35% for the female row implies a count between 10.01 and 10.29, and no whole number fits; the nearest count, 10, gives 34.48%, so the recomputed value sits 0.02 percentage points outside the half-unit band. For the Hispanic row, the printed 45% implies a count of 12.9 to 13.2, which gives 13 (13/29 = 44.83%). The only denominator that reproduces 14 at 45% is 31 (14/31 = 45.16%), which exceeds the usual-care n of 29 and is not possible.

Totals. If the usual-care Hispanic count is 13 rather than 14, the Hispanic total becomes 22 + 15 + 13 = 50, which matches the abstract's 50/109 and its 45.9%. That single cell therefore reconciles the percentage and the abstract at once. The results text's 57 cannot be reconciled by any single cell, since it would require six more Hispanic participants than Table 2 prints. For the female row, no single-cell change produces the abstract's 54 while keeping each printed percentage: 20/40 = 50.0% (printed 53%), 23/40 = 57.5% (printed 60%), and 9/29 = 31.0% (printed 35%) all break a printed value.

Primary outcome. The results text gives a lower limit of -14.8 and Table 3 gives -14.0. An estimate of -9.1 with SE 2.9 gives limits of -14.8 and -3.4 (1.96 x 2.9 = 5.7), which agrees with the text's -14.8 and with the printed upper limit -3.3 within rounding of the estimate and SE. The Table 3 limit of -14.0 would need an SE of (−3.3 + 14.0) / 3.92 = 2.7 and a centre of -8.65, which is not the printed estimate. Both versions exclude zero, so the sign and significance of the primary outcome are not affected.

Other intervals. The printed widths of the four other failing rows fit SEs of 3.06 (printed 3.4), 3.37 (printed 4.0), 3.78 (printed 4.1) and 8.78 (printed 8.9). The three adjusted DBP intervals include zero under both the printed and the computed limits, and the LDL-C interval excludes zero under both.

Other values. A minus sign in front of 0.98 places it at the centre of its interval. The 13.6 printed in Table 3 for usual-care FPG is the SE that Table 2 prints for the 4-week DMO arm.

Severity. Findings chk-2 is minor rounding (Tier 3). All the other findings are table, count or interval arithmetic (Tier 2). None of them changes the primary result's direction or significance, so the headline impact is recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Each finding was rerun under the alternative denominators and readings the paper does not rule out. For the usual-care female cell, n = 28 gives 35.7% and n = 30 gives 33.3%, so no denominator in the usual-care range reproduces 35%. For the Hispanic cell, the only denominator that reproduces 45% is 31, which exceeds n = 29. Neither the footnote to Table 2 (which marks only the SBP comparison as significant) nor the Methods gives a different denominator for these rows. The Methods state "Missing data were handled using last observation carried forward." That sentence describes outcome data; it gives no denominator for the Table 2 counts, so it does not explain the usual-care cells.

For the sum checks, the alternative explanations considered were a different population, a different time point and a different definition of Hispanic ethnicity. Table 2 uses one label for the row and the abstract uses the same label, so the population and time point match. No footnote describes a subset. The same pair of figures, 52.3% and 57/109, is attributed to two different variables in the paper: "≤ high school education" in the abstract and "Hispanics" in the Results. Table 2 prints neither 57 as a Hispanic total (the arms give 51) nor a 57 for any education category, so the paper does not state which variable the figure belongs to, and the Results figure is sealed as a mismatch with the table.

For the matched comparison, the alternative explanation checked was an adjusted rather than crude interval. The adjusted interval (-16.1 to -3.9) is a different quantity and does not match either value, so it does not explain the gap.

For the interval checks, the paper states that "95% confidence intervals (95% CI) were calculated for all changes" and names no interval method. The other rows of Tables 3 to 6 fit estimate +/- 1.96 x SE, apart from the FPG row described above. A t reference gives a multiplier above 1.96 at any df, so it widens the computed interval and increases each of the five gaps. The four intervals in chk-17 to chk-20 are symmetric about their estimates, so a skewed interval does not explain them. An interval built from a different SE than the one printed would produce these gaps, and the paper does not describe one.

For the HbA1c values, the subgroup with baseline HbA1c of 8% or more has its own sentence and table row, so it does not explain 0.28 against 0.26. For the FPG SE, the mean (165.0) is the same in both tables and no footnote gives a different sample.

Not sealed, with reasons. The Table 3 and 4 differences are recorded in the table above. Tables 5 and 6 use the same mixed-effects wording and were not recomputed; their printed differences are also not sealed, for the same reason. The verbal claim that DMO providers made "approximately 3 times more medical decisions" is not a kernel check; the printed means (6.5 against 2.7) give a ratio of 2.4, and the verbal ratio is recorded as written. The "≤ high school" education figure in the abstract (57/109, 52.3%) is not sealed because Table 2 prints "Education <high school", which is a different category. The registry record lists a study start of 2015-05 and a first submission of 2016-06-29, which is after the printed completion of 2016-01; the article's trial-registration line does not mention this. This is a registry date and is recorded here without any kernel verdict.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the abstract, the Results and the Methods statements in the cached full-text XML, and the registry fields in the cached ClinicalTrials.gov record. It does not cover figure images, which were not read; the four figures were not used for any number. No supplementary material was retrieved. The raw participant data, the mixed-effects model outputs and the per-cell n values for each week were not published, so the "Difference" columns could not be recomputed.

Counts and rounding bounds in this report were computed by the audit script from printed values only. Values marked as derived are recomputed from printed counts or means; values marked printed are read directly from the source. The audit does not assess causation, clinical effect size or whether the study design was appropriate for its aim.

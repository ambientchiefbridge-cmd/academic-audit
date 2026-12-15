# Audit Report: Admission D-dimer levels, D-dimer trends, and outcomes in COVID-19.

- Work ID: `nutr-pmc7439969`
- Track: `nutrition-epi`
- DOI: `10.1016/j.thromres.2020.08.032`
- PMCID: `PMC7439969`
- Journal: Thrombosis research

## Target Work & Canonical Source Anchors

- `pmc_pmc7439969` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7439969&retmode=xml` (SHA-256: `92caf23bfab16a824cd63d2d4338b03cf04c891bc9b0368a655d009a7cc6793b`)

The target is a retrospective cohort of 1,065 hospitalized adults with laboratory-confirmed COVID-19 across six New York hospitals (admissions March 1 to April 1, 2020). The study reports Cox models of admission D-dimer against all-cause mortality, intubation, and venous thrombotic event (VTE), and joint latent class models of D-dimer trajectories in subsets of 368 (mortality), 243 (intubation), and 364 (VTE) patients. The JATS record lists a received date of 2020-06-26, an accepted date of 2020-08-18, and a published date of 2020-08-20. The paper has three tables and four figures; the supplemental tables are referenced in the text but are not in the cached XML.

The audit used the cached full-text XML only. The figures were not used, and no value in this report was read off a figure image. Printed values are the numbers in the article text and tables. Derived values are computed here from printed numbers using the stated arithmetic, and each derived value is labelled as such. No patient-level data were available.

## Audited Claims & Verbatim Quotes

Four categorical comparisons in Table 3 (stable versus increasing D-dimer trajectory, mortality cohort, n = 368) were recomputed as Pearson chi-square tests from the printed counts. The printed p values are:

- Race: "Race, n (%) 0.0014".
- Female sex: "Female, n (%) 128 (0.0%) 95 (34.5%) 33 (35.5%) 0.8695".
- Prior VTE: "Prior VTE 13 (3.5%) 11 (4.0%) 2 (2.2%) 0.4036".
- Anticoagulant use before diagnosis: "On anticoagulant prior to diagnosis 29 (7.9%) 27 (9.8%) 2 (2.2%) 0.0177".

The Methods sentence used as the methods quote reads "using the chi-square test for categorical variables". Other printed values examined in the falsification section were extracted with the quote tool. They include "Other 0.74 0.56-0.97 0.0307", "Admission D-dimer 1.05 1.04-1.07 <0.0001", "HR of 1.06 (95% CI 1.04-1.08, p < 0.0001)", "a HR of 1.08 (95% CI 1.03-1.13, p = 0.0087) for VTE", "Current smoker 13 (3.5%) 11 (4.0%) 2 (2.2%) 0.3915", "Obesity (BMI > 30 kg/m 2 ) Yes 394 (37.0%) No 648 (60.9%)", "Three-hundred-seventy-four patients (35.1%)", "A total of 6/325 (1.9%) patients", and "( n = 325, 89.2%)".

## Deterministic Forensic Verification

Rows run and sealed:

- Table 3 categorical p values: six printed p values were recomputed from counts. Four reproduce exactly under uncorrected Pearson chi-square (race, p = 0.0014; female, p = 0.8695; prior VTE, p = 0.4036; anticoagulant use, p = 0.0177). These four were sealed as REPRODUCED_CLEAN contingency checks. Derived values: race chi-square 15.50 on 3 df (p = 0.00144); anticoagulant 5.63 on 1 df (p = 0.01767); prior VTE 0.698 on 1 df (p = 0.4036); female 0.027 on 1 df (p = 0.8695). The two rows not sealed are listed in the falsification section.
- Table 2 hazard ratios with 95% CIs and printed p values: ten univariable and five multivariable rows were checked by recomputing a log-scale standard error from the CI, then a z statistic and a two-sided p, with a rounding grid over the HR and both CI limits. Ten printed p values are numeric, and all ten fall inside the bounds derived from rounding. The remaining rows print p as below 0.0001 and were checked only as inequalities. The three trajectory HRs reported in the Results text beside Figures 1 to 3 (0.29, 0.22, and 0.18) were also checked, and each printed p value falls inside the derived bounds. The univariable VTE HR of 1.08 given in the text does not (see falsification).
- Table 1 counts with printed percentages (N = 1,065): 21 printed percentages were recomputed. Sex, race, smoking, and obesity counts each sum to 1,065, matching the sibling variables. Twenty of 21 percentages reproduce to the printed decimal; the obesity "No" entry does not (see falsification).
- Table 3 and trajectory-text percentages: 37 printed percentages were recomputed against denominators 368, 275, 93, 325, 364, 39, 200, and 43. Thirty-four reproduce. Three do not (the female total typo, and two trajectory percentages in the text), all discussed below.

Rows run and not sealed:

- Table 3 smoking row (printed p = 0.3915) and obesity row (printed p = 0.1566), both recomputed under the same chi-square test used for the sealed rows.
- The printed correlation of pre-admission anticoagulant use with admission D-dimer (r = -0.121, p = 0.739), which has no printed sample size.
- The chi-square of 0.859 for therapeutic anticoagulation against D-dimer trend (p = 0.354). This reproduces exactly on 1 df (p = 0.3540), but it was not sealed because the df is implied rather than printed.
- The printed sensitivity, specificity, predictive values, and likelihood ratios for the time-dependent ROC analyses, which are discussed below.

Rows not testable from the printed text: the Wilcoxon-based p values for age (0.2861), Charlson index (0.9012), and first D-dimer (below 0.0001) in Table 3, which need patient-level data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four sealed rows, the mechanism is a single path: printed counts form a 2 by 2 or 4 by 2 table, the uncorrected Pearson statistic gives a chi-square value, and the chi-square gives a p value. For the Table 2 rows the path is the printed HR and CI, which yield a log-scale standard error, then a z statistic and p value. The diagram shows both paths.

Counterfactual values were computed for the rows that did not reproduce. For the Table 3 obesity row the printed p of 0.1566 corresponds to a chi-square value of about 2.01 on 1 df, while the printed counts give 3.50, which is p = 0.0615. Yates continuity correction gives p = 0.0806 and Fisher's exact test gives p = 0.0662, so no tested variant reproduces 0.1566. For the Table 3 smoking row the printed p of 0.3915 corresponds to a chi-square of about 0.73 on 1 df, while the counts (11 of 275 and 2 of 93) give 0.698 and p = 0.4036. Those counts are identical to the prior VTE row, which reproduces at 0.4036.

For the Table 2 univariable VTE HR of 1.08 with CI 1.03 to 1.13, the printed p of 0.0087 would require a CI of about 1.02 to 1.14. The printed interval gives a derived p between 0.0001 and 0.0054. The decision (below 0.05) is the same either way.

Sensitivity thresholds follow the kernel tolerance for p values printed to four decimals: half a unit is 0.00005, so a row flags only when derived and printed values differ by more than 0.0001. The sealed rows are within that tolerance. The obesity and smoking rows differ by far more, which is why they are listed here, and the reasons they are not counted are given below.

## Falsification Checks & Alternative Explanations

The sealed contingency checks use uncorrected Pearson chi-square. This is the test that reproduces the printed p values; Yates-corrected values would differ (for example 0.0316 instead of 0.0177 for anticoagulant use). The methods sentence describes chi-square for categorical variables, which is consistent with this choice.

Discrepancies recorded but not counted under the brief's non-finding rules:

1. Table 3 total for female sex is printed as "128 (0.0%)". The cell counts 95 and 33 sum to 128, and 128 of 368 is 34.8%. This is a single-cell typo contradicted by the other cells.
2. Table 3 smoking row, printed p = 0.3915. The counts are identical to the prior VTE row, which prints p = 0.4036 and reproduces. Both rows cannot come from the same test on the same counts. Both p values are above 0.05, so the decision is unchanged.
3. Table 3 obesity row, printed p = 0.1566, derived p = 0.0615 (uncorrected), 0.0806 (Yates), 0.0662 (Fisher). Both printed and derived values are above 0.05, so the decision is unchanged.
4. Table 2 univariable VTE HR, printed p = 0.0087 against CI 1.03 to 1.13. Derived p from the printed interval is between 0.0001 and 0.0054. The decision is unchanged (below 0.05 either way).
5. Table 1 obesity "No" printed as 60.9%. The count 648 of 1,065 is 60.845%, which rounds to 60.8%. The miss is 0.055 points.
6. Table 3 printed 1.9% for 6 of 325 (derived 1.846%, which rounds to 1.8%) and 89.2% for 325 of 364 (derived 89.29%, which rounds to 89.3%). Misses are 0.004 and 0.086 points.
7. Anticoagulant timing. The text states that 901 patients (97%) received prophylactic anticoagulation. Of 1,065 patients, 97% is reproduced only if the denominator is 926, which equals 1,065 minus the 97 pre-admission anticoagulant users and the 42 patients with in-hospital therapeutic anticoagulation. That denominator is not stated in the text. Under that reading, 25 patients are not accounted for in the printed categories.
8. Pre-admission anticoagulant and admission D-dimer, printed r = -0.121 with p = 0.739. No sample size is printed. With n = 97 (the pre-admission users) the p value is about 0.24, and a p of 0.739 would imply n of about 10. The decision (not significant) holds at n = 97.
9. Predictive values for mortality. Printed PPV 48% and NPV 80% differ from the values implied by the printed sensitivity 51%, specificity 78%, and cohort prevalence 29.4% (PPV about 49%, NPV about 79%). The paper uses inverse-probability-of-censoring weighted time-dependent estimates whose cell counts are not printed, so this is not a deterministic recomputation.
10. Section labelling. The paragraph under the D-dimer trend heading reports time-dependent ROC values (0.678, 0.699, 0.722) that it describes as "admission D-dimer". The label appears to be a copy error.

Consistent items checked: the univariable exclusions (race 51, smoking 68, obesity 23) match the unknown counts in Table 1, and the multivariable denominator of 997 equals 1,065 minus the 68 patients with unknown smoking status.

Alternative explanations for the sealed rows: the Table 3 comparison is unadjusted, so the race and anticoagulant results describe the two trajectory groups without covariate adjustment. The printed p values match uncorrected Pearson chi-square, which suggests that is the test used, but the paper does not name it.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on four sealed chi-square recomputations from Table 3 counts. These checks do not test the Cox models, the joint latent class models, the ROC analyses, or the supplemental tables, which are referenced in the text but absent from the cached XML. The figures were not read. No patient-level data were available, so the Wilcoxon p values, the medians, and the trajectory assignments cannot be verified.

The discrepancies listed above are recorded under the brief's non-finding rules. They are arithmetic or reporting points, and none changes a significance decision. The predictive-value discrepancy is not deterministic and is not counted. Readers who need to confirm any of these should check the printed article directly.

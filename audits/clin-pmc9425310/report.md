# Audit Report: First-line treatment of chronic lymphocytic leukemia with ibrutinib plus obinutuzumab versus chlorambucil plus obinutuzumab: final analysis of the randomized, phase III iLLUMINATE trial.

- Work ID: `clin-pmc9425310`
- Track: `clinical-trials`
- DOI: `10.3324/haematol.2021.279012`
- PMCID: `PMC9425310`
- Journal: Haematologica

## Target Work & Canonical Source Anchors

The target is the final analysis of the iLLUMINATE randomized, open-label, phase III trial, published in Haematologica in 2022. The trial randomized 229 patients with previously untreated chronic lymphocytic leukemia or small lymphocytic lymphoma: 113 to ibrutinib plus obinutuzumab and 116 to chlorambucil plus obinutuzumab (ClinicalTrials.gov NCT02264574). The median follow-up at final analysis was 45 months. The 229 total used in this bundle is the sum of the two printed arm sizes (113 + 116).

Canonical sources:

- `pmc_pmc9425310` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9425310&retmode=xml` (SHA-256: `f585965cacaa5f64efe7b53fe74169f0dd11da45484ff5914eda19f248f27894`). Every quoted passage in this bundle comes from this source.
- `ctgov_nct02264574` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02264574` (SHA-256: `185305a69f47593be7470bd86ab58d832b2ac4af5942c45b647ae83307370da2`). The registry record was not compared with the paper's outcomes in this bundle.

Table 1 (summary of treatment disposition) is deposited in the source as an image graphic and was not downloaded, so its cell values are not checked here. Figures 1 to 7 and the online supplementary tables were not downloaded, and no value read from a figure image is used anywhere in this bundle.

## Audited Claims & Verbatim Quotes

The audit covers the count-and-percentage statements in the Results, Discussion and the abstract. Each quoted fragment below is copied from the JATS full text. The fragments are short and cite only the printed numbers.

1. Discontinuation reasons, all 229 patients: "sponsor termination of the study (74%; n=170), death (18%; n=42), withdrawal of consent (6%; n=14)" and "other (1%; n=1 each ...)".
2. Undetectable minimal residual disease (MRD) in bone marrow or peripheral blood: "38% (43/113)" versus "25% (29/116)", with "(P=0.033)".
3. Complete response with or without incomplete marrow recovery: "(47 [42%])" versus "(n=20 [17%]; P<0.0001 for the difference between arms)".
4. Overall response rate: "(n=103/113; 91%)" versus "(n=94/116; 81%)".
5. MRD by compartment: "25% for BM (28/113) and 33% for PB (37/113)" versus "17% (20/116) in BM and 20% (23/116) in PB".
6. High-risk subgroup MRD: "([n=15/23]; 65% vs. [n=3/11]; 27%)".
7. MRD within response groups: "28/47 patients (60%)" and "15/20 patients (75%)" for CR/CRi; "14/56 patients" (25%) and "14/74 (19%)" for PR/nPR.
8. Crossover to ibrutinib in the chlorambucil arm: "50 (43%)", "(n=45; 39%)", "(n=6; 5%)", and "35 of the 45 crossover patients (78%)".
9. Concomitant medication: "63/113 (56%)", "36/113 (32%)", "48/113 (42%)".
10. Acid-reducing medication: "78 (69%)", "71/113 (63%)", "14/113 (12%)", "8/113 (7%)".
11. Discontinuation of ibrutinib: "26 (23%) and 10 (9%) patients", and "(n=5; 4%)" for progression.
12. Treatment completion: "65 (58%) patients remained on ibrutinib", "100 (88%) patients completed six cycles of obinutuzumab", "103 (89%)" and "100 (86%)" in the chlorambucil arm.
13. Time to next treatment: "3/113 [3%] vs. 55/116 [47%]".
14. Demographics: "(n=183; 80%) aged 65 years", "148 [65%]" with high-risk features.
15. Deaths during the study: "22 (19%)" and "21 (18%)".
16. Dose reduction: "17 (15%) patients", "neutropenia (6 [5%] patients)", "28/32 [88%]", and "94% (17/18)".
17. Grade 3 or higher hypertension by year: "2% (n=2/113), 3% (n=3/98), 4% (n=3/84), and 3% (n=2/74)".
18. Atrial fibrillation by year: "10% (n=11/113), 10% (n=10/98), 8% (n=7/84), and 9% (n=7/74)" for any grade, and "4% (n=5/113), 2% (n=2/98), 0%, and 1% (n=1/74)" for grade 3 or higher.

## Deterministic Forensic Verification

Twenty-one contingency checks were built and sealed. They cover 59 printed percentage cells and two printed p-values (P=0.033 and P<0.0001). Each check has the printed counts as its table, the printed denominators in the percentage entries, and the printed percentages rounded to the printed decimals (no decimals beyond the whole number were printed for any of these percentages). Where a table cell is a complement that the paper does not print, it is derived and bound as a difference of printed numbers: 70 = 113 - 43 and 87 = 116 - 29 for the MRD table; 66 = 113 - 47 and 96 = 116 - 20 for the CR/CRi table; 10 = 113 - 103 and 22 = 116 - 94 for the overall response table. The denominator 229 is the sum 113 + 116. The "other" discontinuation category (three listed causes, n=1 each, total 3) is reconciled in the sums paragraph below but is not part of the sealed table.

P-values. For the overall MRD comparison (43/113 versus 29/116) the printed P=0.033 matches the uncorrected Pearson chi-square, p = 0.0334, and the likelihood-ratio form, p = 0.0330. The Yates-corrected value is 0.0472 and the Fisher exact value is 0.0459; neither rounds to the printed value. The paper does not name its test. For the CR/CRi comparison (47/113 versus 20/116) the Pearson value is 5.1 x 10^-5, the Yates value 9.4 x 10^-5 and the Fisher value 7.5 x 10^-5. All three lie below the printed bound of 0.0001.

Sums that reconcile exactly. Discontinuation reasons sum to 229 (170 + 42 + 14 + 3). Complete response plus partial response gives the printed overall response counts: 47 + 56 = 103 and 20 + 74 = 94. The crossover counts reconcile with one patient in both categories: 45 + 6 - 1 = 50.

Hazard ratios. These were checked by hand and not sealed, because the standard errors are derived from rounded interval bounds rather than printed. For the overall PFS hazard ratio of 0.25 (95% CI 0.16 to 0.39), the geometric midpoint of the bounds is 0.250. For the hazard ratio of 0.93 (0.32 to 2.69), the Wald p-value is 0.894, and over the rounding bounds of the printed values it lies between 0.885 and 0.902, which includes the printed P=0.895. For the hazard ratio of 1.08 (0.60 to 1.97), the Wald p-value is 0.800, and over the rounding bounds it lies between 0.786 and 0.813, which includes the printed P=0.793. For the time-to-next-treatment hazard ratio of 0.04 (0.01 to 0.13), the Wald p-value is about 8.7 x 10^-7, below the printed P<0.0001.

Leads. The lead tool produced five count-and-percentage leads. Each was checked against the source. Four of them use a denominator of 113 where the printed percentage uses another printed denominator: 42 and 14 against 229 (18% and 6%), and 103 and 100 against 116 (89% and 86%). The fifth uses 45 against 116, while the printed 78% matches 35 of 45. No lead was a numerical discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for every check: printed counts, printed denominators, recomputed percentages, and recomputed p-values. No check failed, so no counterfactual value is asserted.

Rounding bounds were computed for the printed p-values. P=0.033 covers values from 0.0325 up to, but not including, 0.0335; the uncorrected Pearson value of 0.0334 lies inside that interval. P<0.0001 is satisfied by every variant computed. For the percentage 28/32, the exact value is 87.5%, which rounds to the printed 88% under round-half-up; the paper prints 88%. For 17/18 the exact value is 94.4%, printed as 94%.

Sensitivity of the percentages to the denominators: the printed 58% (65/113) and 88% (100/113) are reproduced with the arm size 113 and not with 116. The chlorambucil percentages 89% (103/116) and 86% (100/116) are reproduced with 116 and not with 113.

## Falsification Checks & Alternative Explanations

The following discrepancies were noticed and are not sealed. Each is listed with the reason it is not a sealed check.

1. Ibrutinib discontinuation for adverse events. The Results give 26 (23%) of the ibrutinib arm. A later paragraph gives 25 patients who discontinued due to adverse events, within a group restricted to patients who discontinued for reasons other than progression or death, and the Discussion gives a rate of 22%. The printed 25 over 113 is 22.1% and the printed 26 over 113 is 23.0%. The paper does not state whether the 26 uses the same population as the 25. The gap is one patient, and the population cannot be confirmed from the text, so it is not sealed.

2. Deaths. The disposition reasons give death for n=42 patients across both arms. The overall survival paragraph gives 22 deaths in the ibrutinib arm and 21 in the chlorambucil arm, a total of 43, "died during the study". The paper does not state whether these use the same definition or period. The gap is one, not sealed.

3. Undetectable MRD in response groups. Among ibrutinib patients, 28 with CR/CRi and 14 with PR/nPR had undetectable MRD, a total of 42. The overall figure is 43. The 10 ibrutinib patients who did not respond (113 - 103) could include one patient with undetectable MRD, but the paper does not say so. In the chlorambucil arm, 15 + 14 = 29 equals the overall figure, so this difference is specific to one arm. Not sealed.

4. Ibrutinib completion and discontinuation. Of 113 ibrutinib patients, 65 remained on ibrutinib to study completion and 5 stopped for progression. Adding the 38 patients who stopped for other reasons gives 108. The remaining 5 patients are not assigned to a reason in the text. The paper's wording suggests deaths but does not state it. Not sealed.

5. Year denominators for hypertension and atrial fibrillation. The per-year denominators are 113, 98, 84 and 74. The text does not define them. The printed 74 for years 3 to 4 is one more than the 73 patients who received at least three years of ibrutinib. The percentages reproduce with the printed denominators, so the check was sealed with them, but the definition of the denominator is not stated in the paper.

6. Acid-reducing medication. The subgroup counts 71 (proton pump inhibitors), 14 (H2-receptor antagonists) and 8 (other) add to 93, above the total of 78 patients who received any acid-reducing medication. The text does not state that these subgroups are mutually exclusive. A sum above the total is therefore not a finding here, and each subgroup row was checked on its own against 113.

7. Death causes. The text says four ibrutinib-arm deaths after the reporting period were due to adverse events and names three causes, one each. The fourth is not named. The total of five deaths is consistent with the text. This is a wording point and not a numerical check.

8. Figure 2 wording. The sentence giving "70% vs. 77%, respectively" for 48 months pairs the 48-month value with the 30-month primary-analysis value, and the arms are not named in that sentence. No figure value was checked.

9. The "other" discontinuation category in the disposition sentence reports n=1 each for three named causes. The count of 3 is taken from those three items.

Alternative explanations for the p-value checks. The printed P=0.033 could come from a corrected test, but the Yates and Fisher forms do not reproduce it, and the uncorrected forms do. The printed P<0.0001 is below the bound under every form computed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 21 contingency checks listed above, which together contain 59 percentage cells and two p-values, and nothing else. It does not verify the trial's efficacy or safety conclusions.

Not covered: Table 1, which is an image and was not downloaded; Figures 1 to 7; the online supplementary tables S1 to S7; estimates read from Kaplan-Meier curves; the registry record's outcomes and enrollment; and hazard ratios beyond the hand checks listed above. The hazard-ratio checks were not sealed because the standard errors are derived from rounded bounds.

The counts 70 and 87 in the MRD table, the total 229, and the count of 3 in the "other" category are derived from printed numbers and are labelled where used. No other value in this bundle was obtained from a source other than the JATS full text and the registry record.

Each discrepancy listed in the falsification section is stated with the reason it cannot be tested deterministically from the available text, and the verdict does not depend on them. Each of them would need the full Table 1 or the supplementary material to be resolved.

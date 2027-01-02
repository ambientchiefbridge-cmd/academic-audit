# Audit Report: Obesity and BMI Cut Points for Associated Comorbidities: Electronic Health Record Study

- Work ID: `nutr-pmc8386370`
- Track: `nutrition-epi`
- DOI: `10.2196/24017`
- PMCID: `PMC8386370`
- Journal: Journal of Medical Internet Research (2021)

## Target Work & Canonical Source Anchors

The article reports an electronic health record study from one university health system. It covers 243,332 adult patients observed between June 2008 and December 2018, and it estimates body mass index (BMI) cut points for eleven comorbidities. Six comorbidities are reported to have a cut point: coronary artery disease, hyperlipidemia, hypertension, obstructive sleep apnea, osteoarthritis and type 2 diabetes. The audited source is the PMC JATS XML record for PMC8386370, retrieved for this audit and recorded in the source snapshot. The article prints four tables. Table 1 gives baseline demographics and comorbidity prevalence for the full cohort. Table 2 gives overall cut points, Table 3 gives cut points by sex, and Table 4 gives cut points by race or ethnicity. Figures 1 and 2 are cited, and the twelve multimedia appendices are referenced. Their image and file contents were not retrieved, so no value printed only in a figure or appendix was tested.

## Audited Claims & Verbatim Quotes

Table 1 prints the insurance rows as "Commercial 191,697 (78.8) Medicare 31,778 (5.7) Medicaid 6032 (2.5) Other or unspecified 13,825 (5.7)". The Results paragraph on patient characteristics states: "In our study cohort, 57.7% (139,753/243,332) of patients had never smoked or used tobacco products". Table 1 prints the same nonsmoker count as "Nonsmoker 139,753 (57.4)". The race and ethnicity rows, the smoking rows and the sex rows are printed in the same table, and the cohort total of 243,332 is printed in the table title and the Results text. Table 2 prints the osteoarthritis row with a Youden index of 0.161, a sensitivity of 58.7 and a specificity of 51.7.

## Deterministic Forensic Verification

Six checks were sealed: three reproduce cleanly and three are findings. The clean checks are the sex row (male 45.07% and female 54.93%, printed 45.1 and 54.9), the insurance rows for commercial, Medicaid and other (78.78%, 2.48% and 5.68%, printed 78.8, 2.5 and 5.7), and the comorbidity rows for anxiety, coronary artery disease and cerebrovascular disease (13.97%, 3.92% and 1.26%, printed 14, 3.9 and 1.3). Each reproduces at the printed precision.

The three findings are as follows. First, the Medicare count of 31,778 is 13.06% of 243,332, which prints as 13.1%, while the table prints 5.7%. The four insurance counts sum to exactly 243,332, so the count is consistent and the percentage is the value that does not follow. Second, the Results text gives 57.7% for 139,753 non-smokers, but that count is 57.43% of 243,332, which prints as 57.4%, the value Table 1 prints. Third, the abstract says patients had their visits "from 2008 to 2016", while the Methods give the record period as "June 1, 2008, to December 31, 2018". The paper requires the visits to fall in that study period, so the two end years describe the same thing and differ by two years.

Not sealed. The six race and ethnicity counts sum to 243,692, which is 360 above the cohort of 243,332 (100.15%). Sealing a subgroup overage requires a quote stating that the categories are mutually exclusive, and the article contains no such statement, so the overage is reported here without a sealed verdict. The four smoking counts sum to 241,158, which is 2,174 short of the cohort (0.89%). The table prints no missing or unknown row and no block total for smoking status, so this gap is also reported without a sealed verdict. The osteoarthritis Youden index of 0.161 does not equal its printed sensitivity plus specificity minus one, which is 0.587 + 0.517 - 1 = 0.104. No kernel mode maps sensitivity and specificity to a Youden index without counts, so this is listed as inconclusive and is not sealed. The Youden indices for the other five cut-point rows match their printed sensitivities and specificities by hand, and the Table 2 cut points themselves cannot be recomputed without patient-level BMI. The quantile regression estimates and their confidence intervals, the bootstrap P values in Tables 3 and 4, and the incidence rates all depend on patient-level data and are untested. The BMI 30 or more count of 89,660 (36.8%) matches its categories by hand but was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Medicare row, the count is fixed by the insurance total, so the only value that could change is the printed percentage. A percentage of 5.7 for 31,778 patients requires a denominator between 552,661 and 562,442, which is far from the cohort size of 243,332. If the printed percentage were correct, the insurance count would not match the cohort. If the count were wrong, the four insurance counts would not sum to the cohort total, and they do.

For the smoking text, 57.7% for 139,753 patients requires a denominator between 241,997 and 242,416. The text uses the full cohort of 243,332 in the same sentence, so the text value is the one inconsistent with the printed counts. Table 1 gives 57.4 for the same row, which is consistent with the count.

For the race and smoking sums, the counts have no printed overlap or missing row. If the smoking gap of 2,174 were unknown status, it would be 0.89% of the cohort, which is small. If the race overcount of 360 came from patients counted in two categories, the paper would need to describe that assignment, and it does not. Neither sum changes any cut point, because the cut points are computed on the patient-level BMI data, not on these subgroup tables.

## Falsification Checks & Alternative Explanations

For each finding, the falsification step tested whether a reading of the paper would make the printed value consistent. For the Medicare row, no integer denominator near the cohort size reproduces 5.7%. For the smoking text, the only consistent denominator is about 242,000 patients, and the paper states the cohort as 243,332 in the same sentence. For the record period, an enrolment window that closed in 2016 with follow-up to 2018 would reconcile the two places, but the paper describes no such window. For the race overage, the article does not state whether the race and ethnicity categories are mutually exclusive, and the table prints no overlap or missing category; the overage is therefore not sealed. For the smoking sum, the methods state no exclusion for missing data, and the table prints no unknown row; the gap is not sealed for these reasons.

The clean checks were tested with the same denominator of 243,332 that the printed N gives. Every clean check reproduced at the printed number of decimals, and none needed a different denominator. No missing-data footnote appears in the article, so the footnote fields were filled with the footnote text that does exist, and the finding notes state that no missing-data rule is printed.

## Limitations & Scope of Verdict

This verdict covers the text, Table 1 and Table 2 of the PMC JATS XML for PMC8386370, with Tables 3 and 4 read for their stated cut points and P values. Figures 1 and 2 and the twelve multimedia appendices were not retrieved, so any value that appears only there was not tested, including the incidence rates and the full cut point tables by sex and race. The patient-level EHR data and the analysis code were not downloaded, so the cut points and confidence intervals cannot be recomputed from source data.

The verdict is FINDING_CONFIRMED on three sealed findings: one Table 1 percentage that does not follow from its count, one text percentage that differs from the table, and one end year that differs between the abstract and the Methods. The race overage of 360 and the smoking gap of 2,174 are stated but not sealed. No sealed finding changes the cut point results, which depend on patient-level BMI. The Youden index discrepancy for osteoarthritis is stated but not sealed, because no kernel mode tests it.

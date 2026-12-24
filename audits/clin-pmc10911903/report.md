# Audit Report: A Pilot Study of Pembrolizumab in Combination With Y90 Radioembolization in Subjects With Poor Prognosis Hepatocellular Carcinoma.

- Work ID: `clin-pmc10911903`
- Track: `clinical-trials`
- DOI: `10.1093/oncolo/oyad331`
- PMCID: `PMC10911903`
- Journal: The oncologist

## Target Work & Canonical Source Anchors

The target is the HCRN GI15-225 pilot, an open-label, single-arm, multicenter study of pembrolizumab 200 mg every 3 weeks given with glass yttrium-90 radioembolization in localized, poor-prognosis hepatocellular carcinoma (ClinicalTrials.gov NCT03099564). The article reports 29 enrolled patients, of whom 2 were excluded per protocol. The Trial Information table prints 27 patients evaluable for toxicity and 26 evaluated for efficacy. The Results text describes 27 evaluable patients and an intention-to-treat (ITT) population of 29. The canonical sources pinned in `source_snapshot.json` are:

- `pmc_pmc10911903` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10911903&retmode=xml` (SHA-256: `1945768d1b93b55907ccfadfb680be5ca713dde0dfce39ab4e1556b093e05cab`)
- `ctgov_nct03099564` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03099564` (SHA-256: `0f157b99a49ebc77dabc263abecd6bc6ee67fb39f5f2882a3fcf78055c963fea`)

The ClinicalTrials.gov record is pinned but was not used as an input to any check in this bundle. Every check below uses the JATS XML.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 2 (baseline characteristics), Table 3 (RECIST 1.1 response, current and best), Table 4 (mRECIST, footnote denominators 24 and 25), Table 6 (ITT RECIST, denominator 27) and Table 7 (ITT mRECIST, footnote denominators 25 and 26). Denominators are taken from printed text or table footnotes. The 27 evaluable patients for Table 2 is printed in the Trial Information table as "Number of patients evaluable for toxicity 27" and in the Results text as "Of the 27 evaluable patients, 15 (55.6%; 95% CI, 35.3-74.5%) were free of progression at 6 months". The 26 for Table 3 is printed as "Number of patients evaluated for efficacy 26".

Key verbatim passages used as locators:

- Table 2: "Sex Female 3 11 Male 24 89"; "Race Caucasian 23 85 African American 1 4 American Indian or Alaska Native 1 4 Unknown 2 7"; "Ethnic Hispanic or Latino 2 7 Non-Hispanic 22 81 Unknown 3 11"; "ECOG PS 0 13 48 1 14 52"; "Child-Pugh A 26 96 B7 1 4".
- Table 3: "5 19.2 (6.6%, 39.4%) 8 30.8 (14.3%, 51.8%) SD 5 19.2 (6.6%, 39.4%) 14 53.8 (33.4%, 73.4%) PD 16 61.5 (40.6%, 79.8%) 4 15.4 (4.4%, 34.9%)".
- Table 6: "Response is based on 27 patients because patients 1024 and 1026 were missing response data."
- Table 4 footnote: "mRECIST based on 24 patients"; "Best mRECIST based on 25 patients".
- Table 7 footnote: "Response based on 25 patients. Patients 1006, 1026, 1027, and 1031 have missing mRECIST. ITT Best mRECIST Based on 26 patients."
- Abstract: "One patient was not evaluable for response due to death; among the remaining 26 patients, ORR was 30.8% (95% CI, 14.3-51.8) and DCR was 84.6% (95% CI, 65.1-95.6)."

Text claims were recomputed from the printed counts in the tables. The 30.8% ORR is 8 of 26 (8/26 = 30.8). The DCR of 84.6% is 22 of 26 (CR + PR + SD = 0 + 8 + 14 = 22; 22/26 = 84.6). The 55.6% six-month progression-free figure is 15 of 27 (15/27 = 55.6). These three text values are derived, not printed as counts in the same place, and they agree with the table counts.

## Deterministic Forensic Verification

Nine `contingency` checks were run and all nine were sealed as `REPRODUCED_CLEAN` (chk-1 to chk-9). Each check compares the printed table counts with their margin totals and reproduces every printed percentage from its count and denominator at the printed number of decimals. The checks cover 41 printed percentages in total:

| Check | Table and population | Denominators | Printed percentages reproduced |
| --- | --- | --- | --- |
| chk-1 | Table 2, sex | 27 | 2 of 2 |
| chk-2 | Table 2, race | 27 | 4 of 4 |
| chk-3 | Table 2, ethnicity | 27 | 3 of 3 |
| chk-4 | Table 2, ECOG PS | 27 | 2 of 2 |
| chk-5 | Table 2, Child-Pugh | 27 | 2 of 2 |
| chk-6 | Table 3, RECIST current and best | 26, 26 | 6 of 6 |
| chk-7 | Table 6, ITT RECIST current and best | 27, 27 | 6 of 6 |
| chk-8 | Table 4, mRECIST current and best | 24, 25 | 8 of 8 |
| chk-9 | Table 7, ITT mRECIST current and best | 25, 26 | 8 of 8 |

Rows run: 9 checks covering 5 tables. Rows sealed: 9. The count margins also reconcile. The Table 2 variables sum to 27 each. The Table 3 columns sum to 26 each. The Table 6 columns sum to 27 each. The Table 4 columns sum to 24 and 25. The Table 7 columns sum to 25 and 26.

Sibling-variable rule. Every sibling variable of Table 2 (sex, race, ethnicity, ECOG PS, Child-Pugh) was run, and none failed. Both columns of Tables 3, 4, 6 and 7 were run, and none failed. No sibling split failed, so there are no failures to list.

Table 5 (treatment-emergent adverse events) has 71 event rows. For each row, the five grade columns sum to the printed total (all 71 rows reconcile). Table 5 has no printed percentages, so these count-only sums were not used as substantive checks and no check was sealed on them.

Near-threshold rows. Each printed value was compared with its exact value. The following rows sit close to a rounding boundary, with the distance from the exact value to the boundary computed by the same arithmetic. Table 6 best SD: 14/27 = 51.852, printed 51.9, which is 0.0019 above the 51.85 boundary. Table 2 non-Hispanic: 22/27 = 81.481, printed 81, which is 0.0185 below the 81.5 boundary. Table 3 best SD: 14/26 = 53.846, printed 53.8, which is 0.0038 below the 53.85 boundary. Table 6 current PD: 17/27 = 62.963, printed 63 at zero decimals, which is 0.463 below the 63.5 boundary. These rows reproduce; none is a discrepancy.

The contingency kernel also reports an uncorrected chi-square for the two-column Table 4 and Table 7 blocks. Those columns describe the same patients at two time points, so the chi-square is not interpreted here and no p-value from the paper is compared against it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is simple. A printed percentage equals a printed count divided by a denominator, rounded to the printed precision. The diagram shows that path. The sensitivity question is whether a different denominator would also reproduce the printed values. For the 13 printed Table 2 percentages, I tested every integer denominator from 20 to 35. Only 27 reproduces all 13. For the 6 printed ITT RECIST percentages in Table 6, only 27 reproduces all 6 in the same range. A different denominator would not have printed these percentages, so the printed denominators are the ones that match the data.

Rounding bounds. For a value printed to one decimal, the exact value must lie within 0.05 of the printed value. For a value printed to zero decimals, it must lie within 0.5. The nearest rows are those listed in the verification section. All printed values fall inside their bounds.

Printed, derived and figure values. Every count and printed percentage used here is printed in a table or footnote. Every percentage recomputed from a count and denominator is derived. The text values 30.8%, 84.6% and 55.6% are derived from table counts as stated above. The adverse-event percentages in the Safety text are derived from Table 5 grade counts. No value was read off a figure image. Figures 2 to 9 (Kaplan-Meier curves and waterfall plots) were not used.

Adverse-event text values. The text states 96.3% of patients had any adverse event, which is 26/27 = 96.3. It states 48.1% had grade 3 or higher, which is 13/27 = 48.1 from the grade 3, 4 and 5 counts (9 + 3 + 1 = 13). It states lymphocyte count decrease at 19%, which is grade 3 and 4 counts 4 + 1 = 5, and 5/27 = 18.5, rounding to 19. It states bilirubin elevation at 11%, which is the grade 3 and 4 counts 2 + 1 = 3, and 3/27 = 11.1. The text's 7% liver-function figure comes from grade 3 counts for aspartate aminotransferase and alanine aminotransferase (1 + 1 = 2, and 2/27 = 7.4). That figure assumes the two counts are different patients, which the table does not show, so it is reported here but was not tested.

## Falsification Checks & Alternative Explanations

The methods statement that RECIST 1.1 was the primary response criterion and mRECIST was secondary is quoted under each check. It accounts for why Table 3 and Table 4 are separate tables with separate denominators.

Alternative denominators. The benign alternative for Table 2 would be the 29 enrolled patients or the 26 efficacy-evaluated patients. Neither reproduces the printed Table 2 percentages, as shown in the sensitivity analysis. The 27 denominator is consistent with the printed toxicity population.

ITT and treated populations. Table 6 (ITT, 27 response denominators) has one more progressive-disease count than Table 3 (treated, 26 evaluable) in both columns: current PD 17 against 16, and best PD 5 against 4. The article states that one patient was not evaluable for response due to death, and it states that patients 1024 and 1026 were missing response data. The article does not state how the ITT table classifies the patient who died without an assessment. The one-patient difference is therefore a reporting observation. It is consistent with that patient being recorded as progressive disease in the ITT table, but the paper does not say so, and no kernel check can test the classification. It was not sealed as a finding.

Registry timing lead. The precheck reported a ClinicalTrials.gov last update about 628 days after the recorded primary completion date (2021-05-19). The registration itself was submitted on the start date (2017-03-28). This is a registry-timing lead from precheck. It is not a printed-count discrepancy, and no kernel check was run on it in this bundle.

Supplement. The article points to one Supplementary Appendix, which it says holds the full inclusion and exclusion criteria. It was not retrieved for this bundle, so no check depends on it.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the nine contingency checks listed above. It covers only the printed counts and percentages in Tables 2, 3, 4, 6 and 7, and the reconciliation of their margins. It does not assess trial design, the choice of endpoints, the statistical plan, or whether the treatment is effective or safe.

Not tested: all confidence intervals in the paper, including those for ORR, DCR, progression-free survival, overall survival, and the median survival times. The kernel has no mode for single-rate exact intervals or for Kaplan-Meier median intervals. Table 1 (the one-sided one-sample log-rank power values) was not tested. Its accrual assumptions are not stated, so the power cannot be recomputed deterministically. Figures 2 to 9 were not used. The Supplementary Appendix was not examined. The article states that the underlying data are held by Merck under licence and are not available for this audit.

Table 5 count-only row sums reconcile but do not carry printed percentages, so they were not used as substantive checks. The text percentages of 7% for liver-function tests and the ITT classification question are stated above as untested. The verdict does not depend on either of them.

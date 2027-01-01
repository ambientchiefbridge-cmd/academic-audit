# Audit Report: Stroke risk factors and outcomes in Trinidad and Tobago: the START study.

- Work ID: `clin-pmc13483544`
- Track: `clinical-trials`
- DOI: `10.1186/s12883-026-05063-5`
- PMCID: `PMC13483544`
- Journal: BMC neurology

## Target Work & Canonical Source Anchors

This audit covers a 2026 cross-sectional study with follow-up in BMC Neurology. It describes 546 patients admitted with acute neurologic deficits at the Eric Williams Medical Sciences Complex in Trinidad between January 2023 and January 2024. Of these, 410 were diagnosed with stroke and 136 with transient ischemic attack (TIA). The trial registration number printed in the paper is NCT05256550, with a stated registration date of 02/15/2022.

The canonical source is the PMC JATS XML record for PMC13483544, retrieved from the NCBI efetch endpoint. Its SHA-256 digest is recorded in the source snapshot as f72fe4f5b974a226c9510219b98d477bbd93bbabb1e5762f097209b25781325d. The paper prints three tables: Table 1 (demographics, comorbidities, medications, clinical presentation and CT findings, with counts and percentages on a base of 546 unless stated), Table 2 (odds ratios for in-hospital and 3-month mortality), and Table 3 (three-month modified Rankin Scale counts). The supplementary material named in the Supplementary Information section, the STROBE checklist and the two figures (a CONSORT flowchart and a map) were not retrieved. The registry record was cached but was not compared with the paper in this audit.

## Audited Claims & Verbatim Quotes

The audit tested the printed counts and percentages in Tables 1 to 3, the odds ratios and intervals in Table 2 and in the Results text, and the stroke-subtype sentence in the Results.

1. Stroke subtypes. The Results state: "Of the stroke cases, 328 (80%) were ischemic, 78 (19%) were hemorrhagic, and 5 (1%) were with ischemic lesions complicated by hemorrhagic transformation." The preceding sentence states that "410 were diagnosed with a stroke" out of "a total of 546 patients."

2. Hemiparesis. Table 1, clinical presentation, prints "Hemiparesis 280 (48.7%)" on the base of 546 patients.

3. Heart failure. Table 2 prints "Heart Failure (HF) 8 (2%)" on the same base.

4. Speech impairment, 3-month mortality. Table 2 prints "Speech Impairment Only 72 (13%) 0.20 (0.06–0.64) 0.007 0.23 (0.01–0.53) 0.001". The restored en dashes in the ranges are the printed characters.

5. Method. The Statistical analysis section states: "Binary logistic regression was used to explore associations of dichotomous outcomes that were adjusted for confounders." The section names SPSS version 29.0 and names no exact, profile-likelihood or bootstrap interval.

Quotations are verbatim from the cached JATS XML. Table cells are quoted in flattened form, and the en dashes in the ranges of the speech-impairment row were restored to match the source.

## Deterministic Forensic Verification

Rows run, counted from the checks above and the scripted comparisons:

- Percentage rows: 71 were run. 52 reproduced on the base the paper states for them (5 gender and ethnicity rows on 546; 10 comorbidity rows on 546; 5 presentation rows on 546; 12 CT-finding rows on 546; 10 Table 2 rows on 546; 7 Table 3 rows on 546; 3 stroke-subtype rows on 410). Two failed and are sealed: hemiparesis and heart failure. One reproduces only on a base of 410 and is not sealed (hemorrhagic stroke). Sixteen medication rows reproduce only on a base of 363, which is not printed or stated anywhere in the paper, and are reported as untested.
- Odds ratios: 32 were run, 26 from Table 2 and 6 from the Results text. The log-scale midpoint, CI-containment and p-versus-CI decision tests of the kernel flagged one (the speech-impairment 3-month row, sealed). The other 31 passed.
- Count sums: the three stroke-subtype counts sum to 411, against the printed stroke total of 410. This is the sealed flow mismatch. The Table 1 gender (306 + 240) and ethnicity (323 + 169 + 54) rows sum to 546 and their percentages sum to 100. The Table 3 modified Rankin Scale counts sum to 546 (derived), with percentages that reproduce on 546.
- Table 1 CT findings: the 12 counts sum to 560 against 546, but the printed percentages sum to 102.4 and the paper does not state that the categories are exclusive. They are treated as multi-select and are not a finding.

Sealed checks: 5 are in the proof. Four are findings (claim_consistency flow, two contingency checks and one log-ratio check). One is a passing contingency check (the stroke-subtype percentages on 410). The verify output lists the same five checks.

Derived values used above, each computed from printed numbers: 280 / 546 = 51.28%; 266 / 546 = 48.72%; 8 / 546 = 1.47%; 8 / 410 = 1.95%; 328 / 410 = 80.0%; 78 / 410 = 19.0%; 5 / 410 = 1.22%; 328 + 78 + 5 = 411; the log-scale midpoint of 0.01 and 0.53 is 0.073; and the Table 2 speech-impairment p implied by a symmetric Wald interval centred on 0.23 is 0.147.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Stroke subtypes. If the 410 stroke total is correct, one of the three printed subtype counts is one too high, or the ischemic-with-transformation group is counted inside another class. Changing 328 to 327, 78 to 77 or 5 to 4 closes the sum. The printed percentages 80, 19 and 1 reproduce on 410 (derived), so the counts are the likelier source of the discrepancy. Table 2 prints hemorrhagic stroke as 83 (20%). If 83 equals 78 + 5, the two-class sum 328 + 83 is also 411, so no reading of the printed counts yields 410.

Hemiparesis. The printed percentage 48.7% is reproduced by a count of 266 out of 546 (derived). A count of 280 would require a base of 575, which exceeds the cohort. Under the count as printed, the percentage should read 51.3%. No sensitivity range applies because the printed count and the printed base are both integers.

Heart failure. The printed 2% matches the Table 1 value of 1.5% rounded a second time. On the 546 base, the exact value 1.47% rounds to 1%. The value 2% is also reproduced by 8 of 410 (1.95%, derived), the stroke count, but the paper does not restrict the heart-failure count to stroke cases. One row of the same table, hemorrhagic stroke (83, 20%), does use the 410 base, so the column mixes bases without saying so. The other comorbidity rows (diabetes 43%, atrial fibrillation 5%) reproduce only on 546, and Table 1 prints the same 8 patients as 1.5% of 546. The printed 2% is therefore not reproduced on the base the comorbidity rows use. The miss is 0.03 points beyond the rounding boundary.

Speech impairment, 3-month mortality. The printed odds ratio 0.23 lies outside the log-scale midpoint of its printed interval (0.073, derived). A symmetric Wald interval centred on 0.23 would run from about 0.032 to 1.67 (derived), and under that interval the printed p of 0.001 is not reproduced. The printed p is reproduced by a z built from the printed interval width on the odds-ratio scale (p about 0.0009, derived), which the paper does not name. A lower limit of 0.10 in place of 0.01 would give a midpoint of 0.230 and p of about 0.0006 (derived), so a dropped digit in the lower limit would account for the row; the audit does not assert that this is the correct value. The row as printed cannot be reconciled with its own printed interval under the method the paper states.

Effect on the headline. None of the four sealed defects touches the associations named in the abstract (age, CKD, diabetes, atrial fibrillation, heart failure with reduced ejection fraction, SAH, IPH, MCA and ACA infarcts). The speech-impairment row is not named in the abstract.

## Falsification Checks & Alternative Explanations

For the stroke-subtype flow check, the matched context is the Results sentence and the preceding 410 total. The alternative explanations were tested. If the five ischemic-with-transformation cases were counted inside the 328 ischemic cases, the sum would be 406 and would still fail. If they were counted as hemorrhagic (Table 2's 83), the two-class sum would be 411 and would still fail. The printed percentages reproduce on 410, so the denominator is the stroke count. The check is sealed as a tier 3 count defect.

For the hemiparesis contingency check, the table footnotes were checked and none covers the presentation block. Every other presentation row reproduces on 546, and so do the demographic, comorbidity and CT-finding rows, so 546 is the block's denominator. A larger denominator is impossible for the cohort. The check is sealed as a tier 3 rounding-scale defect with the count 266 implied by the printed percentage.

For the heart-failure contingency check, the alternative denominator is 410. The paper does not state that the heart-failure count is restricted to stroke cases, and no footnote gives a smaller base. The other Table 2 rows except hemorrhagic stroke reproduce on 546, and Table 1 gives the same count on that base. The check is sealed. It is not cleared by the 410 alternative, because clearing would need a footnoted subgroup denominator, and the paper prints none.

For the speech-impairment log-ratio check, the kernel was re-run with the asymmetric-method flag set. That alternative clears the flag, but the paper names no exact, profile or bootstrap limit, so the alternative is not stated and is not a benign reading. The check is sealed as tier 2.

Items not sealed, with reasons:

1. Hemorrhagic stroke, Table 2: 83 (20%) against 78 (19%) in the Results text under the same label. The 20% reproduces on the 410 stroke base, which the same Results paragraph uses, so no percentage finding is sealed. The count difference is unexplained, and it is not sealed because the paper does not say whether the five hemorrhagic-transformation cases are in the Table 2 class.
2. CKD odds ratio 11.10 (3.39 to 36.36) with p = 0.020, cited to Table 2. Table 2 prints no CKD row, so the estimate cannot be matched to a table. Its log-scale midpoint is 11.10 (derived), which passes. The p implied by its printed interval is about 0.00007 (derived). The kernel does not test p magnitude for an odds ratio, and no kernel mode applies to a cited table that does not print the estimate. Reported as a hand-computed discrepancy.
3. Medications, Table 1: all 16 percentages reproduce on a denominator of 363 (derived), and no such denominator is printed or stated. Untested.
4. Heart-failure label: Table 2 says "Heart Failure (HF)" and Table 1 says "Heart Failure with Reduced Ejection Fraction (HFrEF)" with the same count of 8. The labels differ; the counts agree.
5. Age and modified Rankin Scale, Spearman rho 0.174 with p = 0.013. With N = 546 the printed rho gives p below 0.001 (derived, t about 4.12). The printed p corresponds to about 199 participants (derived). The analysis N is not stated. The deaths-excluded result (rho 0.165, p = 0.001) reproduces with N = 404 (derived, 546 minus 142 deaths).
6. Sex and stroke versus TIA, p = 0.036. The text gives 59% of stroke cases and 48% of TIA cases male, which implies 241 of 410 and 65 of 136 (derived). These counts are not printed, and a Fisher exact test on the derived counts gives p = 0.028 (derived). The printed test is not named, so the value is not reproduced.
7. Sample size of 276: the effect size and test assumed in the power calculation are not given. Not recomputable.
8. Inpatient mortality of 16%: no count is printed. 16% of 546 is about 87 (derived). Not testable.
9. Clinical severity statements: the Discussion's background-specific percentages and the stated "median mRS 3 versus 5" have no printed table. Not testable.
10. Atrial fibrillation and 3-month mortality. The Discussion says the association was statistically significant for both inpatient and 3-month mortality. Table 2 prints 2.10 (0.98 to 4.52) with p = 0.057 for 3 months, and the abstract and Results claim the association for in-hospital mortality only. The Discussion sentence prints no number, so no kernel check can test it.
11. Registry: the registration number and date are printed. The cached registry record was not compared with the published outcomes in this audit.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on four sealed printed-value defects: one count sum, two percentages on the printed base, and one odds-ratio interval. Each is a mismatch between printed values, not an established error in data collection, and the audit did not have the source data to decide which printed value is correct.

The audit used the printed text, tables and the cached XML only. The supplement, the checklist, the figures and the registry comparison were not part of the checks. Percentages on a base of 363 (the medications block) were not tested because the base is not printed. The CKD odds ratio, the hemorrhagic-stroke count difference, and the age-versus-modified-Rankin p-value are reported as unsealed because the paper does not state the relevant base, table or analysis size.

Each sealed finding is marked does_not_affect_headline. No statement in this report concerns intent. The scope of the verdict is the printed values of this paper as cached on the audit date.

# Audit Report: Accuracy of Inferior Vena Cava Ultrasound for Predicting Dehydration in Children with Acute Diarrhea in Resource-Limited Settings.

- Work ID: `appl-pmc4713074`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0146859`
- PMCID: `PMC4713074`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4713074` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4713074&retmode=xml` (SHA-256: `d8a3650716af3ca48671a09efd77c5db7755efe6f5df042e3e7d12bd1f05bc90`)
- `ctgov_nct02007733` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02007733` (SHA-256: `815bf6794a62dc08ccc6f4a2077a58d2afccf7fc360f068a653d48f8fb2068bd`)

The target is a 2016 report of a prospective study of children under five with acute diarrhea who presented to a rehydration unit at icddr,b in Dhaka, Bangladesh. Of 850 children enrolled, 771 had complete outcome data and form the analysis set. Study nurses measured the aorta and inferior vena cava (IVC) diameters, and the primary predictor is the aorta-to-IVC ratio. The outcome is percent weight change with rehydration, categorized as no, some, or severe dehydration. The paper reports the study as registered under NCT02007733.

Only the JATS full text was used for recomputation. Five values were recomputed: one Table 1 p-value, three Table 2 count-and-percentage rows, and one count sentence in the results text. No value in this report was read off a figure image, and the ROC, repeat-measure, and enrollment figures were not used. The ClinicalTrials.gov record was not used for any recomputed value; a registry date comparison from the precheck output is recorded below only as a lead.

## Audited Claims & Verbatim Quotes

The five recomputed claims are quoted from the JATS source through `desk.py quote`:

1. Table 1 gender row, three-group comparison (included, excluded for lost weight, excluded for no final weight), printed p = 0.84. The table caption and header read "Included in final analysis (n = 771) Excluded, lost weight (n = 16) Excluded, no final weight (n = 63) p-value".
2. Table 2 nurse-rated image quality, printed as Good 617 (80), Poor 133 (17), Uninterpretable 21 (3). The text states "Among all 771 arrival ultrasounds, 617 (80%) were deemed by research nurses to have good image quality, while 133 (17%) were".
3. Table 2 nurse-rated confidence, printed as High 403 (54), Moderate 232 (31), Low 115 (15). The text states "Of the 750 ultrasound exams considered interpretable".
4. Table 2 quality-assurance review of 100 exams, printed as IVC correctly identified 76 (76), IVC not correctly identified 11 (11), and unclear 13 (13).
5. Results text: "Eighty five (11%) children were classified with severe dehydration, 347 (45%) with some dehydration, and 339 (44%) with no dehydration."

## Deterministic Forensic Verification

Each check was run through the contingency kernel (`verify_contingency`) on the printed counts. Every check returned REPRODUCED_CLEAN with no anomalies.

- chk-1 (Table 1 gender, three groups, 850 children): the uncorrected chi-square p computed from the 3 x 2 table is 0.8396, which rounds to the printed 0.84. This value is derived from printed counts.
- chk-2 (image quality, denominator 771): the row sums to 771. Computed percentages are 80.02, 17.25, and 2.72, which round to the printed 80, 17, and 3.
- chk-3 (confidence, denominator 750): the row sums to 750, which equals 771 minus the 21 uninterpretable exams. Computed percentages are 53.73, 30.93, and 15.33, which round to the printed 54, 31, and 15.
- chk-4 (quality-assurance review, denominator 100): the row sums to 100. The printed 76, 11, and 13 reproduce exactly from the counts.
- chk-5 (severity counts, denominator 771): the three counts sum to 771. Computed percentages are 11.02, 45.01, and 43.97, which round to the printed 11, 45, and 44.

Printed values are the counts, the denominators stated in the text, and the printed p-value. Derived values are the row and column sums, the percentages, and the chi-square p-value. Each computed percentage lies inside the printed rounding interval, with the closest case at 30.93 against the interval 30.5 to 31.5 for printed 31.

Discrepancies seen but not counted, per the brief:

- Table 1 home-district p-value. The printed p is 0.99. The three-group chi-square on the printed counts (urban 478, 14, 45; rural 293, 2, 18) gives p = 0.0413. Other variants tested were included versus lost-weight (0.037 uncorrected, 0.068 Yates, 0.0385 Fisher), included versus no-final-weight (0.137), included versus all excluded (0.026 uncorrected, 0.027 Fisher), and lost versus no-final-weight (0.187). None gives 0.99. The recomputed value is below 0.05 for the three-group test (0.0413), for included-versus-lost (0.037 uncorrected, 0.0385 Fisher), and for included-versus-all-excluded (0.026 uncorrected, 0.027 Fisher), so the printed non-significance would differ under those comparisons. This is not counted because the printed value sits in a single cell that the other cells of its row contradict under every variant tested; whether it is a single-cell typo cannot be settled from the paper.
- Table 1 nutritional-status p-value. The printed p is 0.30 and the recomputed value is 0.2948 (0.29 at two decimals). The decision does not change, so it is not counted.
- Table 1 nutritional-status row. The included counts (614, 121, 35) sum to 770 against a header n of 771. Printed SAM 4% compares with 35/771 = 4.54%, a miss of 0.04 point, which is under the 0.2-point threshold.
- Table 1 diarrhea-type row. The included counts (448, 317, 4) sum to 769 against a header n of 771. The printed 58, 41, and 1 reproduce with denominator 771 (58.11, 41.12, 0.52) and with 769 (58.26, 41.22, 0.52). The chi-square p of 0.6911 reproduces the printed 0.69 from the printed counts.
- Diagnostic-accuracy algebra. The 2x2 counts are not printed. Using the printed sensitivity 67% and specificity 49% with the prevalence 85/771 = 11.02%, the computed PPV is 14.0% (bounds 13.8 to 14.2) and NPV is 92.3% (bounds 92.1 to 92.5), matching the printed 14% and 92%. This assumes the 2x2 analysis used the same cohort. Derived; not counted.
- Likelihood ratios. Computed LR+ is 1.31 (bounds 1.29 to 1.34) against printed 1.3. Computed LR- is 0.674 (bounds 0.657 to 0.691), which contains the printed 0.68.
- AUC confidence intervals. A Hanley-McNeil standard error with AUC 0.60, n1 = 85 and n0 = 686 gives 0.533 to 0.667, against printed 0.53 to 0.67. With n1 = 432 and n0 = 339 it gives 0.560 to 0.640, against printed 0.56 to 0.64. These use assumed denominators and are not counted.
- Odds-ratio and regression intervals. The geometric midpoints of the printed intervals reproduce the printed point estimates (1.79, 1.59, 1.51, 1.45 against printed 1.8, 1.6, 1.5, 1.4). The midpoints of the linear-regression intervals equal the printed betas (1.1 and 0.8). These are interval-symmetry checks only, and no standard error or t value is printed, so they are not counted.
- Repeat-measure subgroup means (IVC 33% and 17%, overall 18%). The subgroup sizes are not printed, so weighted-mean conservation cannot be run.
- Registry lead. The precheck output lists a first-submission date of 2013-11-25 and a study start of 2014-02 for NCT02007733. This came from tool output and was not verified against the record.

No whole-row duplication was found in Tables 1 or 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the recomputed values. The counterfactual analysis asks which denominator or test would reproduce each printed value. For Table 2 confidence, the printed percentages do not reproduce with denominator 771 (52.27, 30.09, 14.92, against printed 54, 31, 15). They reproduce only with denominator 750. For the severity sentence, denominator 750 would give 11.33, 46.27, and 45.20, and the printed 45 does not match 46.27. The printed percentages therefore fit denominator 771 for that sentence and 750 for the confidence row.

For the quality-assurance review, the printed 76% for IVC identification fits only a denominator of 100 (76/100). A reclassification sensitivity was computed by hand: if the 13 unclear exams were counted as identified, the IVC-identified share would be 89 of 100 (89%); if they were counted as not identified, it would be 76 of 100 (76%). The paper reports the unclear exams separately, so neither reclassification is part of the printed result.

For the district p-value, the recomputed value of 0.0413 would have to be replaced by a value near 0.99 for the printed figure to hold. No variant tested produced a value near 0.99, as listed under the discrepancies above.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the reproduced counts is a denominator other than the printed one. Denominator 771 was tested against the confidence row, and denominator 750 was tested against the severity sentence. In each case the printed percentage fails under the alternative. The QA row fails under any denominator other than 100.

For the gender p-value, the test variant is a choice between the uncorrected and corrected chi-square. The Yates correction applies only to 2 x 2 tables, so the uncorrected value is the only chi-square variant for this 3 x 2 table, and it reproduces the printed 0.84. The printed test is described in the methods as a chi-square with equality-of-medians testing for continuous variables, which is consistent with the recomputed test.

For the district p-value, the alternative explanations are the denominator choice, the correction, the pairwise comparison, and the exact versus asymptotic test. All of these were run and none produced 0.99. The paper does not describe which comparison produced the printed p-value. Because the paper does not state the comparison, the discrepancy is reported without a verdict.

The diagnostic-algebra values depend on whether the 2x2 analysis used the full cohort of 771. The paper does not print the 2x2 counts, so the diagnostic values are reported as consistency checks and not as verified checks.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five printed values: four Table 1 and Table 2 count-and-percentage tables and one severity count, plus the gender p-value. It does not cover the regression, ROC, odds-ratio, or repeat-measure results beyond the derived consistency notes above, because those rely on standard errors, subgroup sizes, or 2x2 counts that the paper does not print.

Not audited: the figures (ROC curves, repeat-measure plots, enrollment flow), the supplementary S1 File describing the ultrasound protocol, the raw data, and the full ClinicalTrials.gov record. No paywalled supplement was required for the checks reported here.

The unresolved home-district p-value is not part of the verdict. It is recorded above as a discrepancy that was not counted, and the orchestrator should decide whether it is a single-cell typo or a finding. The verdict does not state that the paper's inferences are correct or incorrect, and it does not assess the clinical conclusions.

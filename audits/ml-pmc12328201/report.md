# Audit Report: Detecting structural heart disease from electrocardiograms using AI.

- Work ID: `ml-pmc12328201`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-025-09227-0`
- PMCID: `PMC12328201`
- Journal: Nature (2025)

## Target Work & Canonical Source Anchors

The target is a 2025 Nature article describing EchoNext, a deep learning model that estimates the presence of structural heart disease (SHD) from a 12-lead electrocardiogram (ECG) together with seven standard ECG values. The development data are a multicentre cohort from eight New York-Presbyterian affiliated hospitals. The article reports 1,245,273 ECG-echocardiogram pairs from 230,318 unique patients, split at patient level into 149,819 training patients, 35,780 validation patients and 44,719 test patients. The article also reports external test cohorts, a temporally distinct cohort, a survey of 13 cardiologists reading 150 ECGs with and without AI assistance, and a prospective pilot trial called DISCOVERY.

The canonical source is the JATS XML of the article retrieved from NCBI E-utilities for PMC12328201. The article contains three tables and four figures. The supplementary information and the supplementary tables were not retrieved, so the text and the three printed tables were the only sources used. Every number in this report is either printed in the article or derived from printed numbers by the author of this audit, and derived values are labelled as derived.

## Audited Claims & Verbatim Quotes

The audit tested the following printed quantities against one another. The Results text states that the dataset comprises "1,245,273 ECG-echocardiogram pairs from 230,318 unique patients". The Methods repeat the number: "Those 230,318 unique patients who had a diagnostic quality, non-ventricularly paced ECG". The Fig. 1 caption states "1.2 million ECG-echocardiogram pairs in 230,018 unique patients". Table 1 prints 149,819, 35,780 and 44,719 patients in the train, validation and test sets, and 796,816, 35,780 and 44,719 ECGs. Table 2 prints test-set counts for age groups, sex, race and ethnicity, clinical context and hospital. Table 1 prints a male count of 21,439 with 47.9% in the test column.

## Deterministic Forensic Verification

Seven checks were sealed. One is FINDING_CONFIRMED and six are REPRODUCED_CLEAN.

The finding is the cohort size. The Results and Methods text give 230,318 unique patients, and the Fig. 1 caption gives 230,018 for the same cohort. The difference is 300 patients, or 0.13% (derived). The first clean check bears on which number is right: the three patient sets in Table 1 sum to 230,318 (149,819 + 35,780 + 44,719), the number in the text. The finding has tier 3 severity and does not affect the headline.

The other five clean checks cover the test set. The sex, age-group, race and clinical-context counts each sum to 44,719, and 21,439 of 44,719 is 47.9%, as printed.

Across Table 1, 83 distinct printed percentage cells from 28 rows were recomputed against the ECG-level column totals for train (796,816), validation (35,780) and test (44,719). Each reproduced within 0.05 points. One train cell, the procedural count printed as "141,39", was excluded because the printed token is not a valid integer.

Items the audit did not seal, with the reason:

- Total ECG pairs. The text gives 1,245,273 pairs, and the three sets in Table 1 hold 877,315 (derived). The paper explains this: "only the most recent ECG-echocardiogram pair per patient was retained for validation and testing". This is not a discrepancy.
- Table 2, hospital rows. The eight counts sum to 44,571 (derived), 148 below the test-set size of 44,719. The Methods list adult patients at Morgan Stanley Children's Hospital among the eight sites, and Table 2 has no row for them. The table does not say that its hospital rows cover every test patient, so the shortfall is not sealed.
- Table 1, the token "141,39" in the training procedural row. The printed 1.8% and the clinical-context column total both fit 14,139 (derived), so this looks like a misplaced comma and is not a testable count.
- Table 3, positive predictive value at 10% sensitivity: 27.3% at 0.5% prevalence and 25.9% at 1% prevalence. Predictive value should rise with prevalence when sensitivity and specificity are fixed. No kernel mode tests this.
- Table 2 odds ratios. The Methods state that 95% intervals were generated from 1,000 bootstrap estimates, so the symmetric log-midpoint test does not apply. The largest distance of a point from its interval midpoint is 1.7% (derived).
- Survey results. Accuracy of 77.3%, sensitivity of 72.6% and specificity of 80.7% fit 116 of 150, 45 of 62 and 71 of 88 (derived). The counts are not printed, so no check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the two printed cohort sizes beside the sum of the three patient sets. If the caption were right, the three sets would hold 300 more patients than the cohort they were drawn from. If the text is right, all three set sizes agree with it and only the caption needs to change. The second reading needs one digit to change in one place.

The size of the difference is small. It changes no percentage in Table 1, because those use the set totals and not the cohort total. The model performance values are estimates from the test set of 44,719 patients, and that number is the same in every place it appears.

## Falsification Checks & Alternative Explanations

Three alternatives were tested for the cohort size. First, the caption could describe the cohort after a further exclusion. The caption lists the exclusions and then says the resulting patients were split into train, validation and test sets, and the set sizes sum to 230,318, so no further exclusion fits. Second, the two passages could describe different cohorts. Both describe the multicentre cohort, with the same pair total of about 1.2 million. Third, rounding cannot explain the difference, because both numbers are printed to the last digit.

For the clean checks, the printed parts sum exactly to the printed totals, so no alternative reading was needed.

## Limitations & Scope of Verdict

The verdict covers the printed text, captions and tables of the JATS XML. The supplementary information and the figure images were not retrieved, so the external, temporal, calibration and subgroup results in the supplement were not tested, and the patient count drawn inside Fig. 1 itself was not read. The verdict does not assess model design, training choices, label definitions, the reference standard, external validity or the prospective pilot. It does not recompute any AUROC, AUPRC or F1 value, because the model outputs are not printed.

Checks run and sealed: 7 (1 finding, 6 clean). The finding concerns one number in a figure caption.

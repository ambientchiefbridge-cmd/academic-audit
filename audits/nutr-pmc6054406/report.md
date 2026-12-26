# Audit Report: Predicting hospital admission at emergency department triage using machine learning.

- Work ID: `nutr-pmc6054406`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0201016`
- PMCID: `PMC6054406`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6054406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6054406&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The article is a retrospective study of adult emergency department visits from three hospitals between March 2014 and July 2017. It trains logistic regression, gradient boosting (XGBoost) and deep neural network classifiers to predict admission versus discharge, using triage information, patient history, or both. The cached JATS XML contains three tables: Table 1 (variable counts by feature category), Table 2 (characteristics of admitted and discharged visits) and Table 3 (AUC with 95 percent CI, sensitivity, specificity, PPV and NPV for ten models). The text reports 560,486 visits, an overall admission risk of 29.7 percent, and a random split into training (80 percent), validation (10 percent) and test (10 percent) sets. Supplementary text, supplementary tables and figure images were not retrieved for this audit.

## Audited Claims & Verbatim Quotes

Claims tested:

1. Sample size and admission rate. The Results sentence reads "A total of 560,486 patient visits were included in the study, with an overall admission risk of 29.7%." Table 2 prints group sizes of 166,638 admitted and 393,848 discharged visits.
2. Table 2 category shares. The Gender-Male, Language-English and Arrival mode-Ambulance rows print counts with row percentages for each group. Each percentage was tested against its own group size.
3. Table 3 AUC values and CIs against the Results text. The text reports, for example, a full-variable XGBoost AUC of 0.92 (95 percent CI 0.92 to 0.93); Table 3 prints 0.924 (0.922 to 0.927). The text values were compared with the table values at the printed precision of the text.
4. Table 1 variable counts (972 total, 223 triage-only, 759 history-only) against the category rows and their footnote.

## Deterministic Forensic Verification

The contingency kernel was run on four substantive percentage checks, each with its counts, its printed group sizes and its printed percentages: Gender-Male (admitted 46.3 percent, discharged 44.1 percent), Language-English (92.9 and 91.4 percent), Arrival mode-Ambulance (54.0 and 25.5 percent), and the overall admission rate (29.7 percent of 560,486). All four reproduce at the printed precision and returned REPRODUCED_CLEAN.

Checked by hand, not sealed:

- Table 2 mean CIs contain each printed mean (for example 61.6 with 61.5 to 61.7; 97.5 with 97.5 to 97.5). Confidence-interval containment alone is not a substantive check, so these rows are not sealed.
- The group sizes sum to 560,486 (166,638 plus 393,848), which matches the Results total. This is a count sum with no percentage, so it is not a substantive check.
- Table 3 AUC values and CIs agree with the Results text at two decimals for all ten models; for example, LR triage 0.865 (0.862 to 0.868) is reported as 0.87 (0.86 to 0.87) in the text.
- Table 1 category rows: Triage-only 223 equals 1 + 9 + 13 + 200; History-only 759 equals 1 + 9 + 4 + 281 + 48 + 28 + 379 + 9; the full model 972 equals 223 + 759 minus the 10 shared rows (the response variable and demographics). The total of 972 matches the text.
- Table 3 PPV and NPV were checked against sensitivity and the fixed specificity of 0.85. Solving for the test-set prevalence from each row gives values between 0.284 and 0.303 (the overall prevalence is 0.297). These are consistent with 0.297 within the rounding of the printed two-decimal values. The test-set prevalence is not printed, so this is not sealed.

Count of runs and seals: 4 contingency runs, all 4 sealed as REPRODUCED_CLEAN; no check failed. The CI-containment, count-sum and PPV/NPV-consistency rows above were run and are not counted toward the substantive minimum.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram traces the four passing checks from their printed counts and group sizes to their printed percentages. No counterfactual value is needed because no check failed.

For the admission rate, 166,638 divided by 560,486 is 29.73 percent, which rounds to the printed 29.7. For the male share, 77,093 of 166,638 is 46.26 percent (printed 46.3) and 173,740 of 393,848 is 44.11 percent (printed 44.1). For the English-language share, 154,831 of 166,638 is 92.91 percent (printed 92.9) and 359,985 of 393,848 is 91.40 percent (printed 91.4). For ambulance arrival, 89,955 of 166,638 is 53.98 percent (printed 54.0) and 100,415 of 393,848 is 25.49 percent (printed 25.5). These values were computed from the printed counts and group sizes.

The test-set prevalence needed for the PPV and NPV check is a derived quantity. Solving PPV = s p / (s p + (1 - c)(1 - p)) and NPV = c (1 - p) / (c (1 - p) + (1 - s) p) for p, with the printed sensitivity s and specificity c = 0.85, gives the per-row values reported above. The rounding of the printed sensitivity, PPV and NPV to two decimals spreads each row's value by about 0.01, so the spread from 0.284 to 0.303 is within that range.

## Falsification Checks & Alternative Explanations

Alternative denominators. The percentages were tested against the printed group sizes in the column headers. Table 2 prints no missing-data denominator, and the Results text reports that 13 percent of samples were excluded for disposition other than admission or discharge before the 560,486 visits were counted. Under the printed denominators the four percentage checks reproduce, so no alternative denominator is needed to explain them.

Variable-count mismatch, not sealed. The Table 1 Demographics row prints 9 variables. The Methods list names eight demographic fields (age, gender, primary language, ethnicity, employment status, insurance status, marital status and religion). The list may not be exhaustive, and it does not state how many features each field expands into, so this is not deterministic and is not sealed.

Test statistics not printed. Table 2's footnote states that all comparisons were significant with p < 2.2e-16. No test statistic, degrees of freedom or test name is printed, so no p value can be recomputed. The footnote is recorded as untested.

Model results not recomputed. The AUCs, CIs and sensitivity or specificity values depend on the trained models and the held-out test set (56,000 visits). Neither the model outputs nor the visit-level data are in the cached source, so they were not recomputed. The Table 3 cutoff is described as set to fix specificity at 0.85, and the printed specificity is 0.85 in all ten rows; this is consistent with the description but was not recomputed.

Identical-precision items. Several Table 2 mean CIs have a zero-width interval at one decimal (for example, 18.0 with 18.0 to 18.0 and 98.2 with 98.2 to 98.2). These are consistent with the printed precision and are not treated as findings.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Table 2, the sample total and admission rate in the Results text, and the cross-reference between Table 3 and the text, all taken from the cached JATS XML. The model AUCs, the classifier design and the statistical tests were not reproduced. Supplementary Text S1, the supplementary tables, the ESI-level figure and the figure images were not retrieved, so statements that depend on them were not tested. The verdict is REPRODUCED_CLEAN on the four substantive checks, which meets the two-check minimum. It does not cover claims about the models' performance on other populations, which were not tested.

Counts reported here: 4 substantive contingency runs, 4 sealed, 0 failed. Non-sealed items are listed above with their reasons.

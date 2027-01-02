# Audit Report: Visuospatial cognition in people with Parkinson's disease: a pilot study assessing a block span task using fMRI.

- Work ID: `psyc-pmc13059864`
- Track: `psych-behavior`
- DOI: `10.3389/fnhum.2026.1762612`
- PMCID: `PMC13059864`
- Journal: Frontiers in human neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc13059864` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13059864&retmode=xml` (SHA-256: `2f7321a05532810302ae5846fbf4257bfa661a24404d0bca34a4bb72372c85d0`)
- `ctgov_nct04122690` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04122690` (SHA-256: `feb190566dc71dfb30d1fc89423892d48bf26f2628a393c8ee1fa442da0b4ac6`)

The study is a single-session pilot of an adapted Corsi-type block span task (BST) run during fMRI in 21 adults with mild to moderate Parkinson's disease. The paper reports baseline demographics and clinical measures (Table 1), per-participant BST accuracy and handedness for the subset with usable data (Table 2), and independent component analysis results for the encoding (Corsi visual minus random motor) and retrieval (Corsi motor minus random motor) contrasts (Table 3). Sample size is small and there is no healthy control group. The clinicaltrials.gov record NCT04122690 was retrieved as a source anchor; its registered fields were not used in any check.

## Audited Claims & Verbatim Quotes

The Table 1 categorical blocks were checked against their printed N of 21, quoted from the table footnote "N = 21." Quotes are taken from the full-text XML. Table 1 row quotes used in the checks are the printed cell strings, for example "Right 18 (85.7%) Left 2 (0.1%) Unknown 1 (0.05%)". The Methods sentence "Descriptive statistics and means were computed for the demographic and clinical characteristics" supports the reading that the Table 1 blocks are descriptive counts over the full sample. The Results sentence "BST performance data could not be collected for 7/21 participants" explains the 14 Table 2 rows that carry a BST value.

## Deterministic Forensic Verification

Rows run: 15 categorical rows with printed percentages in Table 1. Rows passed: 12. Rows failing: 3. Checks sealed: 8 (5 passing contingency checks covering the 12 passing rows, 3 contingency findings covering the 3 failing rows). Passing rows reproduce at one decimal: Male 57.1, Female 42.9, White/Caucasian 71.4, Black/African American 23.8, High school 9.5, Some college 28.6, Bachelor's 19.0, Master's 33.3, Doctoral 9.5, Left 52.4, Right 47.6, handedness Right 85.7.

Failing rows: Multiracial (1 of 21 printed as 0.05%; 1/21 = 4.76%, printed value 4.8 at one decimal), handedness Left (2 of 21 printed as 0.1%; 2/21 = 9.52%), handedness Unknown (1 of 21 printed as 0.05%; 1/21 = 4.76%). Each block's counts sum to 21, so the counts themselves are internally consistent and only the printed percentages differ.

Table 2 subgroup means were recomputed by hand and were not sealed, because the subgroup sizes are not printed. From the 14 printed BST values: overall mean 50.0 and sample SD 27.75 (printed 50 ± 28); right-handed n = 12, mean 49.44, SD 29.99 (printed 49.4 ± 30.0); left-handed n = 2, mean 53.35, SD 9.41 (printed 53.4 ± 9.4); right onset n = 5, mean 34.68, SD 20.21 (printed 34.7 ± 20.2); left onset n = 9, mean 58.51, SD 28.62 (printed 58.5 ± 28.6). All five pairs reproduce at the printed precision. Pooled from the subgroup statistics, the overall mean is 49.97 or 50.00, which is consistent with the printed 50. Table 3 P values were not recomputable, since no cluster sizes or test statistics are printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing row, the printed percentage would be reproduced only by a denominator of about 2000 (0.05% = 1/2000; 0.1% = 2/2000). No denominator d with d at most 21 gives a value below 4.76%, so no alternative denominator in the paper's sample range explains the printed values. A unit slip does: as proportions, 1/21 = 0.048 rounds to 0.05 and 2/21 = 0.095 rounds to 0.1, which are the printed digits. The three cells most likely show proportions with a percent sign attached. The value that the printed counts and N imply is 4.8% for Multiracial and for Unknown handedness, and 9.5% for Left handedness. The printed values are therefore not percentages of the counts. The other printed percentages in the same blocks reproduce at N = 21, which points to an error in these three cells rather than a different sample.

## Falsification Checks & Alternative Explanations

For each contingency check, the table footnote was read. Its only statement is "N = 21", so the denominator is the full sample and no missing-data footnote applies to these blocks. The fall-history block (Yes 8, No 12; sum 20) is not sealed: it is a block a participant may leave unanswered, the paper prints no missing count for it, and it does not state that the data are complete. The Table 2 cells printed as "20 0.0" are read as 20.0, since only that reading reproduces the printed mean; this is a typesetting issue, not a sealed discrepancy. The Table 2 average row for finger, hand and tremor scores was recomputed by hand from the 21 subject rows: 1.55 (SD 0.865), 1.67 (0.856), 0.86 (1.108), 1.07 (0.870) and 0.52 (1.030). All five agree with the printed row within rounding; no kernel check recomputes a mean and SD from listed rows, so they are not sealed. The Table 2 subgroup weighted-mean checks were not sealed: the subgroup sizes are counted from the table rows, not printed. The proportion reading above explains the three percentage discrepancies as a unit slip. The cells carry a percent sign, so they remain wrong as printed.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 percentages and the recomputable summary values. It does not evaluate the imaging results, the FDR-adjusted P values in Table 3, or the interpretation of the posterior cingulate and precuneus findings. The sample is 21 people with no control group, and the paper states that it is a feasibility study. Supplementary material was not present in the cached source. The three percentage discrepancies concern baseline descriptors and do not feed the BST or imaging analyses, so they are classed as not affecting the headline result.

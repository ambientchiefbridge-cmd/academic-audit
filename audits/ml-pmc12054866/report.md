# Audit Report: Comparing the predictive discrimination of machine learning models for ordinal outcomes: A case study of dehydration prediction in patients with acute diarrhea.

- Work ID: `ml-pmc12054866`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pdig.0000820`
- PMCID: `PMC12054866`
- Journal: PLOS digital health

## Target Work & Canonical Source Anchors

The target article (PLOS digital health, 2025) compares four prediction methods for a three-level ordinal outcome, no, some, or severe dehydration, in patients over five years of age presenting with acute diarrhea at the icddr,b Dhaka Hospital. The methods are proportional odds logistic regression (POLR), ridge-penalized ordinal regression (RIDGE), classification and regression trees (CART), and random forest (RF). The derivation (training) sample has 2172 enrolled patients, of whom 2139 had complete data. The validation (test) sample has 1601 enrolled patients, of whom 1580 had complete data. Both are stated in Table 1 and in the Results text.

The canonical source is the PMC JATS XML record listed below. The cached XML carries the target identifiers (PMCID PMC12054866, PMID 40327713), and its SHA-256 digest matches the snapshot value. The publication dates in the cached metadata are received 2024-09-03, accepted 2025-03-08, and published 2025-05-06.

- `pmc_pmc12054866` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12054866&retmode=xml` (SHA-256: `34a6c18e8e7a19d23c76a881680a61b72a4ef274afffdf21c55e88f113a5a7e2`)

The article lists a data deposit at https://osf.io/pncms/. That deposit was not retrieved for this audit, so no model was refitted and no value in Table 4 was recomputed from raw data.

## Audited Claims & Verbatim Quotes

The audit covered the printed counts and percentages in Table 1 (study design and missing data), Table 3 (sample description), and the internal consistency of the performance table, Table 4. Each quoted passage below was extracted with the desk quote tool and matches the cached JATS XML.

Table 1 prints the derivation and validation missing-data rows as "Missing outcome data 33 (1.6%) patients (26 missing outcome and 7 missing a predictor) 21 (1.3%) patients (all missing outcomes)". The same table prints complete data as "2139 (98.4%)" for the derivation study. The text states that "Because the amount of missing data was small, we used only the complete cases for analysis."

Table 3 prints the dehydration distribution as "Severe 277 (12.9) 120 (7.6) Some 1431 (66.9) 1159 (73.4) None 431 (20.1) 301 (19.1)", with the training column headed N = 2139 and the test column headed N = 1580. The nutritional status rows print "Severe acute malnutrition 31 (1.4) 10 (0.6)", "Moderate acute malnutrition 164 (7.7) 160 (10.1)", and "No acute malnutrition 1944 (90.9) 1410 (89.2)". The urban row prints "Urban (vs. rural/suburban) 628 (76.1) 1159 (73.4)".

The Results text states "431 (20.1%) with no dehydration, 1431 (66.9%) with some dehydration, and 277 (12.9%) with severe dehydration" for the training sample. Table 4 prints ADC, ORC, and GC values for four methods, with bootstrap intervals computed from 1000 samples.

## Deterministic Forensic Verification

Two contingency checks were counted. Each recomputes row totals and each printed percentage from the printed counts and the printed denominator, and compares the result with the printed value at one decimal place.

Check chk-1 covers the Table 3 dehydration distribution. Both row totals reproduce (277 + 1431 + 431 = 2139 and 120 + 1159 + 301 = 1580, derived). All six printed percentages reproduce at one decimal place. The tightest case is severe dehydration in the training sample: 277 divided by 2139 is 12.94998 percent (derived), which sits just below the 12.95 rounding boundary and prints as 12.9. The verdict for this check is REPRODUCED_CLEAN.

Check chk-2 covers the Table 3 nutritional status rows. The row totals reproduce (31 + 164 + 1944 = 2139 and 10 + 160 + 1410 = 1580, derived). All six printed percentages reproduce at one decimal place (for example 1944 of 2139 is 90.88 percent, printed 90.9). The verdict for this check is REPRODUCED_CLEAN.

Overall verdict: REPRODUCED_CLEAN on the two counted checks. For Table 4, the audit also computed that all 48 printed intervals contain their point estimate and that POLR has the highest test-set value on all three indices (ADC 0.71, ORC 0.74, GC 0.69); this was not counted as a check.

Values in this report are classed as follows. Printed values are the counts, totals, percentages, and intervals as they appear in the article. Derived values are exact percentages, rounding bounds, implied denominators, and differences computed by the audit. No value was read from a figure image, because the cached record contains no figure files.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how each printed percentage was tested, including the two rows discussed below that were not counted. For the counted checks, each printed percentage is reproduced by its printed count over the printed group size, so no counterfactual input is needed. The sensitivity of these checks to the denominator is small: the training and test N values of 2139 and 1580 are the complete-case sizes, and both the dehydration and nutritional rows sum exactly to them.

Two printed percentages were examined and not counted, because each has a plausible transcription or rounding explanation and neither can be classed as a deterministic defect. In Table 1, the derivation missing-data row prints 33 (1.6%) of 2172, while 33 of 2172 is 1.52 percent (derived) and the complement 2139 of 2172 is 98.48 percent, printed 98.4. Truncating 98.48 to 98.4 and taking 100 minus 98.4 reproduces both printed values, so the 0.08-point difference is consistent with a rounding convention. In Table 3, the Urban row prints 628 (76.1) for training and 1159 (73.4) for test. 628 of 2139 is 29.36 percent (derived), and 76.1 percent of 628 implies a denominator of 825, which is not printed. The test cell 1159 (73.4) is identical to the test cell of the "Some" dehydration row, which points to a copying error in the Urban row rather than to an arithmetic property of the data. The correct Urban values cannot be recovered from the article.

The sensitivity of the Table 4 interpretation was not tested by refitting. The article's statement that RF performance is unchanged across hyperparameter tuning could not be checked, because the tuning output is in a supplement that is not in the cached record.

## Falsification Checks & Alternative Explanations

The two counted checks use the article's complete-case statement as the methods reference: "Because the amount of missing data was small, we used only the complete cases for analysis." That statement is consistent with the training and test N values used as denominators in chk-1 and chk-2, and the counts in each block sum exactly to those N values, which rules out an undisclosed exclusion within these rows.

For the two uncounted rows, the alternative explanations considered were truncation rather than rounding in Table 1, a different denominator for the Urban row (for example patients with recorded residence, which the article does not report), and a transcription error in the Urban row. The duplication of the "Some" dehydration test cell in the Urban row supports the transcription explanation. Because benign explanations remain open, these rows are reported as discrepancies and not as findings.

Several statements in the text were compared with printed values and are not counted. The Discussion says performance "declined significantly" for RF and CART after adjustment, but no test is reported. The Results say performance "decreased more for RIDGE and RF than POLR and CART" on the external test set; on the unadjusted ADC index CART fell 0.10 (0.77 to 0.67) and POLR fell 0.08 (0.79 to 0.71), so the ordering is not uniform across indices. The Table 3 income row for the test sample prints a median of 180.0 with a 25th to 75th percentile range of 120.0 to 40.0, so the printed upper quartile is below the median. The Methods describe 14 candidate predictors while Table 2 lists 15 entries including sex. The Brant-Wald p = 0.1 cannot be recomputed from the printed text.

## Limitations & Scope of Verdict

The scope of this audit is the printed content of the cached JATS XML: the Table 1, Table 3, and Table 4 values, the Methods and Results statements, and the Table 2 predictor list. The OSF data deposit was not retrieved, the supplementary S1 Text was not in the cached record, and no model was refitted. The verdict does not address whether the four methods are correctly implemented, whether the bootstrap intervals are reproducible, or whether the conclusions generalize beyond the single Dhaka setting, which the article itself notes.

The REPRODUCED_CLEAN verdict applies to the two counted checks on the Table 3 dehydration and nutritional status rows. The Table 1 missing-data percentage and the Table 3 Urban row do not reproduce from their printed counts and denominators, and the other discrepancies listed above remain unresolved. These are reported for reader assessment and are not counted for or against the verdict. The audit makes no statement about the cause of any discrepancy.

# Audit Report: Evaluating the Potential Impact of AI on Urinary Tract Infection Diagnosis in the Emergency Department Across Demographic Groups: Retrospective Cohort Study

- Work ID: `nutr-pmc13148603`
- Track: `nutrition-epi`
- DOI: `10.2196/91148`
- PMCID: `PMC13148603`
- Journal: JMIR AI (received 2026-01-21, accepted 2026-03-13, published 2026-05-06)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc13148603` (`jats_xml`), retrieved from the NCBI efetch endpoint, with SHA-256 `57217eb8a7adcca5aa91c4a24aa7193fe0e8aa974ee312582b20e55d935c008e`. The article is a retrospective cohort of 149,449 adult emergency department encounters across nine emergency departments in one US health system (June 2013 to August 2021). It evaluates an XGBoost model that uses natural-language-processing signs and symptoms to predict urine culture positivity, with a strict urinary tract infection (UTI) definition as the primary analysis and a liberal definition as a sensitivity analysis.

Table 2 (baseline characteristics) is the only table with counts. It gives UTI (n = 20,080), no UTI (n = 129,369) and overall (n = 149,449) columns, with counts and percentages for sex, age group, self-reported race, self-reported ethnicity, preferred language, past medical history, NLP-identified signs and symptoms, clinician diagnosis and culture positivity. Table 1 gives the strict and liberal UTI definitions without numbers. The multimedia appendix that details symptom identification is not in the cached source.

## Audited Claims & Verbatim Quotes

The cohort size is quoted from the Table 2 title: "Baseline emergency department encounter and patient characteristics (N=149,449)". The column headers are quoted as "UTI a (symptoms and positive culture; n=20,080), n (%)" and "No UTI (n=129,369), n (%)".

The sex, age, ethnicity and language blocks are quoted from the table rows, for example "Sex Female 16,186 (80.6) 90,194 (69.7) 106,380 (71.2) Male 3894 (19.4) 39,175 (30.3) 43,069 (28.8)" and "Preferred language English 17,308 (86.2) 113,336 (87.6) 130,644 (87.4) Other 2772 (13.8) 16,033 (12.4) 18,805 (12.6)". The methods sentence used as the methods anchor is "We conducted a single-center, multisite retrospective cohort analysis of nonpregnant adult".

The audited claims are: (a) for each of four Table 2 blocks, the category counts sum to the printed UTI, no-UTI and overall totals; (b) each printed percentage reproduces its count over the printed denominator at the printed precision; and (c) the race block, which was run as a sibling of the four counted blocks.

## Deterministic Forensic Verification

Rows run: 5. Four Table 2 blocks (sex, age group, ethnicity, preferred language) were run through the contingency kernel with column totals, row totals, the stated N and every printed percentage. The fifth row is the race block, run as the required sibling check.

Rows sealed: 4. All four counted blocks return REPRODUCED_CLEAN. Each counts-to-total reconciliation holds exactly: UTI column 20,080, no-UTI column 129,369 and overall column 149,449 for every block. Every printed percentage matches its count over the matching denominator at the printed precision. Derived values used for the checks are the column denominators and the row totals; no value was read from a figure.

Race block (not sealed). The seven race rows do not reconcile. The UTI column sums to 20,080 exactly. The no-UTI column sums to 129,396, which is 27 above the printed 129,369. The overall column sums to 149,418, which is 31 below the printed 149,449. Two rows fail the row identity (UTI count plus no-UTI count equals overall count): Native Hawaiian or Pacific Islander gives 61 + 441 = 502 against a printed overall of 475, a difference of 27; and Other or not listed gives 3,877 + 23,758 = 27,635 against a printed overall of 27,604, a difference of 31. The kernel output (CONTINGENCY_MARGIN_IMPOSSIBILITY) lists a row-total mismatch at each of those two rows, a column-total mismatch on the no-UTI column, and a grand total of 149,476 against the stated 149,449. The percentages in the race block reproduce for the rows that carry them, so the failures are in counts.

Sibling-row treatment. The race block was run as a sibling of the four counted blocks and fails, so it is listed here rather than left out of the report. The value 441 also appears as the no-UTI count for American Indian or Alaska Native, which is noted as an observation only.

Near-threshold rows: the kernel reports no percentage mismatch anywhere in the race block, so every printed race percentage reproduces at its printed precision. The failures are in the counts, not the percentages.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path. Each printed count is checked against its row identity and column total, and each printed percentage is compared with the exact count over the column denominator, rounded to the printed precision.

What value would have reconciled the race block: two single-cell changes are enough. Setting the no-UTI count for Native Hawaiian or Pacific Islander to 414 (instead of 441) makes that row's identity hold (61 + 414 = 475) and brings the no-UTI column to exactly 129,369. Setting the overall count for Other or not listed to 27,635 (instead of 27,604) makes that row's identity hold (3,877 + 23,758 = 27,635) and brings the overall column to exactly 149,449. With those two values, all seven rows satisfy the row identity and all three columns match their printed totals. These values are derived from the printed counts; the text does not state either of them.

Sensitivity of the counted blocks: the four counted blocks reconcile without any change to the denominators, so no alternative denominator was needed to pass them. A different denominator (for example, encounters with complete race data) was not tested, because the printed totals already reconcile.

## Falsification Checks & Alternative Explanations

Benign alternative for the race block: the Methods describe the race field as self-reported responses to a registration prompt and do not say whether more than one race may be selected. If several selections were allowed, a patient could appear in more than one row, which would push column sums above their totals. That fits the no-UTI column (129,396 against 129,369), but it does not fit the overall column, which sums to 149,418, below its printed total of 149,449, so the multi-select reading does not explain the whole block. The Methods also list a multiracial option that does not appear in Table 2, so the printed rows may not be exhaustive for the overall column. The UTI column reconciles exactly, which indicates that the rows are exhaustive for the UTI group.

Transcription alternative for the race block: each of the two failing cells is pinned down by two independent constraints. For Native Hawaiian or Pacific Islander, the row identity (475 minus 61) and the no-UTI column total (129,369) both point to a no-UTI count of 414. The printed 441 is the same three digits in a different order, and 441 is also the printed no-UTI count in the row directly above (American Indian or Alaska Native). For Other or not listed, the row identity (3,877 plus 23,758) and the overall column total (149,449) both point to an overall count of 27,635 rather than the printed 27,604. The printed percentages cannot tell the readings apart: 414 and 441 over 129,369 both round to 0.3, and 27,635 and 27,604 over 149,449 both round to 18.5. With those two cells changed, the race block passes the contingency kernel with no other change. The race block is therefore an arithmetic inconsistency in two printed counts, and each count is contradicted by its own row and column totals. That pattern fits a transcription error in each cell, which the audit's rules do not count as a finding. The source does not confirm this reading. The race block is outside the verdict for that reason, and the four counted blocks do not use any race count.

Non-partition rows: past medical history, NLP signs and symptoms, clinician diagnosis and culture positivity are not stated to be mutually exclusive, so they were not used as partitions. The overall column for these rows is not checked against a sum.

Alternative explanation for the model results: the cohort tables describe the population only. They do not show the model's performance by group, which is not reconstructable from the printed text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four Table 2 blocks: sex, age group, ethnicity and preferred language. It does not cover the model's discrimination, calibration, false-negative rates or their 95% CIs, the intersectional group results, the physician comparison, the sensitivity analysis with the liberal definition, or the Multimedia Appendix. The race block is outside the verdict. It fails the contingency kernel in two printed counts, each of which its own row identity and column total contradict, as set out above. A reader who counts single-cell transcription errors as defects would count those two cells.

The audit recomputes printed counts and percentages only. It does not evaluate the NLP symptom classification, the outcome definition, the threshold choice or any causal interpretation of the model's effect on diagnosis. The derived values in this report (row identities, column sums, exact percentages) were computed from the printed counts. The cached source does not include the supplement or the figures, and no value was read from a figure image.

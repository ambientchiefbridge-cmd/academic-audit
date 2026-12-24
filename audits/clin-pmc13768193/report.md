# Audit Report: Blood proteomics of menopause map to brain aging and dementia risk.

- Work ID: `clin-pmc13768193`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04648-4`
- PMCID: `PMC13768193`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13768193` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13768193&retmode=xml` (SHA-256: `1f8adfcd400665a926b0eb4a259410c5bc3333776f242d10b06cd5ba28dc5ab2`)

The paper reports serum NULISAseq proteomics in 80 women (30 premenopausal, 26 perimenopausal, 24 postmenopausal) and 36 men from the UCSB Healthy Aging Study, then replicates in UK Biobank Olink data and tests a menopause proteomic score in four aging cohorts. The only table in the JATS source is Table 1 (cohort characteristics). Precheck found one table, eleven figures, no printed correlation matrices, and no NHST candidates that the kernel could bind. The audit therefore covers Table 1 arithmetic and the text confidence intervals that can be checked from printed values.

## Audited Claims & Verbatim Quotes

The table header quote, verified with the quote tool: "Female ( n = 80) Male ( n = 36) P value Age, mean (s.d.) years 47.3 (2.23) *** 51.0 (2.31) *** 53.1 (2.02)". The perimenopausal header: "Perimenopausal ( n = 26)". The unilateral oophorectomy row: "Unilateral oophorectomy, n (%) 0 (0) 0 (0) 2 (8.3) 0.09 1 (1.25)". The contraceptive row: "Current hormonal contraceptive use, n (%) 1 (3.4) 0 (0) 0 (0) 0.43 1 (1.3)". The only footnote that states a missing-stage count is in the Results text: "n = 1 perimenopausal woman for whom exact stage could not be ascertained".

The text claims tested are the post-versus-premenopausal menopause score coefficient (beta = 2.20, 95% CI 1.178 to 3.21), the perimenopausal-versus-premenopausal coefficient (beta = 1.87, 95% CI 0.772 to 2.98), the ADNI interaction (beta = -0.30, 95% CI -0.42 to -0.18), and the UK Biobank Alzheimer dementia hazard ratio (HR = 1.15, 95% CI 1.01 to 1.31).

## Deterministic Forensic Verification

Six checks were run and sealed. Three are count-sum checks (claim_consistency, flow mode) and three are percentage-reproduction checks (contingency, reported_percentages).

- chk-1 (claim_consistency flow): unilateral oophorectomy stage cells 0, 0, 2 sum to 2; the printed female total is 1. Mismatch.
- chk-2 (claim_consistency flow): female ethnicity rows 1, 1, 1, 2, 2, 1, 69, 1 sum to 78; the printed female header is 80. Mismatch.
- chk-3 (claim_consistency flow): perimenopausal ethnicity row sums to 24 (White 24, 100.0%); the printed perimenopausal header is 26. Mismatch.
- chk-4 (contingency): premenopausal contraceptive use, 1 of 30, reproduces to 3.3%; printed 3.4%. Mismatch of 0.07 percentage points, outside the half-unit tolerance.
- chk-5 (contingency): nine perimenopausal rows reproduce on 25 (the stage-staged count) and do not reproduce on the printed header of 26. Ethnicity White reproduces on 24. Smoking history printed 16.0 (4 of 25) against 15.4 (4 of 26).
- chk-6 (contingency): six female rows reproduce on 79 or 78 and do not reproduce on the printed header of 80. Smoking printed 24.1 (19 of 79); cholesterol printed 19.0 (15 of 79); past hormone therapy printed 2.6 (2 of 78); White printed 88.5 (69 of 78); Mexican and Mixed each printed 2.6 (2 of 78), where 2 of 80 gives 2.5.

Rows run: all 88 printed count-percentage cells of Table 1 against the printed column headers. Eighteen do not reproduce: 16 are sealed in chk-4 to chk-6, and two are the STRAW −2 and −1 cells explained by the stated unascertained woman. The run also covered the count sums of every Table 1 categorical block. Rows sealed: all six. Count sums that reconcile: stage counts 30, 25 (after the stated unascertained woman) and 24 in the STRAW block; smoking, cholesterol, diabetes, hypertension, past hormone therapy and contraceptive counts sum correctly across stages to the printed female totals; male ethnicity sums to 36.

Rerun under benign alternatives: the percentages reproduce consistently on 79 (female comorbidity rows), 78 (female ethnicity and past hormone therapy), 25 (peri symptom and comorbidity rows) and 24 (peri ethnicity). These are the denominators implied by the row counts; the paper does not state a missing-data count for these rows. Because missing data is not a genuine non-finding listed in the rules, these checks are sealed as findings. The alternative denominators are reported here so the reader can see which denominator each row uses. The one stated exclusion (the unascertained perimenopausal woman) covers the STRAW stage percentages (10 of 25 = 40.0%; 15 of 25 = 60.0%), which reproduce exactly and are not counted.

Near-threshold or unsealed rows: the text confidence intervals were checked by hand against printed rounding. The post-versus-pre coefficient CI midpoint lies between 2.19125 and 2.19675 under printed rounding; the printed beta of 2.20 spans 2.195 to 2.205, so the two ranges overlap and the value is inside tolerance. The perimenopausal coefficient midpoint lies between 1.87325 and 1.87875; beta 1.87 spans 1.865 to 1.875, so it is inside tolerance. The ADNI midpoint is -0.300, matching the printed -0.30. The UK Biobank hazard ratio exp(mean of log 1.01 and log 1.31) = 1.1503, matching the printed 1.15. None of these was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation logic. Each printed Table 1 percentage is a count divided by a denominator; the header denominators (80 female, 26 perimenopausal) are the ones the table states, while the printed percentages reproduce on smaller denominators (79, 78, 25 and 24). Under the printed header, the expected percentage for each affected cell would differ from the printed value by up to 2.25 percentage points (for example, White in women: 69 of 80 gives 86.3%, not the printed 88.5%). The alternative explanation of missing data would reconcile each affected row, but the paper states no such count, so the sensitivity reported here is the difference between the printed header and the printed percentages. No value in the proteomic model results was recomputed, because model sample sizes are not printed.

The value that would reproduce the printed female ethnicity percentage of 88.5% is a denominator of 78 (69 of 78 = 88.46%). The value that reproduces the printed perimenopausal percentages is 25 (for example 11 of 25 = 44.0%), except the White row, which reproduces on 24.

## Falsification Checks & Alternative Explanations

For each sealed check, the required falsification fields were supplied. The benign alternative examined is missing data: a participant lacking an ethnicity, smoking or comorbidity value would lower the denominator without being recorded in the table. Table 1 does not state such a count. The paper's text states one unascertained perimenopausal stage, which explains the STRAW denominator of 25 but not the ethnicity denominator of 24 or the female denominators of 78 and 79.

A second alternative is a transcription error in the source. The JATS quotes were extracted with the desk quote tool and match the table text verbatim, so the mismatches are in the printed values, not in the extraction.

The unilateral oophorectomy mismatch (chk-1) has no alternative denominator; the stage cells sum to 2 while the female total is printed as 1. If the printed female total is correct, one stage cell is wrong; if the stage cells are correct, the female total is wrong. The paper does not state which.

The peri percentage mismatches (chk-5) and female percentage mismatches (chk-6) are consistent with one or two participants being excluded from some rows, but the exclusion is not stated, so they are reported as findings. The contraceptive percentage (chk-4) is a single printed value; a denominator of 29 reproduces it (1 of 29 = 3.45%), which would mean one missing response, but the paper states no missing count for this row.

## Limitations & Scope of Verdict

The verdict covers Table 1 arithmetic and the text confidence intervals listed above. It does not cover the proteomic regression models, the ANCOVA results, the UK Biobank cross-platform comparison, the organ and cell aging clocks, the four aging-cohort analyses, the Cox models or any Supplementary Table, because the sample sizes used by those models are not printed in the main text and the supplementary tables were not available to the audit. The Table 1 P values are not sealed. The footnote names ANOVA, t-tests and χ2 tests without assigning them to rows or stating a continuity correction. One row is recorded for the reader: hot flashes print 11 (44.0) and 16 (66.7) with P = 0.008, while a chi-square on 11 of 25 against 16 of 24 gives 0.11 (0.19 with Yates correction). The premenopausal cell is printed as a dash, and the paper does not say whether that group entered the test, so this row is not deterministic.

The GitHub repositories linked for the organ and cell clocks were not examined. The findings are arithmetic discrepancies in a descriptive table with a stated sample size. The audit makes no claim about the cause of the discrepancies and does not assess whether the proteomic results would change under corrected denominators.

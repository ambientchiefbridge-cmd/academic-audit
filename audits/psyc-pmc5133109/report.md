# Audit Report: Development of a Web-Based 24-h Dietary Recall for a French-Canadian Population

- Work ID: `psyc-pmc5133109`
- Track: `psych-behavior`
- DOI: `10.3390/nu8110724`
- PMCID: `PMC5133109`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc5133109` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5133109&retmode=xml` (SHA-256: `b58c6c36e0f2d437445cdd54764bf04da13b56f9335242d9ecf738f982084144`)

The target is a 2016 methods-development article describing R24W, a French-language, self-administered, web-based 24-hour dietary recall. The paper reports a pre-test in a convenience sample of 29 adults (n = 29, Section 2.9). Its only tabular content is Table 1, which lists the percentage of food items by the number of portion-size pictures (six rows, percentages only), and Table 2, which describes the 29 pre-test participants (five blocks of counts with percentages). The results text also gives percentages for the pre-test satisfaction and completion-time questions. The paper has one supplementary file, which was not opened for this audit. The three figures were not read as numeric sources, and no value in this report comes from a figure image. The precheck found no retraction, expression of concern, or prior scrutiny, and no linked code repository.

## Audited Claims & Verbatim Quotes

The quoted passages below were taken with `desk.py quote` and are verbatim from the cached JATS XML.

- Table 2 age and sex blocks, with the caption n: "of the sample for the pre-test ( n = 29). Characteristics n (%) Age (years) 46.3 ± 14.1 1 16-24 1 (3) 25-44 11 (38) 45-64 13 (45) 65 or older 4 (14) Sex Male 13 (45) Female 16 (55) Education"
- Table 2 education and computer-skills blocks: "Female 16 (55) Education level Less than high school 1 (3) High school 6 (21) College 9 (31) University 13 (45) Self-assessed computer skills Poor/medium 7 (24) Good 7 (24) Very good/excellent 15 (52)"
- Table 2 meal-preparation block and footnote: "good/excellent 15 (52) Involvement in meal preparation Never 3 (10) Rarely/sometimes 3 (10) Often/most of the time 23 (79) 1 Expressed as a mean ± standard deviation (SD)."
- Pre-test sample size (Section 2.9): "All individuals interested were included in the pre-test study ( n = 29)."
- Completion time (Section 3): "For 27.6% of the respondents, less than 20 min were needed, while 31.0% of respondents took between 20 and 30 min, 24.1% took between 30 and 45 min, 7.0% took between 45 and 60 min, whereas 10.3% were not aware of the time needed to complete R24W."
- Acceptability claim (Section 3): "That being said, 88% of the respondents found self-reported completion time to be acceptable."

## Deterministic Forensic Verification

Rows run: 16 count cells in Table 2 across five blocks (age 4, sex 2, education 4, computer skills 3, meal preparation 3), each run as a `contingency` check with the printed n = 29 as the row total. Sibling-block rule: all five blocks were run, and none fails. Table 1 has six percentage rows (0, 1, 2, 3, 4 and 8 pictures) that sum to 100.0 exactly, but it prints no counts, so no count-sum reconciliation is possible and Table 1 was not sealed. The results-text completion-time percentages were run as one `contingency` row.

Sealed: 5 checks, all REPRODUCED_CLEAN (Table 2 age, sex, education, computer skills and meal preparation blocks). One discrepancy (completion-time 7.0%) is not sealed, because its count is not printed and the kernel cannot bind it; it is reported below as unsealed.

Derived values, all computed by Python at full precision (counts printed; percentages derived): age 1, 11, 13, 4 of 29 gives 3.45, 37.93, 44.83 and 13.79; sex 44.83 and 55.17; education 3.45, 20.69, 31.03 and 44.83; computer skills 24.14, 24.14 and 51.72; meal preparation 10.34, 10.34 and 79.31. Each rounds to the printed value at the printed precision. Near thresholds: 1/29 = 3.448%, which rounds to the printed 3 with a margin of 0.05 from the boundary at 3.5. No other row sits within 0.05 of a rounding boundary.

The unsealed discrepancy is the completion-time percentage 7.0%. Printed values for the same sentence, 27.6, 31.0, 24.1 and 10.3, reproduce as 8, 9, 7 and 3 of 29. The 7.0% does not: 2/29 = 6.897%, which rounds to 6.9. The count 2 is derived, not printed, so no binding to a source cell exists and no kernel check was sealed. A search over every count from 0 to 29 with denominator 29 finds no count that rounds to 7.0. Reported as unsealed, with both printed values: 7.0% (printed) and 6.9% (2 of 29, derived).

Not sealed, with reasons:
- "88% of the respondents found self-reported completion time to be acceptable." The paper does not say which answer categories count as acceptable or which denominator applies. Counts out of 29 give 25/29 = 86.2% and 26/29 = 89.7%, and none rounds to 88. Other denominators reproduce 88 (22/25 and 23/26), so the result depends on a denominator and category the paper does not state. Not deterministic; not sealed.
- "86.2%" (25/29), "89.7%" (26/29) and "90%" (26/29, rounded to the integer) are consistent with n = 29 when computed, but the paper prints no counts for these items, so they were not sealed as checks.
- Table 2 mean age 46.3 ± 14.1 cannot be recomputed from printed data (individual ages are not reported).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The unsealed discrepancy is sensitive to the denominator and to rounding. The printed 7.0% would be reproduced by count 2 only if the denominator were about 28.6, which is not an integer. Denominators 26, 27 and 28 (respondents who might have answered the item) give 7.69, 7.41 and 7.14 for count 2; none rounds to 7.0. Denominators 43 (3/43 = 6.98%) and 57 (4/57 = 7.02%) would reproduce 7.0, but the paper states n = 29. A printed 6.9 would reproduce exactly, so the mismatch closes with one digit changed (6.9 to 7.0). The percentages printed in the same sentence sum to 100.0 with 7.0 and to 99.9 with 6.9. The sum-to-100 pattern is noted because a rounding-adjustment step would produce the same printed sum; the paper does not describe any such step.

## Falsification Checks & Alternative Explanations

Alternatives tested: (1) a different denominator, tested at 26, 27 and 28 (no match) and at 29 (no integer count matches); (2) truncation rather than rounding, which gives 6.8 and does not match; (3) a different count, which the search over counts 0 to 29 rules out. The only denominators that reproduce 7.0 are 43 and 57, which the paper does not use. The one alternative the paper does not rule out is an undisclosed rounding-adjustment step that forces the printed shares to sum to 100.0. That step is not described, so it cannot be applied as a deterministic correction, and the item stays unsealed.

Table 2 blocks were checked against the same falsification pattern: each block's counts sum to 29 and each percentage reproduces, so no alternative denominator was needed. The only Table 2 footnote reads "Expressed as a mean ± standard deviation (SD)" and applies to the age mean; no missing-data statement appears for the pre-test, so no exclusion is assumed in any check.

## Limitations & Scope of Verdict

The verdict covers the two tables and the printed pre-test percentages in the results text. It does not cover the supplementary file, the three figures, or the full R24W software. The 7.0% discrepancy is not sealed, so it does not enter the verdict. Whether it should change the verdict is a reviewer decision: it is a single descriptive pre-test percentage that bears on the paper's headline description of the tool only indirectly. Two text claims (88% and 90%) were not sealed because the paper does not state their denominators or categories. The Table 1 percentages sum to 100.0 but cannot be checked without counts. No figure value was read.

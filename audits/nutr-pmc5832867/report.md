# Audit Report: Depressive symptoms and their association with social determinants and chronic diseases in middle-aged and elderly Chinese people.

- Work ID: `nutr-pmc5832867`
- Track: `nutrition`
- DOI: `10.1038/s41598-018-22175-2`
- PMCID: `PMC5832867`
- Journal: Scientific Reports (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc5832867` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5832867&retmode=xml` (SHA-256: `fc1a16926e2dae2119bddc0a16a9007c3d9e4202de0d5ad9c4d045a571f2913b`)

The paper uses two population-based cohorts from urban Shanghai: the Shanghai Women's Health Study (women aged 40 to 70 at recruitment) and the Shanghai Men's Health Study (men aged 40 to 74). It reports depressive-symptom (DS) prevalence by sex and by socio-demographic, lifestyle and disease characteristics in Table 1, and odds ratios from polynomial logistic regression in Tables 2 to 4. The analysed sample is 103,595 participants. No supplementary files, registration records or linked code repositories were found for this article, so the canonical source is the PMC JATS full text alone.

## Audited Claims & Verbatim Quotes

Methods statement on the study population (verified with the desk quote tool): "Participants of the SWHS and the SMHS, two population-based prospective studies, were included in this analysis."

Table 1 caption and header (verified): "Socio-demographic characteristics and lifestyle factors of participants in the SMHS and SWHS. Total (N = 103595)", with column groups for men and women split into "No DS" and "DS" cells.

Results text on sex-specific prevalence (verified): depressive-symptom prevalence is "2.4% in men and 5.6% in women". The audit recomputed these as 1223 of 50006 men (2.4%) and 2982 of 53589 women (5.6%), which reproduces the text.

Table 1 blocks checked: age (three categories), education (three), BMI (four), leisure-time physical activity (two), current alcohol drinking (two) and diseases (two). Each block was reconciled against the printed column totals and percentages.

## Deterministic Forensic Verification

Six contingency checks were run, one for each complete Table 1 block (chk-1 to chk-6). Each check compares the row counts with the printed column totals for five columns: all participants, men without depressive symptoms (48783), men with them (1223), women without (50607) and women with them (2982). It also reproduces each printed percentage: the total-column percentage against 103595, and the within-sex percentages against the sex-specific row sum.

All six blocks reconcile exactly. Column sums equal 103595, 48783, 1223, 50607 and 2982 in every block. Every printed percentage reproduces at one decimal. These six checks are the substantive, verified clean checks. As one example, 1295 of the 25528 women under 60 (24233 without symptoms plus 1295 with) is 5.1%, and 64603 of 103595 participants with a disease gives 62.4% in the total column.

Three blocks do not sum to the printed column totals, and they are not counted as findings. Marital status (categories sum to 97522, against 103595; the male no-symptom column is short by 5917 and the male symptom column by 156). Income (categories sum to 103492, short by 103). Current smoking (categories sum to 96656, short by 6939, of which 6783 are men without symptoms and 156 men with them). For marital status and income, the printed percentages reproduce against the category-sum denominators (for example, married 90836 of 97522 gives 93.1%; the 6000-to-under-10000 RMB income band of 79245 gives 76.6% of 103492 but 76.5% of 103595). For smoking, the printed 72.8% and 27.2% sit about 0.05 points from the category-sum values (72.85% and 27.15%), which is inside the 0.2-point rounding tolerance. The table does not disclose any missing or excluded category for these three variables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was reached, so no counterfactual value is asserted. The sensitivity analysis concerns the three blocks that do not sum to the column totals. Under the kernel tolerance (a percentage flags only when the derived and printed values differ by more than twice the half-unit of the printed decimal, here 2 x 0.05 = 0.10 points), the marital-status row flags against the total denominator (87.7% derived against the printed 93.1%, a gap of 5.4 points) and clears against the category-sum denominator of 97522 (93.1%). The income band of 79245 flags against 103595 (derived 76.50% against the printed 76.6%, a gap of about 0.105 points, just above the 0.10 tolerance) and clears against the category-sum denominator 103492 (derived 76.57%, a gap of about 0.03 points). The smoking row, at the category-sum denominator 96656, gives 72.85% against the printed 72.8%, a gap of about 0.05 points, below the tolerance.

The counts behind these blocks are the only quantities that determine whether the printed percentages reproduce. Because the printed row percentages match the category-sum denominators and not the column totals, the difference is consistent with an unlisted missing category, which is an exclusion the paper does not disclose. That is recorded as a discrepancy, not a finding.

## Falsification Checks & Alternative Explanations

Missing-category explanation. For marital status, income and smoking, the most direct reading is that records with a missing response were dropped from the percentage denominators. The Table 1 footnotes do not state this. Because the printed percentages match the reduced denominators, the omission is internally consistent, so no arithmetic impossibility is claimed.

Denominator alternative. The primary alternative is that the percentages were computed on a different, undisclosed base. The check of all three affected blocks found that no single base reproduces every printed value at the total column: marital status and income match their category sums, and smoking matches its category sum within 0.05 points. This does not prove the omission was deliberate, and the audit makes no inference about cause.

Single-cell typography. The Table 4 header reads "Femae" in place of "Female". This is a typographical error in a header and is not a count or a statistic, so it is not counted.

Table 4 unknown-interval counts. In Table 4, the stroke and myocardial infarction rows with a "Yes" total are not fully covered by their "less than 5 years" and "5 years or more" sub-rows. For men with stroke, 1798 plus 1555 equals 3353, against a printed "Yes" total of 3585 (a difference of 232). For women with stroke, 2323 plus 1673 equals 3996, against 4036 (40). For women with myocardial infarction, 242 plus 138 equals 380, against 388 (8). These are consistent with an unreported interval category and are recorded as discrepancies, not counted.

Whole-row duplication. On inspection, no two rows in the six checked Table 1 blocks share a count tuple, so a whole-row copy-paste explanation was not found.

## Limitations & Scope of Verdict

The scope is the arithmetic of Table 1, the count and percentage reconciliation of the six complete blocks, and the Table 4 interval sub-row counts. Tables 2 to 4 report odds ratios with confidence intervals from polynomial logistic regression, as the table footnotes state. Their denominators are not printed, so no GRIM-type or log-scale ratio test was run on them; they are outside this bundle. The article carries no registration record, and no supplementary tables or code were available for this bundle, so no check against an external source was run. Table 1 values were read from the JATS table, not from any figure image. The verdict is REPRODUCED_CLEAN for the six complete Table 1 blocks. It does not evaluate the regression models, the causal interpretation or the validity of the cohort measures, and it makes no statement about the intent behind any missing category.

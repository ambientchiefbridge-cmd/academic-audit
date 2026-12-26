# Audit Report: Clinical and genetic profile of patients enrolled in the Transthyretin Amyloidosis Outcomes Survey (THAOS): 14-year update.

- Work ID: `clin-pmc9206752`
- Track: `clinical-trials`
- DOI: `10.1186/s13023-022-02359-w`
- PMCID: `PMC9206752`
- Journal: Orphanet journal of rare diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc9206752` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9206752&retmode=xml` (SHA-256: `05807786f29241ab0148b7926b6243c2cfb58744fd1451bff3948050a67dcb5c`)

The article is a descriptive registry analysis of the Transthyretin Amyloidosis Outcomes Survey (THAOS), reporting baseline characteristics of symptomatic patients with ATTR amyloidosis and asymptomatic pathogenic-variant carriers, with data cutoff August 1, 2021. The JATS record gives three tables (Table 1 symptomatic patients by genotype; Table 2 asymptomatic carriers by genotype; Table 3 cardiac characteristics of predominantly cardiac or mixed-phenotype patients), five figures and four supplementary tables. The supplementary files were not retrieved. The record lists NCT00628745. The analysis population is stated as all patients enrolled at the data cutoff, and the Methods state that the analysis is descriptive.

Printed sample counts: 5894 enrolled (Results, Demographics and genotype); 3779 symptomatic; 1830 asymptomatic carriers; 61 with missing symptomatic status (Results). Table 1 overall column n = 3779; Table 2 overall column n = 1830. The Methods define three symptom-status categories, and these do not cover every enrolled patient, as explained below.

## Audited Claims & Verbatim Quotes

The following printed claims were checked against the cached JATS text:

- The Results sentence that splits the enrolled total: "There were 5894 patients from 84 study sites in 23 countries enrolled in THAOS at the data cutoff date (Fig. 1). Of these, 3779 were symptomatic patients, 1830 were asymptomatic gene carriers, and 61 were missing symptomatic status." This split was examined and is explained below.
- Table 1 Male row: "Male, n (%) 2698 (71.4) 1086 (93.9) 447 (54.1) 381 (64.8) 284 (74.0) 429 (61.5)", with column headers "Overall (n = 3779)", "ATTRwt amyloidosis (n = 1156)", "Val30Met early onset (n = 826)", "Val30Met late onset (n = 588)", "Cardiac mutations (n = 384)" and "Non-Val30Met excluding cardiac (n = 697)".
- Table 2 Male row: "Male, n (%) 776 (42.4) 514 (38.4) 115 (57.5%) 147 (50.5)", with headers "Overall (n = 1830)", "Val30Met (n = 1339)", "Cardiac mutations (n = 200)" and "Non-Val30Met excluding cardiac (n = 291)".
- Table 1 and Table 2 age rows: "Age at enrollment (years), mean (SD) 42.4 (15.7) 39.3 (14.5) 57.3 (16.1) 46.0 (14.1)" (Table 2) and the time-to-diagnosis rows "Time from symptom onset to diagnosis (years), n 3492 1092 826 588 347 639" with means "4.0 (5.9) 4.7 (6.9) 2.0 (3.0) 4.4 (5.0) 4.6 (6.7) 4.6 (6.5)" (Table 1).
- Table 3 rows for heart failure, abnormal ECG, atrial fibrillation/flutter, pacemaker and ICD, with headers "ATTRwt amyloidosis (n = 1142)", "Cardiac mutations (n = 307)" and "Other mutations (n = 718)".

Text claims that rely on the same counts were compared with the tables: 42.4% of 1830 carriers male, 73.2% Val30Met (1339 of 1830 is 73.2%), and the early-onset male and female percentages of 54.1% and 45.9% (447 and 379 of 826).

## Deterministic Forensic Verification

Five kernel checks were sealed. All five reproduce within the kernel's rounding tolerance: two contingency checks on the male percentages (Table 1, six columns; Table 2, four columns), one contingency check on the five n (%) rows of Table 3 (fifteen cells), and two subgroup weighted-mean checks on raw means (Table 1 time from symptom onset to diagnosis, which reproduces the printed overall mean of 4.0 from 3.98; and Table 2 age at enrollment, which reproduces 42.4 from 42.33 within the two half-unit tolerance).

Every printed percentage in the sealed contingency checks equals the exact quotient rounded to one decimal: 2698/3779 = 71.4, 1086/1156 = 93.9, 447/826 = 54.1, 381/588 = 64.8, 284/384 = 74.0, 429/697 = 61.5, 776/1830 = 42.4, 514/1339 = 38.4, 115/200 = 57.5, 147/291 = 50.5. Table 3 percentages reproduce on the printed column n (1142, 307 and 718) for each of the five rows.

Hand checks, not sealed. The race/ethnicity percentages in Tables 1 and 2 and the NYHA percentages in Table 3 reproduce to the printed decimals when the denominator is the sum of the non-missing counts in that block, which footnote a states. For example, the overall race column of Table 1 sums to 2720, and 2083/2720 is 76.6 percent. These are not sealed because the denominator is a derived sum of more than two printed counts, and the binding gate accepts two operands. The NYHA blocks sum to 1023, 284 and 448. The Table 1 male row reproduces against the overall n, so the leads output that flagged it is not a finding.

Count-only sums, checked by hand and not sealed as substantive: Table 2 genotype columns (1339 + 200 + 291 = 1830), and Table 1 genotype columns with the 128 Val30Met patients without a diagnosis date (1156 + 826 + 588 + 384 + 697 = 3651, plus 128 = 3779). The 128 figure is printed in the footnote to Table 1.

Enrolled total. The three groups in the Results sentence sum to 5670 (3779 + 1830 + 61), which is 224 fewer than the 5894 enrolled. The sentence does not say that the three groups are the whole, and the Methods definitions leave a remainder, so this is not a mismatch and no check was sealed.

Counts for this report: five kernel checks sealed, all reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The 224 patients outside the three listed groups can be compared with the printed genotype shares. The Results give wild-type disease as 23.5% of all THAOS patients. That is about 1385 of 5894 (1382 to 1388 with rounding), while Table 1 lists 1156 symptomatic wild-type patients. About 229 wild-type patients are therefore not in the symptomatic group. They cannot be gene carriers, because they have no pathogenic variant. That number is enough to hold the 224 patients, with a few more among the 61 with missing status.

The sensitivity of the weighted-mean checks to the unlisted patients is shown by the implied means of the 128 patients who lack a subgroup row. For the age at symptom onset, the overall mean of 56.3 with n = 3775 and the subgroup rows (n = 3647) imply a mean of about 46.7 for the 128 patients; this lies within the range of the Val30Met early-onset (33.1) and late-onset (61.8) means, so it is possible and is not a finding. For age at enrollment, the overall mean of 62.3 would imply about 52.9 for 128 patients if the overall n were 3779, which the table does not print. Both are reported as inconclusive.

## Falsification Checks & Alternative Explanations

For the enrolled total, the question was whether the three groups must add up to 5894. The Methods define symptomatic patients as those with at least one definitely related symptom. Asymptomatic gene carriers need a pathogenic variant, no such symptom and a full symptom assessment. Missing status applies to patients with no such symptom who were not assessed for all symptoms. A wild-type patient with a full assessment and no definitely related symptom fits none of the three. The paper does not print a count for this group, so the explanation follows from the definitions and the genotype share and is not a printed reconciliation.

For the percentage checks, the alternatives checked were: a different denominator for the male rows (the printed column n reproduces every row, so no alternative is needed); and rounding (each sealed percentage is within half a unit of the printed decimal). The race and NYHA rows were checked against their footnote denominators and reproduce.

For the weighted means, the alternatives checked were: unlisted patients with a different mean (the 128 patients are described in the footnote as Val30Met patients without a diagnosis date; their means are not printed, which makes the overall-mean check inconclusive for the age rows but not for time to diagnosis, where the printed n's sum exactly to 3492); and rounding of subgroup means (the tolerance allows two half-units, and the gaps are 0.02 and 0.07).

## Limitations & Scope of Verdict

This audit covers the printed text, Tables 1 to 3 and the figure legends of the cached JATS record. The supplementary tables were not retrieved, so the genotype, phenotype and clinical characteristic tables in the additional files were not checked. Individual-level data are not in the cached record; the data availability statement says the sponsor will provide data on request and subject to review.

The verdict is REPRODUCED_CLEAN on five checks that recompute from printed counts, denominators and means. It covers only those rows. Percentages without printed counts in the text, the follow-up time row and the supplementary tables are untested, and the size of the group outside the three symptom-status categories is not printed.

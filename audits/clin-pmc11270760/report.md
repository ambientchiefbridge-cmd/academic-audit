# Audit Report: A randomized, open-label, phase 3 trial of pembrolizumab plus epacadostat versus sunitinib or pazopanib as first-line treatment for metastatic renal cell carcinoma (KEYNOTE-679/ECHO-302).

- Work ID: `clin-pmc11270760`
- Track: `clinical-trials`
- DOI: `10.1186/s12885-023-10971-7`
- PMCID: `PMC11270760`
- Journal: BMC cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc11270760` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11270760&retmode=xml` (SHA-256: `4420fa116e9568f449d1f46dd023783534e1a9f01809315d629cbb8be3f3ec5b`)
- `ctgov_nct03260894` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03260894` (SHA-256: `a1467d3d2850acec2965cf728344505bff4bc93cf24875aa6759fa7fa1d85c8a`)
- `ctgov_nct03329846` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03329846` (SHA-256: `5bfae604eaa5dd9d24883bef4ee7a4922a0910e43847eb957f4103794c2bf805`)
- `ctgov_nct03661320` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03661320` (SHA-256: `33eba772add1ed7dd2fbfde9324437780836efc2b91ff912064f621337e7dfad`)

The paper reports a randomized phase 3 trial of pembrolizumab plus epacadostat (64 patients) against sunitinib or pazopanib (65 randomized patients) as first-line treatment for metastatic renal cell carcinoma, 129 patients in total. Enrollment was stopped on May 2, 2018, and the primary endpoint was changed to investigator-assessed objective response rate. The audited tables are Table 1 (patient demographics, 11 blocks of counts and percentages), Table 2 (objective response, with exact Clopper-Pearson intervals), Table 3 (summary of adverse events) and Table 4 (non-serious adverse events at 10% or more). The source used is the JATS full text from PubMed Central and the three registry records listed above. The registry records were not used for any numerical check.

## Audited Claims & Verbatim Quotes

The quotes below were taken from the cached JATS text and verified against it. Each check in `proof.json` carries the quote for its own table row.

- Table 1, Race, Asian row: "Asian 10 (15.6) 9 (13.9) 19 (14.7)". The sunitinib or pazopanib cell is printed as 13.9%.
- Table 1, Geographic region, US row: "US 5 (7.8) 9 (13.9) 14 (10.9)". The sunitinib or pazopanib cell is printed as 13.9%.
- Table 1, ECOG performance status 0 row: "0 41 (64.1) 35 (53.9) 76 (58.9)". The sunitinib or pazopanib cell is printed as 53.9%.
- Table 1, IMDC risk category, Intermediate row: "Intermediate 36 (56.3) 35 (53.9) 71 (55.0)". The sunitinib or pazopanib cell is printed as 53.9%.
- Table 1, Sarcomatoid histology, No row: "No 36 (56.3) 35 (53.9) 71 (55.0)". The sunitinib or pazopanib cell is printed as 53.9%.
- Table 1, Sarcomatoid histology, Unknown row: "Unknown 24 (37.5) 22 (33.9) 46 (35.7)". The sunitinib or pazopanib cell is printed as 33.9%.
- Table 1, Geographic region, Non-US row: "Non-US 59 (92.2) 56 (86.2) 115 (89.2)". The total-column cell is printed as 89.2%.
- Table 1 text, Results paragraph: "A total of 129 patients were randomly assigned to treatment (pembrolizumab plus epacadostat, n = 64; sunitinib/pazopanib, n = 65)". The randomized counts match the column headers of Table 1.
- Table 3 and Table 4 header: "Sunitinib or Pazopanib n = 63". The safety tables use 63 patients in that arm, while Tables 1 and 2 use 65. The Methods explain this: the all-patients-as-treated population used for safety "included all randomly assigned patients who received at least 1 dose of study treatment", while efficacy used all randomized patients.
- Adverse-event text: "Overall, 81.3% of patients in the pembrolizumab plus epacadostat arm and 93.7% of patients in the sunitinib/pazopanib arm had AEs that were considered by the investigator to be related to study drug." Table 3 prints 52 (81.3) and 59 (93.7) for these counts, and the arm denominators are 64 and 63.
- Results sentence: "Treatment arms were balanced with regard to most patient characteristics (Table 1)."

## Deterministic Forensic Verification

The kernel checks were run on 11 contingency checks, in table form, with every printed count and percentage entered as a reported percentage with its denominator. Seven of the checks are one row each and are sealed as kernel failures. Four checks cover the passing cells of each table (Table 1 in one check, Table 2 in one check, Table 3 in one check, Table 4 in one check).

Sealed failures (tier 3, minor rounding). Each failing percentage was recomputed as count divided by the header n, and then as count divided by the block sum and the overall N. In every case the block sum equals the header n.
- Race, Asian, sunitinib or pazopanib: 9/65 = 13.846%. Printed 13.9%.
- Geographic region, US, sunitinib or pazopanib: 9/65 = 13.846%. Printed 13.9%.
- ECOG 0, sunitinib or pazopanib: 35/65 = 53.846%. Printed 53.9%.
- IMDC intermediate, sunitinib or pazopanib: 35/65 = 53.846%. Printed 53.9%.
- Sarcomatoid No, sunitinib or pazopanib: 35/65 = 53.846%. Printed 53.9%.
- Sarcomatoid Unknown, sunitinib or pazopanib: 22/65 = 33.846%. Printed 33.9%.
- Geographic region, Non-US, all patients: 115/129 = 89.147%. Printed 89.2%.

Each of the seven printed values is the exact value rounded to two decimals and then to one decimal (for example 53.846 rounds to 53.85, then to 53.9). The kernel accepts only the direct rounding of the exact value, so these cells fail. The printed value is not reached from any neighbouring denominator: no integer denominator near the header n gives a value in the printed interval for the same count. The counts themselves are the counts the printed percentage implies at n = 65 (for 53.9% the implied count is 35.0 out of 65, and 9.04 out of 65 for 13.9%).

Passing checks. The remaining Table 1 cells (23 rows, 69 cells) reproduce at the printed decimals with half-up or half-even rounding. Table 2 (objective response, 11 rows), Table 3 (adverse-event summary, 12 rows) and Table 4 (non-serious adverse events, 25 rows) reproduce in full. Table 4 is analysed with its own denominators of 64 and 63. The Table 2 subgroup rows use the printed denominators of 19, 45, 46, 36, 35, 9 and 11.

Intervals were recomputed outside the kernel, because no kernel mode checks a single-rate exact interval. The exact Clopper-Pearson limits for 20/64 (20.2 to 44.1), 19/65 (18.6 to 41.8), 1/64 (0.0 to 8.4), 19/64 (18.9 to 42.4), 45/64 (57.6 to 81.1) and 46/65 (58.2 to 81.4) match the printed intervals. The 27/65 interval is 29.4 to 54.4, which matches the printed stable disease row's interval.

Text percentages. The text percentages of Table 1 (42.6% aged 65 or over, 72.9% male, 84.5% white, 58.9% and 39.5% ECOG, 44.2% and 55.0% stage, 29.5%, 55.0% and 15.5% IMDC) reproduce from the all-patient counts. The text figure of 7.9% for discontinuation in the sunitinib or pazopanib arm (5 patients) reproduces with the safety denominator of 63 (5/63 = 7.94%), not with 65. The text figures in the adverse-event paragraph (34.4% versus 31.7%, 25.0% versus 1.6%, 20.3% versus 47.6%, 18.8% versus 23.8%) reproduce from Table 4.

Not sealed. The Results text gives grade 1/2 treatment-related adverse events as 65.6% and 57.1%. Table 3 does not print these counts. They equal 42 of 64 and 36 of 63, which are the arm sizes less the grade 3 to 5 counts (22 and 27). The figures are consistent with the printed totals of 81.3% and 93.7% only if the grade 1/2 and grade 3 to 5 groups overlap, which the paper does not state, so no deterministic check was applied.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each failing row is the count that the printed percentage implies at the header denominator. For the sunitinib or pazopanib column that count is 9 of 65, 35 of 65 or 22 of 65, which are the counts printed in the table. The printed value lies 0.054 points from the exact value (13.846 against 13.9 for the first row), which is outside the half-unit of 0.05 at one decimal. Rounding each exact value once to one decimal gives 13.8, 53.8, 33.8 and 89.1, which differ from the printed values. A second sensitivity analysis uses the safety denominator of 63 for the sunitinib or pazopanib column: 9/63 = 14.29%, 35/63 = 55.56% and 22/63 = 34.92%, which do not reproduce any printed value, so the safety denominator does not explain the printed values, and the header denominator of 65 is the one used for the sunitinib or pazopanib column.

Values that are printed in the paper are the counts and percentages of Tables 1 to 4. Values that are derived are the exact percentages and the block sums. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanations tested for each sealed failure: (1) a different denominator, either the safety denominator 63, the block sum, or the overall N of 129, none of which reproduces the printed value; (2) a different test or correction, which does not apply to a descriptive percentage; (3) double rounding of the exact value through two decimals, which reproduces all seven printed values and is the only explanation found. The double-rounding explanation is not one of the benign cases that clear a kernel failure, so the seven cells are sealed as tier 3 minor rounding with headline impact recorded as not affecting the headline result.

The number of checks is 11 in total: 7 sealed failures, and 4 passing checks covering the remaining cells. Rows run: 7 one-row failing checks plus 23 Table 1 passing rows, 11 Table 2 rows, 12 Table 3 rows and 25 Table 4 rows. Rows passed by the kernel: all passing rows. Rows sealed as failures: 7.

Footnotes checked. Table 1 has no rounding footnote, no missing-data footnote for the affected rows, and no statement that the sunitinib or pazopanib column is a subset. Tables 3 and 4 print 64 and 63 as their header counts. The Methods define the safety population as randomized patients who received at least one dose, which accounts for 63 patients there against 65 in the demographic and response tables. The same Table 1 column also prints 35 of 65 as 53.8% in the M1 staging row, the direct rounding, while three other rows print the same fraction as 53.9%.

## Limitations & Scope of Verdict

The verdict covers the four tables of the JATS full text and the percentages, counts, exact response intervals and text percentages listed above. It does not cover the Kaplan-Meier figures, the supplemental tables, the registry entries, or the trial's statistical analysis plan, none of which were used for numerical checks. The registry records were not used for any numerical check. Figure 1 (patient disposition) was not read for counts.

The seven sealed failures are one-tenth rounding differences in percentages. They do not change any count, any response rate, or any adverse-event comparison reported in the paper, and the verdict records them as minor. The verdict does not state whether the rounding arose in typesetting or in analysis, and no other cause is asserted.

The adverse-event tables use 63 patients in the sunitinib or pazopanib arm, while the demographic and response tables use 65. The Methods define the safety population as treated patients, so this difference is explained and is not an error. The grade 1/2 percentages in the Results text cannot be tested from the printed counts and were not sealed.

# Audit Report: Patient-Reported Outcomes Measurement Information System (PROMIS) instruments among individuals with symptomatic knee osteoarthritis: a cross-sectional study of floor/ceiling effects and construct validity.

- Work ID: `clin-pmc4570513`
- Track: `clinical-trials`
- DOI: `10.1186/s12891-015-0715-y`
- PMCID: `PMC4570513`
- Journal: BMC musculoskeletal disorders

## Target Work & Canonical Source Anchors

- `pmc_pmc4570513` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4570513&retmode=xml` (SHA-256: `137438dd86b9d4e617abe61f3e7305b574eb5a8c6372c84780e3209081b9f999`)
- `ctgov_nct01258985` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01258985` (SHA-256: `a62794088f9b42a4167d59ba3b8761861af2c5db575ac6c219acdcb7facab386`)

The article is a secondary analysis of baseline data from 204 participants with symptomatic knee osteoarthritis who were enrolled in a randomized trial comparing Tai Chi and physical therapy. The article reports floor and ceiling percentages for four PROMIS static short-form instruments and six legacy measures in Table 2, a demographic table in Table 1, and Spearman correlations in the text and in Figures 1 and 2. The supplement (Additional file 1) was not retrieved, so the correlation values in Table S1 were not read.

## Audited Claims & Verbatim Quotes

The audit tested every printed percentage in Table 1 and in the floor and ceiling columns of Table 2. Table 1 prints the sample as n = 204 in its title. Table 2 prints its own n for each row. The Results text states that ninety-two percent of participants had Kellgren/Lawrence grade 2 or higher, that 17 percent of participants scored the minimum on PROMIS Anxiety, and that 24 percent scored the minimum on PROMIS Depression. The Abstract states that data from 204 participants were analyzed and that 70 percent were female.

Table 1 row quoted for the Kellgren/Lawrence finding: "Tibiofemoral Kellgren/Lawrence grade ≥ 2 183 (92.4)", with the title "Demographic and clinical characteristics of patients with knee osteoarthritis ( n = 204)". Table 2 row quoted for the PROMIS Anxiety finding: "PROMIS Anxiety 36.3-82.7 203 50.2 (8.9) 51.3 (36.3-72.9) 34 16.8". The table footnote reads "a n (%) unless noted otherwise. SD = standard deviation" for Table 1, and the Table 2 footnote b reads "Does not include patients who refused, or attempted and failed", which is attached to the 6-minute walk row.

## Deterministic Forensic Verification

Four contingency checks were sealed. They cover 27 of the 30 printed percentage cells: 4 cells in Table 1 and 23 cells in Table 2. Two checks pass and contain every sealed cell that reproduces. Two checks are failures and each contains one cell. The three race cells in Table 1 were recomputed by hand and are not sealed, for the reason given below.

Passing check 1 (chk-t1-demographic-pct-pass) covers three Table 1 rows with the printed denominator of 204: female sex 143 (70.1%), married 52 (25.5%) and greater than high school education 170 (83.3%). Each percentage equals the exact value rounded to one decimal. The three race rows, 107 (52.7%), 72 (35.5%) and 24 (11.8%), were recomputed by hand. Their denominator of 203 is not printed anywhere in the article; it is the sum of the three race counts (107 + 72 + 24 = 203), and the binding format accepts only two-operand sums, so these rows are not sealed. With 203 all three percentages reproduce. At 204 the race percentages would be 52.5, 35.3 and 11.8, so the race rows reproduce only with 203.

Passing check 2 (chk-t2-floor-ceiling-pct-pass) covers 22 Table 2 cells (10 floor cells and 12 ceiling cells, each with its own printed n), excluding the PROMIS Anxiety floor cell that fails in the separate check below. These include the cells printed as 0. All 22 reproduce to one decimal from the count and the row n.

Failing check 1 (chk-t1-kl-tibiofemoral-pct) covers the Table 1 Kellgren/Lawrence row. The printed 183 with n = 204 gives 89.71%, which rounds to 89.7. The printed 92.4 is not reproduced by any integer count at n = 204: 188 gives 92.16% and 189 gives 92.65%. The printed value is reproduced by 183 of 198 (92.42%). The result is a difference of 2.7 percentage points between the printed value and the value implied by the printed denominator.

Failing check 2 (chk-t2-anxiety-floor-pct) covers the Table 2 PROMIS Anxiety floor cell. The row prints n = 203 and the count 34 (16.8%). The exact value is 34/203 = 16.749%, which rounds to 16.7. The printed 16.8 requires an exact value of at least 16.75, so the printed value is 0.0012 percentage points above the rounding interval of the exact value. The kernel applies no slack to contingency percentages, so this cell fails.

Rows run: 30 percentage cells. Rows sealed: 27 (in four checks). The three race cells were run by hand and are reported as unsealed, because their denominator is not printed. Substantive checks: two passing checks and two failing checks, four in total, as listed by the verify output for this bundle.

Other printed numbers were not tested. The mean and SD columns of Table 2 and the median and range columns of Table 2 contain no counts and no printed test statistics, so no kernel mode applies. The WOMAC Pain mean is printed as "254 (98.6)", which is a mean with an SD in the same cell; it was not tested. Age, body mass index, duration of pain and the Table 2 means were not tested for the same reason. The correlations in the text and in Figures 1 and 2 are printed with 95 percent confidence intervals but without a test statistic or p value for each coefficient. The printed point estimates lie inside their printed intervals in every case read; this containment is not a substantive check and is not counted.

The printed text values were compared with the tables. The 92 percent Kellgren/Lawrence statement agrees with the printed 92.4 in Table 1 but shares the denominator problem described above. The 17 percent Anxiety floor and 24 percent Depression floor agree with the printed 16.8 and 24.3. The 5 percent Pain Interference floor agrees with 5.4, the 3 percent PSS floor agrees with 2.5, and the 14 percent BDI-II floor agrees with 13.6. The 70 percent female proportion in the Abstract agrees with 70.1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values and derived values are kept separate. The printed values are the counts, denominators and percentages in Tables 1 and 2. The derived values are the exact percentages, the implied denominator of 198 for the Kellgren/Lawrence row, the race denominator of 203 that is the sum of the three race counts, and the rounding intervals. No values were read off a figure image.

For the Kellgren/Lawrence row, the printed 92.4 is consistent with a denominator of 198 only among the denominators from 150 to 259. If the denominator were 204, the count implied by 92.4 would lie between 188.39 and 188.59, which contains no integer. The difference between the printed percentage and the percentage at 204 is 2.7 percentage points.

For the PROMIS Anxiety floor row, the printed 16.8 is consistent with a count of 34 only at a denominator of 202 among the denominators from 150 to 259. At n = 203, the printed value would require a count between 34.003 and 34.206, which contains no integer. At n = 204 the exact value is 16.67%. The difference between the printed percentage and the percentage at 203 is 0.0512 percentage points.

Both failing cells are small arithmetic differences in the presentation of two percentages. Neither the printed Results sentences nor the Abstract statements that use these values change direction under the implied denominators. The sensitivity thresholds follow from the kernel's rounding rule: a printed value to one decimal is consistent only if the exact value lies in the half-open interval of width 0.1 centred on the printed value.

## Falsification Checks & Alternative Explanations

Each failing cell was recomputed under the benign alternatives the article does not rule out.

For the Kellgren/Lawrence row, the alternatives are the printed n of 204 and the implied n of 198. The article prints no missing-data statement for Table 1 and its footnote states only that values are n (%) unless noted otherwise. The row therefore reproduces only with a denominator that the article does not state. This is reported as a discrepancy and is not explained by a printed footnote.

For the PROMIS Anxiety row, the alternatives are the printed n of 203, the n of 204 used for most of Table 2, and the n of 202 printed for PROMIS Depression. Only 202 reproduces the printed 16.8. The article does not state which denominator was used for this cell, and the Table 2 footnote that excludes patients who refused or attempted and failed applies to the 6-minute walk row only. This is reported as a discrepancy. The discrepancy is at the rounding boundary and does not change the descriptive statement that the floor is about 17 percent.

The methods state that descriptive statistics and percentages of participants scoring the minimum and maximum were calculated. They do not state how missing responses were handled for each measure, so the row-level n values are taken as printed. The same methods paragraph describes the sample as 204 participants, which matches the Table 1 and Abstract sample size.

The passing cells were tested with the same kernel. No passing cell was changed to pass by a rerun under another denominator; a cell that passes at its printed n is reported as passing at that n.

## Limitations & Scope of Verdict

This audit covers the cached full-text JATS XML of the article, the cached ClinicalTrials.gov record for NCT01258985, and the printed tables and text. The supplement, Additional file 1 with Table S1 and the correlation references, was not retrieved and was not tested. The correlation coefficients in the text and in Figures 1 and 2 were not recomputed because the article prints no test statistic or p value for each coefficient.

The verdict is limited to the printed percentages in Tables 1 and 2 and to the printed statements in the Abstract and Results that restate them. The verdict does not evaluate the psychometric conclusions, the choice of the floor and ceiling threshold of 15 percent, the statistical methods, or the clinical interpretation.

The registered trial's primary outcomes are not stated in this secondary analysis, so no registry comparison was made. The registry record was not compared against any claim in the article.

The two discrepancies reported here are arithmetic presentation differences in single cells of the printed tables. They were sealed as findings under the repository threshold. Their headline impact was judged to be none because no Results claim depends on the exact value of either cell.

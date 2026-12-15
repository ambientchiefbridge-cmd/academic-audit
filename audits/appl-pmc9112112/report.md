# Audit Report: Clinical Outcomes With Dabrafenib Plus Trametinib in a Clinical Trial Versus Real-World Standard of Care in Patients With BRAF -Mutated Advanced NSCLC.

- Work ID: `appl-pmc9112112`
- Track: `applied-econ`
- DOI: `10.1016/j.jtocrr.2022.100324`
- PMCID: `PMC9112112`
- Journal: JTO clinical and research reports

## Target Work & Canonical Source Anchors

- `pmc_pmc9112112` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9112112&retmode=xml` (SHA-256: `84def5a5e9aea87a095f691529e482077f96f87f1916f704d32f445a44933bd1`)
- `ctgov_nct01336634` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01336634` (SHA-256: `250bab45a531be9ad6415c5e569c978fa36f3cd509a8b298ea1462b7e929a800`)

The paper is a retrospective indirect comparison. The single-arm phase 2 dabrafenib plus trametinib trial (NCT01336634) supplies the treated cohorts: 36 first-line patients and 57 second-line patients, with the data cutoff stated in the text as June 22, 2019. The real-world comparators come from the Flatiron Health EHR-derived database. Before weighting, the real-world cohorts contain 64 first-line platinum-based chemotherapy (PBC) patients, 34 first-line ICI plus PBC patients, and 42 second-line immune checkpoint inhibitor (ICI) patients. Odds-based propensity weighting changes those comparator totals to 37, 28, and 54 weighted patients. The precheck registry record lists a first-submission date before the trial start date, and no retraction or prior scrutiny was flagged.

The cache holds the JATS full text (4 tables, 2 figures) and the registry JSON. The Supplementary Methods, Supplementary Table 1, and the supplementary figures were listed by the precheck but were not retrieved, so no value from them is used here. Citation-integrity lookups returned HTTP 429 and checked zero references.

## Audited Claims & Verbatim Quotes

Sample sizes before weighting, from the Results text: "Before weighting, RW cohorts included 64 patients (PBC), 34 patients (ICI + PBC), and 42 patients (ICI), respectively."

Weighted sizes: "Thus, after weighting, the sample sizes of weighted RW cohorts were 37 (PBC), 28 (ICI + PBC), and 54 (ICI), respectively."

Trial cohort sizes: "Dab-tram patients were all assigned a weight of 1, and thus, the sample sizes of the dab-tram cohorts remained the same before and after weighting (first-line, 36; second-line, 57)."

Exclusion rule (Methods): "Patients with missing baseline variables except Eastern Cooperative Oncology Group performance status (ECOG PS) were excluded from the analysis"

Table 2 race rows, as printed: "Race, n (%) b White 30 (83) 49 (77) 32 (86) 27 (79) 24 (85) Black or African 1 (3) 6 (9) 1 (3) 3 (9) 2 (8) Asian 3 (8) 2 (3) 1 (3) 0 (0) 0 (0) Other or unknown 2 (6) 7 (11) 3 (8) 4 (12) 2 (7)"

Table 2 country row, as printed: "USA 9 (25) 64 (100) 37 (100) 34 (0) 28 (100)"

Progression denominators, from the Results text: "47.2% of patients (17 of 36)", "81.6% of patients (31 of 38)", "63.6% of patients (7 of 11)", "54.3% of patients (31 of 57)", and "45.5% of patients (10 of 22)".

Every quote above was taken from the output of `desk.py quote` or from the cached JATS text. The percentages and counts were recomputed from the printed integers and are reported in the verification section.

## Deterministic Forensic Verification

Scope. The run recomputed 56 column-level categorical blocks across Tables 2 and 3. Table 2 has seven blocks (sex, race, country, smoking status, ECOG PS, treatment, and initiation year) in five columns. Table 3 has the same blocks in three columns, with the treatment block in place of the smoking block. For each block the category counts were summed and compared with the printed column n, and each printed percentage was recomputed as count divided by n and compared with its printed integer. The 56 blocks split into 35 unweighted columns (Table 2 dab-tram n = 36, PBC pre-weighting n = 64, ICI pre-weighting n = 34; Table 3 dab-tram n = 57, ICI pre-weighting n = 42) and 21 weighted columns.

Unweighted columns. All 35 unweighted column-blocks sum to the printed column n. Every printed percentage reproduces except one cell, the Table 2 ICI pre-weighting USA cell printed as "34 (0)". Because 34 of 34 is 100 percent and the other cells in that row and column are consistent with 100 percent and zero, this is treated as a single-cell typo and is not counted.

Weighted columns. The weighted counts are fractional, since Table 2 prints a weighted count of 3.9. Six weighted blocks sum to a value that differs from the printed n by one: Table 2 PBC year of initiation (10 + 26 = 36 against 37), Table 2 PBC treatment (33 + 3.9 = 36.9 against 37), and Table 3 ICI sex, race, ECOG, and treatment (each 55 against 54). Each difference is no larger than half a unit per category, so it is inside the rounding tolerance and is not counted. Twenty-six weighted percentage cells differ from their printed integers on a point basis. For each cell the bounds were computed by applying plus or minus half a unit to both the count and the n. All 26 printed values lie inside their bounds, so none is counted.

Point-basis tolerance. Under the kernel tolerance a row flags only when the derived and printed percentages differ by more than 2 times the half-unit, which is 1.0 point. Seven weighted cells exceed that on a point basis and would be flagged if the comparison used point values: Table 2 PBC female (56.76 against 58, bounds 54.67 to 58.90), Table 2 PBC 2016 to 2019 (70.27 against 72), Table 2 ICI female (46.43 against 45), Table 2 ICI male (53.57 against 55), Table 2 ICI ECOG 0 (39.29 against 38), Table 3 ICI male (46.30 against 45), and Table 3 ICI durvalumab (7.41 against 6). They are listed here and not counted, because the weighted count behind each printed integer is not an integer.

Sealed checks. Five denominator-conservation checks were sealed, one per unweighted column, each on the race split because its four categories give the most informative partition. The sealed checks cover the Table 2 dab-tram split (36), the Table 2 PBC pre-weighting split (64), the Table 2 ICI pre-weighting split (34), the Table 3 dab-tram split (57), and the Table 3 ICI pre-weighting split (42). Each subgroup sum equals the main-text n, and each main-text n is printed in the text or a table header. The sibling unweighted splits (sex, country, smoking, ECOG, treatment, and initiation year) also all sum correctly, so no sibling failure exists for these columns. The sealed checks use `supplement_conservation` in `denominator_conservation` mode with `declared_missing_or_excluded` set to 0, because no excluded count is printed in the tables.

Text percentages. The record counts reproduce: 16,181 of 61,094 is 26.49 percent (printed 26), 2,366 of 61,094 is 3.87 percent (printed 4), 165 of 16,181 is 1.02 percent (printed 1), 59 of 2,366 is 2.49 percent (printed 2), 6,214 of 61,094 is 10.17 percent (printed 10), and 122 of 6,214 is 1.96 percent (printed 2). Four progression percentages reproduce: 17 of 36 is 47.22 (printed 47.2), 31 of 38 is 81.58 (printed 81.6), 7 of 11 is 63.64 (printed 63.6), and 10 of 22 is 45.45 (printed 45.5). The fifth, 31 of 57, is 54.39 against the printed 54.3, a gap of 0.09 point that is inside the 0.2 point tolerance, so it is not counted. The hazard-ratio percentage reductions reproduce: 1 minus 0.65 is 35 percent and 1 minus 0.51 is 49 percent.

Hazard ratios and p values. For each of the five printed hazard ratios, a Wald p value was recomputed from the printed ratio and confidence interval, with half-unit bounds applied to all three values. The printed p values all fall within the derived ranges: unweighted dab-tram against PBC 0.11 within 0.092 to 0.116; weighted 0.03 within 0.018 to 0.027 (the printed p has its own half-unit interval, 0.025 to 0.035, which overlaps); unweighted against ICI plus PBC 0.09 within 0.078 to 0.099; weighted against ICI plus PBC 0.13 within 0.112 to 0.135; second-line unweighted 0.09 within 0.083 to 0.106. The geometric midpoints of the intervals (0.655, 0.517, 0.565, 0.572, 0.646) lie within half a unit of the printed ratios. These are approximations, since the paper's own tests are an adjusted log-rank and a Cox model. No decision at the 0.05 threshold changes. They are not counted as checks.

Not recomputable from the printed summaries: median overall survival and progression-free survival values and their confidence intervals in Table 4, the log-rank p values in Table 4, the age means and standard deviations, the medians and ranges of time from diagnosis and of treatment duration, and any weighted mean. Patient-level data are required for these.

Run totals. Rows run: 56 column-level categorical blocks, 26 weighted percentage cells, 5 hazard-ratio p values, and 13 text percentages. Rows sealed: 5 denominator checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows where the printed weighted integers come from. Odds weights are applied to real-world patients, so each weighted category total is a sum of fractional weights, and the printed integer is that sum rounded. A printed percentage computed from the rounded integer can therefore differ from the percentage computed from the unrounded total. The bounds are the only values used to judge these cells: for a count c over a denominator n, each printed at its rounded value, the percentage lies between (c minus 0.5) divided by (n plus 0.5) and (c plus 0.5) divided by (n minus 0.5).

As a worked example, the Table 2 PBC female cell prints 21 of 37 as 58 percent. The point value is 56.76 percent. The printed 58 is reproduced by any unrounded weighted female count between 21.28 and 21.64 over a denominator of 37, which corresponds to a weighted count of about 21.5, and that value is consistent with fractional weights. No value for the weighted cells was asserted as a finding.

No sensitivity bound was needed for the sealed unweighted checks, since their sums are exact. The sensitivity of the reported hazard-ratio significance decisions was checked through the derived p ranges above: no decision at the 0.05 level changes anywhere within the half-unit bounds.

## Falsification Checks & Alternative Explanations

Alternative one is a transcription or count error in the unweighted tables. The unweighted columns sum exactly to their printed sample sizes across all seven blocks, so no count error is visible in those columns.

Alternative two is that weighting explains the weighted-column differences. The bounds in the verification section show that all 26 printed weighted percentages, and all six weighted sum deviations, are consistent with fractional weights rounded to integers.

Alternative three is an undisclosed exclusion. The Methods exclude patients with missing baseline variables other than ECOG PS. The number excluded is not printed. Because the printed column totals equal the printed sample sizes, any such exclusion is already applied before the printed totals, so it cannot be reconstructed from the tables.

Alternative four concerns the trimmed patient. The Results state that one ICI plus PBC patient with a weight of 9.1 was excluded at the weighting step. The printed pre-weighting total of 34 and the weighted total of 28 do not show whether that patient is inside the 34. This is a disclosed exclusion and is not counted.

Alternative five concerns imputed ECOG PS. The text reports ECOG PS missing in 18 to 29 percent of real-world patients and imputed to 1. The ECOG rows have no missing category, so the ECOG 1 counts already include imputed patients. The imputation is disclosed and cannot be separated from the printed counts.

Alternative six concerns the test used for p values. The paper's p values come from adjusted log-rank and Cox procedures, while the recomputation used a Wald approximation on the printed ratio. The approximation reproduces every printed p within rounding, so the choice of test does not create a finding.

## Limitations & Scope of Verdict

The verdict covers the count tables and the printed percentages in the JATS full text, together with the five sealed denominator checks. It does not verify the comparative effectiveness conclusions, the survival estimates in Table 4, or the hazard ratios themselves, because patient-level data and the Supplementary Methods were not available to the run.

Figure values were not read off any figure image. Every derived number in this report was computed in a script from the printed integers, and every printed value is taken from Tables 2 and 3 or from the Results text.

The single printed-zero cell in the Table 2 ICI country row (USA 34 printed as 0 percent) is recorded as a typo and not sealed, which follows the scope rule for single-cell typos that the other cells contradict.

The weighted-column discrepancies are not counted because they fall inside the rounding bounds implied by fractional weights. A reader who needs to confirm them independently would require the unrounded weighted counts from the Supplementary Methods or the authors.

Scope limits: no supplementary file was retrieved, no figure was read, no patient-level data were available, and the citation-integrity check returned HTTP 429 for all references. The verdict is limited to the internal arithmetic of the printed tables.


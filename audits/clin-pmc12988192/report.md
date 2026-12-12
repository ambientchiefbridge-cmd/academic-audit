# Audit Report: Pembrolizumab and epigenetic modification with azacitidine reshapes the tumor microenvironment of platinum-resistant epithelial ovarian cancer: a phase 2 non-randomized clinical trial

- Work ID: `clin-pmc12988192`
- Track: `clin`
- DOI: `10.1038/s43856-026-01404-0`
- PMCID: `PMC12988192`
- Journal: Communications medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12988192` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12988192&retmode=xml` (SHA-256: `1f79a37292c5e2e039bfc4b16801180a74b0af951bb5e26eb4f86049b9802c0f`)
- `ctgov_nct02900560` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02900560` (SHA-256: `f00bb2a3b7fa3ee944187dacf30ffcb990d73d778e8cc60ddb4d049a12019413`)

The target is an open-label, four-cohort, non-randomized phase 2 trial of pembrolizumab (200 mg intravenously every 21 days) combined with oral azacitidine (5-AZA) at four dosing schedules, in patients with platinum-resistant or platinum-refractory epithelial ovarian, fallopian tube or primary peritoneal carcinoma. The text reports 34 patients enrolled between January 2017 and August 2019 at four centers in the United States, of whom 34 formed the intention-to-treat population, 32 formed the safety population, and 20 were evaluable. The printed demographic and clinicopathologic characteristics are in Table 1, and the treatment-related adverse events by cohort are in Table 2. The ClinicalTrials.gov record (NCT02900560) is listed in the scaffold but was not analyzed in this audit. The canonical source is the PMC JATS XML cached in the bundle, and every quoted value below was located with the `desk.py quote` verifier against that file.

## Audited Claims & Verbatim Quotes

Six printed quantities were recomputed. The first group is the Table 2 adverse-event rows, with cohort counts: "Fatigue 12 (37.5) 4 (12.5) 5 (71.4) 1 (14.3) 3 (30) 1 (10) 6 (85.7) 1 (14.3) 7 (87.5) 1 (12.5)"; "Nausea 24 (75) 1 (3.1) 5 (71.4) 0 6 (60) 0 5 (71.4) 0 7 (87.5) 1 (12.5)"; and "AST 8 (25.0) 1 (3.1) 4 (57.1) 0 1 (10) 0 0 0 2 (25.0) 1 (12.5)". The column headers give the All column as n = 32, and the four cohort columns as n = 7, 10, 7 and 8. The Methods define the safety population: "The safety population consisted of all patients who received at least one dose of treatment." The Results state: "Of the 34 patients in the intent to treat (ITT) population, 32 patients were in the safety population, and 20 patients were evaluable."

The second group is the dose-reduction sentence in the Results: "Cohort 1 (1 patient, 11.1%), and Cohort 2 (3 patients, 30%)", preceded by the statement that within the safety population cohorts 3 and 4 had 4 (57.1 percent) and 5 (62.5 percent) patients. The third group is the efficacy text and Table 1: "resulting in an objective response rate (ORR) of 2.9%" and "a DCR rate of 50%", with the best-response categories 0, 1, 16, 12 and 5 in Table 1. The fourth is the histology row of Table 1, "High-grade serous carcinoma 28 (82.4) Clear cell carcinoma 4 (11.8) Mixed 1 (2.9) Endometrioid 1 (2.9)".

The paper also states that eligible subjects "were treated in one of four cohorts", which is the basis for treating the cohorts as a partition of the 32 safety patients.

## Deterministic Forensic Verification

Five checks were run with the `contingency` kernel and are counted. Three are margin checks on Table 2, and two are clean checks on Table 1.

The first three checks compare the All column of Table 2 against the sum of the four cohort columns. Each uses a 4-by-2 table of cohort by (any grade, no grade) with row totals 7, 10, 7 and 8 and column totals taken from the All column. For fatigue, the printed All value of 12 differs from the cohort sum of 21 (derived). For nausea, the printed All value of 24 differs from the cohort sum of 23 (derived). For AST increase, the printed All value of 8 differs from the cohort sum of 7 (derived). The grade 3/4 fatigue and nausea columns are consistent, and every printed cohort percentage in these rows reproduces from its printed count (derived).

One further value is recorded as an uncounted observation. The dose-reduction sentence prints cohort 1 as 1 patient, 11.1 percent, while one patient out of seven in the safety population gives 14.3 percent (derived). The percentages for cohorts 2, 3 and 4 (30, 57.1 and 62.5 percent) reproduce from the sizes 10, 7 and 8 (derived), and the four counts sum to the printed 13. On review this single printed percentage was removed from the counted checks, because a single transcription-level value is not treated as a confirmed finding.

The fourth check is a clean check on the best-response row of Table 1. The categories sum to 34 (derived). One partial response out of 34 gives 2.9 percent (derived, 2.94), and one partial response plus 16 stable disease out of 34 gives 50.0 percent (derived), matching the printed ORR of 2.9 percent and DCR of 50 percent.

The fifth check is a clean check on the histology row of Table 1. The four categories sum to 34 (derived). The percentages 82.4, 11.8, 2.9 and 2.9 reproduce from counts over 34 (derived 82.35, 11.76, 2.94 and 2.94 percent).

Printed values are the Table 1 and Table 2 entries and the quoted sentences. Derived values are the sums, percentages and rounding comparisons computed for this report.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the fatigue row, a printed All value of 21 would reproduce the cohort counts, and the printed value of 12 would require the four cohort counts to sum to 12. For the nausea row, the cohort sum of 23 would give 71.9 percent over 32 (derived), against the printed 75.0. For the AST row, the cohort sum of 7 would give 21.9 percent over 32 (derived), against the printed 25.0. For the dose-reduction sentence, a denominator of 9 for cohort 1 reproduces the printed 11.1 percent (1/9, derived), while the Table 2 cohort 1 size of 7 gives 14.3 percent (derived).

The margin checks use integer counts, so no rounding band applies to them. For the uncounted dose-reduction value, the printed 11.1 percent carries a rounding band of 11.05 to 11.15 (derived from one decimal place), and the value 14.29 (derived) lies outside that band. The clean ORR and DCR checks use a band of 2.85 to 2.95 for the 2.9 percent value and of 49.5 to 50.5 for the 50 percent value (derived from the printed precision), and the derived values lie inside both bands.

## Falsification Checks & Alternative Explanations

Each margin finding was tested against the alternative explanations that the table itself allows. A counting unit mixing patients and events would make the All column larger than the cohort sum, but not smaller, so it cannot account for the fatigue row, where the All value is 9 below the cohort sum. For the nausea and AST rows, the All value exceeds the cohort sum by one. A mixed counting unit (events in the All column, patients in the cohorts) would account for that direction, but the table does not state such a mix, and the same mix would also produce a larger fatigue All value than the cohort sum, which is not observed.

A second alternative is that the All column and the cohort columns were drawn from different attribution sets. The Table 2 caption reads "Treatment-related adverse events in the study population", while the Results text describes "All-grade adverse events (AEs) occurring in >20% of patients". If the All column and the cohort columns used different attribution rules, the rows could differ, but this would also apply to the grade 3/4 columns, which are consistent. The cached XML shows no table footnote for Table 2, so no footnote could resolve the difference.

For the uncounted dose-reduction value, a denominator of 9 for cohort 1 would reproduce 11.1 percent, but the sentence reads "Within the safety population" and Table 2 gives cohort 1 a size of 7 there. A typographical slip is the simplest explanation, and the value is not counted.

Several other discrepancies were seen but not counted. The text reports three patients (8.8 percent) with a CA-125 response, and states that 27 patients were evaluable for CA-125 response; 3 of 27 would be 11.1 percent, while 3 of 34 gives 8.8 percent (derived). The denominator used is therefore not the evaluable set. A later paragraph gives n = 2 for patients with a CA-125 response in a subset analysis, which is a different subset. The analysis of endometrioid or clear cell tumors excludes n = 3 patients and leaves 27 high-grade serous patients, while Table 1 gives 4 clear cell and 1 endometrioid patient and 28 high-grade serous patients (5 non-high-grade-serous patients in total, derived); the analysis population is not stated, so no count is asserted. The statement that grade 3 or 4 events were 16.9 percent of the listed events has no printed denominator in the text read, and it was not recomputed.

## Limitations & Scope of Verdict

The verdict is provisional. It rests on the printed values of two tables and on the sentences quoted above, and it has not been checked against the underlying trial records, the supplementary data files, or the ClinicalTrials.gov record. The three margin findings are each a single-row mismatch of one or nine patients within a 32-patient safety set, and they are reported as printed. The fatigue row carries the finding: its All count and percentage agree with the Results text, and its four cohort counts each agree with their own printed percentages, so the two sets of printed values cannot both describe the same 32 patients. The dose-reduction value is recorded as an uncounted observation.

The checks do not evaluate the efficacy claims beyond the printed ORR and DCR, the transcriptomic analyses, the biomarker associations, or the safety conclusions. The six Supplementary Data files and the Supplementary Figure were not read. Rounding bounds were derived from the printed decimal places and were not asserted as properties of underlying data.

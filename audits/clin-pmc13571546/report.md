# Audit Report: Effects of hearing intervention on blood-based biomarkers of neuroinflammation and neurodegeneration: a secondary analysis of the ACHIEVE randomised controlled trial

- Work ID: `clin-pmc13571546`
- Track: `clinical`
- DOI: `10.1016/j.eclinm.2026.104164`
- PMCID: `PMC13571546`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13571546` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13571546&retmode=xml` (SHA-256: `6aca59a5963c56bab82fd2b9106b9339e8afd78ff29d6e62688ae0c9388aa273`)
- `ctgov_nct03243422` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03243422` (SHA-256: `843473c92f62526780001520f4d445daaca819af042ba0cc6ba3a54e987936a1`)

The target is a secondary analysis of the ACHIEVE randomised controlled trial (NCT03243422). It compares a hearing intervention with a health education control on three-year change in plasma glial fibrillary acidic protein (GFAP) and neurofilament light chain (NfL), measured with the NULISA CNS panel. The analytic sample is 164 participants from the ARIC cohort who had blood samples before and after randomisation. The paper's only table with counts and summary statistics is Table 1, which reports baseline characteristics by randomised arm: intervention (n = 78) and control (n = 86). The audit used the cached JATS full text. The ClinicalTrials.gov record was used only for the registration dates discussed below.

Figures 1 through 3 and the supplementary tables (eTables S1 to S28, eFigures S1 to S6) were not available as numeric sources. No value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the arithmetic in the printed Table 1 and the sample-description sentences in the Results. The Results section describes the analytic sample: "In the primary analytic sample ( Fig. 1 ) of 164 participants ( Table 1 ), the mean (SD) age was 78.1 (2.9) years, 64.0% (105/164) were women, 26.8% (44/164) were Black, 73.2% (120/164) were White, and the mean (SD) better-ear 4-frequency PTA was 38.94 (6.61) dB."

The table caption, which anchors all source locators in this bundle, reads: "Table 1 Demographic and clinical characteristics of ACHIEVE participants with baseline and follow-up blood-based biomarkers stratified by randomly assigned treatment (n = 164)."

The footnote defines the percentage denominators, which is the falsification anchor for each check: "Denominators for percentages are based on the number of participants with complete data as indicated after each characteristic."

The audited claims therefore are: the arm sizes 78 and 86 sum to the analytic n of 164; the categorical counts for field site, education, and alcohol use sum to the printed arm totals and their printed percentages reproduce; and the printed overall means for age, better-ear pure-tone average, and Mini-Mental State Examination score are the subgroup-size-weighted averages of the arm means.

## Deterministic Forensic Verification

Six checks were run and all reproduced. Values are labeled as printed (read from Table 1), derived (computed by the audit), or read from a figure (none).

Check chk-1 (field site, contingency). Printed: Forsyth County 38 (23.2%), Jackson 43 (26.2%), Minneapolis 30 (18.3%), Washington County 53 (32.3%), all over 164. Printed arm counts: intervention 17, 19, 13, 29 (sum 78); control 21, 24, 17, 24 (sum 86). Derived: the row totals equal the printed overall counts, the column totals equal the printed arm sizes 78 and 86, and all printed overall and arm-level percentages reproduce at one decimal. Derived chi-square statistic 1.62, uncorrected p 0.65; no printed P value was tested against this.

Check chk-2 (education, contingency). Printed: less than high school 17 (10.4%), high school or vocational 68 (41.5%), some college or more 79 (48.2%), over 164. Printed arm counts: intervention 9, 32, 37 (sum 78); control 8, 36, 42 (sum 86). Derived: row totals equal 17, 68, and 79 (sum 164), column totals equal 78 and 86, and every printed percentage reproduces at one decimal.

Check chk-3 (alcohol use, contingency). Printed: current 81 (49.4%), former 40 (24.4%), never 43 (26.2%), over 164. Printed arm counts: intervention 36, 24, 18 (sum 78); control 45, 16, 25 (sum 86). Derived: row totals sum to 164 and column totals equal 78 and 86. All printed percentages reproduce at one decimal.

Check chk-4 (age, subgroup weighted mean). Printed: intervention 78.3 (SD 3.0, n 78), control 77.9 (SD 2.8, n 86), overall 78.1 (SD 2.9, n 164). Derived: the n-weighted mean is 78.090. Rounding to one decimal allows each printed mean to lie within 0.05 of its true value, so the weighted mean lies in 78.040 to 78.140. The printed overall interval is 78.05 to 78.15, and the two intervals overlap. The derived pooled SD range is 2.841 to 2.948, which contains the printed 2.9.

Check chk-5 (better-ear pure-tone average, subgroup weighted mean). Printed: intervention 39.58 (SD 7.05), control 38.36 (SD 6.16), overall 38.94 (SD 6.61), each with n 164 in total. Derived weighted mean 38.9402, with a rounding interval of 38.9352 to 38.9452, overlapping the printed overall interval of 38.935 to 38.945. The derived pooled SD range is 6.601 to 6.612, which contains 6.61.

Check chk-6 (Mini-Mental State Examination, subgroup weighted mean). Printed: intervention 28.29 (SD 1.72), control 28.09 (SD 1.71), overall 28.18 (SD 1.71). Derived weighted mean 28.1851, interval 28.1801 to 28.1901, overlapping the printed overall interval of 28.175 to 28.185. The derived pooled SD range is 1.707 to 1.718, which contains 1.71.

Derived consistency notes, not counted as checks. The Results text percentages reproduce from their printed counts: 44/164 = 26.8%, 79/164 = 48.2%, 38/157 = 24.2%, 219/230 = 95.2%, 176/181 = 97.2%, and 376/389 = 96.7%. The comparison sentences reproduce as well: 112/977 = 11.5%, 521/976 = 53.4%, and 147/950 = 15.5%. The supplementary analysis counts also reconcile: 176 ARIC plus 376 de novo participants equals the printed total of 552. Table 1's income row prints 157 participants, and the printed arm percentages reproduce only with arm denominators of 75 (intervention) and 82 (control). Those denominators are derived by the audit and are not printed.

Discrepancies seen and not counted. (1) The precheck reported four GRIM flags on the intervention-arm biomarker rows (n 78: NfL and GFAP baseline and follow-up or change values). They are not counted. GRIM tests whether a mean of integer-valued items can occur, and these rows are NPQ concentrations or rank-based inverse-normal transformed values, which are not integer-scored. (2) The paper states the trial was "prospectively registered on July 7th, 2017". The cached ClinicalTrials.gov record lists a first-submission date of 2017-07-27 and a first-posting date of 2017-08-09. Both dates precede the recorded start of 2018-01-04, so the prospective-registration claim holds on either date. The discrepancy is in the registration date only and is not counted. (3) The cached registry record lists a last update of 2024-02-01, which is 430 days after its recorded completion date of 2023-06-12. This was not assessed further. (4) The Table 1 P values are not recomputed as checks, because the footnote names chi-square, t, and Cochran-Armitage tests without stating which applies to each row. The age P value of 0.31 is compatible with the printed means and SDs under rounding: the printed difference of 0.4 can range from 0.3 to 0.5, and the corresponding two-sided P values span about 0.27 to 0.51.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the subgroup-mean checks, the kernel flags a row only when the derived and printed values differ by more than two half-units of the printed decimal. For age, printed values below 77.990 or above 78.190 would flag against the printed 78.1 (derived 78.090). For the better-ear pure-tone average, printed values below 38.9302 or above 38.9502 would flag against 38.94 (derived 38.9402). For the Mini-Mental State Examination, printed values below 28.1751 or above 28.1951 would flag against 28.18 (derived 28.1851). The printed values lie inside all three thresholds, so no flag was produced.

For the contingency checks, a flagged percentage would be one whose printed one-decimal value lies outside the rounding variants of its exact quotient. Every printed percentage in chk-1, chk-2, and chk-3 lies on its rounding variants, so no counterfactual value is needed to reproduce a printed figure.

The sensitivity thresholds above use only the printed arm sizes of 78 and 86. If the arm sizes differed, the derived means would shift, but the printed arm sizes are the ones that the column headers state.

## Falsification Checks & Alternative Explanations

The main benign explanation for a mismatch in Table 1 is that the percentage denominators differ by variable, because the paper states that denominators are based on participants with complete data. The checks above use the denominators that the audit could recover: the arm sizes in the column headers, the total of 164 in the row headers, and the arm sizes implied by the printed counts. Where the denominators were not printed (income), the derived split of 75 and 82 was used only as a consistency test and is labeled as derived.

A second explanation is multiple imputation. The Methods state that missing covariates were imputed with MICE. The descriptive values in Table 1 could come from the imputed or the complete-case data. Each check is an arithmetic identity on the printed values, so it tests internal consistency of the table, not which data set produced it. The checks would not detect a case in which the printed arm summaries came from different imputed data sets.

A third explanation is the GRIM flags on the biomarker rows, which are assay concentrations on a continuous NPQ scale and rank-transformed values, not integer item scores. The GRIM test does not apply to those rows, so the flags are treated as inapplicable rather than as evidence of a mismatch.

The model-based estimates reported in the Abstract and Results (the covariate-adjusted differences in GFAP and NfL change, with their confidence intervals and P values) cannot be reconstructed from the printed tables. Their CIs were compared only to the reported point estimates in the text, and no mixed-effects model was re-fitted.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic in Table 1: three contingency checks on arm-level counts and percentages, and three subgroup weighted-mean checks on the age, pure-tone average, and Mini-Mental State Examination rows. It does not cover the mixed-effects model, the intention-to-treat estimates, the per-protocol analyses, the multivariate three-level model, the exploratory pTau analyses, or the supplementary analyses of all 552 participants. Figures 1 to 3 and the supplementary tables were not available as numeric sources. The blood-biomarker assay data and the individual-level trial data were not available. The audit makes no claim about the validity of the trial, the intervention, or the biomarker interpretation. The overall verdict of REPRODUCED_CLEAN applies only to the six substantive checks listed above and is not a statement about the paper's conclusions.

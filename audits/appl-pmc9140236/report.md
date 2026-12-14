# Forensic Audit of Li et al. (PLoS One, 2022; PMC9140236)

## Target Work & Canonical Source Anchors

We audited "Oncologist phenotypes and associations with response to a machine learning-based intervention to increase advance care planning: Secondary analysis of a randomized clinical trial" by Eric Li, Christopher Manz, Manqing Liu, Jinbo Chen, Corey Chivers, Jennifer Braun, Lynn Mara Schuchter, Pallavi Kumar, Mitesh S. Patel, Lawrence N. Shulman, and Ravi B. Parikh (*PLoS One*, May 27, 2022; DOI `10.1371/journal.pone.0267012`; PMCID `PMC9140236`; ClinicalTrials.gov `NCT03984773`). Handling editor metadata lists Randall J. Kimple, with received date August 5, 2021, acceptance date March 29, 2022 (236-day turnaround), and publication date May 27, 2022.

All canonical records were anchored with SHA-256 checksums: NCBI E-utilities JATS XML (`pmc_pmc9140236`, SHA-256 `583c5c433bce20cbe763481b1102d60612ae1d06179cd726122e84ef70f94f76`), ClinicalTrials.gov APIv2 JSON (`ctgov_nct03984773`, SHA-256 `5f63f500e79a4b54a9d22ed33b01f9f02efab5218709cf0ff79eb2ed88d75c54`), PMC Open Data S3 supplement S3 Table DOCX (`pone.0267012.s005.docx`, SHA-256 `7b8ad15befe3b8d243b364f20430f8f8aa7f1ccbcd71e121424ff429b97da31f`, plus CC-BY-4.0 `word/document.xml` extracted at `sources/pone_0267012_s005_document.xml`), clinician CSV `pone.0267012.s006.csv` (42 rows, SHA-256 `f4dc126d167ea538709395034f4e436a79bed15569b60387155a0b067f8f62fc`), encounter CSV `pone.0267012.s007.csv` (26,059 rows, SHA-256 `55fddee34c1b9f36158dabd1944020985920f4f6dacb255b0e9ff711e2a3e1d2`), and peer-review response `pone.0267012.s008.docx` (SHA-256 `40507a6f492e4eb02241509e8097778bb65a4bc0fe666589307411b05a077dc5`).

![Arithmetic and logistic-regression discrepancies in Table 1 and S3 Table](diagrams/table_and_s3_discrepancies.svg)

## Audited Claims & Verbatim Quotes

In Table 1 (`pone.0267012.t001`, XML and `pone.0267012.t001.jpg`), under "Practice specialty" for "Overall (N = 42)", the table lists:

> "General Oncology 6 (66.7%) 0 (0%) 0 (0%) 6 (14.3%)"
> "Specialty Oncology 3 (33%) 5 (100%) 28 (100%) 36 (82%)"

In Results section `sec014` ("Clinician characteristics"), the prose instead states:

> "6 (14.3%) were general oncologists and 36 (86%) were specialty oncologists."

In S3 Table (`pone.0267012.s005.docx`, "Logistic regression at the patient-wedge level identifying clinician characteristics associated with increased likelihood of conducting an SIC"), under "Race" (reference category Black), the row for "Other" states:

> "Other 1.35 0.77 1.40 0.77"

Results section `sec011` specifies the model: "The logistic regression was conducted at the level of the patient-wedge with the outcome of SIC receipt." Methods sections `sec006` and `sec011` analyze 42 oncologist-APP dyads (from 78 clinicians in `NCT03984773`), 14,607 unique patients, and 26,059 encounters across pre-intervention and intervention periods using R version 3.6.0.

## Deterministic Forensic Verification

Two independent deterministic defects were confirmed alongside five clean control checks:

1. Table 1 contingency percentage mismatch (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Using `verify_contingency`, the 2-by-3 Practice specialty count matrix `[[6, 0, 0], [3, 5, 28]]` sums to `[6, 36]` row totals and `[9, 5, 28]` column totals (`N = 42`). Out of 42 clinicians, 36 equals `85.7143%` (which rounds to `86%` at integer precision, not `82%`). The reported percentages in the Overall column sum to `14.3% + 82% = 96.3%`, leaving a 3.7 percentage-point deficit despite zero missing observations.
2. S3 Table odds-ratio and CI contradiction (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): Evaluating `(OR = 1.35, 95% CI = [0.77, 1.40], P = 0.77)` with `verify_table_ratio_and_subgroup` (`mode="log_ratio_ci_midpoint"`) yields a geometric midpoint of `sqrt(0.77 * 1.40) = 1.038`. In log space, `ln(1.35) - ln(0.77) = 0.5615` whereas `ln(1.40) - ln(1.35) = 0.0364`, a 15.4-fold asymmetry (`asymmetry_z = 1.7215`). Under a Wald standard error derived from `(0.77, 1.40)` (`SE = 0.1525`), an odds ratio of 1.35 implies `p = 0.0491`, contradicting the published `P = 0.77`.
3. Clean verification controls: Re-running the complete-case multivariable logistic regression in `repro.py` across all 25,693 non-missing encounters (732 SIC events; 366 encounters excluded because clinician `AO` has `NA` for `PercentageNewPtsPerWeek`) reproduces Marital status `Other` (`OR = 1.3540`, CI `[1.11, 1.64]`, `p = 0.0020` vs published `1.35 [1.11, 1.64], P = 0.00`) and all other 26 non-discrepant rows (`REPRODUCED_CLEAN`). Spreadsheet forensics on `pone.0267012.s007.csv` (26,059 rows), subgroup mean/SD conservation on Table 1 Days in Clinic (`weighted_mean = 2.809` vs `2.81`; ANOVA SD `[1.1019, 1.1139]` vs `1.11`), ClinicalTrials.gov `NCT03984773` registration alignment (`-35` days pre-start, 78 clinicians disclosed in `sec006`), and review timeline chronology (`236` days) all pass cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

For Table 1, inspecting the published peer-review file `pone.0267012.s008.docx` (`ResponseToReviewers_PLOS.docx`, dated December 11, 2021) reveals the exact mechanism. Reviewer 2 wrote: "I think there may be an error in line 197 - I think that 82% may be miscalculated." The authors replied: "We thank the reviewer for pointing out this error. We have corrected line 206 to 86%." Results prose in `sec014` reflects `86%`, while Table 1 (`pone.0267012.t001` XML and `pone.0267012.t001.jpg`) retained the pre-revision `36 (82%)` cell.

For S3 Table, offline IRLS logistic regression with R-equivalent profile-likelihood confidence intervals (`confint()`) across `pone.0267012.s006.csv` and `pone.0267012.s007.csv` recovers every confidence bound and p-value to two decimal places: `Race = White` gives `OR = 1.0467` (`1.05`, 95% CI `0.85` to `1.29`, `p = 0.6660` vs published `0.67`), and `Race = Other` gives `OR = 1.0456` (`1.05`), profile-likelihood 95% CI `0.7737` to `1.4019` (`0.77` to `1.40`), and `p = 0.7682` (`0.77`). Meanwhile, `Marital status = Other` equals `1.3540` (`1.35`, CI `1.11` to `1.64`, `p = 0.0020`). Thus S3 Table retains the true confidence interval `(0.77, 1.40)` and true p-value (`0.77`) from `OR = 1.0456`, while displaying `1.35` (identical to the neighboring `Other` category under Marital status and `DaysinClinicPerWeek` below it) in the odds-ratio cell.

In addition, Results sections `sec016`–`sec018` describe per-class "Years in practice" medians (`8.42`, `5.26`, `7.43` years) as "mean [range]", whereas Table 1 correctly labels those exact figures as "Median [Min, Max]" and `pone.0267012.s006.csv` yields means of `16.78`, `8.47`, and `9.72` years.

## Falsification Checks & Alternative Explanations

We tested and excluded missing-data denominators, rounding tolerance, and asymmetric profile-likelihood CIs. First, Table 1 includes explicit "Missing" rows whenever clinicians have missing variables (`Percentage of New Patients Per Week`, `Hospice Enrollment`, `Inpatient death`, `Chemotherapy use`), and lists zero missing entries for Practice specialty; `pone.0267012.s006.csv` confirms zero missing specialty labels across all 42 clinicians (`6` General Onc, `36` specialists). Second, `36 / 44 = 81.82%` would round to `82%`, but Table 1 fixes the denominator at `N = 42` (`6 + 36 = 42`). Third, although binomial profile-likelihood CIs can be slightly asymmetric in small strata, exact profile-likelihood bounds for `Race = Other` around `OR = 1.0456` give `(0.77, 1.40)` and `p = 0.77`, ruling out `OR = 1.35` as a skewed CI around the upper bound. Across all 42 clinicians in `s006.csv` and `s007.csv`, pre-intervention and intervention SIC rates match identically (`0 / 42` differences exceeding 0.01 percentage points). External checks of NIH grant `K08CA263541` (PI Ravi B. Parikh, University of Pennsylvania) and all 37 references (32 PubMed PMIDs with zero retractions plus 5 verified Crossref records) revealed no integrity defects.

## Limitations & Scope of Verdict

Both confirmed defects represent localized numerical reporting and transcription errors rather than synthetic data generation or invalidated trial outcomes: the overall trial intervention effect (`NCT03984773`), clinician phenotype membership (`9`, `5`, and `28` clinicians matching `5,467`, `484`, and `8,656` total patients and `673`, `139`, and `1,883` high-risk patients in Table 2 and S2 Table), and primary phenotype difference-in-differences conclusions remain supported by the deposited datasets. Preprint comparison, independent figure-panel pixel digitization, and an internal automated funding-conflict API check (tested externally via NIH RePORTER instead) were outside the formal bundle check list.

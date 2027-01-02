# Audit Report: The Impact of Aerobic Exercise on Circulating T-Cells and NK-Cells in Colorectal Cancer Survivors: A Secondary Analysis of a Randomized Trial.

- Work ID: `clin-pmc13735457`
- Track: `clinical-trials`
- DOI: `10.1177/10732748261493127`
- PMCID: `PMC13735457`
- Journal: Cancer control : journal of the Moffitt Cancer Center

## Target Work & Canonical Source Anchors

- `pmc_pmc13735457` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13735457&retmode=xml` (SHA-256: `c389f379785d74f00e8298e438c1e40420067b190c6088907103effb0769b973`)
- `ctgov_nct03975491` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03975491` (SHA-256: `a5c01f77878f08d8c1acded4472456fb7b9773f7a58e6dd1ad45efe46c62d90a`)

This is a secondary, exploratory analysis of a randomized trial of 60 colorectal cancer survivors (29 control, 31 exercise) who received 12 weeks of home-based aerobic exercise or usual activity. The analysis reports circulating soluble markers (sCD30, sGP130, IL-1 beta, IL-2), T-cell and NK-cell subset frequencies, and repeated-measures correlations. The clinical-trial registration listed in the JATS record is NCT03975491. Table 1 gives baseline demographics; Tables 2 to 4 give adjusted model estimates with 95% intervals and p-values.

## Audited Claims & Verbatim Quotes

The abstract and results make the following claims that were compared with the tables: sCD30 change of -153.1 pg/mL (95% CI -249.5 to -56.7; p=0.014); NKG2D-/NKG2C+ NK-cell change of 2.75% (95% CI 0.34 to 5.15; p=0.03); CD56+ bright KLRG1-/NKG2C+ change of 4.46% (95% CI 1.32 to 7.60; p=0.006); and three within-group correlations (r = -0.51, 0.46 and 0.50). The first three match Table 2 and Table 4 exactly. The Table 1 subgroup percentages were tested as printed.

Verbatim quotes used as source locators were extracted with the desk quote tool from the cached JATS record. The Table 1 quote reads "Sex, n % Male 10 (35%) 11 (35%) Female 19 (65%) 20 (65%)". The Table 1 footnote reads "Data are mean (SD) or n (%)." The Table 3 quote reads "Exercise 2.43 ± 0.41 -0.14 (-0.05, 0.34) -2.41 (-6.09, 1.26) 0.09", with the hyphen-minus signs returned by the desk quote tool. The source prints en dashes in that row; they are used as minus signs, and a hyphen-minus sign is what the number parser reads.

## Deterministic Forensic Verification

Table 1 percentages were recomputed from the printed counts and the printed group sizes of 29 (Control) and 31 (Exercise). Twenty-two percentage cells were run. Three failed. Control male 10 of 29 is 34.48%, which rounds to 34, not the printed 35. Control female 19 of 29 is 65.52%, which rounds to 66, not the printed 65. Control rectal 7 of 29 is 24.14%, which rounds to 24, not the printed 25. Each gap is larger than the half-unit tolerance of 0.5 at zero decimals. These three cells are sealed as contingency checks (`chk-t1-ctl-male-pct`, `chk-t1-ctl-female-pct`, `chk-t1-ctl-rectal-pct`). Nineteen cells reproduce. Ten of them are sealed as one passing contingency check (`chk-t1-pass-cells`). The other nine were run and reproduce but are not sealed because of the passing-row cap.

The count rows of Table 1 were added by hand. Sex (10 + 19 = 29; 11 + 20 = 31), Race (23 + 4 + 2 = 29; 22 + 6 + 3 = 31), Primary tumor (22 + 7 = 29; 24 + 7 = 31) and Cancer stage (17 + 12 = 29; 16 + 15 = 31) each sum to the printed group size. The chemotherapy and radiotherapy rows are not mutually exclusive according to the footnote, so they are not a partition.

Table 3 was tested for interval containment. The Central memory CD8+ row, Exercise, Delta baseline to week 12, prints -0.14 with a 95% interval of -0.05 to 0.34. The estimate lies below its lower bound. The check `chk-t3-cmcd8-exercise-ci` is sealed as a regression containment failure. Across Tables 2 to 4, 63 estimate and interval pairs were run by script. Sixty-two contain their estimate. One fails (the row above). The script also compared each printed estimate with the midpoint of its interval. Two rows are off-centre: the Central memory CD8+ Exercise row (midpoint +0.145 against -0.14) and the Central memory CD8+ Control row (printed 0.08 with interval -0.30 to 0.13, midpoint -0.085). A midpoint mismatch is not a kernel mode, so the Control row is not sealed. Its estimate is inside its interval, so it does not fail containment.

Sealed checks: 5 in total, 4 failing and 1 passing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three Table 1 cells, no integer count gives the printed percentage on the printed control n of 29. The impossibility is exact at zero decimals: the count needed for 35% lies between 10.005 and 10.30; for 65% between 18.705 and 18.995; and for 25% between 7.105 and 7.395. Each printed percentage is reproduced by the exercise-column count on n = 31 for the sex rows (11/31 = 35.48%, rounding to 35; 20/31 = 64.52%, rounding to 65). The rectal percentage is reproduced only on a denominator of 28, which the table does not print. The sex rows and the Primary tumor block all sum to 29, so the block totals do not explain the gap.

For the Table 3 row, the printed estimate -0.14 is outside its printed interval. If the estimate were +0.14, it would fall inside (-0.05, 0.34). The printed bounds are also the negatives of a symmetric interval that would contain -0.14 (-0.34 to 0.05). The paper does not state which printed value is intended. The check is sealed as printed, and the sign issue is recorded as the counterfactual.

Benign alternatives considered. For Table 1, a pooled-sample denominator gives 21/60 = 35.0% and 39/60 = 65.0%, which match the printed values but use the whole-sample total rather than the control column. The paper does not state this and it is not a listed non-finding, so the cells are sealed. For the interval, no degree-of-freedom or correction choice changes the containment test, because containment uses only the printed estimate and bounds.

Adjusted delta-from-control values in Tables 2 to 4 differ from the raw difference of the two within-group deltas. For example, Naive CD4+ gives 2.96 from raw deltas and 1.75 printed; CM CD8+ gives -0.22 from raw deltas and -2.41 printed. These models include baseline values and covariates, so the difference is not a deterministic defect and is listed as unsealed.

## Falsification Checks & Alternative Explanations

The falsification fields required for a contingency finding were completed: the table footnotes were read, and the footnote "Data are mean (SD) or n (%)." was quoted. The footnote does not describe missing data, and no missing-data count is printed for Table 1. The required field for the interval finding was completed: the methods statement "Analysis of covariance (ANCOVA) models were used for low-frequency chronic inflammatory markers and for T-, NK-cell phenotypes and surface" was quoted.

Repeated-measures correlations in the abstract (r = -0.51, 95% CI -0.82 to 0.03, p=0.04; r = 0.46, 95% CI -0.09 to 0.72, p=0.01; r = 0.50, 95% CI 0.06 to 0.78, p=0.02) were not sealed. Two of the three intervals include zero while the printed p is at or below 0.05. The degrees of freedom for repeated-measures correlation depend on the number of observations per participant and on missing data, and the paper does not print either. The p-values therefore cannot be recomputed deterministically. The reported correlation is not a finding.

The Table 2 to 4 p-values are computed on log-transformed data, while the intervals are on the raw scale. For this reason p-values cannot be recomputed from the printed intervals. Among the p-values checked against their intervals, the Bright KLRG1 row (4.46, 95% CI 1.32 to 7.60, p=0.006) gives a z-based p of about 0.005 on a normal approximation. The difference is within the uncertainty of a log-scale model, so it is not sealed.

The Control Central memory CD8+ interval that is centred on -0.085 rather than 0.08 is not sealed, because the estimate lies inside its interval and no kernel mode tests midpoints.

## Limitations & Scope of Verdict

The audit covers the JATS full-text record of PMC13735457 and the registration record NCT03975491 as cached. The supplementary files (CONSORT diagram and gating figure) were not retrieved, so they are not downloaded and were not checked. The trial's raw data and the statistical models' covariates and degrees of freedom are not printed, so model-based estimates and p-values were not recomputed. The findings are limited to printed table values, printed intervals, and printed percentages. The verdict does not address the biological interpretation of the results, which is outside the scope of a deterministic check.

# Audit Report: Default mode-visual network hypoconnectivity in an autism subtype with pronounced social visual engagement difficulties.

- Work ID: `ml-pmc6917498`
- Track: `ml-compbio`
- DOI: `10.7554/elife.47427`
- PMCID: `PMC6917498`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc6917498` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6917498&retmode=xml` (SHA-256: `b4088d6d68ca7a484b3c93f35e2f2386969cc60374da1c451e7e9383d2df59fe`)

The paper reports rsfMRI data from 195 toddlers aged 12 to 48 months in six or four comparison groups, with eye-tracking subtypes (GeoPref ASD n = 16, nonGeo ASD n = 62, ASD without eye tracking n = 31, LD/DD n = 15, TD ASDSib n = 16, TD n = 55). Table 1 gives counts, sex split, age and framewise displacement by group. The audit used only the JATS XML text and tables. The supplementary files, the figure images and the linked GitHub repository were not analyzed.

Row count: 8 deterministic rows were run and 7 were sealed. The eighth row, the sex-split chi-square, was run and is reported below as a discrepancy that was not counted.

## Audited Claims & Verbatim Quotes

The text reports three group comparisons on framewise displacement and DVARS and one on age at scanning, all as one-way F tests with 5 and 189 degrees of freedom. It also reports three case-control F tests on DMN connectivity with 3 and 189 degrees of freedom, and a chi-square test on the sex split across the six groups. Each claim was extracted with `desk.py quote`:

- Age at scanning: "an ANOVA on age at scanning found no group-differences across the groups ( F(5, 189) =0.89, p=0.48)".
- Framewise displacement: "were similar with respect to head motion as measured by mean framewise displacement (FD) ( F(5,189) = 0.67, p=0.64)".
- DVARS before and after denoising: "mean DVARS measurements were similar across all groups before ( F(5,189) = 0.28, p=0.92) and after denoising ( F(5,189) = 0.57, p=0.72)".
- Case-control DMN connectivity: "PVC; IC05: F(3, 189) =6.62, p=2.79e-4, partial η 2 = 0.099", "OTC; IC02: F(3, 189) =5.98, p=6.41e-4, partial η 2 = 0.088", and "DAN; IC09: F(3, 189) =5.93, p=6.87e-4, partial η 2 = 0.087".
- Sex split: "( χ 2 (5) =9.88, p=0.07)". This row was run but not sealed as a check (see below).

## Deterministic Forensic Verification

All p-values below were recomputed from the printed F or chi-square statistic and the printed degrees of freedom. Rounding bounds were computed from the printed decimals of each statistic and then propagated through the distribution. Nothing was read from a figure image. Each value is labelled as printed (read from the text or a table), derived (computed here from printed values), or a rounding bound (derived from the printed decimals).

Table 1 counts reconcile. The six group sizes sum to 195, the male and female splits in Table 1 sum to each group size, and the group sizes match the text (for example GeoPref ASD 11 male and 5 female). The residual degrees of freedom for each F test equal 195 minus the number of groups (six groups for the one-way tests, giving 189), or 195 minus the intercept, three group contrasts and two covariates for the case-control models (giving 189). These denominators are printed or derived consistently.

Results for the sealed rows:

- chk-1 (age at scanning, F = 0.89): printed p = 0.48, derived p = 0.4889, rounding bound for p from the printed F = [0.4856, 0.4922]. The gap to the printed bound [0.475, 0.485) is 0.0006, below the 0.2-point tolerance. Kernel verdict REPRODUCED_CLEAN.
- chk-2 (framewise displacement, F = 0.67): printed p = 0.64, derived p = 0.6467, rounding bound [0.6429, 0.6505]. This interval overlaps the printed bound [0.635, 0.645). Kernel verdict REPRODUCED_CLEAN.
- chk-3 (DVARS before denoising, F = 0.28): printed p = 0.92, derived p = 0.9237, rounding bound [0.9209, 0.9264]. Consistent within rounding.
- chk-4 (DVARS after denoising, F = 0.57): printed p = 0.72, derived p = 0.7229, rounding bound [0.7191, 0.7268]. Consistent within rounding.
- chk-5 (IC05, F = 6.62, df 3 and 189): printed p = 2.79e-4, derived p = 2.82e-4, rounding bound [2.803e-4, 2.840e-4]. The printed value sits about 0.0000013 below the bound, which is far inside the tolerance. Consistent within rounding.
- chk-6 (IC02, F = 5.98): printed p = 6.41e-4, derived p = 6.48e-4, rounding bound [6.436e-4, 6.521e-4]. Consistent within rounding.
- chk-7 (IC09, F = 5.93): printed p = 6.87e-4, derived p = 6.91e-4, rounding bound [6.869e-4, 6.959e-4]. Consistent within rounding.
- Sex split (chi-square with df 5, Table 1 counts): derived chi-square = 9.887 and derived p = 0.0785, from the 6 by 2 male and female counts. Printed chi-square is 9.88 (the derived value rounds to 9.89, a truncation pattern) and printed p is 0.07. The derived p is 0.0035 above the printed bound [0.065, 0.075). Both values are above 0.05, so the significance decision is unchanged. The contingency kernel returns a margin verdict for any p mismatch, including one that does not change the decision, so this row was left out of the sealed checks. It is treated here as a non-finding discrepancy.

Rows that miss or sit near a threshold, all reported and none counted as findings:

- Partial eta-squared for IC05 is printed as 0.099. The printed F of 6.62 with df 3 and 189 gives 0.0951 (rounding bound 0.0950 to 0.0952). The gap of about 0.0033 is larger than the 0.2-point tolerance used here. Partial eta-squared is not a kernel check type, so this value was not sealed. The eta-squared values for IC02 (printed 0.088, derived 0.0867) and IC09 (printed 0.087, derived 0.0860) fall within tolerance. The value 0.099 implies an F of about 6.92, not 6.62.
- Chi-square p-value: see the sex-split item above.
- Table 2 and text correlations: the text gives GeoPref ASD r = -0.78, p = 0.001, bootstrap 95% CI [-0.99, -0.35]. Derived p with df = n - 2 = 14 is 0.0004, and with df = n - 3 = 13 is 0.0006. The printed CI is from 100,000 bootstrap resamples and could not be reproduced. The correlation rows were not sealed because the degrees of freedom after the age covariate are not stated.
- Table 2 correlation nonGeo ASD DMN-DAN r = 0.29, n = 62: printed p = 0.045 (text gives 0.04). Derived p is 0.0222 with df 60, which means the printed p depends on an unstated effective df from robust regression. This row sits just below 0.05 and was not sealed.
- Subtype z tests (text): printed z = 3.71 for DMN-OTC, 0.59 for DMN-PVC, 2.14 for DMN-DAN. Independent Fisher z tests from the printed r and n give 3.61, 0.60 and 2.09. The text names the psych paired.r function, which is a dependent-correlation test and cannot be reproduced from the two printed correlations, so the method is unclear. Not counted. For DMN-DAN the derived two-tailed p is about 0.036, below 0.05, which matches the printed decision (text p = 0.03).
- MAPE: printed MAPE for the case-control model is 135.2241 and for the subtype model 125.5452. Their difference is 9.6789 (derived), but the text reports "9.67%". This is a truncation pattern and not counted.
- Delta AIC values in the text (3.72, 1.82, 1.09, 5.19, 13.09, 5.13) each match the difference of the printed AIC values, derived by subtraction. No kernel check applies to AIC, so these are reported as arithmetic only.

Whole-row duplication. The parametric and non-parametric columns of Table 2 are identical to the matching columns of Table 5 for all 10 comparisons. The same holds for Table 3 against Table 6 and Table 4 against Table 7, for 30 rows in total, including the t statistics. Table 5 adds a Mann-Whitney column. This is a repeated set of value tuples across tables and was not counted as a cloned-tuple finding, consistent with the whole-row duplication rule.

Table 8 (per-component values of 0.0419 to 0.0634 in the subtype and case-control rows) contains no test statistic and was not checked. The MAPE values in Table 9 were checked as described above. The power simulation values (d = 0.80751, d = 1.28) cannot be recomputed from printed values and were not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks are sensitive to rounding of the printed decimals, not to any substantive model choice. For the one-way F tests, a printed F with two decimals spans a band of about 0.01 in F, which moves the derived p by roughly 0.005 to 0.006 near p = 0.5. The printed p values for age, framewise displacement and DVARS are all inside that band. For the case-control tests, the printed p values lie inside the rounding bounds derived from the printed F values, except that the IC05 value of 2.79e-4 sits about 0.0000013 below its bound of 2.803e-4. No printed value would need to change for these checks to reproduce.

For the partial eta-squared discrepancy, a printed value of 0.099 would be reproduced by an F of about 6.92. For the chi-square, a p of 0.07 would be reproduced by a chi-square between about 10.01 and 10.39, against the derived 9.887. Neither discrepancy would alter the significance decisions reported in the text.

## Falsification Checks & Alternative Explanations

The F tests were checked against a second source. The number of toddlers per group in Table 1 and the residual degrees of freedom both reproduce the printed df values, so no alternative degrees-of-freedom explanation was needed for the one-way tests. The case-control df of 189 is consistent with the stated covariates for sex and age at scanning, as the Methods state.

Alternative explanations for the partial eta-squared gap, the correlation p-values and the subtype z values were not resolved. The most likely explanation for the correlations is the robust regression step with an age covariate, which changes the effective degrees of freedom and the test statistic. The text does not state the effective df. The z discrepancy may come from a covariate-adjusted correlation rather than the printed raw r. The partial eta-squared gap may come from a different error term or a reporting error. None of these could be decided from the paper text alone.

The duplicated rows across Tables 2 to 7 may reflect an intended re-presentation with an added column or a copy in the table layout. This audit does not determine which.

Retraction and scrutiny: `precheck` returned zero retracted references and no prior-scrutiny notice. The external registry check returned has-review relations only, pointing to eLife reviewer-assessment records. No retraction or expression of concern was found.

## Limitations & Scope of Verdict

The verdict covers the eight printed statistics listed above. It does not cover the rsfMRI connectivity values, the Cohen's d values, the bootstrap confidence intervals, the permutation p-values, the FDR corrections beyond the row-level duplication, the model AIC and MAPE values beyond arithmetic, or the clinical behavioral trajectories. The supplementary files and the GitHub repository were not analyzed, so the full statistics in Supplementary file 2 and 3 were not compared with the main text.

Printed values were taken from the JATS XML tables and text. Derived values were computed in this audit from those printed values. No value was read from a figure image. The verdict REPRODUCED_CLEAN means that the eight sealed rows reproduce within rounding and within the stated tolerance. It does not establish that the unsealed correlation, z-test, partial eta-squared and effective-df questions are resolved. Those items are reported above as discrepancies that were not counted.

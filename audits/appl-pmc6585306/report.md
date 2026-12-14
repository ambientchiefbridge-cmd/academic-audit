# Audit Report: Feasibility of lung cancer prediction from low-dose CT scan and smoking factors using causal models.

- Work ID: `appl-pmc6585306`
- Track: `applied-econ`
- DOI: `10.1136/thoraxjnl-2018-212638`
- PMCID: `PMC6585306`
- Journal: Thorax

## Target Work & Canonical Source Anchors

The target is the 2019 Thorax original article by Raghu and co-authors on a lung cancer predictor built with probabilistic mixed graphical models (DOI `10.1136/thoraxjnl-2018-212638`, PMCID `PMC6585306`). The canonical source is the PMC JATS XML record listed above, whose SHA-256 digest is recorded in `source_snapshot.json`. The paper reports a training cohort of 92 subjects (50 lung cancer cases and 42 benign-nodule controls, Table 1A) and a validation cohort of 126 subjects (44 cases and 82 controls, Table 1B). The subject counts sum to 218, which matches the figure stated in the abstract; this sum is derived. The audited material is the printed content of Table 1 (the sex, current-smoker, nodule-type and summary rows with their printed P values) and Table 2 (the three retained predictors with printed coefficients, 95% confidence intervals and P values). The paper does not publish row-level data, so every recomputation below uses only printed counts and printed summary statistics. The supplementary tables S1 to S3 were not accessed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed P values attached to dichotomous comparisons in Table 1 and the printed interval and P value triples in Table 2. The Table 1 footnote states that two-sided P values were computed with a t-test for continuous variables and a chi-square test for categorical variables, and the Methods section gives the same description. Verbatim source text used in the bundle includes the training-cohort row "Nodule number, n (%)† 0.203 Solid 28 (56) 34 (81) Non-solid/mixed 22 (44) 8 (19)", the training sex row "Male, n (%) 25 (50) 28 (67) 0.162", the validation sex row "Male, n (%) 23 (52) 48 (59) 0.626", the Table 2 row "Number of nodules -0.203 (-0.325 to -0.081)", and the Methods sentence describing the test families. The row label "Nodule number, n (%)" sits above sub-rows labelled Solid and Non-solid/mixed, so the printed P value on that row is treated here as the P value for the solid versus non-solid comparison. That label mismatch is itself recorded in the limitations section.

## Deterministic Forensic Verification

Six checks were entered in `proof.json`, and all six reproduced. A seventh comparison, the training nodule-type row, was examined and left out of the checks for the reasons given below. For each contingency check the chi-square P value was recomputed in three variants, uncorrected Pearson, Yates-corrected and two-sided Fisher exact, and a printed P value was accepted when it matched any variant within the kernel tolerance. Counts for the female column and the non-smoker column were derived by subtraction from the printed totals. Denominators were confirmed because each printed percentage reproduces from its count and the derived denominator at zero decimal places.

| Check | Table cell | Printed P | Recomputed (uncorrected / Yates / Fisher) | Outcome |
|---|---|---|---|---|
| chk-1 | Training, male | 0.162 | 0.107 / 0.1616 / 0.139 | Reproduces under Yates |
| chk-2 | Training, current smoker | 0.111 | 0.071 / 0.1112 / 0.093 | Reproduces under Yates |
| not counted | Training, solid vs non-solid | 0.203 | 0.0110 / 0.0204 / 0.0142 | Not counted; row attribution unclear |
| chk-4 | Validation, male | 0.626 | 0.499 / 0.6259 / 0.573 | Reproduces under Yates |
| chk-5 | Validation, current smoker | below 0.001 | below 0.001 in all variants | Reproduces |

The training nodule-type cells are printed counts. Cancer cases show 28 solid and 22 non-solid, with percentages 56 and 44 on a denominator of 50. Benign controls show 34 solid and 8 non-solid, with percentages 81 and 19 on a denominator of 42. The three recomputed values are all below 0.05, while the printed value is 0.203. Because the printed P value sits on a row labelled "Nodule number" rather than on the solid or non-solid sub-rows, and Table 2 lists "Number of nodules" as a separate predictor, the printed P value may describe an unprinted nodule-count comparison. The comparison was therefore not entered as a check.

Table 2 was checked with the Wald relation between each printed coefficient, its printed 95% interval and its printed P value. The years-since-quit row (-0.178, interval -0.349 to -0.007, P 0.041) gives a derived standard error of 0.0872, a z of -2.04 and a Wald P of 0.0413. The nodule-count row (-0.203, interval -0.325 to -0.081, P 0.001) gives a derived standard error of 0.0622, a z of -3.26 and a Wald P of 0.0011. Both rows reproduce, and both were entered as regression checks.

Rounding bounds were computed for the Table 1 continuous-variable P values. Each printed mean and SD was varied over its last-digit half-unit, and the t statistic and P value were recomputed under Student and Welch variants. These bounds are derived and are not entered as checks because the t statistics are not printed. For training age (printed P 0.261) the derived range is 0.245 to 0.312 under Welch and 0.246 to 0.313 under Student, so the printed value lies inside both. For validation age (printed P 0.313) the Welch range is 0.310 to 0.316 and the Student range is 0.273 to 0.280, so only the Welch variant is consistent. For training years since quitting (printed P 0.020) the Student range is 0.017 to 0.018 and the Welch range is 0.020 to 0.022, so the printed value is consistent only with the lower edge of the Welch bound.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The uncounted discrepancy concerns the mapping from the printed training nodule-type counts to the printed P value. With the counts held fixed, no admissible variant returns 0.203. The printed percentages fix the denominators at 50 and 42, and the counts are integers, so rounding of the percentages cannot move the 2 by 2 table. The tolerance used for a P value match is 0.002 at three decimals. The nearest variant, Yates-corrected at 0.0204, differs from the printed value by about 0.18, which is roughly ninety times that tolerance.

To find what single change would be needed, the benign solid count was varied from 0 to 42 with the cancer row fixed, and the cancer solid count was varied from 0 to 50 with the benign row fixed, each under the Yates variant. A benign solid count of 17 gives a Yates P of 0.2025, which is near the printed value. That count would print as 40 percent rather than the printed 81 percent, so this change contradicts another printed value. A cancer solid count of 46 gives a Yates P of 0.209, which would print as 92 percent rather than the printed 56 percent. Neither counterfactual is consistent with the printed percentages, so the printed P value does not correspond to any single-cell change that keeps the printed percentages intact.

The validation-cohort analogue on the Table 1B nodule row prints P 0.981. The recomputed values for the 28 and 8 cancer counts and the 54 and 25 benign counts are 0.300 uncorrected, 0.416 Yates and 0.377 Fisher. That mismatch does not change the significance decision because all values are above 0.05. Both nodule rows therefore fail to reproduce from their sub-row counts in the same way, which is consistent with both printed P values belonging to a different variable, such as the nodule count, than the solid and non-solid split printed below them. The printed training P value of 0.203 also equals the magnitude of the printed Table 2 nodule-count coefficient, -0.203; this coincidence was noted and not interpreted.

## Falsification Checks & Alternative Explanations

The falsification questions for a decision-mismatch verdict were examined for the training nodule-type row. The comparison is bivariate, and the Methods describe only t-tests and chi-square tests, so no adjusted model is an alternative explanation for the printed P value. The footnote states that two-sided P values were used, and the recomputation is two-sided.

An exclusion alternative was tested. The footnote states that nodule type was unmeasured for 11 subjects, 8 of them with cancer. If those subjects were removed, the cancer denominator would be 42 and the benign denominator 39. Under those denominators the printed percentages 56 and 81 do not reproduce, since 28 of 42 is 67 percent and 34 of 39 is 87 percent. The printed percentages therefore favour the full denominators, and the exclusion alternative is not consistent with the printed table.

A different-variable alternative was also considered. The printed P value sits on a row labelled "Nodule number", while the printed sub-rows are solid and non-solid. If the P value belongs to an unprinted nodule-count comparison, the printed 2 by 2 table would not be the test it describes. This cannot be resolved from the printed material, because nodule-count data are not printed. Because this alternative cannot be excluded, and the validation row shows the same pattern, the discrepancy was not counted as a finding and the overall verdict is limited to the checks that reproduce.

Benign alternatives were considered for the Table 2 coefficients. The paper reports that the nodule-count and vessel-count coefficients were selected in all cross-validation rounds, but those selection frequencies do not bear on the printed P values, which were not recomputed from resampling output.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values and nothing else. Text statistics were not recomputed. These include the area under the ROC curve values, the bootstrap P values for pairwise AUC comparisons and the 28.3 percent sensitivity figure, because the underlying scores are not published. The validation statement that the LCCM score is at least 0.9 for 82 percent of cancer cases was read from the text and corresponds to 81.8 percent of the 44 cancer subjects, so the 0.9 threshold and the 82 percent figure are not contradicted by the printed cohort size; the per-subject scores are not published, so it was not entered as a check.

Several discrepancies were observed and not counted. First, the vessel-number row of Table 2 prints the interval 0.074 to 0.510 around a coefficient of 0.238, which is asymmetric. The Wald interval implied by the printed coefficient and printed P value of 0.009 would be about 0.059 to 0.417, and the printed interval implies a Wald P of about 0.032. The paper does not state an interval method, and a profile-likelihood interval would be asymmetric, so the mismatch is not counted. Second, the training row for years since quitting does not reproduce under the Student variant, but it does reproduce at the edge of the Welch bound. Third, the footnote on unmeasured nodule types reconciles to the validation counts of 36 and 79 but not to the training counts of 50 and 42, which the printed percentages also confirm. Fourth, the text value of 28.3 percent at a threshold of 0.609 is not an integer fraction of 82 validation subjects, where 23 of 82 is 28.05 percent and 24 of 82 is 29.27 percent, and the denominator used in the text is not stated.

The nodule-row discrepancy is reported as uncounted. It would only become a defect if the printed P values of 0.203 and 0.981 were shown to be the tests of the printed solid and non-solid counts, which the row labels do not state. The clean verdict covers the six checks listed above.

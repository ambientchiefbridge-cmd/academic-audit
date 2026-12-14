# Audit Report: Metabolic Dynamics and Prediction of Gestational Age and Time to Delivery in Pregnant Women.

- Work ID: `ml-pmc7327522`
- Track: `ml-compbio`
- DOI: `10.1016/j.cell.2020.05.002`
- PMCID: `PMC7327522`
- Journal: Cell

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, `pmc_pmc7327522` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7327522&retmode=xml` (SHA-256: `12e341be2d9a68114e9c4f8fe0c9f0c4c794fbf438fce9d5955122ba927109b3`). The paper describes a single-center Danish normal-pregnancy cohort with weekly plasma sampling and untargeted LC-MS metabolomics. The discovery cohort has N = 21 women (n = 507 samples), test set 1 has N = 9 (n = 245 samples), and test set 2 has N = 8 (n = 32 samples). The printed total of 784 samples matches the sum of the three cohort sample counts (507 + 245 + 32 = 784, derived). Of 9,651 metabolic features, the paper reports 4,995 altered during pregnancy or the postpartum period. A five-metabolite linear model predicts gestational age from ultrasound-dated gestational age, with printed correlation coefficients R of 0.92, 0.89, and 0.91 across the three evaluations.

The journal metadata record no received, accepted, or published dates, so no publication-timeline check was run. The audit was limited to the printed tables, the printed inferential statistics, and the text of the results and methods sections. The raw spectra are deposited at Metabolomics Workbench (Project ID PR000918), and those files were not retrieved for this audit.

## Audited Claims & Verbatim Quotes

The first audited claim is the discovery-cohort fit of the 42-feature model. The paper states: "with a Pearson correlation coefficient (R) of 0.96 (R 2 = 0.93, p < 1 X 10 -100 , root mean squared error [RMSE]= 2.49)", and separately "In the cross-validation test of 507 samples in the discovery cohort". The second audited claim is the independent-validation fit: "the model yielded a similar R of 0.95 (R 2 = 0.91, p < 1 X 10 -100 , RMSE = 2.76, test set 1)", with "test set 1, samples n = 245, subjects N = 9" stated in the methods. The methods sentence describing the correlation statistic reads: "A linear fitting from the two above evaluations were performed, between the predicted value and the actual values, with Pearson correlation coefficient (R),".

The third audited item is a Table 1 row. The table lists "Birth weight, grams 3,638 ± 500 3,803 ± 662 3,362 ± 493", with the footnote "Values are means (SDs) or numbers (percentages)." The table also lists the cohort sizes N = 21, N = 9, and N = 8. Two further printed statements were examined but not counted as checks: "4,995 features (51.7%)" and "R 2 = 0.85, p = 8e-222" for the five-metabolite cross-validation. Both are discussed under the falsification section below.

## Deterministic Forensic Verification

Three checks were run with the repository kernels, and each returned REPRODUCED_CLEAN.

Check chk-1 (`nhst`, test type r) takes the printed R = 0.96 with df = 505 (n = 507 minus 2), and the printed bound p < 1e-100. The recomputed two-sided p is 2.4e-281 (t = 77.05, derived), which satisfies the bound.

Check chk-2 (`nhst`, test type r) takes the printed R = 0.95 with df = 243 (n = 245 minus 2), and the printed bound p < 1e-100. The recomputed two-sided p is 7.8e-125 (t = 47.43, derived), which satisfies the bound.

Check chk-3 (`grimmer`) takes the printed test set 1 birth-weight cell, mean 3,803 and SD 662 with n = 9, treating the variable as integer grams. The kernel found a feasible integer dataset: the witness has sum 34,223 and sum of squares 133,635,517, giving an exact SD of 661.500021 (derived), which rounds to the printed 662. The closest feasible SD is 661.5, so the printed value sits at the edge of the feasible interval. It is feasible and was not counted as a defect.

Values are classified as follows. Printed values are R, R 2, p bounds, n, cohort sizes, means, SDs, feature counts, and percentages. Derived values are degrees of freedom, t statistics, recomputed p-values, rounding intervals, and the GRIMMER witness. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes which printed numbers enter each check. No counterfactual value is asserted, because no check was counted as a finding.

Rounding sensitivity was computed for the printed R values, treating each as rounded to two decimals, so R lies in [R - 0.005, R + 0.005). For the discovery fit (R = 0.96, n = 507), the recomputed p ranges from 1.0e-295 to 1.0e-268 (derived). For the test set 1 fit (R = 0.95, n = 245), it ranges from 2.9e-130 to 6.2e-120 (derived). In both cases the whole interval satisfies p < 1e-100, so the printed bounds are not sensitive to rounding. The printed R-squared values are also feasible under R rounding: R = 0.96 admits R 2 in [0.912, 0.931), which contains 0.93, and R = 0.95 admits R 2 in [0.893, 0.912), which contains 0.91 (derived).

The sample counts add up. The three cohort counts sum to 784, matching the printed total, and the subject counts sum to 38 (21 + 9 + 8, derived).

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the required `methods_quote` field. The methods sentence for chk-1 and chk-2 is the Pearson-correlation sentence quoted above. The methods field for chk-3 is the Table 1 footnote.

Four discrepancies were observed but are not counted, under the audit rules for sub-threshold or decision-neutral mismatches.

First, the five-metabolite cross-validation reports R = 0.92 and p = 8e-222 at n = 507. Recomputation gives p = 1.4e-207 (derived). Over the rounding interval for R, the recomputed p ranges from 2.3e-214 to 3.3e-201 (derived), and a printed p of 8e-222 would correspond to n of about 542 (derived). Both values are far below 0.05, so the significance decision is unchanged.

Second, the five-metabolite test set 1 reports R = 0.89 and p = 8e-93 at n = 245. Recomputation gives p = 7.6e-85 (derived), with a rounding range of 3.6e-87 to 1.2e-82 (derived). A printed p of 8e-93 would correspond to n of about 269 (derived). The decision is unchanged.

Third, the paper states "4,995 features (51.7%)". The exact ratio is 4,995 / 9,651 = 51.756 percent (derived), which rounds to 51.8. The printed 51.7 misses that rounding by 0.006 percentage points, well under the 0.2-point threshold.

Fourth, the repository `nhst` kernel tests "=" p-values against a fixed decimal tolerance. At p_decimals = 3, any p below 0.0005 is treated as consistent, so the kernel cannot resolve the exponent discrepancies above. Those were checked separately on a log scale with arbitrary-precision arithmetic.

Two benign explanations were considered for the p-value gaps. The first is a different degrees-of-freedom convention, since the paper does not state how the 507 repeated samples from 21 women were treated; the correlations appear to treat samples as independent, which would make p-values smaller than a subject-level test would give. The second is outlier handling, since the figure legend notes two excluded validation samples. Neither explanation was tested numerically, because the raw data were not retrieved.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the three checks above: two printed correlation p-value bounds and one birth-weight mean-and-SD feasibility test. It does not assess the lasso feature selection, the RMSE values, the AUROC values, the logistic models, or the pathway analyses, since those require the raw metabolomics data. The supplementary tables and figure images were not read, and no figure value was used.

The printed p-values for the cross-validation and test set 1 five-metabolite fits differ from recomputed values, as described above. They are recorded here and were not counted. The verdict makes no statement about the predictive validity of the model, the biological interpretation, or the clinical application discussed in the paper. The verdict is limited to whether the printed numbers reproduce under the stated deterministic checks.

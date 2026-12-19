# Audit Report: Students' intentions to truthfully declare generative AI use in higher education assessment: a cross-sectional SEM study integrating deterrence theory and the theory of planned behavior

- Work ID: `educ-pmc13785289`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1986227`
- PMCID: `PMC13785289`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC13785289, recorded in the source snapshot with the SHA-256 shown in the anchor list. The paper reports a cross-sectional survey of 466 currently enrolled university students in China, recruited through the Credamo platform, analysed with structural equation modeling and 5,000 bootstrap resamples. It contains eight tables: the construct definitions (Table 1), the demographic breakdown (Table 2), the measurement reliability and validity statistics (Table 3), the Fornell-Larcker matrix (Table 4), the heterotrait-monotrait matrix (Table 5), the fit indices for the measurement and structural models (Table 6), the structural path tests (Table 7), and the bootstrap indirect associations (Table 8).

![Mechanism diagram](diagrams/mechanism.svg)

The precheck returned no retraction, expression of concern, PubPeer or public-scrutiny notice, no linked preprint, and no newer published version. Two metadata values disagree and are recorded here without being counted as findings: the scaffold lists a publication date of 2026-01-01, while the JATS editorial metadata returned by precheck lists a received date of 2026-09-02, an accepted date of 2026-10-26, and a published date of 2026-11-06.

## Audited Claims & Verbatim Quotes

The audited claims are the printed fit indices (RMSEA 0.042 for the measurement model and 0.061 for the structural model), the eleven structural path rows of Table 7 (unstandardized B, standard error, and critical ratio), the eight indirect-association rows of Table 8 (point estimate, bootstrap standard error, and Z), and the four demographic blocks of Table 2 (counts and percentages). The fourth audited object is the eight-construct correlation matrix assembled from the Table 4 off-diagonal entries with a unit diagonal.

The Methods sentence that anchors the SEM checks reads: "Structural equation modeling (SEM) was employed to test the hypothesized relationships, and 5,000 bootstrap resamples were used to estimate confidence intervals for indirect associations." The Table 7 footnote states that "The 95% confidence intervals refer to unstandardized direct associations (B)." The Table 2 denominator checks anchor on the Methods sentence "A total of 466 valid questionnaires were obtained."

## Deterministic Forensic Verification

Twenty-six kernel rows were run and twenty-six were sealed. The substantive rows are two clinical_psych_algebra checks (sem_cfa_fit_consistency for the measurement and structural RMSEA), eleven regression_consistency checks for the Table 7 paths, eight regression_consistency checks for the Table 8 indirect rows, four supplement_conservation denominator checks for Table 2, and one correlation_matrix_forensics psd_feasibility check for Table 4. All twenty-six returned REPRODUCED_CLEAN at the time of sealing.

For Table 2, every sibling block was run: gender (212 + 254 = 466), education level (21 + 343 + 92 + 10 = 466), discipline (121 + 94 + 81 + 54 + 43 + 73 = 466), and year (76 + 148 + 135 + 99 + 8 = 466). Each block sums to the printed N, and each printed percentage reproduces as count divided by 466 at two decimals. No block failed, so no sibling failure is omitted.

For Table 7, the derived critical ratio is B divided by S.E. The printed C.R. lies inside the rounding bounds implied by the three-decimal B and S.E. for all eleven rows. The rows closest to a bound are H6a (printed 9.208, derived 9.232, bounds 9.206 to 9.258; printed value is 0.002 above the lower bound), H7a (printed 8.101, derived 8.075, bounds 8.047 to 8.104; printed value is 0.003 below the upper bound), H4a (printed 7.49, derived 7.542, bounds 7.483 to 7.601; printed value is 0.007 above the lower bound), and H6b (printed 8.89, derived 8.876, bounds 8.852 to 8.899; printed value is 0.009 below the upper bound). H2 (printed 4.277, derived 4.245, bounds 4.196 to 4.295) is inside the bounds with a margin of 0.018 at the upper edge. None of these sits outside its bounds.

For Table 8, the printed Z equals the printed point estimate divided by the printed bootstrap S.E. for all eight rows. ATTIE2 is the row nearest a boundary on the product side: the product of the Table 7 coefficients for NSS to ATT (-0.344) and ATT to INT (0.737) is -0.2535, with bounds of -0.2537 to -0.2533, and the printed -0.254 lies inside those bounds. The four PBC rows and the other ATT rows reproduce their printed point estimates to three decimals when the Table 7 B values are multiplied (ATTIE1 0.4002 printed 0.400; ATTIE3 -1.3200 printed -1.320; ATTIE4 0.9463 printed 0.946; PBCIE1 0.1209 printed 0.121; PBCIE2 -0.1191 printed -0.119; PBCIE3 -0.4322 printed -0.432; PBCIE4 0.3092 printed 0.309). These product checks are hand computed and are not sealed as kernel rows, because no kernel mode for a product of two Table 7 coefficients exists.

Several further rows were recomputed by hand and are not sealed as kernel rows. The composite reliability values in Table 3 were recomputed from the printed standardized loadings for all eight constructs; the derived values are 0.869 (NDC), 0.925 (NSS), 0.894 (IIC), 0.933 (ISS), 0.886 (ATT), 0.949 (INT), 0.926 (PBC), and 0.880 (SN), each matching the printed value at three decimals. The average variance extracted values reproduce the same way, for example 0.690 for NDC and 0.823 for INT. The seventeen loading z-values (estimate divided by S.E.) in Table 3 all fall inside their rounding bounds. The square roots of AVE on the Table 4 diagonal reproduce the printed diagonal entries (for example sqrt(0.723) = 0.850 for ATT). The chi-square to degrees-of-freedom ratios in Table 6 reproduce (445.328 / 247 = 1.803; 689.792 / 254 = 2.716). Cronbach alpha values and the heterotrait-monotrait matrix could not be recomputed, because the paper does not print inter-item correlations.

The discrepancies below were observed and are recorded here without a kernel verdict. First, the Fornell-Larcker criterion is not met for the ATT and INT pair: the printed correlation of 0.857 in Table 4 exceeds the square root of the ATT AVE, 0.850. The paper states this exception in its Results section and reports an HTMT of 0.856 for the same pair in Table 5. The paper states an HTMT threshold of 0.90 and cites a conservative 0.85 guideline; the printed HTMT of 0.856 is below 0.90 and above 0.85. This is a discriminant-validity judgment that the authors disclose, not a numerical kernel failure, so it is not sealed. Second, four standardized path coefficients have absolute values above 1 (IIC to ATT -2.175, IIC to PBC -2.154, ISS to ATT 1.916, ISS to PBC 1.892). The paper attributes these to shared predictor variance and reports VIFs of 9.08 (IIC) and 10.20 (ISS) and an ISS to IIC structural correlation of 0.878. The VIFs cannot be recomputed from the printed data, because only one off-diagonal entry of the four-predictor correlation matrix is printed. Third, the metadata dates listed in the anchor section above.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram in this bundle shows the hypothesized paths as printed in Table 7 and Table 8: the four deterrence predictors (NDC, NSS, IIC, ISS) feed attitude (ATT) and perceived behavioral control (PBC), which together with subjective norm (SN) feed intention (INT). The diagram states no quantity that was not printed in the paper.

For each Table 7 row, the rounding bounds were computed from the three-decimal B and S.E. The printed C.R. would have to lie outside those bounds for a row to fail. For H4a, the printed C.R. of 7.49 would fail only if it were below 7.483 or above 7.601. For H6a, the printed 9.208 would fail only if it were below 9.206 or above 9.258. These bounds are computed from the printed precision, so the statement that a row would flag is a derived statement and not an assertion about the paper's data.

For the Table 8 Z values, the printed Z would fail for ATTIE2 only if it were outside the interval from -1.586 to -1.570, which is the range implied by the printed point estimate and bootstrap S.E. at their rounding precision. For the Table 4 correlation matrix, the matrix is positive semi-definite at the printed three-decimal precision, so no counterfactual revision of any single off-diagonal entry is required for the matrix to remain feasible under this check. No counterfactual value is required for any row that was sealed as REPRODUCED_CLEAN.

The RMSEA sensitivity was tested under both common denominators. Using N minus one, the measurement RMSEA is 0.04155 and the structural RMSEA is 0.06074. Using N, the values are 0.04151 and 0.06068. Both variants round to the printed 0.042 and 0.061, so the denominator choice does not change either verdict.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the path rows is that the printed C.R. was computed from the bootstrap standard error rather than the Wald standard error. The table labels the column C.R., and the Wald interpretation reproduces every row, so the reading used for sealing is the Wald one. The bootstrap confidence intervals in Table 7 are reported for B and contain the printed B in all eleven rows under both the bias-corrected and the percentile method, so no row fails containment either.

The second alternative explanation for the Table 8 rows is a Sobel-style standard error. Under the printed Z, the rows are consistent with the printed bootstrap standard errors. A Sobel standard error would generally differ from the bootstrap standard error, so the Z values here are not evidence for either method on their own. The point estimates reproduce as products of the Table 7 coefficients, which supports the reading that the indirect rows were built from those coefficients.

The third alternative explanation concerns the Table 2 denominators. The sums to 466 could be reached under a different denominator only if the paper excludes some respondents. The Methods text states that all 466 participants answered all items with no missing responses, so no exclusion is disclosed and none is assumed. Under this statement, the denominator reading is the only one consistent with the printed counts.

The fourth alternative explanation concerns the path sign reading in the Supported column of Table 7. Four rows (H5a, H5b, H7a, H7b) are marked No. The printed signs of these coefficients are negative for H5a and H5b and positive for H7a and H7b, which is opposite to the directions the paper states in its hypotheses. The Supported column is therefore consistent with the printed coefficients and does not conflict with them.

## Limitations & Scope of Verdict

The verdict covers only the printed numerical content of the paper's tables and the text sentences that restate them. The raw survey data were not available to the audit, so the reproduction checks test internal arithmetic of the published output and do not test the underlying data. The paper's sample is a non-probability, opt-in online sample from one platform in one country, and nothing in the audit addresses representativeness, measurement invariance across groups, or the validity of the structural model specification.

The precheck identified one supplement file. That supplement was not read in this audit, so the audit does not cover any supplementary tables, item wordings, or robustness analyses it may contain. The precheck also reported a rate-limited citation check, so references were not verified against external registries in this run.

The REPRODUCED_CLEAN verdict is scoped to the twenty-six sealed rows and to the hand-computed rows listed above. It does not state that the hypotheses are supported by the data, does not endorse the causal reading of a cross-sectional SEM, and does not evaluate the discriminant-validity exception the authors disclose. The verdict is a statement about arithmetic reproducibility of the published output at its printed precision.

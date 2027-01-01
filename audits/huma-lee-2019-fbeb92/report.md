# Audit Report: Affective variables and informal digital learning of English: Keys to willingness to communicate in a second language

- Work ID: `huma-lee-2019-fbeb92`
- Track: `humanities`
- DOI: `10.14742/ajet.5177`
- PMCID: ``
- Journal: Australasian Journal of Educational Technology, 2019, 35(5)

## Target Work & Canonical Source Anchors

The audited source is the open-access PDF `pdf_huma-lee-2019-fbeb92` (`oa_pdf`), retrieved from `https://ajet.org.au/index.php/AJET/article/download/5177/1593` (SHA-256: `526eac20d57cb4539fe1311c4f14029ce4dd0963f1b4b8036d99c09270705e05`). The PDF has 15 pages and about 9,430 words. The first-page title and authors match the cached work record.

The study is a questionnaire survey of 183 English-major undergraduate and graduate students at one Indonesian state university (Participants and context, page 4). It reports Pearson correlations among seven variables (Table 2, page 6), a linear regression of willingness to communicate (L2 WTC) on six predictors (Table 3, page 6), and a hierarchical regression with four demographic variables added as a first block (Table 4, page 7). Tables were read from the PDF text layer. No supplementary file, raw data, or registry record was retrieved, so every check uses only the printed numbers.

## Audited Claims & Verbatim Quotes

- Participants paragraph (page 4): "111 students (60.7%) had been studying English for more than 10 years, 50 students (27.2%) for 6 to 9 years, and 22 students (12.1%) for less than 5 years." The same paragraph gives "37 males (20.2%) and 146 females (79.8%)" and "17 first year (9.3%), 41 second year (22.4%), 41 third year (22.4%), 24 fourth year (13.1%), and 60 graduate students (32.8%)".
- Table 3 note (page 6): "n = 183; R2 = .63; Adjusted R2 = .38; F (6, 176) = 19.36, p < 0.001".
- Results text (page 6): "approximately 38% of the variability of the L2 WTC score (Adjusted R2) was explained by PIA, grit, self-confidence, and motivation."
- Table 3 coefficient rows (page 6): "RIA -0.06 0.07 -0.07 -0.92 ns", "PIA 0.19 0.06 0.24 3.01 **", "Grit 0.27 0.08 0.23 3.52 **", "Motivation 0.22 0.10 0.15 2.16 *", "Confidence 0.27 0.09 0.22 2.86 **", "Anxiety -0.07 0.05 -0.10 -1.41 ns".
- Table 2 correlation rows (page 6), including "RIA 1 0.62** 0.25** 0.22** 0.25** -0.25** 0.25**" and "Anxiety 1 -0.41**".
- Table 1 descriptives (page 5): means and SDs for RIA (3.20, 0.71), PIA (2.48, 0.77), grit (3.27, 0.52), motivation (4.15, 0.42), self-confidence (3.95, 0.51), anxiety (3.07, 0.85), and L2 WTC (4.03, 0.62). These SDs were used to convert the Table 3 coefficients to standardized betas.

## Deterministic Forensic Verification

The bundle seals 12 checks: 10 REPRODUCED_CLEAN and 2 FINDING_CONFIRMED. Each check ran through the kernel by script after the final edit.

Two printed statistics do not reproduce.

1. Table 3 R2 (`chk-table3-r2-ols`, correlation_matrix_forensics, ols_reconstruction). Using the Table 2 correlations among the six predictors and with L2 WTC, with n = 183 and two-decimal rounding, the reconstructed R2 is 0.405, with a feasible interval of 0.391 to 0.421 across the rounding bounds (derived). The printed standardized betas (-0.07, 0.24, 0.23, 0.15, 0.22, -0.10) reproduce within their bounds, so the failure is in R2 alone. The sum of each printed beta times its zero-order correlation is 0.401 (derived). The printed R2 of .63 lies outside the feasible interval.

2. Years of English study (`chk-years-of-study-pct`, contingency). The counts 111, 50 and 22 sum to 183. The exact percentages are 60.656%, 27.322% and 12.022% (derived). The printed 60.7 matches. The printed 27.2 and 12.1 do not: they are 0.122 and 0.078 points from the exact values, and each printed value differs from the correct one in its last digit.

The remaining checks reproduce. Each Table 3 coefficient row (`chk-t3-ria`, `chk-t3-pia`, `chk-t3-grit`, `chk-t3-motivation`, `chk-t3-confidence`, `chk-t3-anxiety`) satisfies B/SE = t within the rounding bounds, with feasible |t| ranges of 0.733 to 1.000 for RIA, 2.846 to 3.545 for PIA, 3.118 to 3.667 for grit, 2.048 to 2.368 for motivation, 2.789 to 3.235 for self-confidence and 1.182 to 1.667 for anxiety (derived). The Table 3 F test (`chk-table3-f-test`) gives p far below 0.001. The Table 2 matrix is positive semi-definite within rounding (`chk-table2-psd`; minimum eigenvalue 0.335, derived). The sex counts (`chk-sex-counts`) and academic-year counts (`chk-academic-year-counts`) reproduce at one decimal.

Rows run and counted after the final edit: Table 3 coefficient rows, 6 of 6 run and 6 passed; Table 3 F test, 1 run and 1 passed; Table 2 correlation matrix, 1 run and 1 passed; Table 2 and Table 3 reconstruction, 1 run and 1 failed; participant-count checks, 3 run (covering 10 cells: 2 sex, 3 years of study, 5 academic year), 2 passed and 1 failed. Table 4 was not sealed (see below).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Value that reproduces the printed table. For Table 3, an R2 of about 0.40 reproduces the printed adjusted R2 of .38 at n = 183 with six predictors (derived, R2 about 0.400), the printed F(6, 176) = 19.36 (derived, R2 about 0.398), and the reconstruction from the correlations (0.405 point, 0.391 to 0.421 interval). A printed R2 of 0.63 would have produced F(6, 176) about 49.9 and adjusted R2 about 0.617 (derived). The square root of 0.398 is 0.631 (derived), so .63 matches the multiple correlation R. The likely source is that R was printed under the label R2.

For the years-of-study percentages, the values that reproduce the counts at one decimal are 27.3 and 12.0. No single denominator reproduces all three printed percentages. The denominator 182 reproduces 12.1 but gives 60.99 for 111 and 27.47 for 50. The denominator 184 reproduces 27.2 but gives 60.33 for 111 and 11.96 for 22. Largest-remainder rounding to 100.0 gives 60.7, 27.3 and 12.0, which also differs from the printed 27.2 and 12.1.

Sensitivity. The R2 conclusion holds at every point in the rounding box: the largest R2 in the feasible interval is 0.421, still well below 0.63. The standardized betas reconstructed from the printed B values and the Table 1 SDs (for example PIA 0.19 x 0.77 / 0.62 = 0.236 against printed 0.24; grit 0.27 x 0.52 / 0.62 = 0.227 against printed 0.23) also agree with the printed betas, so the regression coefficients are consistent with the printed correlations.

## Falsification Checks & Alternative Explanations

For the R2 finding, the benign explanations considered were: (a) rounding of the correlations, betas or R2, which the kernel tests across the full rounding box and which does not reach 0.63; (b) standardized versus unstandardized betas, where the printed values are standardized and match the correlation-based reconstruction; (c) a different R2 definition, where the printed adjusted R2 of .38 and F of 19.36 both correspond to R2 about 0.40 rather than 0.63; (d) a different model, where Table 4 Model 2 prints R2 = 0.42 for a model that contains the same six predictors plus four demographic variables on the same n = 183 sample. Because R2 cannot decrease when predictors are added to the same sample, a six-predictor R2 of 0.63 is inconsistent with that printed 0.42 (derived). One further reading, (e), reproduces the number but not the label: .63 equals the multiple correlation R (square root of 0.398 is 0.631, derived). The paper prints it as R2 and does not describe it as R, so the printed R2 remains inconsistent with the table.

For the years-of-study finding, the benign explanations considered were: (a) a different denominator: 111 fits only 183 (derived, 182.7 to 183.0), 50 fits only 184 and 22 fits only 182, so no single denominator reproduces all three printed percentages; (b) largest-remainder rounding, which gives 27.3 and 12.0; (c) missing data or a subgroup, which is not indicated because the three counts sum to the printed total of 183 and the paragraph states the total; (d) a footnote, none is printed for this count. The discrepancy is small in size and does not change the comparison the paper draws.

Not sealed, with reasons. Table 4 Model 2 stars: Table 4 prints B and SE but no t. The feasible t range for PIA is 2.20 to 2.69 (derived), and p < 0.01 at df 172 requires |t| of about 2.61 or more, so the printed two-star mark is not excluded. For grit (feasible t 3.00 to 3.53, derived) the two-star mark is consistent. For motivation (feasible t 1.95 to 2.26) and self-confidence (2.33 to 2.68) the one-star mark needs p between .01 and .05 and is also consistent with rounding (derived). Table 4 Model 2 anxiety beta -0.12: B = -0.08 multiplied by the Table 1 SDs (0.85 / 0.62) gives -0.110 (derived), with a feasible range of 0.101 to 0.118 that overlaps the printed interval 0.115 to 0.125; this is inside rounding and is not sealed. Table 4 Model 1 R2 = 0.09 and the change of 0.33: the demographic block has no printed SD for age or gender, so Model 1 betas cannot be reconstructed, and the change equals 0.42 minus 0.09 by arithmetic only. Text correlations (r = 0.25, 0.44, 0.44, 0.42, 0.49, -0.41) match Table 2 by hand; no text-to-table check was sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of this PDF, read from its text layer. It does not cover the raw questionnaire responses, the SPSS output, or any supplementary material, none of which was retrieved. The R2 reconstruction assumes that the Table 3 betas come from ordinary least squares on the printed correlations, which is how the paper describes its regression. The reconstruction is exact only up to the two-decimal rounding of the correlations, and a typo in one printed correlation would move it; the full rounding box was tested. Table 4's demographic block cannot be reconstructed from the printed numbers. The two sealed findings concern printed statistics only. Neither changes the significance pattern of the predictors in Table 3, and the paper's stated conclusions on which predictors of L2 WTC are significant reproduce from the printed coefficients, standard errors and t values.

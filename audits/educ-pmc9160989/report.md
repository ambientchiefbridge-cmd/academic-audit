# Audit Report: Self-Efficacy and Emotion Regulation as Predictors of Teacher Burnout Among English as a Foreign Language Teachers: A Structural Equation Modeling Approach

- Work ID: `educ-pmc9160989`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.900417`
- PMCID: `PMC9160989`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9160989` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9160989&retmode=xml` (SHA-256: `be7db6fc2fb155b12bbdbe114fab56a61cf05015cfca47f7871609b0475cdfa5`)

The study is a cross-sectional online survey of 174 English teachers in China, recruited by convenience sampling. Three scales were administered: the Teachers' Sense of Efficacy Scale, the educator version of the Maslach Burnout Inventory, and the Gross and John emotion regulation questionnaire. The authors ran confirmatory factor analyses (CFA) on each latent construct (Table 1), then a structural equation model with teacher self-efficacy and emotion regulation predicting burnout (Table 3). The analysis used SPSS AMOS 20. The cached JATS XML carries a published date of 2022-01-01 and no received or accepted dates. The raw data are not deposited; the Data Availability statement says they will be provided on request.

## Audited Claims & Verbatim Quotes

Claim 1, measurement fit (Results): "The models demonstrated good fit (see Table 1)." The Data Analysis section states the acceptance rule as "RMSEA < 0.06 (Hu and Bentler, 1999)".

Claim 2, Table 1 (CFA of the three latent constructs). Printed rows: self-efficacy 47.85, 24, 1.99, 0.95, 0.94, 0.05; emotion regulation 12.62, 7, 1.80, 0.97, 0.96, 0.04; burnout 8.78, 5, 1.75, 0.99, 0.98, 0.02. Column headers are chi2, Df, chi2/df, CFI, TLI and RMSEA.

Claim 3, sample size. The Method section reports "a total number of 174 English teachers", with 68 male and 106 female respondents. The structural results report delta chi2 (1, N = 174).

Claim 4, structural tests (Results). Delta chi2 values of 4.37 (model A1) and 5.36 (model A2), each with one degree of freedom, are reported as significant at p < 0.05.

## Deterministic Forensic Verification

Rows run: 3 RMSEA recomputations (Table 1, one per construct), plus the printed chi2/df arithmetic and the delta chi2 arithmetic for Table 1 and Table 3. Rows sealed as checks: 3, all three of the RMSEA recomputations, each a confirmed discrepancy under the sem_cfa_fit_consistency mode with the paper's N = 174 and n_groups = 1. No REPRODUCED_CLEAN check was sealed.

| Construct | Printed chi2 | Printed df | Printed RMSEA | Recomputed RMSEA (N - 1) | Recomputed RMSEA (N) | Gap to printed |
|---|---|---|---|---|---|---|
| Self-efficacy | 47.85 | 24 | 0.05 | 0.0758 | 0.0756 | 0.026 |
| Emotion regulation | 12.62 | 7 | 0.04 | 0.0681 | 0.0679 | 0.028 |
| Burnout | 8.78 | 5 | 0.02 | 0.0661 | 0.0659 | 0.046 |

The recomputed values are derived from the printed chi2, df and N = 174. The printed RMSEA values and the printed chi2, df and CFI values are read from Table 1 text. No value was read off a figure image.

Arithmetic that reproduces: the chi2/df column for self-efficacy (47.85 / 24 = 1.994, printed 1.99) and emotion regulation (12.62 / 7 = 1.803, printed 1.80). The delta chi2 values reproduce from the printed model chi2 values (10.23 - 5.86 = 4.37; 11.22 - 5.86 = 5.36), and both are significant at one degree of freedom (p = 0.037 and p = 0.021).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the RMSEA formula applied to the printed inputs. For each construct, the recomputed value exceeds the printed value by 0.026 to 0.046, which is far outside the half-unit rounding band for two-decimal RMSEA. Three alternatives were tested for each row. A larger sample size would need to be at least 237 (self-efficacy), 267 (emotion regulation) or 619 (burnout) to bring the value within the kernel's 0.015 materiality band. The paper states N = 174 in three places, so this alternative is contradicted. A different degrees-of-freedom value would bring the value within the band only for 28 to 39 (self-efficacy), 9 to 11 (emotion regulation) and 8 (burnout). Each of these contradicts the printed df and the chi2/df column, which both come from the same table row. No scaled or robust chi-square is printed, so no alternative chi-square was available.

The paper's acceptance rule of RMSEA below 0.06 is not met by any recomputed value. The three recomputed values are 0.066 to 0.076. The printed values (0.02 to 0.05) are below the cutoff, so the verdict that the models fit well depends on the printed RMSEA rather than on the printed chi2, df and N.

## Falsification Checks & Alternative Explanations

Each sealed check ran the falsification fields required for PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY. The alternatives considered were a different N, a different df, and a scaled chi-square. Each alternative that passes the kernel band contradicts a printed value in the same table row. A rounding explanation does not apply, because the gap is far larger than the half-unit tolerance for two decimals.

The following discrepancies were observed and deliberately not counted as checks, following the brief's rules:

1. Table 1, burnout chi2/df: 8.78 / 5 = 1.756, printed 1.75. The gap is 0.006, below the 0.2-point threshold.
2. Table 3 chi2/df column: the printed values imply df of about 3.22 (Model A), 4.43 (A1) and 4.09 (A2). No integer df reproduces the column, and the df column is absent from Table 3. The printed Table 3 RMSEA of 0.04 for Models A and B is 0.074 at df = 3 and 0.052 at df = 4 (N - 1 form, N = 174), and df = 4 gives chi2/df of 1.47, not 1.82, so the printed RMSEA and chi2/df cannot both be reproduced at any integer df. The df for Table 3 could not be bound, so no Table 3 RMSEA check was sealed.
3. Table 3, "p = 0.00" for Models A and B. The printed chi2 of 5.86 gives p of 0.016 at df = 1, 0.053 at df = 2, 0.119 at df = 3, 0.210 at df = 4 and 0.320 at df = 5. No df reproduces p = 0.00.
4. Table 2 significance markers. Two-tailed p values at N = 174 are 0.035 for r = 0.16 (CR with SE) and 0.025 for r = 0.17 (CR with IP). Both are unmarked, although they fall below 0.05. Other cells follow no single threshold either: r = 0.21 and 0.22 carry a single asterisk where p is below 0.01. The paper does not state a test or a correction, so the marker convention is not clear. These two single cells are not counted.
5. Text statements of variance. The sentence "5% of shared variance (R2 = 0.235)" pairs a percentage with an R-squared that does not match it. The same pattern appears for "20% common variance (R2 = 0.448)" and "11.2% of variance (R2 = 0.336)". The printed R-squared values equal 0.235, 0.448 and 0.336, and the abstract's 20% and 11.2% match the percentages rather than the R-squared values. The paper's own arithmetic also conflicts with its percentages. The text gives delta R2 = 0.26 - 0.20 = 0.06 next to "8%", and delta R2 = 0.26 - 0.11 = 0.15 next to "16%". These internal statements are not counted.
6. Table 2 zero-order correlations do not reproduce from the SEM values in the text, and the text does not state which quantity the R-squared values refer to. This was not counted.
7. The CFI and TLI values in Table 1 cannot be recomputed because the baseline-model chi2 is not printed.
8. The structural model fit (Table 3) and the regression-like claims were not recomputed. The raw data are not deposited, and no covariance matrix is printed.

## Limitations & Scope of Verdict

The verdict covers the three Table 1 CFA rows and the printed arithmetic that could be recomputed from the cached JATS XML. It does not cover the structural model's full data-level replication, because no raw data or covariance matrix were available. The rows run were the three Table 1 RMSEA recomputations and the Table 1 and Table 3 arithmetic checks listed above; the rows sealed as checks number 3, and each confirmed discrepancy is listed in the proof with its falsification fields. The Table 3 RMSEA and chi2/df values, the Table 2 markers and the text variance statements are listed above as uncounted discrepancies. They were not sealed as checks because the brief excludes single-cell typos, rounding slips below 0.2 points, and p mismatches that cannot be bound to a test or df. Read as provisional: the findings rest on printed values only, and a corrected table from the authors could change the result. The verdict is FINDING_CONFIRMED with headline impact recorded as unclear.

# Audit Report: Co-residence with both parents, attitudes toward parents, and psychological difficulties among Chinese secondary school students: indirect associations through social adaptability

- Work ID: `educ-pmc13661461`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1634755`
- PMCID: `PMC13661461`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13661461` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13661461&retmode=xml` (SHA-256: `a84ffcae8bc8b34403153e8bccd25dc9ce82ae488964660ad9101f862d898e1f`)

The target is a cross-sectional survey article reporting two observed-variable path models. A region-wide census cluster survey distributed 39,739 questionnaires to students in 20 secondary schools in one district of Chongqing. The analytic sample is 34,097 students, a valid-response rate of 85.80 percent. The outcome is a 35-item total from three Mental Health Test subscales (academic anxiety, self-blame, impulsivity), with a range of 0 to 35. The two predictors are a single global item on attitude toward parents (1 to 5) and a derived binary co-residence indicator. Social adaptability (range -40 to 40) is the intervening variable in both models. Both models were estimated in Mplus with TYPE = COMPLEX, maximum likelihood, school as the cluster, and 5,000 cluster bootstrap draws, and both endogenous variables are adjusted for sex and grade. The scaffold metadata lists a publication date of 2026-01-01, while the JATS editorial block lists 2026-09-30. No verdict in this report depends on either date.

## Audited Claims & Verbatim Quotes

The audit covered the numerical content of Table 1, Table 2 and Table 3 and the prose statements that restate them. The quotes below were extracted with `desk.py quote` and are verbatim from the JATS XML.

1. Sample and sex split (Section 2): "The sample included 16,090 male students (47.19%) and 18,007 female students (52.81%)." The same section gives "The final analytic sample comprised 34,097 students, corresponding to a valid-response rate of 85.80%."
2. Attitudes model (Section 5.2): the printed unstandardized and standardized values for the a path (B = 4.741, beta = 0.301), the b path (B = -0.281, beta = -0.491), the direct path (B = -0.431, beta = -0.048), and the indirect path. The text reports "The indirect association through social adaptability was -1.334", with a standardized estimate of -0.148.
3. Variance explained in the attitudes model: "The model explained 12.9% of the variance in social adaptability and 28.4% of the variance in psychological difficulties."
4. Co-residence model: "The adjusted direct association between living with others and psychological difficulties was positive but very small, B = 0.238, bootstrap SE = 0.081, 95% CI [0.075, 0.385], beta = 0.014, p = 0.003." The text also reports "The indirect association through social adaptability was 0.567" and "The model explained 4.4% of the variance in social adaptability and 28.2% of the variance in psychological difficulties."
5. Table 2 footnote: "Correlations are reproduced from the final Mplus sample statistics."

Printed values in Table 2 used by the checks: the two 5 x 5 correlation matrices (Panel A with attitude toward parents, Panel B with co-residence), together with the means and standard deviations (Psychological difficulties 16.188 and 7.952; Social adaptability 1.051 and 13.878; Attitude 4.286 and 0.881; Co-residence 0.367 and 0.482; Sex 0.528 and 0.499; Grade 9.331 and 1.648). Table 1 values used are the counts 16,090 and 18,007 and the total 34,097.

## Deterministic Forensic Verification

Rows run: 8. Rows sealed: 8. Substantive rows: 6 (chk-3 through chk-8). Rows chk-1 and chk-2 are positive-semi-definiteness checks on the two printed correlation matrices. They are reported as verified but are not counted toward the substantive minimum.

Each row lists the printed value, the recomputed point value, and the feasible interval over the rounding box of the printed inputs. Printed values come from Tables 1 to 3 and the prose. Derived values were computed from printed inputs. No value was read off a figure image; Figures 1 and 2 were not used for any number.

| Row | Check | Printed | Recomputed point (feasible interval) | Result |
|---|---|---|---|---|
| chk-1 | PSD, Table 2 Panel A (5 x 5) | none | minimum eigenvalue 0.453 | feasible |
| chk-2 | PSD, Table 2 Panel B (5 x 5) | none | minimum eigenvalue 0.465 | feasible |
| chk-3 | OLS, social adaptability on attitude, sex, grade | beta attitude 0.301; R2 0.129 | beta 0.300567 (0.299917 to 0.301217); R2 0.129255 (0.128627 to 0.129887) | consistent |
| chk-4 | OLS, psychological difficulties on adaptability, attitude, sex, grade | beta adaptability -0.491; beta attitude -0.048; R2 0.284 | beta -0.490954 (-0.492038 to -0.489873); beta -0.048077 (-0.049245 to -0.046905); R2 0.284087 (0.283204 to 0.284975) | consistent |
| chk-5 | OLS, social adaptability on co-residence, sex, grade | beta co-residence -0.068; R2 0.044 | beta -0.068466 (-0.069126 to -0.067807); R2 0.043934 (0.043570 to 0.044301) | consistent |
| chk-6 | OLS, psychological difficulties on adaptability, co-residence, sex, grade | beta adaptability -0.505; beta co-residence 0.014; R2 0.282 | beta -0.504936 (-0.505742 to -0.504132); beta 0.014091 (0.013146 to 0.015034); R2 0.282198 (0.281353 to 0.283047) | consistent |
| chk-7 | Denominator, Table 1 sex counts 16,090 + 18,007 against N = 34,097 | 47.19% and 52.81% | 16,090 + 18,007 = 34,097 with 0 declared exclusions; 47.19% and 52.81% by division | consistent |
| chk-8 | Wald p for the co-residence direct path, z = 0.238 / 0.081 = 2.938 | p = 0.003 | two-sided p 0.00330 (0.00305 to 0.00357 over the rounding box of B and SE) | consistent |

The chk-3 to chk-6 regressions use the printed correlations as the only inputs. The standardized coefficients of a just-identified recursive model estimated by maximum likelihood on complete data equal the OLS standardized coefficients on the same correlation matrix, and the paper states both features (covariance coverage 1.000; each recursive model just identified). The covariate coefficients for sex and grade are not printed, so they were not compared. The feasible intervals come from the kernel's rounding-box search over the 3-decimal correlations.

Derived standardized values, computed by hand from printed unstandardized coefficients and the printed Table 2 standard deviations, agree with the printed betas: attitude a path 4.741 x 0.881 / 13.878 = 0.301; co-residence a path -1.959 x 0.482 / 13.878 = -0.068; co-residence direct 0.238 x 0.482 / 7.952 = 0.014; co-residence total 0.805 x 0.482 / 7.952 = 0.049. These were not sealed as separate rows.

Sibling conservation review for Table 1. The sex split conserves (row chk-7). The co-residence split is printed only as percentages, 63.31 and 36.69, which sum to 100.00; no counts are printed, so no count conservation could be run, and no failure was found. The school-size entry (mean 1,704.85 students per school) equals 34,097 / 20 exactly. No sibling split failed.

Near-threshold rows. All eight rows are consistent, but the following printed values sit near the edge of their rounding bounds and are listed for transparency. (a) Attitude indirect effect, printed -1.334: the product of the printed a and b coefficients is -1.332, and the feasible product of unrounded values spans 1.3297 to 1.3347 in magnitude, so -1.334 is reachable only with a and b both near the upper end of their rounding intervals. (b) Co-residence indirect effect, printed 0.567: the product of the printed coefficients is 0.566, and the feasible range spans 0.56503 to 0.56728, so 0.567 is reachable only near the upper end. (c) Co-residence total standardized effect, printed 0.049: the printed components 0.014 and 0.034 sum to 0.048, while the derived total is 0.0488, so the printed total is reachable only with each component near its upper rounding bound. (d) The co-residence direct p value of 0.003 is consistent with the derived point p of 0.00330, but the rounding box of the printed B and SE spans 0.00305 to 0.00357, and its upper end crosses the 0.0035 rounding boundary, so chk-8 also sits near a threshold. The printed p is reachable at the point values and over most of the box.

Discrepancies seen but not counted:

1. Precheck cloned-tuple lead on Table 2 (synthetic_data_forensics, cloned_summary_tuples). Three mean and SD pairs repeat across the two panels: 1.051 / 13.878 (social adaptability), 16.188 / 7.952 (psychological difficulties), and 9.331 / 1.648 (grade). The rows for psychological difficulties and social adaptability are identical in both panels in their printed cells, which is the expected result of the same variables in the same N = 34,097 sample, not a copy-paste error. The panels differ in the attitude and co-residence rows, and in the third-predictor cell of the grade row (0.000 against attitude in Panel A, -0.032 against co-residence in Panel B). The duplicated tuples are not independent subgroups, so the kernel's independence premise does not hold. The kernel's feasible = false result for that lead (collision probability 1.5e-07 under an independence assumption) was not counted.
2. Table 3 bias-corrected intervals are asymmetric around the point estimate. For example, the co-residence direct effect has B = 0.238, SE = 0.081 and an upper limit of 0.385, where B + 1.96 SE would be 0.397. Bias-corrected bootstrap intervals are not expected to be symmetric, so this is not counted.
3. The school intraclass correlations (0.020 and 0.018), Cronbach alpha values, the KMO value, and the Bartlett statistic chi-square(190) = 129,610.197 cannot be recomputed from the printed information, since no item-level data are printed. They are not counted.
4. The Table 3 standardized and unstandardized indirect and total effects satisfy c = c' + ab exactly in both models (-1.765 = -0.431 + -1.334; 0.805 = 0.238 + 0.567).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The indirect effect is the product of the a path (predictor to social adaptability) and the b path (social adaptability to psychological difficulties). In the attitudes model, a = 4.741 and b = -0.281, giving an indirect effect of -1.334 on the 0 to 35 difficulties scale per one-unit increase in attitude. The direct effect is -0.431, and the total is -1.765. The decomposition sums exactly. The indirect share of the total is 1.334 / 1.765, which is 75.6 percent as a derived figure; this is a descriptive ratio of two printed unstandardized values, not a causal proportion.

In the co-residence model, a = -1.959 and b = -0.289, giving an indirect effect of 0.567. The direct effect is 0.238 and the total is 0.805. The indirect share of the total is 0.567 / 0.805, which is 70.4 percent as a derived figure. Both ratios depend on the sign convention of the binary co-residence coding (0 for living with both parents, 1 for living with others).

Sensitivity to rounding is bounded by the feasible intervals in the table above. In the regression rows (chk-3 to chk-6) every printed beta and R-squared lies inside its feasible interval, and the gap between each printed value and its point recomputation is at most 0.0005. The indirect-effect products in the mechanism discussion are not kernel rows; their gaps are discussed under near-threshold rows (a) and (b). No threshold-based sensitivity claim is made in this report.

## Falsification Checks & Alternative Explanations

The principal alternative to a reproduction finding would be a printed inconsistency that the rounding box cannot absorb. None was found. The regressions in chk-3 to chk-6 reproduce every printed beta and R-squared with the covariate terms included, so the printed standardized paths are consistent with the printed correlation matrix. The reproduction does not test whether the model is correctly specified or whether the paper's causal language is warranted, and the paper itself states that the estimates describe cross-sectional covariance patterns.

Alternative explanations for the two repeated-value patterns in Table 2 were considered and rejected as findings. The repetition of shared-variable rows across panels is expected from the design. The non-identical correlation rows in the two panels show the tables were built from separate models.

The bias-corrected bootstrap intervals cannot be reproduced without the bootstrap draws. The checks therefore verify the point estimates and the algebra that links them, not the interval endpoints. The Wald p value in chk-8 assumes that Mplus reports p from the estimate divided by the bootstrap standard error; the derived value agrees with the printed value, which supports that assumption but does not prove it.

The reference-integrity lead returned an HTTP 400 error from the citation service, with zero references checked. No citation check was run for this paper, and no citation-based conclusion is drawn.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed numbers listed in the eight rows. It means the printed correlations, standardized paths, R-squared values, Table 1 denominator, and one p value are mutually consistent within rounding. It does not assess the raw data, which are not public. The Mplus input and output files, the bootstrap draws, and the item-level responses were not available, so bootstrap intervals and internal-consistency statistics were not recomputed. The precheck found no supplementary files, so no supplement was audited. Figures 1 and 2 were not used for any value. The reference-integrity check did not run. The metadata publication-date mismatch noted above was not used in any check. The paper's measurement limits (single-item predictors, a 35-item composite of three subscales, school-only clustering, and the binary co-residence coding) are stated by the authors and are not re-evaluated here.

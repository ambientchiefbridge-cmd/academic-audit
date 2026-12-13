# Audit Report: The Relationship between a Growth Mindset and Junior High School Students' Meaning in Life: A Serial Mediation Model

- Work ID: `educ-pmc9952829`
- Track: `education-policy`
- DOI: `10.3390/bs13020189`
- PMCID: `PMC9952829`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The target is a 2023 cross-sectional questionnaire study of 565 junior high school students in Henan Province, China. The study invited 620 students by class cluster, and 565 questionnaires were returned (91 percent). The canonical source is the JATS XML full text retrieved from PMC and registered as `pmc_pmc9952829` (SHA-256 `1a780a53b6a83cde86654ce20c6c9057f32704d846e7472523ef00b39037574d`). The audit used the three tables in that XML and the Methods and Results prose. The two figures were not read as images, and no value in this report was taken from a figure. No raw survey responses or supplementary files were available, so every check operates on printed summary statistics only. Values are labelled printed when they appear in the paper, derived when I computed them from printed values, and no value is labelled as read from a figure.

## Audited Claims & Verbatim Quotes

The Results state that growth mindset predicts psychological capital, that psychological capital and core self-evaluation predict meaning in life, and that bootstrapped indirect effects are reported in Table 3. The regression method is described as follows: "Our study used model 6 in process to conduct multiple regression analysis". The descriptive section states: "In Table 1, the mean, standard deviation, and coefficient of correlation of the study variables are presented." The Table 2 caption is "Regression analyses results." and the Table 2 row for the core self-evaluation coefficient in the meaning in life model reads "Core self-evaluation 0.131 0.066 1.968 *". The Table 3 caption is "Summary of indirect effects using the bootstrapping method."

The audited claims are that the Table 1 correlations are internally feasible, that the Table 2 coefficients, standard errors, t-statistics and R-squared values agree with each other and with the Table 1 correlations, that the starred significance markings agree with the printed t-statistics, and that the Table 3 indirect effects and percentages follow from the printed coefficients.

## Deterministic Forensic Verification

Five checks were run, and all five returned REPRODUCED_CLEAN.

1. `chk-1-table1-psd` (correlation_matrix_forensics, psd_feasibility). The six-by-six Table 1 matrix is positive semi-definite under three-decimal rounding. Its smallest eigenvalue is 0.251472 (derived).
2. `chk-2-table2-mil-ols` (correlation_matrix_forensics, ols_reconstruction). The meaning in life model (gender, age, growth mindset, psychological capital, core self-evaluation) was rebuilt from the Table 1 correlations and the printed standard deviations. The derived unstandardized slopes are 0.118335, 0.086759, 0.180943, 0.492669 and 0.131289, with derived R-squared 0.412689. Each printed slope (0.117, 0.086, 0.181, 0.493, 0.131) and the printed R-squared (0.413) lies inside the feasible rounding interval the verifier computed.
3. `chk-3-table2-cse-ols` (correlation_matrix_forensics, ols_reconstruction). The core self-evaluation model was rebuilt the same way. The derived slopes are 0.026896, 0.027034, 0.198203 and 0.472935, with derived R-squared 0.569476. The printed slopes (0.026, 0.027, 0.198, 0.473) and the printed R-squared (0.570) lie inside the feasible intervals.
4. `chk-4-table2-cse-coef-nhst` (nhst). The printed t of 1.968 at 559 residual degrees of freedom gives a derived two-tailed p of 0.049562. That is consistent with the single star, which marks p below 0.05.
5. `chk-5-table2-mil-gm-nhst` (nhst). The printed t of 3.882 at 559 degrees of freedom gives a derived p of 0.000116, consistent with the three stars, which mark p below 0.001.

The residual degrees of freedom of 559 are derived from N = 565 less six estimated terms (five predictors and an intercept). The reconstructions treat the printed standard deviations as exact inputs, and they bound the effect of the three-decimal correlation rounding through the verifier's rounding box.

The Table 3 indirect effects were recomputed from the printed Table 2 coefficients, and these values are derived. The direct effect (0.181) and total indirect effect (0.353) sum to a total effect of 0.534 (derived). The shares of that total are 33.895 percent direct, 66.105 percent indirect, and 54.307, 4.869 and 6.929 percent for the three paths (derived). The printed shares are 33.895, 66.104, 54.307, 4.869 and 6.929 percent. The path products from printed coefficients are 0.290377, 0.025938 and 0.036496 (derived), against printed values 0.290, 0.026 and 0.037. Path 1 minus path 3 is 0.253881 (derived, printed 0.254), and path 2 minus path 3 is -0.010558 (derived, printed -0.011).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three indirect routes and the direct route in the printed serial model. Path 1 runs from growth mindset through psychological capital to meaning in life. Path 2 runs through core self-evaluation alone. Path 3 runs through psychological capital and then core self-evaluation. Path 1 carries most of the indirect effect.

For path 3, the three printed coefficients (0.589, 0.473 and 0.131) have a derived product of 0.036496. Propagating the half-unit rounding bounds of those three coefficients gives a derived interval of 0.036288 to 0.036705. The printed value of 0.037 lies in the upper part of that interval, while the product at printed precision rounds to 0.036. I treat this as a rounding-boundary case and do not count it.

The path shares, the two contrasts and the path-3 product were recomputed only at printed precision and at the half-unit bounds stated above. Apart from the rounding-boundary case, they agree with the printed Table 3 values, and the single truncation pattern is listed under Falsification Checks.

## Falsification Checks & Alternative Explanations

The agreement between the printed and reconstructed values is expected if the authors computed every statistic from the same correlation matrix. The checks therefore confirm internal consistency of the printed summaries. They do not confirm that the underlying responses exist or were collected as described. The methods quotes used for each check are the Table 1 description and the PROCESS model 6 sentence shown above.

The following discrepancies were observed but not counted as findings, because each is below the rounding threshold or is a single-cell typo that the other cells contradict.

- Table 2, psychological capital model, Age slope. Printed 0.030. The derived point estimate is 0.03167, with a feasible interval of 0.030611 to 0.032731 (derived). The printed value misses the lower edge of its rounding bound (0.0295 to 0.0305) by 0.00011. This model is not part of a counted check.
- Table 2, Gender to psychological capital t-statistic. Printed 1.973. The ratio of printed slope to printed standard error gives an interval of 1.976 to 2.025 (derived). The miss is 0.003 and the star is unchanged.
- Table 2, Age to psychological capital t-statistic. Printed 0.762. The ratio gives 0.732 (derived), with an interval of 0.711 to 0.753. The miss is 0.009 and the result is non-significant either way.
- Table 2, psychological capital to core self-evaluation t-statistic. Printed 18.452. The ratio gives an interval of 18.529 to 19.327 (derived). The miss is 0.077 and the stars are unchanged. The printed slope of 0.473 is consistent with the Table 1 correlations (see chk-3).
- Table 2, psychological capital to meaning in life standard error. The printed standard error is 0.015, but the printed slope (0.493) and t-statistic (9.612) imply a standard error of about 0.0513 (derived). This is read as a single-cell typo that the other cells contradict.
- Table 3, total indirect share. Printed 66.104 percent. The derived value is 66.1049 percent, and the printed direct and indirect shares sum to 99.999. This matches a printed-truncation pattern.
- Table 3, path 3 point estimate. Printed 0.037. The derived product is 0.036496, at the rounding boundary described above.
- Section 3.1, sample composition. The counts 264 boys and 301 girls sum to 565, and the Table 1 gender mean of 0.533 equals 301 divided by 565 (derived). The printed percentages 47.2 (boys) and 52.8 (girls) are not reachable at N = 565 with one decimal; the nearest reachable values miss the rounding bounds by 0.0066 points each (derived). The printed grade shares 40.8 and 31.4 percent miss their nearest reachable values by 0.035 and 0.023 points (derived). The printed 27.8 percent is reachable (157 of 565), but the printed count of 153 gives 27.1 percent (derived). Counts of 229 and 183 give 40.5 and 32.4 percent (derived). These percentage-to-count relationships were not counted under the sub-threshold rule, and I flag them for the orchestrator to decide.
- Section 4.4, significance wording. The text states that all three indirect effects were significant, then says neither indirect effect 2 nor indirect effect 3 was significant. The Table 3 bootstrap intervals for paths 2 and 3 are 0.001 to 0.056 and 0.001 to 0.074, so both exclude zero. This is a textual inconsistency and not a numeric defect.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of the printed Table 1, the printed Table 2 coefficients and fit statistics, and the Table 3 quantities derived from them, under printed precision. It does not test measurement validity, the common-method test, the sampling design, the PROCESS model specification, causal interpretation, or whether the cross-sectional design supports the mediation claims. Only the three tables and the text were used, figures were not read, and no raw data or supplementary files were available. The five checks confirm internal consistency of printed summaries only, and the discrepancies listed above are not findings.

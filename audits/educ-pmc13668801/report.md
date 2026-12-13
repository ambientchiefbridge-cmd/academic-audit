# Audit Report: Does learning burnout link physical exercise and problematic short-video use? Evidence from a three-wave random-intercept cross-lagged panel model and supplementary machine-learning analysis among Chinese high school students

- Work ID: `educ-pmc13668801`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1929181`
- PMCID: `PMC13668801`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The target is a three-wave longitudinal survey of 1,327 high school students in Yunnan Province, China, analysed with a random-intercept cross-lagged panel model (RI-CLPM), with a supplementary ridge and XGBoost prediction analysis. The canonical source is the PMC JATS full-text XML, recorded in the bundle snapshot with SHA-256 `bd8283d86a76d008b569f02b342a5e4e0a11c476c4eace91a25b859901eca2f8`. The precheck found six tables, four figures, no clinical trial identifiers, and no data deposit URL. The precheck recorded no linked code repository.

The sample flow is printed in the Results and Methods text. Of 1,664 students at T1, 152 did not take part at T2 (97 of them Grade 12 students who graduated, and 55 unavailable), and a further 114 completed T2 but not T3. Of the 1,398 students with completed T3 questionnaires, 71 were removed (28 unlinked, 29 with unavailable core scores, and 14 with patterned responding or inconsistent demographics), leaving 1,327. Table 1 and Table 3 are the tables used. No figure image was read, and the supplementary materials and any raw data were not accessed.

## Audited Claims & Verbatim Quotes

Five sets of printed sample percentages from Table 1 were checked against their printed counts and the analytic sample of 1,327. Each set is anchored to a printed table cell or a Results sentence:

- Gender: "The sample included 629 boys (47.40%) and 698 girls (52.60%)".
- Only-child status: "Yes 777 58.55" (Table 1, Panel A).
- Residence: "Boarding 1,043 78.60" (Table 1, Panel A).
- Academic performance: "Poor 122 9.19" (Table 1, Panel A), with the other four categories in the same panel.
- Parental education: "Primary school 129 9.72" (Table 1, Panel A), with the other four categories in the same panel.

Four chi-square statistics from Table 3 and its Results paragraph were checked: "χ2 (33) = 38.49, p = 0.235" for the unconstrained model M1, "χ2 (45) = 53.60, p = 0.178" for the fully constrained model M5, "Δχ2 (3) = 9.64, p = 0.022" for the comparison of M4 with M1, and "Δχ2 (12) = 15.11, p = 0.235" for the comparison of M5 with M1.

The methods quote for the percentage checks is "Pearson’s χ2 tests with Cramér’s V for categorical variables", and the methods quote for the chi-square checks is "with χ2 difference tests treated as complementary". Both were confirmed with the quote tool.

## Deterministic Forensic Verification

The five percentage sets were passed to the `contingency` check with the printed counts as a single-row table, the printed percentages and the stated subject number of 1,327. Each printed percentage was recomputed as count divided by 1,327 times 100 (derived), and every value agreed at two decimal places:

| Set | Counts | Recomputed percentages (derived) | Printed percentages |
|---|---|---|---|
| Gender | 629, 698 | 47.40, 52.60 | 47.40, 52.60 |
| Only-child | 777, 550 | 58.55, 41.45 | 58.55, 41.45 |
| Residence | 1,043, 284 | 78.60, 21.40 | 78.60, 21.40 |
| Academic performance | 122, 326, 577, 249, 53 | 9.19, 24.57, 43.48, 18.76, 3.99 | 9.19, 24.57, 43.48, 18.76, 3.99 |
| Parental education | 129, 330, 397, 294, 177 | 9.72, 24.87, 29.92, 22.16, 13.34 | 9.72, 24.87, 29.92, 22.16, 13.34 |

Each set sums to 1,327 (derived), which matches the stated analytic sample.

The four chi-square p values were recomputed from their statistics and degrees of freedom with SciPy 1.18.1 (derived): M1, 0.234944 (printed 0.235); M5, 0.177807 (printed 0.178); M4 minus M1, 0.021888 (printed 0.022); and M5 minus M1, 0.235476 (printed 0.235). All four agree at three decimal places and none changes a significance decision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow used for the checks. Printed counts and printed chi-square statistics are converted to recomputed percentages or p values, and the results are compared with the printed values at the printed precision. The derived consistency reads below are shown in the same figure and are not counted as checks.

Several arithmetic reconciliations in the text were recomputed as derived values and found consistent. The sample flow is internally consistent: 1,664 minus 152 gives 1,512 who took part at T2 (derived), 1,512 minus 114 gives 1,398 who completed T3 (derived), and 1,398 minus 71 gives 1,327 (derived). The printed excluded count of 337 equals 1,664 minus 1,327 (derived). The printed retention rates of 75.23, 84.26, 84.82, 79.35 and 69.30 percent agree with the school-level counts, and the 1,327 total equals 79.75 percent of 1,664 (derived). The grade counts (800, 767 and 97 at baseline, and 680, 647 and 0 in the final sample) also sum to the printed totals (derived).

Root mean square error of approximation values were recomputed from the printed chi-square, degrees of freedom and N = 1,327 using the N minus 1 convention (derived): the traditional CLPM gives 0.0687 (printed 0.069), M1 gives 0.0112 (printed 0.011), and M5 gives 0.0120 (printed 0.012). The chi-square difference for M2 against M1 is 5.95 from the printed values (derived), against the printed 5.94; that gap lies within the rounding of two-decimal chi-square values and is not a discrepancy. Changes in CFI and RMSEA in Table 2 and Table 3 also recompute from the printed values to the printed differences (derived).

The intraclass correlations of 0.592, 0.483 and 0.511 agree with the printed percentages of between-person variance (59.2, 48.3 and 51.1 percent) and of within-person variance (40.8, 51.7 and 48.9 percent) (derived). No discrepancy was found in any of these reconciliations.

## Falsification Checks & Alternative Explanations

The percentage checks would be sensitive to a different denominator. Each percentage reproduces with 1,327 as the denominator, and no alternative denominator such as 1,664 or 1,398 reproduces the printed percentages (derived). The chi-square checks would be sensitive to a different degrees-of-freedom convention. The printed degrees of freedom are internally consistent with the constrained-model structure: M2 to M5 each add the stated number of equality constraints relative to M1 (derived).

The alternative that the printed percentages were computed from a different subsample was considered. The Methods state that the analytic sample is the 1,327 complete three-wave cases, and the printed percentages reproduce from that n, so no alternative subsample was needed to explain them. The chi-square checks are stated by the text to be complementary to approximate fit, so the printed p values were compared as printed and were not treated as the decision criterion.

The checks establish only that the printed sample percentages and chi-square p values are arithmetically consistent with their printed inputs. They do not establish the validity of the measures, the adequacy of the measurement invariance tests, or any causal interpretation of the cross-lagged paths.

## Limitations & Scope of Verdict

The verdict covers nine printed statistics: five sets of sample percentages and four chi-square p values. It does not cover the RI-CLPM path coefficients and their bootstrap confidence intervals, the Cronbach alpha values, the factor-analytic fit indices, the Harman single-factor percentages, the ridge and XGBoost hold-out metrics, the SHAP attributions, or the attrition-test p-value range (0.116 to 0.741), because each depends on raw data or a bootstrap that could not be repeated from the paper alone. No raw data were available, and the OSF or other deposit was not part of the canonical source. The figures were not read.

Values in this report are printed in the text or Table 1 and Table 3, derived by the stated recomputations, or rounding bounds derived from the printed precision. No discrepancy was found that would be counted as a finding, and no discrepancy was recorded as a non-counted item beyond the derived rounding notes above. The audit makes no statement about the design, the sample, or the interpretation of the longitudinal associations.

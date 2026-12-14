# Audit Report: Differential Associations of Deprivation and Threat With Cognitive Control and Fear Conditioning in Early Childhood

- Work ID: `psyc-pmc6517554`
- Track: `psych-behavior`
- DOI: `10.3389/fnbeh.2019.00080`
- PMCID: `PMC6517554`
- Journal: Frontiers in behavioral neuroscience

## Target Work & Canonical Source Anchors

The audited article examines whether deprivation and threat scores are associated with cognitive control performance and with skin-conductance fear acquisition in children aged 4 to 7 years. The article reports ordinary least squares regressions with controls for age, gender, and IQ. The sample characteristics table reports N = 63. The cognitive control regression (Table A2) uses N = 58, after outlier exclusion. The fear-acquisition regressions (Tables A3 and A4) use N = 46 children with complete skin-conductance data.

The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and hashed as recorded in `source_snapshot.json` (SHA-256 `7aa9733b627624271157d89a2a16fd66664b4177aa4bd715ee6301042cb01685`). The article contains four printed tables (A1 to A4) and eight figures. This audit used the four printed tables and the Methods text. The figures were not read, so no value in this report was read off a figure image. Every number below is either printed in a table or in the text, or derived by the arithmetic described for each check.

## Audited Claims & Verbatim Quotes

The Methods state that "Regression analyses were performed including deprivation and threat scores and controls for age, gender, and IQ." For the fear-acquisition analyses, the Methods state that "Ordinary least squares multiple regression models were used to predict amplitude of SCR to the CS+ controlling for amplitude to the CS-." A separate model used "reactivity to the US" as the outcome "with the same set of predictors." The Methods also state that "Thus, 46 children were included in skin conductance analyses with complete data." The sample section states that "Thus, the final sample included 63 children."

Table A2 reports that deprivation was positively associated with cognitive control performance (B = 22.79, SE = 9.06, t = 2.52, p = 0.015) and that age (B = -4.74) and IQ (B = -3.01) were negatively associated. Table A3 reports a threat coefficient of B = 0.21 (SE = 0.09, t = 2.41, p = 0.021) and an age-by-threat interaction of B = -0.00 (t = -2.36, p = 0.023) in the early fear-acquisition model. Table A4 reports a threat coefficient of B = -0.04 (SE = 0.02, t = -2.21, p = 0.033) in the model for the unconditioned-stimulus reactivity outcome.

## Deterministic Forensic Verification

Nine checks were recorded in `proof.json`, all with a REPRODUCED_CLEAN verdict. Two are descriptive feasibility checks on Table A1, and seven are t-to-p recomputations on Tables A2 to A4.

Checks 1 and 2 apply the GRIMMER feasibility test to the age and IQ rows of Table A1, with N = 63 and two decimals. For age, the mean 74.14 and SD 14.06 are feasible for whole-month values. The closest feasible mean is 74.1429, which requires an integer sum of 4,671, and the closest feasible SD is 14.0550 (derived). For IQ, the mean 99.60 and SD 15.27 are feasible for integer scores. The closest feasible mean is 99.6032, which requires an integer sum of 6,275, and the closest feasible SD is 15.2660 (derived). Neither paper states the measurement granularity, so these checks test feasibility only.

Checks 3 to 6 recompute two-sided p values from the printed t statistics for Table A2 at df = 51 (N = 58 minus seven estimated parameters, intercept plus six predictors). The recomputed p values are 0.01417 for age, 0.01491 for deprivation, 0.04257 for IQ, and 0.00759 for the intercept. Each rounds to the printed value at three decimals.

Checks 7 and 8 use Table A3 at df = 38 (N = 46 minus eight estimated parameters). The recomputed p values are 0.02090 for threat and 0.02351 for the age-by-threat interaction. Check 9 uses Table A4 at df = 40 (N = 46 minus six estimated parameters), with a recomputed p of 0.03289 for threat.

Each printed t statistic was also compared with its printed B divided by its printed SE. All printed t values in Tables A2 to A4 agree with that ratio once the half-units of the printed B, SE, and t values are allowed for (derived). For example, threat in Table A3 gives 0.21 divided by 0.09 equal to 2.33, with a rounding range of 2.16 to 2.53 that includes the printed 2.41. This comparison is not counted as a separate check because the regression_consistency kernel requires a printed confidence interval, which these tables do not report.

### Discrepancies not counted

The Methods paragraph describing the fear-conditioning sample states that the fear-conditioning data come from "N = 45" children, in the same sentence that gives N = 58 for cognitive control. Later in the Methods, the text states that 46 children were included in skin-conductance analyses, and Tables A3 and A4 both print N = 46. The recomputed p values are insensitive to this choice: with df = 37 instead of 38, the threat p in Table A3 is 0.0210 instead of 0.0209, and with df = 39 instead of 40, the threat p in Table A4 is 0.0330 instead of 0.0329. The sample-size mismatch is therefore recorded only and not counted.

The sample-characteristics table (Table A1, N = 63) reproduces its race rows with denominator 63. The female row (36, printed 56.3 percent) and the two cutoff rows (17, printed 26.6 percent; 14, printed 21.9 percent) reproduce with denominator 64 instead. Under denominator 63 these would be 57.1, 27.0, and 22.2 percent (derived). The mismatch disappears under an undisclosed denominator of 64, so it is recorded and not counted.

The Table A3 standardized coefficients for threat (0.21 unstandardized, printed beta 2.47) and for the age-by-threat interaction (printed beta -2.43) exceed one in absolute value. Standardized coefficients can exceed one under strong collinearity between a main effect and its product term, but checking that requires the predictor correlation matrix, which is not printed. These values are recorded and not counted.

The Results text reports that threat "was not significantly associated with amplitude of the SCR to the CS+ during early (beta = 0.07, p = 0.67) or late (beta = -0.01, p = 0.99) fear acquisition." No printed table reproduces those values. Table A3 reports a threat coefficient of 0.21 with p = 0.021 in a model that also includes the age-by-threat term, and the Methods say that interaction terms were included separately, so the text values may come from a model that is not printed. This is a text-to-table discrepancy that cannot be resolved from the printed material, and it is recorded and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed B, SE, and t values feeding the degrees-of-freedom calculation and then the recomputed p values, which are compared with the printed p values at three decimals. Every t-to-p comparison in the nine recorded checks agrees with its printed p at the printed precision.

Sensitivity to the sample-size statement is small. Using N = 45 instead of N = 46 in the fear-conditioning models lowers the degrees of freedom by one. The recomputed p values move by about 0.0001 (derived), which does not change any printed rounded p value in Table A3 or Table A4 at three decimals. The threat p in Table A3 would round to 0.021 under either df (0.0210 at df 37, 0.0209 at df 38), and the threat p in Table A4 would round to 0.033 under either df.

For the GRIMMER checks, a sample-characteristic mean or SD would fail only if the printed value sat more than the half-unit allowance from every feasible grid point. Neither age nor IQ does so, under the assumption of integer-valued data. If the true measurement were non-integer, the checks would not apply.

## Falsification Checks & Alternative Explanations

The uncounted discrepancies have benign readings that the paper does not rule out. The N = 45 mention may be a typographical error in the Results or design paragraph, since the Methods and the tables agree on 46. The Table A1 denominator mismatch may reflect a sample of 64 with one participant excluded from the characteristics but not the percentages, or a mislabeled header, and the paper does not say which. The standardized-coefficient magnitudes may reflect collinearity between threat and its product term. The text effects for threat may come from a model without the age-by-threat term, which the paper does not print.

For the nine recorded checks, the alternatives considered were a different degrees-of-freedom convention and a one-tailed test. A one-tailed reading would halve the recomputed p values, but the printed p values match the two-tailed recomputation at three decimals, so a one-tailed reading is not supported by the printed values. The printed p values also agree with df equal to N minus the number of estimated parameters, including the intercept.

## Limitations & Scope of Verdict

The verdict covers the nine recorded checks and the four printed tables with the Methods text. The eight figures were not read. The source snapshot contains only the article XML, so the regression inputs, raw child-level data, and any supplement are not available to this audit. The precheck reported no supplement files for this article. The Results-text effect sizes for threat could not be reproduced from any printed table and are recorded as an unresolved discrepancy, which this verdict does not treat as a finding. The GRIMMER checks depend on an integer-valued measurement assumption that the paper does not state. This verdict does not assess the theoretical interpretation of the associations.

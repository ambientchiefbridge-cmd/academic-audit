# Audit Report: Students' engagement with AI-supported learning and its association with academic interest and career intentions in business analytics education.

- Work ID: `psyc-pmc13235921`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0350661`
- PMCID: `PMC13235921`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc13235921` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13235921&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The target is a cross-sectional online survey of undergraduate business-analytics students, analyzed with confirmatory factor analysis and structural equation modeling. The cached editorial metadata lists publication on 2026-06-04. The final analytic sample is N = 143, drawn from 253 students who began the survey, an attrition of 110 cases or 43.5%. The paper prints two tables: Table 1 lists 23 items across seven constructs with standardized loadings, and Table 2 gives an upper-triangular correlation matrix with the square root of the average variance extracted (AVE) on the diagonal. The paper has two figures, which were not read. The survey data deposit at OSF was listed but not fetched.

## Audited Claims & Verbatim Quotes

The scored claims are the CFA and structural-model fit statistics and five correlation significance markers from Table 2. The model fit sentences are quoted from the Results section: the measurement model reports "333.63, df = 201" and the structural model reports "424.00, p < .001", with RMSEA = .06 in both. The correlation markers are quoted from the Table 2 rows: "0.22**" (Coolness with Interest), "0.17*" (Fun with Interest), "0.14" (Interaction with Interest), "0.16" (Continued AI usage with Interest), and "0.60**" (Interest with Career Choice). The Methods sentence used as the falsification anchor reads: "This study employed a survey-based, cross-sectional quantitative research design". Each quote was extracted with `desk.py quote` against the cached XML.

Table 1 loadings, Table 2 correlations and AVE diagonals, the CR and AVE sentences, the mediation coefficients, and the degrees-of-freedom statements were also read. Those values are used for derived arithmetic and are not scored.

## Deterministic Forensic Verification

Two RMSEA checks used the `clinical_psych_algebra` kernel in `sem_cfa_fit_consistency` mode, with chi-square, df, N = 143, and printed RMSEA = 0.06. The CFA recomputes to 0.0682 with the N-1 denominator and 0.0679 with the N denominator. The structural model recomputes to 0.0644 and 0.0641. The structural-model value rounds to the printed 0.06 and is scored REPRODUCED_CLEAN. The CFA value is 0.0079 from the printed 0.06, which is inside the kernel's flag threshold of 0.015 but larger than half a unit at two decimals, so it does not reproduce at the printed precision. After review the CFA RMSEA was removed from the counted checks and is reported as an uncounted discrepancy.

Five correlation checks used the `nhst` kernel in `r` mode with df = 141, two-tailed, and the printed markers as thresholds. The recomputed p-values are 0.0083 for r = 0.22, 0.0424 for r = 0.17, 0.0954 for r = 0.14, 0.0563 for r = 0.16, and about 2.4e-15 for r = 0.60. Each agrees with its printed marker, so all five were scored REPRODUCED_CLEAN.

Further arithmetic was run by hand and is reported as derived values, not scored. The participant counts in the text sum to 143 for race, age group, grade level, socioeconomic status, and grades, and each percentage matches its count over 143 to one decimal place. The male and female shares, 40.6% and 59.4%, match 58 and 85 of 143. The average variance extracted was recomputed from the Table 1 loadings; each printed Table 2 diagonal value lies inside the rounding range of the square root of the recomputed AVE. Fornell-Larcker holds for the printed values, since the largest off-diagonal correlation is 0.62 and the smallest diagonal is 0.73.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the kernel path used for the RMSEA and correlation checks. No check produced an anomaly, so no counterfactual value was required for the scored checks. For the RMSEA checks, the recomputed values differ from the printed 0.06 by 0.0079 and 0.0041. For the correlation checks, the recomputed p-values sit on the printed side of each marker threshold.

Derived sensitivity values, computed from the printed inputs. A 90% confidence interval for the CFA RMSEA, using the noncentral chi-square inversion, is 0.055 to 0.081, against the printed 0.05 to 0.08. The structural-model interval is 0.053 to 0.076, which matches the printed range. The power figure for the RMSEA test, computed with the MacCallum et al. noncentrality approach for df = 267 and N = 143, is 0.9958, against the printed .996. The CFA lower bound of 0.055 rounds to 0.05 or 0.06 at two decimals depending on the exact value, so it was not treated as a discrepancy.

## Falsification Checks & Alternative Explanations

The kernel's falsification field for REPRODUCED_CLEAN is the methods quote, and each check records the Methods sentence above. The checks confirm arithmetic agreement between printed fit statistics, correlation markers, and N. They do not test whether the constructs are valid, whether the common-method-variance test (Harman's single factor, 33.87%) is adequate, or whether the sample of 143 is representative. A single-factor test is a weak test of common method bias, and the paper reports it without a sensitivity analysis. Attrition from 253 to 143 may bias the sample, which the audit cannot assess.

The printed RMSEA of 0.06 for the CFA is lower than the recomputed 0.068, which would round to 0.07. This may come from a different estimator or denominator, and it stays inside the kernel's tolerance, but because it does not round to the printed value it is not counted. Because the CFA RMSEA and its interval are close to the boundary, the alternative explanation of software rounding is plausible.

## Limitations & Scope of Verdict

The verdict covers the structural-model RMSEA and five correlation markers. That RMSEA check confirms only that the printed chi-square, df, chi-square/df ratio and RMSEA agree with one another at N = 143; it does not confirm that df = 267 is the correct model df, which is questioned in note (4) below. It does not refit the SEM or the CFA, and the covariance matrix was not available, so the chi-square values cannot be reproduced from data. The OSF deposit was not fetched. The figure images were not read, so the structural path values in Figure 2 are unverified beyond the text. The baseline model needed for CFI and TLI is not printed, so those indices were not checked.

Discrepancies noted but not counted. (1) The Results text says all CR values exceed 0.81, but the CR recomputed from the Table 1 loadings is 0.8032 for Fun (rounding range about 0.798 to 0.808) and 0.8083 for Enhancement (about 0.803 to 0.813). The Fun value falls below 0.81 even under the rounding bounds. (2) The text gives the loading range as .65 to .89, while the lowest loading printed in Table 1 is 0.66. (3) The indirect effect of continued AI usage on career choice through interest is printed as 0.19, but the product of the printed paths, 0.23 times 0.66, is 0.152 (rounding range 0.147 to 0.156). Bootstrap indirect-effect estimates are usually products of the path estimates from the same model, so this gap was not resolved; the Figure 2 path values were not read. (4) The structural model is given as df = 267 with about 59 free parameters. With 23 indicators the covariance matrix has 276 unique moments, so 59 parameters imply df = 217, and df = 267 implies only 9 free parameters. The CFA df of 201 implies 75 free parameters, against 67 for a standard CFA with all factor covariances free. The paper's model may include additional observed variables, such as control variables, which would change these counts, and the specification is not fully printed. (5) The attrition figure of 43.5% is printed as approximately 43%. The RMSEA of 0.06 is discussed above.

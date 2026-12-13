# Audit Report: Children's mapping between non-symbolic and symbolic numerical magnitudes and its association with timed and untimed tests of mathematics achievement

- Work ID: `educ-pmc3974738`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0093565`
- PMCID: `PMC3974738`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3974738` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3974738&retmode=xml` (SHA-256: `7891f1af79d30d7e0ab659f0881f64c1387ed63a93ad2a8701625c8bc2ee034a`)

Brankaer, Ghesquière, and De Smedt (2014) examined how children map between non-symbolic quantities (dot arrays) and symbolic Arabic digits in the small number range (1 to 9), and how that mapping skill relates to timed and untimed mathematics achievement. The study enrolled 82 children (41 boys, 41 girls) across four Flemish primary schools: 36 first graders (mean age 6 years 8 months, SD = 4 months) and 46 third graders (mean age 8 years 8 months, SD = 3 months). Participants completed two bidirectional mapping tasks (24 trials each), symbolic and non-symbolic magnitude comparison tasks (72 trials each), a 20-trial motor reaction time control task, Raven's Standard Progressive Matrices, the timed Tempo Test Arithmetic (maximum score = 80), and an untimed curriculum-based Student Monitoring System mathematics test (60 items). The JATS XML record lists submission on 2013-07-19, acceptance on 2014-03-07 (231-day turnaround), and publication on 2014-04-03 under handling editor Evelyn Kroesbergen.

## Audited Claims & Verbatim Quotes

Key sample, procedure, and statistical claims anchored directly in the canonical JATS XML include:

- Sample size and grade split (`.//sec[@id='s2']`): "Participants were 82 children (41 boys, 41 girls) that were selected from four Flemish primary schools who had a dominantly middle- to high-income school population. Children in the first grade ( n = 36) had a mean age of 6 years 8 months ( SD = 4 months) and children from the third..."
- Trial-level outlier exclusion (`.//sec[@id='s3']`): "To control for outliers, all trials that were solved faster than 250 ms or slower than 5000 ms were excluded from the analyses."
- Motor RT and Timed Math grade comparisons (`.//sec[@id='s3']`, `.//sec[@id='s3a4']`): "There were grade differences in children’s response speed on the keyboard, t (80) = 6.11, p <.01, η 2 = .318..." and "There were grade differences on the timed mathematics achievement test, t (80) = 15.29, p <.01, η 2 = .745, indicating that children from Grade 3 ( M = 39.28, SD = 6.36) solved significantly more arithmetic problems within one minute than children from Grade 1 ( M = 18.06, SD = 6.08)."
- Untimed Math descriptive statistics (`.//sec[@id='s3']`, `.//sec[@id='s3a']`): "the administered test differed in content between children from Grade 1 ( M = 52.22, SD = 6.53) and children from Grade 3 ( M = 44.85, SD = 7.71), no direct comparisons between both grades could be made."
- Repeated-measures ANOVAs and Grade × Mapping interaction (`.//sec[@id='s3']`, `.//sec[@id='s3a3']`): "With regard to accuracy, there was a main effect of Grade, F (1,80) = 6.63, p = .01, η 2 = .038...", "Furthermore, a significant Grade × Distance interaction emerged, F (1,80) = 12.23, p< .01, η 2 = .014...", "the main effects of Grade, F (1,79) = 5.76, p = .02, η 2 = .024, and Distance, F (7,553) = 2.30, p = .03, η 2 = .002, remained.", and "an interaction between Grade and the non-symbolic to symbolic mapping task emerged when studying the relation between this mapping task and the untimed mathematics achievement test, F (1,78) = 5.88, p = .02, η 2 = .054."
- Table 1 partial correlations and Table 3 regressions (`.//table-wrap[@id='pone-0093565-t001']`, `.//table-wrap[@id='pone-0093565-t003']`): "Both regression models for timed mathematics achievement are significant (Grade 1: F (3,32) = 4.89, p <.01, R 2 = .31; Grade 3: F (3,42) = 7.21, p <.01, R 2 = .34). Regression model for untimed mathematics achievement is significant in Grade 1 ( F (3,32) = 7.23, p <.01; R 2 = .40) but not in Grade 3 ( F (3,42) = 1.15, p = .34, R 2 = .08)."

## Deterministic Forensic Verification

All 17 deterministic forensic checks executed against the canonical XML produced `REPRODUCED_CLEAN` verdicts:

1. **NHST exact p-value and df verification (10 checks)**: Across all tested `t`-statistics (`t(80) = 15.29`, exact `p = 1.86e-25`; `t(80) = 6.11`, exact `p = 3.42e-08`) and `F`-statistics (`F(1,80) = 6.63`, exact `p = 0.01187`; `F(1,80) = 12.23`, exact `p = 0.000771`; `F(7,553) = 2.30`, exact `p = 0.02566`; `F(1,78) = 5.88`, exact `p = 0.01763`; and Table 3 overall model `F`-tests `F(3,32) = 4.89`, `p = 0.00656`; `F(3,42) = 7.21`, `p = 0.00052`; `F(3,32) = 7.23`, `p = 0.000775`; `F(3,42) = 1.15`, `p = 0.3401`), every reported p-value matches the analytical test distribution within two-decimal rounding, and every degree of freedom matches `N = 82` (`n1 = 36`, `n3 = 46`) and stated covariate/within-subject structure. Independent two-sample `t` recomputations from reported group means and SDs also match (`t = 15.2845` for Timed Math, `t = 6.1114` for Motor RT, `t = 0.6871` for Raven IQ).
2. **GRIMMER integer score feasibility (4 checks)**: For integer-valued count scores on the timed arithmetic test (0–80) and untimed mathematics test (0–60), exact integer sums and sums of squares reproduce every reported mean and sample SD: Grade 1 Timed (`S = 650`, `SS = 13028`, `M = 18.0556`, `SD = 6.0755`), Grade 3 Timed (`S = 1807`, `SS = 72803`, `M = 39.2826`, `SD = 6.3584`), Grade 1 Untimed (`S = 1880`, `SS = 99668`, `M = 52.2222`, `SD = 6.5252`), and Grade 3 Untimed (`S = 2063`, `SS = 95193`, `M = 44.8478`, `SD = 7.7056`).
3. **Correlation matrix positive semi-definiteness (2 checks)**: Both 4×4 partial correlation matrices in Table 1 are strictly positive definite without rounding adjustments, with minimum eigenvalues `0.429036` (Accuracy) and `0.158175` (Reaction Time) and zero infeasible 3×3 submatrices.
4. **Evidential fragility p-curve (1 check)**: Across 11 focal significant F-tests with non-underflowing exact p-values, the Simonsohn–Nelson–Simmons p-curve indicates right-skewed evidential value (`chi2 = 54.51`, `p = 0.000139`), zero left-skew (`p = 0.999858`), and no inadequacy relative to 33% power (`p = 0.961245`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the paper, reported summary statistics remain invariant within standard two-decimal rounding tolerances (`±0.005` on correlations, means, SDs, and p-values). In Table 3, the individual predictor `R^2` column represents squared semipartial correlations (`sr^2 = t^2 (1 - R^2_model) / df_resid`) rather than bivariate `r^2`; under that definition, every reported predictor `R^2` matches exact algebra (`0.0025 -> .00`, `0.0874 -> .09`, `0.1852 -> .19` for Grade 1 Timed; `0.1294 -> .13`, `0.0180 -> .02`, `0.2415 -> .24` for Grade 3 Timed; `0.1895 -> .19`, `0.0063 -> .01`, `0.2256 -> .23` for Grade 1 Untimed; `0.0053 -> .01`, `0.0077 -> .01`, `0.0502 -> .05` for Grade 3 Untimed). Moreover, `sum(beta_i * r_iy)` computed from Table 3 standardized betas and Table 2 bivariate correlations equals `0.3144` (reported `.31`), `0.3385` (reported `.34`), `0.4077` (reported `.40`), and `0.0778` (reported `.08`), confirming internal algebraic coherence between Table 2 and Table 3.

## Falsification Checks & Alternative Explanations

Three potential anomalies were tested against benign explanations before verdict assignment:

1. **Grade 1 Motor RT accuracy (`M = 97.49%`, `n = 36`, 20 trials)**: Without trial exclusions, a 20-trial task for 36 children has 720 total trials, where `702 / 720 = 97.50%` and `701 / 720 = 97.36%` bracket `97.49%`. However, Section 3.1 explicitly states that "all trials that were solved faster than 250 ms or slower than 5000 ms were excluded from the analyses." Excluding even a single outlier trial for one child (e.g., 18/19 valid trials combined with four 19/20 and thirty-one 20/20 scores) yields `(31*100 + 4*95 + 18/19*100)/36 = 97.4927% -> 97.49%`, fully explaining the decimal within stated methods.
2. **Table 3 Grade 1 non-symbolic comparison predictor (`t(32) = 2.02`)**: Exact two-tailed `p = 0.051822` rounds to `.05`. The authors reported `p = .05` as "only a trend towards significance" and omitted significance asterisks in Table 3, consistent with exact thresholding at `p < .05`.
3. **Editorial timeline and handling-editor citation**: Reference 16 (`Kolkman, Kroesbergen, & Leseman, 2013`) includes handling editor Evelyn Kroesbergen, representing 1 of 35 citations (2.86%) on the exact core topic of symbolic and non-symbolic numerical development, alongside a 231-day peer-review turnaround. Neither metric indicates an anomaly.

## Limitations & Scope of Verdict

This audit verified internal statistical, distributional, matrix, and reporting consistency from the published PLoS ONE JATS XML article (`PMC3974738`). Raw trial-level E-Prime logs and participant-level spreadsheets were not deposited with the article (no public data repository link appears in the XML), so trial-level outlier counts, response-time distributions, and individual-level ANOVA residuals could not be directly re-executed. Automated reference retraction lookup in precheck encountered an HTTP 429 rate-limit response and was outside the local canonical XML verification scope. Within the published summary statistics, test results, and correlation/regression tables, all audited numerical claims reproduce cleanly with zero discrepancies.

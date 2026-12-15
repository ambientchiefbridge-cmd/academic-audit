# Audit Report: The influence of teacher care on middle school students' social-emotional competence: evidence from the China Education Panel Survey (2013-2014)

- Work ID: `educ-pmc12982437`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1748385`
- PMCID: `PMC12982437`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12982437` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12982437&retmode=xml` (SHA-256: `7407ea6ca0349a9ebd512687327142b321fa927819ece6a94e362d2eb5235dcd`)

The target is a Brief Research Report in Frontiers in Psychology (published 2026-01-01 per the scaffold metadata) that fits a moderated mediation model to 2013-2014 cross-sectional data from the China Education Panel Survey. The stated analytic sample is 12,319 students. The model tests whether teacher-student relationship (TSR) mediates the association between teacher care and social-emotional competence (SEC), and whether migration status moderates the path from teacher care to TSR. The canonical source is the JATS XML of the published article. The XML carries five table-wrap elements (Tables 1 to 5). Table 1 lists variable definitions and prints no statistics. Tables 2 to 5 print descriptive statistics, a correlation matrix, and regression output. The article lists no supplement and no data deposit, and the cache reports zero supplement files. Figures 1 to 3 were not used for any value in this audit.

## Audited Claims & Verbatim Quotes

The sample size is stated in Section 2.1 as "the final effective sample size retained for analysis was 12,319 students". The moderated mediation analysis is described in Section 2.3 as "Model 8 of the PROCESS macro" with "a bootstrap method with 5,000 resamples" used "to estimate the 95% confidence intervals for the moderation analysis". The mediation analysis in Section 3.4 is run with "the mediation model was tested using the SPSS macro PROCESS", and it controls for "gender, age, only-child status, parental education level, parental relationship quality, and family economic condition". Section 3.5 lists the moderated-model controls as "Gender, only-child status, parental education level, parental relationship quality, and family economic condition", which omits age.

The printed regression rows that were checked are quoted from the tables as extracted by the quote tool. Table 4 contains the row "Teacher care 0.19 22.47 *** [0.18,0.21]" for the total effect on SEC, "Teacher care 0.46 57.01 *** [0.44,0.47]" for the a-path to TSR, "Teacher care 0.11 11.02 *** [0.09,0.12]" for the direct effect on SEC, and "TSR 0.19 20.35 *** [0.18,0.21]" for the b-path. Table 5 contains "Teacher care 0.44 54.67 *** [0.43, 0.46]", "Migration status -0.03 -3.41 *** [-0.04, -0.01]", and "Teacher care × Migration status 0.05 6.78 *** [0.03, 0.06]". The Table 5 SEC row repeats the direct-effect and TSR figures from Table 4, so those figures are counted once.

Two descriptive percentages in Section 3.1 were compared with the Table 2 means. The text says "17.45% are migrant children" and "About 83.48% of parents report having a good relationship with each other". The Table 2 rows read "Migration status 1.19 0.39 1 2" and "Relationship between parents 1.85 0.36 1 2". These are compared in the verification section below and are not counted as findings.

## Deterministic Forensic Verification

Rows run: 7 regression_consistency checks, one for each coefficient row with a printed beta, t statistic, and 95 percent interval. Rows sealed: 7. Rows failed: 0. Each check uses sample_n 12319, ci_level 0.95, and a residual degree of freedom taken from the model size described in the methods (12311 for models with one focal predictor and six controls, 12310 for models with two focal predictors or three focal predictors and five controls). The arithmetic used in this audit computes SE as beta divided by t, then compares the printed interval with beta plus or minus 1.96 times that SE, within the rounding of the printed digits.

Printed values are beta, t, and the interval endpoints. Derived values are SE (beta divided by t), the implied interval, and the rounding-consistent beta range. The rounding-consistent range is the set of beta values within plus or minus 0.005 of the printed beta for which the implied interval endpoints fall within the rounding bounds of the printed endpoints. Each row passes with the feasible beta range shown in the table below.

| Check | Printed beta, t, CI | Implied SE | Implied 95% CI | Rounding-consistent beta range (share of rounding interval) | Status |
|---|---|---|---|---|---|
| Table 4, teacher care to SEC (total) | 0.19, 22.47, [0.18, 0.21] | 0.00846 | 0.1734 to 0.2066 | 0.19172 to 0.19500 (33%) | REPRODUCED_CLEAN, near threshold |
| Table 4, teacher care to TSR (a-path) | 0.46, 57.01, [0.44, 0.47] | 0.00807 | 0.4442 to 0.4758 | 0.45500 to 0.45921 (42%) | REPRODUCED_CLEAN |
| Table 4, teacher care to SEC (direct) | 0.11, 11.02, [0.09, 0.12] | 0.00998 | 0.0904 to 0.1296 | 0.10500 to 0.10612 (11%) | REPRODUCED_CLEAN, near threshold |
| Table 4, TSR to SEC (b-path) | 0.19, 20.35, [0.18, 0.21] | 0.00934 | 0.1717 to 0.2083 | 0.19365 to 0.19500 (13%) | REPRODUCED_CLEAN, near threshold |
| Table 5, teacher care to TSR | 0.44, 54.67, [0.43, 0.46] | 0.00805 | 0.4242 to 0.4558 | 0.44080 to 0.44500 (42%) | REPRODUCED_CLEAN |
| Table 5, migration status to TSR | -0.03, -3.41, [-0.04, -0.01] | 0.00880 | -0.0472 to -0.0128 | -0.02858 to -0.02500 (36%) | REPRODUCED_CLEAN |
| Table 5, teacher care x migration to TSR | 0.05, 6.78, [0.03, 0.06] | 0.00737 | 0.0355 to 0.0645 | 0.04500 to 0.04923 (42%) | REPRODUCED_CLEAN |

The table above is the verification record for all seven rows, and the bundle verification reports all seven as REPRODUCED_CLEAN. Each row passes, but the rounding-consistent band is narrow in several rows, and rows with a band below one quarter of the rounding interval are marked near threshold. Each row's CI and t relation is computed from the printed values and does not depend on the bootstrap procedure, which is stated only for the moderation analysis.

Several derived consistency relations were computed outside the kernel and are reported here without being counted as checks. The mediation identity gives c' + a x b = 0.11 + 0.46 x 0.19 = 0.197, with a rounding range of 0.189 to 0.206, which contains the printed total effect of 0.19. The indirect share implied by these printed values is about 46 percent, which the paper does not print. The simple-slope figures in Section 3.5 (migrant beta 0.54, non-migrant beta 0.42) imply a standardized interaction of 0.046 to 0.047 and a main effect of 0.441 to 0.443 under a standardized dummy coding for migration. Both are consistent with the printed 0.05 and 0.44 within rounding.

The model F statistics in Table 5 were checked against the printed R squared values. The TSR model reports R squared 0.24 and F 425.25. Under N 12319 this F implies R squared 0.2165 for eight predictors and 0.2372 for nine predictors, so the printed values are consistent with nine predictors, which is one more than the five controls listed in Section 3.5 would give. The SEC model reports R squared 0.13 and F 239.81, which implies eight predictors (R squared 0.1348), consistent with the six controls including age in Section 3.4. The degrees of freedom are not stated, so these F checks are not counted.

Descriptive values in Table 2 for the binary variables were checked for internal consistency between mean and SD. Gender (SD printed as "050"), only child (1.53, 0.50), migration status (1.19, 0.39), and parental relationship (1.85, 0.36) all reproduce their printed SDs from their printed means under a 1 and 2 coding, for means implying shares of 0.51, 0.53, 0.19, and 0.85. These binary-SD relations are identities and were not sealed as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the arithmetic linking each printed coefficient, its t statistic, and its 95 percent interval. Under the normal approximation, a coefficient with t statistic t has SE beta divided by t, and its interval is beta plus or minus 1.96 times that SE. The check asks whether some beta and t within their printed rounding bounds produce an interval whose endpoints round to the printed endpoints. For the Table 4 total effect, the printed beta 0.19 and t 22.47 imply an interval of 0.1734 to 0.2066. That interval rounds to the printed 0.18 and 0.21 only if beta is at least 0.19172, so the total-effect row is consistent only in the upper part of its rounding interval.

For the direct effect of teacher care on SEC in Table 4, the rounding-consistent beta band is 0.10500 to 0.10612. The TSR to SEC path has a band of 0.19365 to 0.19500. These two rows are the most sensitive to rounding, and they are the rows marked near threshold. The counterfactual reading is that the printed interval for each row is reproduced by the printed t statistic only if the coefficient is at the upper or lower edge of its rounding interval, not at its midpoint. No value was asserted as a finding on this basis.

No "would be flagged" threshold is asserted in this report. Each sensitivity band above is derived from the printed beta, t, and endpoints under the rounding bounds described in the verification section. The mediation identity and the simple-slope relations are reported as derived consistency values and do not change any verdict.

## Falsification Checks & Alternative Explanations

The falsification checks required for a REPRODUCED_CLEAN verdict were recorded for each sealed row as the methods quote. The methods quote for Table 4 is the PROCESS Model 4 statement in Section 3.4. The methods quote for Table 5 is the bootstrap statement in Section 2.3.

Several discrepancies were observed and are recorded here without being counted as findings.

1. Migrant share. Section 3.1 states that 17.45 percent of the sample are migrant children. The Table 2 migration row (mean 1.19, SD 0.39, range 1 to 2) implies a share of about 18.5 to 19.5 percent under a 1 and 2 coding, and the SD of 0.39 also implies about 19 percent. The difference between the text value and the table-implied value is about 1.0 to 2.0 percentage points, larger than the 0.2 point tolerance. No kernel check in the catalogue compares a text percentage with a Table 2 mean, so this is not sealed as a FINDING_CONFIRMED record. It is listed for orchestrator review, and the reason may be a different analytic sample or missing-data handling that the paper does not describe.
2. Parent relationship share. Section 3.1 states that 83.48 percent of parents report a good relationship. The Table 2 row (mean 1.85, SD 0.36, range 1 to 2) implies a share of about 84.5 to 85.5 percent. The gap is about 1.0 to 2.0 percentage points. It is recorded on the same basis as item 1 and is not sealed.
3. Gender coding. Table 1 defines gender as 1 male and 0 female, while the Table 2 mean of 1.51 matches the stated 50.7 percent male only if male is coded 2. The coding cannot be resolved from the paper, so the mean is recorded as ambiguous.
4. Gender SD typo. The Table 2 SD for gender is printed as "050". Given the mean and the binary coding, the intended value is 0.50. This is a single-cell typo and is not counted.
5. Correlation stars. All correlations in Table 3 carry two stars, which the table legend assigns to p below 0.01. At N 12319 a correlation of -0.06 corresponds to a two-sided p of about 2.5 times 10 to the minus 11, which would carry three stars. The significance decision is unchanged, so this is not counted.
6. Model degrees of freedom. The TSR-model F statistic implies nine predictors, consistent with age being included, whereas Section 3.5 lists the controls without age. This is an unstated model degree-of-freedom difference and is not counted.
7. Bootstrap scope. The bootstrap method is stated only for the moderation analysis. The interval method for the mediation rows in Table 4 is not stated. The checks treat both sets of intervals as normal-approximation intervals within rounding.

Alternative explanations for the printed statistics that the methods leave open include a different denominator for the Table 2 categorical means, a different coding of the binary variables, and the inclusion or omission of age in the moderated model. Each of these would change the descriptive or df reading and none of them produces an arithmetic impossibility in the seven regression rows.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the seven regression rows listed above. It covers only the arithmetic consistency of printed coefficients, t statistics, and 95 percent intervals, with the printed sample size of 12,319. It does not assess the causal design, the measurement validity of teacher care, TSR, or SEC, the common-method-bias test (which reports a first-factor share of 23.56 percent and cannot be recomputed from the paper), or the choice of covariates.

No raw data, codebook, or analysis script was available, and the article lists no supplement. The CEPS survey may carry sampling weights that the article does not mention, so any weighting effect cannot be assessed. The reported residual degrees of freedom are inferred from the described model size and are not printed. The discrepancies in items 1 and 2 of the falsification section are not counted and remain open for the orchestrator to decide. No values were read from any figure image. The verdict does not extend to the simple-slope tests in Section 3.5 or to the Table 3 correlations, which were not run as kernel checks.

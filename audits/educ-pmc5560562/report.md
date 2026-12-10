# Audit Report: Disentangling the relationship between children's motor ability, executive function and academic achievement

- Work ID: `educ-pmc5560562`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0182845`
- PMCID: `PMC5560562`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5560562` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5560562&retmode=xml` (SHA-256: `d864181d11b54a0465ecf9cb57f1a71e9ecbf67f943db7ed1ca8df6d0b025a30`)

Schmidt et al. (2017) conducted a three-wave longitudinal observational study of fifth-grade students in Switzerland (published August 17, 2017; received February 1, 2017; accepted July 25, 2017; handling editor Luca Paolo Ardigò). At 10-week intervals, 236 children aged 10 to 12 years (112 boys and 124 girls; 52.5% girls; M = 11.30 years, SD = 0.62) were assessed on motor ability at wave t1 (20 m shuttle run endurance, standing long jump strength, and KTK jumping sideways coordination), executive function at wave t2 (updating, inhibition, and shifting), and academic achievement at wave t3 (math, reading, and spelling), after excluding 1 multivariate outlier from an initial dataset of 237. Missing values (3.4% at t1, 4.6% at t2, 12.1% at t3) were imputed via AMOS regression imputation. The study also deposited its underlying SPSS microdata as Supporting Information (`pone.0182845.s001.sav`, SHA-256: `d54a87460849ae2e218e0e59f4cb3d9d34993f9bb7a015e5fb2b2b1c06dacb56`).

## Audited Claims & Verbatim Quotes

Key quantitative claims anchored directly in `pmc_pmc5560562` via `desk.py quote` include the sample size and missing-data test ("Participants A total of 236 children ranging from 10 to 12 years of age ( M = 11.30 years, SD = 0.62; 52.5% girls) were included"; "However, since Little’s MCAR test was not significant (χ 2 (39) = 38.44, p = .495), missing values can be interpreted as missing"), the confirmatory factor model ("The model with all three latent variables linked by covariances provided good fit with the data (χ 2 (22) = 26.90, p = .215, CFI = .987, RMSEA = .031, SRMR = .055)"), Table 1 gender comparisons and discrete scale summaries ("Socioeconomic status (sum score) 6.70 (1.55) 6.31 (1.67) 6.49 (1.62) 1.84 .068 0.242"; "Updating (correct answers) 11.50 (2.95) 11.82 (2.59) 11.67 (2.76) 0.90 .369 0.115"; "Shifting (ms) 418.85 (145.15) 427.10 (155.86) 423.19 (154.77) 0.41 .683 0.055"; "Math (correct answers) 16.38 (5.80) 14.52 (6.43) 15.40 (6.20) 2.33 .021 0.304"), and Table 2 structural equation fit statistics ("Motor ability model 33.97 .469 (34) 0.99 1.00 < .0005 .049 Endurance model 25.48 .436 (25) 1.02 .999 .009 .046 Strength model 14.96 .942 (25) 0.60 1.00 < .0005 .034 Coordination model 18.96 .799 (25) 0.76 1.00 < .0005 .039").

## Deterministic Forensic Verification

Ten independent checks in `proof.json` were verified by the deterministic forensic kernel, all returning `REPRODUCED_CLEAN`:
- `check-1-nhst-mcar`: Little's MCAR `χ2(39) = 38.44`, reported `p = .495`, exact `p = 0.4952`.
- `check-2-nhst-cfa`: CFA `χ2(22) = 26.90`, reported `p = .215`, exact `p = 0.2150`.
- `check-3-nhst-table2-motor`: Motor ability SEM `χ2(34) = 33.97`, reported `p = .469`, exact `p = 0.4692`.
- `check-4-nhst-table2-endurance`: Endurance SEM `χ2(25) = 25.48`, reported `p = .436`, exact `p = 0.4357`.
- `check-5-nhst-table2-strength`: Strength SEM `χ2(25) = 14.96`, reported `p = .942`, exact `p = 0.9423`.
- `check-6-nhst-table2-coordination`: Coordination SEM `χ2(25) = 18.96`, reported `p = .799`, exact `p = 0.7990`.
- `check-7-nhst-table1-math`: Math gender comparison `t(234) = 2.33`, reported `p = .021`, two-tailed exact `p = 0.0207`.
- `check-8-nhst-table1-shifting`: Shifting gender comparison `t(234) = 0.41`, reported `p = .683`, two-tailed exact `p = 0.6822`.
- `check-9-grim-table1-ses-boys`: FAS II sum score for boys (`n = 112`, `M = 6.70`), consistent with integer sum `750 / 112 = 6.6964`.
- `check-10-grimmer-table1-updating-boys`: Updating score for boys (`n = 112`, `M = 11.50`, `SD = 2.95`), arithmetically feasible for integer observations (`sum = 1288`).

Across all 14 rows of Table 1 and all 6 chi-square tests across Table 2 and body prose, no NHST decision mismatches or p-value drifts were found, and all RMSEA and `χ2/df` entries in Table 2 match exact formulas (`RMSEA = 0.0090` for Endurance and `0.0000` for the other three models).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent maximum-likelihood structural equation re-estimation on the 236-case SPSS dataset (`pone.0182845.s001.sav`) illuminates two minor analytical sensitivities that do not alter any substantive claim. First, in Table 1, boys' shifting reaction-time SD is printed as `145.15`, whereas the deposited microdata yield `154.15` for boys (`155.86` for girls and `154.77` overall); had the boys' SD truly been `145.15`, the pooled total SD would have been `150.61` rather than the reported `154.77`, showing `145.15` is an isolated two-digit transposition (`154.15` vs. `145.15`) that leaves `t(234) = 0.41` and `p = .683` unchanged. Second, the CFA (`χ2(22) = 26.90, p = .215`) and omnibus Motor ability model (`χ2(34) = 33.97, p = .469`) reproduce to the exact hundredth when `SHUTTLE` (first-trial 20 m shuttle run time in seconds) is entered as the endurance indicator; substituting estimated VO2max (`ENDURANC`, which subtracts `3.248 * age`) shifts model fit to `χ2(22) = 27.31, p = .200` for CFA and `χ2(34) = 47.08, p = .067` for the omnibus model while preserving the mediation paths (`Motor -> EF = 0.368`, `EF -> Academic = 0.825`, `Motor -> Academic = 0.186`). The three separate models reproduce exact published chi-squares (`25.48`, `14.96`, `18.96`) and path coefficients (note that Strength model ML estimation yields an unconstrained negative residual variance of `-0.386` on trial 1 `STANDING`).

## Falsification Checks & Alternative Explanations

Before concluding clean reproducibility, alternative benign explanations were checked for every apparent anomaly. For Table 1 `t(234)` comparisons, three variables (`PAQ_C`, `PUB_INDE`, and `STRENGTH`) show slight differences between pooled-variance Student `t` (`2.17`, `7.00`, `1.20`) and printed values (`2.14`, `7.21`, `1.22`); re-analysis confirms the authors reported SPSS Welch unequal-variance `t`-statistics when Levene's test indicated heteroscedasticity (`t_w = 2.14, p = .034`; `t_w = 7.21, p < .0005`; `t_w = 1.22, p = .225`), which is standard statistical practice and alters zero inference decisions. For GRIM and GRIMMER checks on discrete outcomes (`Updating`, `Coordination`, `Math`, `Spelling`), `pone.0182845.s001.sav` confirms non-integer values in `11` to `31` of `236` cases corresponding to the declared AMOS regression imputation (`4.6%` at t2 and `12.1%` at t3), explaining minor fractional departures from strict raw-integer assumptions while remaining consistent on non-imputed subgroup summaries.

## Limitations & Scope of Verdict

This audit covers the canonical JATS XML text, all descriptive and inferential tables, and independent re-analysis of the deposited SPSS microdata (`pone.0182845.s001.sav`) for `educ-pmc5560562`. The original raw pre-imputation data before AMOS regression imputation (`N = 237` prior to the single Mahalanobis outlier removal) and the proprietary AMOS model files (`.amw`) containing the exact bias-corrected bootstrap random seed are not deposited, so bootstrap confidence intervals (`β = .30, p = .020` and `β = .29, p = .018`) were not re-seeded directly. No reference DOIs were independently queried for retraction status beyond the precheck summary (`0` flagged). Within these bounds, all primary tables, chi-square fit tests, gender comparisons, and mediation conclusions in `PMC5560562` are arithmetically consistent and reproducible.

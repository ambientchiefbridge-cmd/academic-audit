# Audit Report: Psychometric validation of the positive youth development scale-short form in Peruvian university students

- Work ID: `educ-pmc13661508`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1909136`
- PMCID: `PMC13661508`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13661508` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13661508&retmode=xml` (SHA-256: `b43fcca909e7b2d260dd342f3ecb48f1ea12b858e98b0f804b85d317e4c0f857`)

The paper validates a Spanish-language version of the 34-item Positive Youth Development Short Form (PYD-SF) in 1,015 university students in Peru, aged 18 to 30. The sample is a non-probability convenience sample of enrolled students. The study reports a five-factor confirmatory model (competence, confidence, character, caring, connection) fitted with the diagonally weighted least squares (DWLS) estimator for ordinal data, a bifactor comparison, reliability and discriminant-validity coefficients, a sex invariance sequence, and correlations with a purpose-in-life measure. The Methods state that the original dataset held 1,030 participants and that 15 participants aged 17 were excluded, leaving 1,015. Precheck found five tables, one figure and one supplement, and no printed test statistic for the NHST scan. The five tables hold item descriptives and loadings, fit indices, reliability and discriminant-validity coefficients, invariance differences and a correlation matrix. None of them contains counts or percentages other than the sex composition stated in the Methods text.

## Audited Claims & Verbatim Quotes

The primary claim is that the five-factor PYD-SF structure fits the sample (Table 2). The supporting claims are the sample composition (Methods), the correlation structure among the five dimensions and purpose in life (Table 5), and the invariance sequence (Table 4). The quoted source windows used as locators are:

- Table 2 fit rows: "Initial correlated five-factor model without residual covariances 5366.95 517 0.950 0.946 0.078 0.096 [0.094] [0.099]"; "Final correlated five-factor model with six residual covariances 2903.67 511 0.975 0.973 0.061 0.068 [0.066] [0.070]"; "Bifactor model 3553.06 487 0.968 0.964 0.069 0.079 [0.076] [0.081]"
- Sample: "The final sample comprised 1,015 university students (449 men [44.2%] and 566 women [55.8%])"
- Table 5 rows: "5. Connection 3.5 0.6 0.538 ** 0.554 ** 0.452 ** 0.299 ** ... 6. Purpose in life 3.9 0.7 0.488 ** 0.562 ** 0.387 ** 0.192 ** 0.464 **"

The Table 1 item values, Table 3 coefficients and Table 4 invariance values were read from the cached JATS table text and compared with the printed numbers by hand. Each transcribed number matched the source table.

## Deterministic Forensic Verification

Five kernel checks are sealed in `proof.json`. All five reproduce (`REPRODUCED_CLEAN`):

- `chk-01`: initial five-factor model RMSEA. From chi-square 5366.95, df 517 and N = 1,015, the kernel gives 0.09618 with the N-1 denominator and 0.09614 with N. The printed value is 0.096.
- `chk-02`: final five-factor model RMSEA. From chi-square 2903.67 and df 511, the kernel gives 0.06795 (N-1) and 0.06792 (N). The printed value is 0.068.
- `chk-03`: bifactor RMSEA. From chi-square 3553.06 and df 487, the kernel gives 0.07880 (N-1) and 0.07876 (N). The printed value is 0.079.
- `chk-04`: Table 5 correlation matrix (six variables, lower triangle printed, diagonal set to 1). The kernel's positive semi-definite feasibility check passes. The smallest eigenvalue of the printed matrix is 0.31.
- `chk-05`: sex composition of N = 1,015. Men, 449, give 44.2%, and women, 566, give 55.8%. Both printed percentages reproduce, and the printed counts sum to the printed N.

Derived checks, not sealed. Each value below was computed from printed numbers. The status of each is stated.

- Table 1, R-squared against squared standardized loading (34 items). Every item matches within rounding. Example: item 1, 0.614 squared is 0.377; item 21, 0.825 squared is 0.681. No sealed kernel mode takes a loading with a printed R-squared and no test statistic.
- Table 1, 95% confidence intervals against loading plus or minus 1.96 times SE (34 items). Every printed interval lies inside the bounds implied by the rounding of its loading and SE. Not bound to a kernel mode.
- Table 2, RMSEA 90% confidence intervals, computed from the noncentral chi-square with the N-1 denominator. Initial model: 0.093862 to 0.098525 (printed 0.094 to 0.099; the upper limit is close to the rounding boundary). Final model: 0.065561 to 0.070368 (printed 0.066 to 0.070). Bifactor: 0.076375 to 0.081239 (printed 0.076 to 0.081). All six printed limits reproduce. No kernel mode checks interval bounds.
- Table 3, composite reliability, derived from the Table 1 loadings by the standard formula. Competence 0.7755 (printed 0.775), Confidence 0.9084 (0.908), Character 0.7984 (0.798), Caring 0.8047 (0.805) reproduce. Connection derives to 0.8169 against printed 0.816. Rounding of the loadings moves that value by at most 0.0004, so the printed figure sits at the edge of the reachable range. Reported, not sealed, because no kernel mode computes composite reliability.
- Table 3, ordinal alpha, omega3, HTMT and omega hierarchical values. These need polychoric item correlations and item-level data, which the article does not print. Not reproducible from printed values.
- Table 4, invariance differences. The 12 printed changes (delta CFI, delta SRMR, delta RMSEA for four steps) reproduce by subtraction of the printed model values. The degrees-of-freedom steps are 68, 29, 29 and 34. No kernel mode checks invariance differences, and the paper does not state the parameterization behind the df steps.
- Table 5, factor means against the unweighted average of the Table 1 item means. Competence 3.27 (printed 3.3), Confidence 3.60 (3.6), Character 3.77 (3.8), Caring 3.68 (3.7), Connection 3.49 (3.5). All five reproduce. No kernel mode checks means of item means.
- Table 5, significance marks. Every starred correlation is 0.123 or larger, which is consistent with p below 0.01 at N = 1,015. This is a consistency observation only, because no test statistic is printed.
- Table 1, skewness, kurtosis, item means and SDs. These cannot be recomputed without item-level data, which the article does not print.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values come from the JATS text of Tables 1 to 5 and from the Methods sample sentence. Derived values are the RMSEA values recomputed from chi-square, df and N; the RMSEA 90% intervals from the noncentral chi-square; the composite reliabilities from loadings; and the factor means from item means. No value was read from a figure image.

The RMSEA results do not depend on the denominator choice. The N-1 and N versions round to the same printed value for all three models. The sealed kernel flags an RMSEA only when the reported value differs from both recomputed values by more than 0.015. An error of that size would have been flagged, and a smaller one would pass, so the sealed checks confirm the printed values at the precision the paper prints.

For composite reliability, moving each loading by half a unit of its printed third decimal changes Connection's CR by at most 0.0004. This is why the 0.816 figure is recorded as sitting at the edge of the reachable range rather than as a defect. No value in this bundle is a confirmed error.

## Falsification Checks & Alternative Explanations

- Denominator. The RMSEA checks were run with both the N-1 and N denominators. Both reproduce every printed RMSEA to three decimals, so the printed values do not depend on which denominator the software used.
- Estimator. The Methods state that the fit indices and loadings come from the DWLS estimator for ordinal data. The printed chi-square values are consistent with that estimator's reporting, but the chi-square itself cannot be recomputed from the printed values, so the RMSEA checks take the printed chi-square as given.
- Sample. The N of 1,015 is the same number used in the RMSEA recomputation and the sex percentages. The Methods report that 15 participants aged 17 were excluded from 1,030, which is consistent with 1,015.
- Correlation type. Table 5 does not state whether its correlations are Pearson or polychoric. Positive semi-definiteness holds for either type of matrix, so the sealed check does not depend on that choice.
- Connection CR. A composite reliability computed from unrounded loadings could round to 0.816. The printed loadings cannot exclude that, so the value is not treated as a finding.
- Invariance differences. The printed changes match subtraction exactly, so no arithmetic alternative needs testing. Whether the df steps follow the stated models depends on parameterization the paper does not state, so those steps are not tested.

## Limitations & Scope of Verdict

The verdict is `REPRODUCED_CLEAN`. Five substantive kernel checks reproduce and no kernel check fails. The verdict covers only what those five checks test: three RMSEA values, the positive semi-definiteness of the Table 5 correlation matrix, and the sex composition of the sample. It does not validate the instrument, its reliability, its discriminant validity, or its invariance conclusions. The derived values listed above reproduce or sit near a threshold, but none of them is sealed. Supplementary Table S1 was not retrieved, so item-level IECV values are not examined. The item-level data behind the reliability and HTMT coefficients are not in the article, so those coefficients cannot be checked from their inputs. The Methods also describe latent mean differences between men and women, which are reported only in the text and cannot be checked from the printed tables. This audit makes no claim about how the printed values were produced.

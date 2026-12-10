# Audit Report: Self-Efficacy, Satisfaction, and Academic Achievement: The Mediator Role of Students' Expectancy-Value Beliefs

- Work ID: `educ-pmc5513915`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.01193`
- PMCID: `PMC5513915`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5513915` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5513915&retmode=xml` (SHA-256: `0a55ba63dfe7e879e33299dddd999c76b7cc7e73e044887dd1ca5bf6e09ec262`)

This audit examines Doménech-Betoret, Abellán-Roselló, and Gómez-Artiga (2017), published in *Frontiers in psychology* (received May 1, 2017; accepted June 30, 2017; published July 18, 2017; handling editor Jesus de la Fuente). The study investigates whether Spanish secondary students' expectancy-value beliefs mediate the relationships between general academic self-efficacy and two outcomes measured later in the school year: academic achievement and teaching-process satisfaction. The enrolled sample comprises 797 students across 36 classrooms in three schools (one private, two public) spanning levels 1st ESO through 4th ESO (404 male, 50.7%; 393 female, 49.3%; ages 12 to 17 years), alongside 23 participating teachers (63.88% of classes). For measurement validation, the authors split the sample randomly into calibration subsample 1 (`n = 399`) for exploratory factor analysis (EFA) and validation subsample 2 (`n = 398`) for confirmatory factor analysis (CFA) using ML and ML Robust (Satorra-Bentler) estimation in EQS, and noted that 23 students did not complete all scales during full-sample structural analyses.

## Audited Claims & Verbatim Quotes

In the Results section (`.//sec[@id='s3']`), the CFA of the 13-item Expectancy-Value scale on Sample 2 (`n = 398`) reports:

> "Confirmatory Factor Analysis (Sample 2). The fit indices values obtained using the ML (χ 2 = 136.238; p = 0.000, d.f . = 94; χ 2 / d.f . = 1.449; NFI = 0.963; NNFI = 0.985; CFI = 0.988; GFI = 0.960; AGFI = 0.942; RMSEA = 0.034) and ML Robust (Satorra-Bentler scaled χ 2 = 117.663; p = 0.000, d.f . = 94; χ 2 / d.f . = 1.251; NFI = 0.963; NNFI = 0.990; CFI = 0.992; IFI = 0.992; MFI = 0.971; RMSEA = 0.025) estimation methods indicated that the model fitted the data."

In Table 3 (`.//table-wrap[@id='T3']`), the structural equation models report:

> "M1A Direct effects ML method 194.52 0.000 34 0.93 0.95 0.92 0.078"
> "ML Robust Method 343.17 0.000 100 0.89 0.91 0.056"

In Table 1 (`.//table-wrap[@id='T1']`), the school-by-level sample distribution states row totals `72`, `238`, and `487` across `NSLL` (`37`, `35`), `IESLP` (`37`, `84`, `85`, `32`), and `IESFR` (`169`, `111`, `107`, `100`), with level totals `243`, `230`, `192`, and `132` (`Total = 797`, `Total = 36` classrooms). In Table 2 (`.//table-wrap[@id='T2']`), factor means and standard deviations include `Study techniques` (`4` items, `M = 2.88`, `S.D. = 0.81`) and `Cost expectancy` (`4` items, `M = 2.37`, `S.D. = 1.05`).

## Deterministic Forensic Verification

Seven deterministic kernel checks in `proof.json` were executed against the canonical JATS XML:

1. `chk_cfa2_robust_nhst` (`nhst` — `MINOR_NHST_DRIFT`): For the Expectancy-Value CFA Sample 2 ML Robust model (`test_type="chi2"`, `stat=117.663`, `df1=94`, `reported_p=0.0`, `p_operator="="`, `p_decimals=3`), the exact upper-tail chi-square probability is `p = 0.04979713` (`0.050` rounded to three decimal places). The discrepancy from the reported `p = 0.000` is `+0.04979713` (`99.6` times the three-decimal rounding half-ULP of `0.0005`), exceeding the kernel minor-drift threshold (`0.005`) while remaining on the same side of the `alpha = 0.05` boundary (`0.0498 < 0.05`).
2. `chk_cfa2_ml_nhst` (`nhst` — `REPRODUCED_CLEAN`): For the companion Expectancy-Value CFA Sample 2 ML model (`stat=136.238`, `df1=94`, `reported_p=0.0`), the exact probability is `p = 0.00290044` (`0.003` rounded to three decimals). Although larger than `0.000`, the `0.0029` difference falls below the kernel's `0.005` minor-drift threshold.
3. `chk_sem_m1a_ml_nhst` (`nhst` — `REPRODUCED_CLEAN`): Table 3 model M1A ML (`stat=194.52`, `df1=34`, `reported_p=0.0`) yields exact `p = 2.11e-24`, reproducing `p = 0.000`.
4. `chk_sem_m2s_robust_nhst` (`nhst` — `REPRODUCED_CLEAN`): Table 3 model M2S ML Robust (`stat=343.17`, `df1=100`, `reported_p=0.0`) yields exact `p = 2.15e-28`, reproducing `p = 0.000`.
5. `chk_table1_contingency` (`contingency` — `REPRODUCED_CLEAN`): All Table 1 row totals (`[72, 238, 487]`), column totals (`[243, 230, 192, 132]`), and grand total (`797`) sum exactly without margin errors.
6. `chk_table2_study_tech_grimmer` (`grimmer` — `REPRODUCED_CLEAN`): Under `n = 399` and `items_per_score = 4` on a `1–4` scale, `M = 2.88` and `S.D. = 0.81` are arithmetically feasible.
7. `chk_table2_cost_expectancy_grimmer` (`grimmer` — `REPRODUCED_CLEAN`): Under `n = 399` and `items_per_score = 4` on a `1–5` scale, `M = 2.37` and `S.D. = 1.05` are arithmetically feasible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the chi-square distribution with `df = 94`, reporting `p = 0.000` to three decimal places requires `p < 0.0005`. At `df = 94`, achieving `p < 0.0005` requires a chi-square statistic of at least `145.7513`, which is `28.09` units larger than the reported Satorra-Bentler scaled chi-square of `117.663`. Conversely, holding `117.663` fixed, achieving `p <= 0.0005` would require `df <= 71` (`p = 0.00042`), which would force `chi2 / df >= 1.657` and `RMSEA >= 0.041` (at `n = 398`), contradicting the paper's reported `chi2 / d.f. = 1.251` and `RMSEA = 0.025`. Across all twelve chi-square models in the paper (four CFA tests and eight SEM tests in Table 3), every model was printed with `p = 0.000` (or `0.0000`), suggesting a blanket `p = 0.000` entry across tests that overlooked `0.0029` (`CFA2 ML`) and `0.0498` (`CFA2 ML Robust`).

## Falsification Checks & Alternative Explanations

We tested three alternative explanations for the `CFA2 ML Robust` discrepancy (`p = 0.0498` vs. `p = 0.000`):

1. **Satorra-Bentler scaling and distributional reference**: As stated in Materials and methods (`Satorra and Bentler (1988, 1994)` in `EQS`), the Satorra-Bentler scaled chi-square is specifically rescaled so that its asymptotic reference distribution is standard `chi2(df)`.
2. **Degrees-of-freedom or statistic typo**: Reported `chi2 / d.f. = 1.251` matches `117.663 / 94 = 1.2517` (truncated to three decimals), and `RMSEA = 0.025` matches `sqrt((117.663 - 94) / (94 * 397)) = 0.0252` at `n = 398`. Both companion fit indices independently confirm `117.663` and `94`.
3. **Tailedness or multiple-comparison adjustments**: Chi-square goodness-of-fit tests are strictly upper-tailed, and multiplicity adjustments only inflate rather than reduce p-values, so neither could convert `0.0498` into `0.000`.

## Limitations & Scope of Verdict

This audit is scoped to the canonical JATS XML text and embedded tables (`Tables 1–3`). Two minor reporting observations outside the seven kernel checks are noted for completeness: in Table 2, the four Expectancy-Value factor variances sum to `61.70%` (`19.43 + 14.50 + 14.25 + 13.52`) while the scale header prints `77.06`, and in Table 3, all eight reported RMSEA values align with `N = 774` (`797 - 23` incomplete cases noted in Results) rather than the caption's `N = 797`, alongside minor two-decimal rounding differences from text (`0.926` printed as `0.92`, `0.938` as `0.93`). Neither raw survey microdata, EQS output logs, nor the covariance matrices underlying Figures 1–3 were deposited, so structural path coefficients in Figures 2 and 3 could not be independently recomputed. Because the confirmed `p = 0.0498` vs. `p = 0.000` discrepancy does not cross the `0.05` threshold and CFA model evaluation in the paper rests on `CFI = 0.992`, `NNFI = 0.990`, and `RMSEA = 0.025`, the substantive measurement conclusion is unaffected.

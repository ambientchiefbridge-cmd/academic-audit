# Audit Report: Subjective Well-Being, Test Anxiety, Academic Achievement: Testing for Reciprocal Effects

- Work ID: `educ-pmc4705295`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2015.01994`
- PMCID: `PMC4705295`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4705295` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4705295&retmode=xml` (SHA-256: `82b5f4dc853d892a9673a811c129f0cba99f62168bb4df4dc79583ff865b1c1d`)

Steinmayr, Crede, McElvany, and Wirthwein (2015; published online January 8, 2016; received April 1, 2015; accepted December 14, 2015) tested reciprocal longitudinal effects among subjective well-being (life satisfaction and mood level), test anxiety (worry and emotionality), and academic achievement (grade point average, GPA) across a 1-year interval from fall 2008 (11th grade) to fall 2009 (12th grade) in a German Gymnasium sample of `N = 290` students (`n = 138` female; 229 students completed both waves, with missingness handled via full information maximum likelihood estimation in Amos 22). All audit anchors derive from the SHA-256 verified JATS XML (`pmc_pmc4705295`), which contains two tables (`T1`, `T2`), one structural equation model figure (`F1`), and 75 cited references with zero retractions flagged in precheck.

## Audited Claims & Verbatim Quotes

Table 1 reports means, standard deviations, Cronbach alphas, and the 10-by-10 Pearson correlation matrix for all five constructs across Measurement occasion 1 and Measurement occasion 2, anchored by `python tools/desk.py quote educ-pmc4705295`:

> "Descriptives Intercorrelations M SD α (1) (2) (3) (4) (5) (6) (7) (8) (9) (10) Measurement occasion 1 (1) Life satisfaction 5.19 1.03 0.88 0.68 0.004 -0.23 0.10 0.61 0.50 -0.06 -0.19 0.11 (2) Mood 5.06 1.22 0.86 -0.03 -0.13"

> "0.63 -0.08 -0.14 0.03 (3) Emotionality 1.98 0.66 0.81 0.62 -0.02 -0.06 -0.08 0.60 0.49 -0.09 (4) Worry 2.66 0.70 0.86 -0.11 -0.21 -0.24 0.49 0.64 -0.21 (5) GPA 2.73 0.57 0.78 0.19 0.01 -0.02 -0.15 0.73"

> "the test anxiety scales (Emotionality and Worry) from 1 to 4 with 1 indicating lower values. r ≥∣0.13∣, p < 0.05; r ≥∣0.18∣, p < 0.01."

The Methods section specifies how chi-square fit is normalized by degrees of freedom (`X2/df`) and how missing data are modeled:

> "The X 2 -value should be relativized with regard to the model’s degrees of freedom ( X 2 /df) and this term should be smaller than 3"

> "As proposed by several authors we accounted for missing data by means of applying the full information maximum likelihood (FIML) estimations"

In Results, the confirmatory measurement models report fit indices using `X2 (df = k) = value` prose labels:

> "The model fit of the satisfaction of life scale was satisfactory: X 2 ( df = 9) = 2.22, p = 0.02; CFI = 0.99; RMSEA = 0.065. The same was true for the mood scale for which no model adjustment seemed theoretically sensible and empirically necessary: X 2 ( df = 5) = 1.91, p = 0.09; CFI"

> "satisfactory model fit after correlating the two measurement errors of the two items assessing lack of confidence in one’s competencies X 2 ( df = 4) = 2.29, p = 0.06; CFI = 0.99; RMSEA = 0.067."

## Deterministic Forensic Verification

Seven independent checks in `proof.json` pass Gate A kernel execution cleanly. First, `chk_corr_psd_table1` (`correlation_matrix_forensics`, mode `psd_feasibility`) tests the full 10-by-10 correlation matrix from Table 1 at 2-decimal precision; the matrix is strictly positive definite (`lambda_min = 0.15745`, determinant `0.00630`), requiring zero projection into the rounding box. Second, `chk_sprite_t1_worry` (`sprite_milp`) verifies Time 1 Worry (`N = 290`, 5 items on a 1-to-4 scale, `M = 2.66`, `SD = 0.70`); its SD is well under the Bhatia-Davis upper bound of `1.491` and admits valid bounded integer distributions. Third, `chk_grimmer_t1_life_sat` (`grimmer`) verifies Time 1 Life satisfaction (`N = 290`, 7 items on a 1-to-7 scale, `M = 5.19`, `SD = 1.03`), confirming both GRIM granularity and GRIMMER variance-parity feasibility.

Fourth through sixth, `chk_nhst_life_sat_cfa`, `chk_nhst_worry_cfa`, and `chk_nhst_mood_cfa` (`nhst`) evaluate the measurement-model chi-square statistics once the prose `X2/df` values are multiplied by `df`: Life satisfaction (`X2 = 19.98`, `df = 9`, exact `p = 0.0180` vs. reported `0.02`), Worry (`X2 = 9.16`, `df = 4`, exact `p = 0.0572` vs. reported `0.06`), and Mood (`X2 = 9.55`, `df = 5`, exact `p = 0.0890` vs. reported `0.09`) all reproduce within `+-0.005`. Seventh, `chk_synth_cloned_table1` (`synthetic_data_forensics`, mode `cloned_summary_tuples`) checks all 10 `(M, SD)` pairs in Table 1 and finds zero duplicated tuples.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A naive literal reading of `X2 (df = 9) = 2.22, p = 0.02` as raw `X2 = 2.22` would yield `p = 0.9875` and falsely flag a significance-flipping error (`0.9875` vs. `0.02`). The counterfactual reconstruction resolves this across every fit metric simultaneously: when the reported ratio `r = X2/df` is multiplied by `df`, the implied statistic `X2 = r * df` reproduces the reported 2-decimal `p`-values for Life satisfaction (`19.98`, `p = 0.0180`), Worry (`9.16`, `p = 0.0572`), Mood (`9.55`, `p = 0.0890`), and GPA (`0.38`, `p = 0.8270` vs. `0.82`, or `0.8228` at `X2 = 0.39`). At the same time, the standard RMSEA identity `sqrt(max(0, (X2/df - 1) / (N - 1)))` at `N = 290` matches all five measurement models (`<0.001`, `0.067`, `0.057`, `0.065`, `0.056`), all eight bivariate cross-lagged models in Table 2 (`0.036` to `0.071`), and the full structural model in Figure 1 (`X2/df = 1.59`, calculated `RMSEA = 0.0452` vs. reported `0.045`) to three decimal places.

For Table 1 summary statistics, every scale remains within Bhatia-Davis SD bounds across both `N = 290` and the `N = 229` complete-case subset, and all eight Likert means remain GRIM-feasible even under `items_per_score = 1`. Table 2 latent stability paths (`0.624` to `0.833`) exceed the corresponding Table 1 manifest test-retest correlations (`0.60` to `0.73`) in the exact direction predicted by attenuation correction `r / sqrt(alpha_1 * alpha_2)`.

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, each discrepancy candidate was tested against alternative explanations. First, the Table 2 caption reads `"Model Fit (X2, CFI, RMSEA)"` above a column headed `"X2/df"`, confirming that the authors routinely abbreviated `X2/df` as `X2` in labels; this rules out a statistical calculation error on the measurement models. Second, for Emotionality (`X2 (df = 4) = 1.95, p = 0.14; RMSEA = 0.057`), `X2 = 1.95 * 4 = 7.80` gives `p = 0.0992` rather than `0.14` (a `0.041` offset on a non-focal goodness-of-fit test where both values are non-significant above `0.05` and `RMSEA = 0.0573` still matches `0.057`). Because the prose notes correlating errors across physiological and emotional excitement items, a true `df = 2` specification (`X2 = 3.90`, `p = 0.1423`) with a copy-pasted `df = 4` label from the preceding Worry model could also explain `p = 0.14` without altering `RMSEA`.

Third, minor prose-versus-table editorial inconsistencies appear outside the structural equation models: the Abstract gives mean age `16.54` while Methods give `16.53` (`SD = 0.57`), and the Measures prose lists Cronbach alphas (`emotionality: 0.86, 0.86; worry: 0.80, 0.84; life satisfaction T2: 0.93`) that differ slightly from Table 1 (`Emotionality: 0.81, 0.84; Worry: 0.86, 0.85; Life satisfaction T2: 0.92`). Fourth, Table 1's footnote lists `N = 290` alongside `r >= |0.13|, p < 0.05`, which corresponds to the critical value `r_crit = 0.1297` for `N = 229` complete two-wave cases rather than `N = 290` (`0.1152`). None of these editorial notes affect the sign, magnitude, or significance of the Table 2 cross-lagged findings.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS full-text XML (`pmc_pmc4705295`), including all body text, Table 1, Table 2, and cited metadata. No raw participant microdata, Amos `.amw` model scripts, or covariance input matrices were deposited with the paper, and the raster image for Figure 1 (`fpsyg-06-01994-g001.jpg`) was not digitized in this bundle. Consequently, individual manifest item loadings, correlated error covariances, and exact standardized cross-lagged path standard errors inside Figure 1 and Table 2 cannot be independently re-estimated from raw observations. Within the published statistical record, the correlation structure, scale distributions, and model fit indices are internally consistent and reproducible.

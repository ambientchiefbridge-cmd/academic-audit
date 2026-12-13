# Audit Report: Combined Effect of Levels in Personal Self-Regulation and Regulatory Teaching on Meta-Cognitive, on Meta-Motivational, and on Academic Achievement Variables in Undergraduate Students

- Work ID: `educ-pmc5322205`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.00232`
- PMCID: `PMC5322205`
- Journal: Frontiers in psychology (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5322205` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5322205&retmode=xml` (SHA-256: `b67eef57aee957e8aa407aeac70e6f6820d1678505ad7dec39d817519f90d353`)

This audit examines de la Fuente et al. (2017), published in *Frontiers in psychology* (received 2016-12-01, accepted 2017-02-06, published 2017-02-23; 67-day turnaround). The study evaluates an ex-post-facto observational cohort of 544 undergraduate students from two universities in southern Spain (86.5% women, 13.5% men; ages 19 to 49, mean 23.08, SD 4.4) enrolled in Psychology, Primary Education, and Educational Psychology programs. Using K-means cluster analysis, the authors partition Personal Self-Regulation (PSR, 17-item Short Self-Regulation Questionnaire, 1 to 5 scale) into low (`n = 196`), medium (`n = 260`), and high (`n = 88`) levels, and Regulatory Teaching (RT, 29-item ATLP-D1 scale, 1 to 5 scale) into low (`n = 54`), medium (`n = 107`), and high (`n = 66`) levels (`N = 227` across Table 1 and Table 2 RT headers). Subsequent analyses examine a `3 x 3` factorial subsample (`n = 201`, Table 3) and a four-group low/high combination typology (`n = 173`: Type 1 `n = 34`, Type 2 `n = 47`, Type 3 `n = 29`, Type 4 `n = 63`, Table 4) via between-subjects ANOVAs and Pillai's Trace MANOVAs across learning approaches, resilience, engagement, academic confidence, test anxiety, and academic achievement.

## Audited Claims & Verbatim Quotes

All audited numerical claims were anchored directly against the SHA-256-verified JATS XML (`pmc_pmc5322205`) using `tools/desk.py quote`:

- **Methods (Participants & Design, `.//sec[@id='s2']`)**: `"we used a total sample of 544 undergraduate students from two universities in the south of Spain. For the analysis of combined relations a selected sample of 201, and 173 students for the"` and `"Using an ex-post-facto design, first a 3 K-means cluster analysis was conducted to establish low-medium-high groups in each of the two variables: Personal Self-Regulation"`.
- **Table 1 PSR Total & Components (`.//table-wrap[@id='T1']`)**: `"1. Low ( n = 196) 2. Medium ( n = 260) 3. High ( n = 88)"`, `"Personal self-reg . 2.81 (0.22) 3.33 (0.16) 4.05 (0.29) F (2, 542) = 1045.25, p < 0.001, n 2 = 0.794"`, `"Goals 3.09 (0.41) 3.49 (0.41) 4.41 (0.46) F (2, 541) = 195.02, p < 0.001, n 2 = 0.419"`, and `"Components F (10, 368) = 0.118, p < 0.118, n 2 = 0.041"`.
- **Table 2 Main Effects (`.//table-wrap[@id='T2']`)**:
  - `"2.78 (0.77) 2.87 (0.65) 3.07 (0.60) F (2, 205) = 2.789, p < 0.05, n 2 = 0.026 3>1 *"` (Deep learning, RT)
  - `"Engagement (+) 2.86 (0.71) 3.31 (0.63) 3.42 (0.57) F (1, 300) = 2.860, p < 0.05, n 2 = 0.101"` (Engagement, PSR)
  - `"Vigor 2.89 (0.82) 3.15 (0.80) 3.26 (0.53) F (2, 300) = 2.860, p < 0.05, n 2 = 0.032"` (Vigor, PSR)
  - `"2.77 (0.89) 3.17 (0.65) 3.10 (0.89) F (2, 112) = 2.741, p < 0.05, n 2 = 0.057"` (Vigor, RT)
  - `"3.29 (0.59) 3.65 (0.27) 3.73 (0.59) F (2, 115) = 2.841, p < 0.05, n 2 = 0.047"` (Tenacity, RT)
  - `"Conceptual (4 p) 2.89 (0.68) 2.77 (0.75) 2.59 (0.91) F (2, 326) = 2.83, p < 0.05, n 2 = 0.018"` (Conceptual achievement, PSR)
  - `"6.82 (0.8) 7.31 (1.1) 7.58 (1.2) F (2, 384) = 8.00, p < 0.001, n 2 = 0.050"` (Achievement, RT, where RT header groups sum to `54 + 107 + 66 = 227`)
  - `"1.04 (0.35) 1.13 (0.40) 1.19 (0.41) F (2, 158) = 1.161, p < 0.161 n.s."` (Attitudinal achievement, RT)
- **Table 3 Factorial Effects (`.//table-wrap[@id='T3']`)**:
  - `"Components RT F (8, 340) = 1.793, p < 0.05, n 2 = 0.040"` (Learning approach components, RT)
  - `"Components PSR F (6, 184) = 2.086, p < 0.05, n 2 = 0.104"` (Engagement components, PSR)
  - `"PSR F (2, 104) = 2.236, p < 0.05, n 2 = 0.072 3,2>1 *"` (Dedication, PSR)
  - `"PSR F (2, 158) = 2.226, p < 0.05, n 2 = 0.035"` (Achievement total, PSR)
  - `"Components PSR F (6, 242) = 2.012, p < 0.05, n 2 = 0.047"` (Achievement components, PSR)
  - `"RT F (2, 122) = 2.363, p < 0.05, n 2 = 0.037 3,2>1 *"` (Procedural achievement, RT)
- **Table 4 Typology Effects (`.//table-wrap[@id='T4']`)**:
  - `"Deep motivation 2.81 (0.79) 3.08 (0.70) 2.93 (0.85) 3.20 (0.61) F (3, 160) = 2.35, p < 0.05, n 2 = 0.041 4>1 *"`
  - `"Surface motivation 2.28 (0.79) 1.95 (0.57) 1.91 (0.60) 1.90 (0.76) F (3, 160) = 2.580, p < 0.05, n 2 = 0.046 4<1 *"`
  - `"Surface strategy 2.76 (0.70) 2.46 (0.64) 2.56 (0.72) 2.41 (0.70) F (3, 160) = 2.527, p < 0.05, n 2 = 0.045 4<1 *"`
  - `"Components F (3, 159) = 2.40, p < 0.05, n 2 = 0.124"` (Test anxiety components)

## Deterministic Forensic Verification

We executed 26 deterministic forensic checks in `proof.json` across `nhst`, `grimmer`, and `evidential_fragility`.

First, **16 F-tests reported as `p < 0.05` yield exact analytical F-distribution p-values strictly above `0.055`** (crossing the `0.05` significance threshold even under conservative two-decimal rounding bounds):

1. Table 3 Engagement Dedication (PSR): `F(2, 104) = 2.236`, reported `p < 0.05`, exact `p = 0.1120` (delta `+0.0620`).
2. Table 3 Achievement Total (PSR): `F(2, 158) = 2.226`, reported `p < 0.05`, exact `p = 0.1113` (delta `+0.0613`).
3. Table 3 Procedural Achievement (RT): `F(2, 122) = 2.363`, reported `p < 0.05`, exact `p = 0.0984` (delta `+0.0484`).
4. Table 2 Engagement Total (PSR): `F(1, 300) = 2.860`, reported `p < 0.05`, exact `p = 0.0918` (delta `+0.0418`; even with `df1 = 2`, exact `p = 0.0588`).
5. Table 3 Learning Approach Components MANOVA (RT): `F(8, 340) = 1.793`, reported `p < 0.05`, exact `p = 0.0774` (delta `+0.0274`).
6. Table 4 Deep Motivation (Typology): `F(3, 160) = 2.35`, reported `p < 0.05`, exact `p = 0.0745` (delta `+0.0245`).
7. Table 4 Test Anxiety Components (Typology): `F(3, 159) = 2.40`, reported `p < 0.05`, exact `p = 0.0699` (delta `+0.0199`).
8. Table 2 Engagement Vigor (RT): `F(2, 112) = 2.741`, reported `p < 0.05`, exact `p = 0.0688` (delta `+0.0188`).
9. Table 3 Achievement Components MANOVA (PSR): `F(6, 242) = 2.012`, reported `p < 0.05`, exact `p = 0.0648` (delta `+0.0148`).
10. Table 2 Deep Learning (RT): `F(2, 205) = 2.789`, reported `p < 0.05`, exact `p = 0.0638` (delta `+0.0138`).
11. Table 2 Resilience Tenacity (RT): `F(2, 115) = 2.841`, reported `p < 0.05`, exact `p = 0.0625` (delta `+0.0125`).
12. Table 2 Conceptual Achievement (PSR): `F(2, 326) = 2.83`, reported `p < 0.05`, exact `p = 0.0605` (delta `+0.0105`).
13. Table 4 Surface Strategy (Typology): `F(3, 160) = 2.527`, reported `p < 0.05`, exact `p = 0.0594` (delta `+0.0094`).
14. Table 2 Engagement Vigor (PSR): `F(2, 300) = 2.860`, reported `p < 0.05`, exact `p = 0.0588` (delta `+0.0088`).
15. Table 3 Engagement Components MANOVA (PSR): `F(6, 184) = 2.086`, reported `p < 0.05`, exact `p = 0.0568` (delta `+0.0068`).
16. Table 4 Surface Motivation (Typology): `F(3, 160) = 2.580`, reported `p < 0.05`, exact `p = 0.0555` (delta `+0.0055`).

In Results prose, several of these non-significant F-tests are interpreted as statistically significant effects, including `"a statistically significant partial effect for dedication"`, `"with a statistically significant partial effect for the conceptual type"`, and `"types of interaction affected deep motivation (4 > 1) and surface motivation /strategy (1 > 4)"` despite a non-significant multivariate MANOVA (`F(12, 447) = 1.208, p < 0.274 n.s.`). Two additional tests reported as `p < 0.05` (Table 2 Absorption RT `F(2, 112) = 3.054`, exact `p = 0.0511`; Table 3 Worry RT `F(2, 68) = 3.091`, exact `p = 0.0519`) also exceed `0.05` but remain within a two-decimal `0.005` rounding margin.

Second, **two analyses fail degrees-of-freedom conservation** relative to stated group counts: in Table 1, PSR total reports `F(2, 542) = 1045.25` when `196 + 260 + 88 = 544` across 3 groups yields `df2 = 541` (matching the four subscale rows below it); in Table 2, Achievement (RT column) reports `F(2, 384) = 8.00` despite `N = 227` (`54 + 107 + 66 = 227`, expected max `df2 = 224`), duplicating the PSR column string verbatim.

Third, **four audited tests show substantial p-value drift without flipping `alpha = 0.05`**: Table 1 RT Components under PSR (`F(10, 368) = 0.118, p < 0.118`, exact `p = 0.9996`, duplicating the F-statistic); Table 2 Attitudinal RT (`F(2, 158) = 1.161, p < 0.161`, exact `p = 0.3158`); Table 2 Surface learning PSR (`F(2, 407) = 4.831, p < 0.001`, exact `p = 0.00844`); and Table 2 Engagement RT (`F(1, 115) = 5.730, p < 0.001`, exact `p = 0.01830`).

Fourth, **four control checks reproduce cleanly**: Table 1 PSR Goals (`F(2, 541) = 195.02, p < 0.001`, `df2 = 541` for `N = 544`), Table 1 Perseverance across RT (`F(2, 187) = 0.370, p < 0.691`, exact `p = 0.6912`), Table 1 Low PSR mean and SD (`n = 196`, `M = 2.81`, `SD = 0.22`, 17-item 1 to 5 scale) under GRIM and GRIMMER, and the Table 4 nine-construct primary p-curve (`6/9` tests significant at `0.05`, Fisher right-skew `chi2 = 21.92`, `p = 0.0384`, inadequacy-33 `p = 0.1831`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each of the 16 decision-flipping F-tests, the counterfactual minimum F-statistic required to satisfy `p < 0.05` strictly exceeds the published F-value. For example, at `df = (2, 104)` (Table 3 Dedication), achieving `p < 0.05` requires `F > 3.084`, which is `37.9%` larger than the reported `F = 2.236`. At `df = (2, 158)` (Table 3 Achievement), `p < 0.05` requires `F > 3.053` versus reported `2.226` (`+37.2%`). At `df = (3, 160)` (Table 4 Deep motivation, Surface strategy, Surface motivation), `p < 0.05` requires `F > 2.661`, whereas the reported values are `2.35`, `2.527`, and `2.580`.

Crucially, the reported partial eta-squared (`n2`) column resolves whether these F-values could be printing typos. In fixed-effects ANOVA and univariate GLM output, `eta_p^2 = (df1 * F) / (df1 * F + df2)`. Recomputing `eta_p^2` from the printed `(F, df1, df2)` reproduces the printed `n2` to three decimal places across these rows: `0.0265 -> 0.026` (Table 2 Deep learning RT), `0.0471 -> 0.047` (Table 2 Tenacity RT), `0.0405 -> 0.040` (Table 3 Learning approach RT), `0.0475 -> 0.047` (Table 3 Achievement components PSR), `0.0373 -> 0.037` (Table 3 Procedural RT), `0.0461 -> 0.046` (Table 4 Surface motivation), and `0.0452 -> 0.045` (Table 4 Surface strategy). Consequently, the printed `F` and `df` pairs match the underlying effect-size outputs, indicating that the significance thresholds (`p < 0.05`) and post-hoc asterisks were misassigned to results whose exact `p` lay between `0.0555` and `0.1120`.

## Falsification Checks & Alternative Explanations

We systematically evaluated benign explanations before classifying any discrepancy:

1. **One-tailed vs. two-tailed tests**: F-tests are upper-tail variance-ratio tests (`stats.f.sf(F, df1, df2)`), so two-tailed halving does not apply. Even if p-values were erroneously halved, `F(2, 104) = 2.236` (`p/2 = 0.0560`) and `F(2, 158) = 2.226` (`p/2 = 0.0557`) remain above `0.05`.
2. **Rounding tolerance**: Using `p_decimals = 2` around `0.05` sets the upper half-ULP bound at `0.055`. All 16 flagged decision flips exceed `0.055` (up to `0.1120`), while the two borderline cases (`0.0511` and `0.0519`) were excluded from the confirmed defect list.
3. **Model adjustments, covariates, or sphericity corrections**: Methods specify between-subjects K-means groups tested via ANOVAs and MANOVAs with no covariates and no repeated-measures factors requiring Greenhouse-Geisser or Huynh-Feldt corrections. Exact `eta_p^2` alignment confirms unadjusted `(df1, df2, F)` tuples.
4. **Attrition and missing data**: Subscale sample sizes vary across instruments (for instance `df2 = 160` in Table 4 learning approaches vs. `df2 = 98` in resilience), which explains reduced `df2 < N - k` in many rows. However, missing data can only reduce residual degrees of freedom, never increase `df2` above `N - k` as observed in Table 1 (`df2 = 542` vs. `541` max for `N = 544`) and Table 2 Achievement RT (`df2 = 384` vs. `224` max for `N = 227`).

## Limitations & Scope of Verdict

This audit relies exclusively on the published open-access JATS XML (`PMC5322205`) because no raw participant dataset, SPSS syntax, or supplementary spreadsheet was deposited (`data_deposit_urls = []`, `supplement_files_found = 0`). Where subgroup sample sizes differ from header totals due to unstated instrument-level missingness (such as Table 2 RT outcomes and Table 4 components), subgroup-level ANOVA F-statistics cannot be recomputed solely from the printed cell means and standard deviations. Likewise, the four-group configuration row in Table 4 does not disclose its exact coding rule and was not evaluated with single-item GRIM. The confirmed discrepancies establish that 16 published `p < 0.05` claims are arithmetically non-significant (`0.0555 <= p <= 0.1120`) and two reported residual degrees of freedom exceed the stated group sample sizes, based solely on deterministic recomputation of the published statistics.

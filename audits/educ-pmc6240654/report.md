# Audit Report: Measuring Burnout Among University Students: Factorial Validity, Invariance, and Latent Profiles of the Italian Version of the Maslach Burnout Inventory Student Survey (MBI-SS)

- Work ID: `educ-pmc6240654`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.02105`
- PMCID: `PMC6240654`
- Journal: Frontiers in Psychology (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6240654` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6240654&retmode=xml` (SHA-256: `86d70e3d23e2b00586ab624d56c08e7cfae1175aa3fcd14487252dad8df55b3c`)

Portoghese et al. (2018) evaluated the psychometric validity, multi-group measurement invariance, and latent burnout profiles of the 15-item Italian Maslach Burnout Inventory Student Survey (MBI-SS) in a cross-sectional online sample of `N = 7,757` Italian university students (`75.3%` female, `24.7%` male; mean age `22.6` years, `SD = 3.1`; `4,723` bachelor students and `3,034` master students). The authors split the sample into an exploratory factor analysis training set (`n = 3,879`) and a confirmatory factor analysis test set (`n = 3,878` in Tables 1 and 2, though text on page 4 writes `3,879`), tested configural through structural invariance across degree level and gender on the full sample (`N = 7,757`), and estimated latent profile models across the three MBI-SS subscales: Emotional Exhaustion (EX, 5 items), Cynicism (CY, 4 items), and Professional Efficacy (PE, 6 items), each scored from `0` (never) to `6` (always). JATS front-matter timestamps record manuscript receipt on `2018-07-10`, acceptance on `2018-10-12` (94-day turnaround), and publication on `2018-11-12` under handling editor Renato Pisanti.

## Audited Claims & Verbatim Quotes

Every forensic check in `proof.json` is anchored directly to the canonical JATS XML (`pmc_pmc6240654`):

1. **Table 5 Latent Profile Descriptive Statistics** (`//table-wrap[@id='T5']`):
   > "by profile. Profile n Exhaustion Cynicism Professional efficacy M ( SD ) M ( SD ) M ( SD ) Burnout 2655 4.24 (1.12) 3.42 (1.17) 2.98 (0.97) Overextended 3953 3.01 (1.19) 1.13 (0.59) 3.84 (0.85) Engagement 1149"
   > "3953 3.01 (1.19) 1.13 (0.59) 3.84 (0.85) Engagement 1149 2.56 (1.27) 0.06 (0.11) 4.50 (0.75) Overall mean ( SD ) 7757 3.36 (1.34) 1.75 (1.49) 3.64 (1.02)"

2. **Item Scoring Range** (`//sec[@id='s1']`):
   > "All the items are scored by using a seven-point Likert scale [from 0 (never) to 6 (always)]."

3. **Table 3 Multi-Group Measurement Invariance** (`//table-wrap[@id='T3']`):
   > "Bachelor students 2652.57 84 0.909 0.080 0.058 Master students 1400.92 84 0.931 0.072 0.052 M0. Configural invariance 4053.54 168 0.918 0.077 0.056 M1. Metric invariance 4097.92 180 0.917 0.075 0.058 M1-M0 -0.001 -0.002 0.002"
   > "M3. Uniqueness invariance 4389.34 207 0.912 0.072 0.059 M3-M2 -0.002 -0.002 0.000 M4. Structural invariance 4471.07 210 0.910 0.072 0.061 M4-M3 -0.002 0.000 0.002"

4. **Latent Factor Correlations** (`//body`):
   > "All three subscales had good internal consistency: EX = 0.86, CY = 0.82, and PE = 0.77. Correlations between the three latent burnout factors were as follows: 0.52 between EX and CY, -0.36 between EX and PE, and -0.52 between CY and PE."

5. **Prose Typographical Discrepancy Reference** (`//abstract`, `//table-wrap[@id='T3']`, `//table-wrap[@id='T4']`):
   > "burned-out (high levels of exhaustion, cynicism (CY), and low professional efficacy (PE); n = 2665, 34.2%)"
   > "M2. Partial scalar invariance 4335.11 189 0.912 0.075 0.058 M2b-M1 0.006 -0.002 0.002"
   > "Two profiles 35,946.453 72,063.076 0.87 0.25 Three profiles 35,578.002 71,335.131 0.87 <0.001"

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical XML record, and all eight reproduced within standard mathematical tolerances:

1. **Table 5 Subgroup Weighted-Mean and ANOVA Pooled-SD Conservation (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`)**:
   - **Exhaustion (`chk-01`)**: `n = [2655, 3953, 1149]` sums to `7,757`. The implied weighted mean is `3.364` (reported `3.36`), and the rounding-feasible ANOVA pooled SD interval is `[1.3394, 1.3527]`, which contains the reported `1.34`.
   - **Cynicism (`chk-02`)**: The implied weighted mean is `1.755` (within `0.005` rounding of `1.75`), and the feasible ANOVA pooled SD interval is `[1.4841, 1.4966]`, which contains the reported `1.49`.
   - **Professional Efficacy (`chk-03`)**: The implied weighted mean is `3.643` (reported `3.64`), and the feasible ANOVA pooled SD interval is `[1.0194, 1.0324]`, which contains the reported `1.02`.

2. **Bounded Seven-Point Scale Distribution Feasibility (`sprite_milp`, `chk-04`)**:
   - Because the Engagement profile reported a low Cynicism mean and tight spread (`n = 1,149`, `M = 0.06`, `SD = 0.11`) on a 4-item `0` to `6` scale (step `0.25`), we tested exact distribution feasibility via MILP. The kernel located an exact feasible witness (`898` scores at `0.00`, `250` at `0.25`, and `1` at `0.75`), yielding `REPRODUCED_CLEAN`.

3. **Closed-Form Multi-Group CFA RMSEA (`clinical_psych_algebra`, `sem_cfa_fit_consistency`)**:
   - For Bachelor vs. Master `M0` configural invariance (`S-Bchi2 = 4053.54`, `df = 168`, `N = 7,757`, `G = 2`, `chk-05`), exact multi-group RMSEA recomputes to `0.07723` against reported `0.077` (error `0.00023`).
   - For Female vs. Male `M4` structural invariance (`S-Bchi2 = 4471.07`, `df = 210`, `N = 7,757`, `G = 2`, `chk-06`), exact multi-group RMSEA recomputes to `0.07234` against reported `0.072` (error `0.00034`).
   - Independent manual verification across all 15 rows of Table 3 confirmed that every single-group (`G = 1`) and two-group (`G = 2`) RMSEA matches `sqrt(max((S-Bchi2 - df) / (df * (N - G)), 0) * G)` to three decimal places.

4. **Latent Factor Correlation Matrix PSD Check (`correlation_matrix_forensics`, `psd_feasibility`, `chk-07`)**:
   - The `3 x 3` latent correlation matrix (`0.52`, `-0.36`, `-0.52`) has determinant `0.5243` and minimum eigenvalue `0.4229 > 0`, confirming strict positive definiteness with zero rounding-box perturbation required.

5. **JATS Peer-Review Chronology (`editorial_and_cartel_forensics`, `review_timeline_impossibility`, `chk-08`)**:
   - Editorial dates progress monotonically across `94` days from submission (`2018-07-10`) to acceptance (`2018-10-12`) and publication (`2018-11-12`), with zero handling-editor citation concentration in the 64-reference bibliography.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We tested four notable reporting discrepancies outside the core kernel passes to determine whether any reflects an underlying statistical distortion or a benign transcription or software convention:

1. **Table 2 `rRMSEA` vs. Standard RMSEA**: In Table 2 (`n = 3,878`), unscaled `sqrt((S-Bchi2 - df)/(df*(N-1)))` produces `0.1599`, `0.1224`, `0.0898`, and `0.0709`, compared to reported `rRMSEA` values of `0.174`, `0.133`, `0.098`, and `0.076`. The consistent ratio `(rRMSEA / unscaled)^2` of `1.15` to `1.19` matches the Brosseau-Liard and Savalei scaling correction implemented by `lavaan` under `estimator = "MLM"` when multivariate kurtosis is elevated (`62.18`).
2. **Table 3 `M2b - M1` Subtraction Reference**: Table 3 labels the Bachelor vs. Master partial scalar row comparison as `M2b-M1`, but prints `0.006`, `-0.002`, and `0.002`, which equal `M2b - M2` (`0.912 - 0.906`, `0.075 - 0.077`, `0.058 - 0.056`). The true `M2b - M1` differences are `DeltaCFI = 0.912 - 0.917 = -0.005`, `DeltaRMSEA = 0.000`, and `DeltaSRMR = 0.000`. Counterfactually, `DeltaCFI = -0.005` still satisfies the authors' stated partial scalar invariance threshold (`DeltaCFI <= -0.01`), leaving the substantive conclusion unchanged.
3. **Burnout Profile Count (`2,665` vs. `2,655`)**: Both the Abstract and the LPA Results paragraph state `n = 2665, 34.2%`, which would sum with `3,953` and `1,149` to `7,767` instead of `7,757`. Table 5 reports `n = 2655`, which sums exactly to `7,757` and yields `2655 / 7757 = 34.23%` (`34.2%`), confirming that `2,665` is a prose single-digit transcription slip rather than an extra 10 participants.
4. **Table 4 Log-Likelihood Signs and BIC**: Table 4 prints positive log-likelihoods (`35,946.453` and `35,578.002`). Under standard `BIC = -2*LL + k*ln(7757)`, `LL = -35,578.002` with `k = 20` parameters (exact VVI 3-profile count: `3*(3+3) + 2 = 20`) yields `71,335.131`, matching the reported BIC to three decimals. For the 2-profile row, `LL = -35,946.453` matches `BIC = 72,063.076` at `k = 19` parameters (`72,063.077`), suggesting the 2-profile row in Table 4 may correspond to an unconstrained covariance specification (`VVV`, `2*(3+6)+1 = 19`) rather than VVI (`k = 13`).

## Falsification Checks & Alternative Explanations

Before classifying any check as clean or flagging any anomaly, we evaluated alternative explanations for each apparent irregularity:
- **Rounding Tolerance**: Table 5 weighted means (`3.364`, `1.755`, `3.643`) all lie within `0.0053` of the two-decimal overall means (`3.36`, `1.75`, `3.64`), directly explainable by rounding subgroup means to two decimals before table printing.
- **Software Estimator Conventions**: Table 2 `rRMSEA` differences align with `lavaan` MLM robust scaling (`c_hat ~ 1.18`), whereas Table 3 reports standard S-B `RMSEA` (`sqrt((S-Bchi2 - df)/(df*(N-G))*G)`), explaining the between-table formula shift.
- **Minor Text-Table Slips Without Decision Impact**: Besides `2,665` vs. `2,655` and `M2b-M1` vs. `M2b-M2`, the CFA Results text writes `n = 3879` (Tables 1 and 2 footnote: `n = 3878`), `S-Bchi2(87) = 2805.93` (Table 2: `2808.93`), and `DeltaSRMR = -0.002` for metric invariance (Table 3: `+0.002`), and Table 2 lists `df = 86` for the two-factor model (3 df lower than an uncorrelated-error 2-factor model, consistent with retaining the three correlated residual pairs). None of these editorial slips reverses any model selection or invariance decision.

## Limitations & Scope of Verdict

This audit relies solely on the published JATS XML (`PMC6240654`) and embedded summary tables because no raw participant microdata, analysis scripts (`lavaan` or LPA R syntax), or supplementary tables were deposited with the article. Consequently, individual item-level CFA factor loadings in Table 1, exact `rCFI`/`rTLI`/`SRMR` values, Cronbach's alpha recomputations from item covariances, and the 4- to 6-profile LPA models omitted from Table 4 could not be independently re-executed. Within these bounds, all eight verifiable deterministic checks on subgroup conservation, bounded Likert distributions, multi-group RMSEA algebra, correlation matrix positive definiteness, and peer-review chronology reproduce cleanly.

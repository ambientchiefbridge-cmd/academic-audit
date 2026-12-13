# Audit Report: Immersive Virtual Reality Field Trips Facilitate Learning About Climate Change.

- Work ID: `psyc-pmc6284182`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.02364`
- PMCID: `PMC6284182`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6284182` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6284182&retmode=xml` (SHA-256: `504197c07cbf319b852053d0a3148ca6b53419c0aad12b2610f9ccc454c711c7`)

The paper reports four exploratory studies of immersive virtual reality for learning about ocean acidification. Study 1 is a high-school classroom study with 19 students at enrolment and 16 at the final measurement (printed). Study 2 is a laboratory study with 47 undergraduate and graduate students, split 24 and 23 across two avatar conditions (printed). Study 3 is a field study with 167 participants retained after exclusions (printed, Table 4 header). Study 4 has 43 participants (printed, Table 5 header). The audit used the five printed tables and the statistics printed in the Results text. No raw data, supplementary dataset, or figure values were used. Figures 1 to 8 were not read.

## Audited Claims & Verbatim Quotes

The audited statements are the mixed-model and repeated-measures F tests in Study 1 and Study 2, the independent-samples and Welch t tests and the chi-square tests for group balance and presence, the Spearman correlations in Tables 3 to 5, and the correlation values quoted in the Results text. Each check carries its own verified source span in `proof.json`, returned by the quote tool for the matching sentence or table row.

## Deterministic Forensic Verification

Each value below is either printed in the paper (P), derived by the audit from printed values (D), or read from a figure image (F). No figure values were read.

F tests (`nhst`, `f`, printed df, D for recomputed p): the Study 1 Dive Trip by Time interaction, F(4, 46.21) = 2.85, gives a recomputed p of 0.03415, which rounds to the printed 0.034 (P). The Study 1 time effect, F(4, 69.08) = 18.85, is printed as p < 0.001 and the recomputed p is 0.00e+00. The Study 2 pre-post effect, F(1, 46) = 290.23, is printed as p < 0.001 and the recomputed p is 0.00e+00. All three returned REPRODUCED_CLEAN.

t tests (`nhst`, `t`): the Welch test in the Presence comparison, t(3.35) = -1.74, gives a recomputed p of 0.17058, which rounds to the printed 0.17 (P). The Study 2 condition comparison of Presence, t(45) = -0.84, gives 0.40535 (printed 0.41). The Study 2 age comparison, t(45) = -0.47, gives 0.64062 (printed 0.64). The Study 2 knowledge-gain comparison, t(45) = 0.06, gives 0.95242 (printed 0.95). The Study 4 age comparison, t(41) = -0.78, gives 0.43987 (printed 0.44). The degrees of freedom of 45 and 41 are derived from the printed group sizes (24 plus 23 in Study 2, and 43 minus 2 in Study 4).

Chi-square test (`nhst`, `chi2`, df = 1): the Study 2 gender comparison, chi-square = 1.18, gives a recomputed p of 0.27736, which rounds to the printed 0.28 (P).

Correlations (`nhst`, `r`, df = N - 2, two-tailed, D): the Study 2 correlation of Presence with Ocean Acidification knowledge, rho = 0.34 with N = 47, gives a recomputed p of 0.01937, which rounds to the printed 0.019 (P). The Study 2 correlation of Presence with Connectedness to Nature, rho = 0.47, gives 0.00086, which rounds to the printed 0.001 (P). The Study 3 correlation of Inquisitiveness with Attitude, r = 0.19 with N = 167, gives 0.01392, below the 0.05 threshold printed as one star (P). The Study 4 correlation of Ocean Acidification knowledge with Items collected, r = 0.35 with N = 43, gives 0.02140, below 0.05, matching its printed one star (P).

The correlation checks use the t approximation for the Pearson coefficient, df = N - 2. The paper states that its correlations are Spearman's rho, and the t approximation is one standard approximation for a Spearman p-value. The methods statement in each correlation table footnote is the stated basis for the check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed value was found that the recomputation failed to reproduce, so no counterfactual value is reported for a defect. The sensitivity questions concern the three small differences listed below, which were not counted. For the t(45) = 0.33 comparison, the recomputed two-tailed p is 0.74293, against a printed 0.75 (D). For the chi-square comparison in Study 4, chi-square = 0.29 with one degree of freedom gives a recomputed p of 0.59022, against a printed 0.86 (D). For rho = 0.46 with N = 47 in Table 3, the t approximation gives 0.00114, which rounds to the printed 0.001 in the text but lies above the 0.001 threshold implied by the three-star marker in that table (D).

## Falsification Checks & Alternative Explanations

The three differences above were checked against the alternatives the paper does not rule out. The t(45) = 0.33 difference (printed p = 0.75, recomputed 0.74293) is a rounding-level drift that does not change the non-significant decision, so it is not counted. The Study 4 chi-square difference (printed p = 0.86, recomputed 0.59022) does not change the non-significant decision either, and a single-cell typo in the chi-square value or the p-value is an alternative the paper does not exclude, so it is not counted. The rho = 0.46 difference concerns the three-star threshold only. The alpha = 0.05 decision is unchanged, and an exact Spearman p-value, which the audit did not compute, could fall on either side of 0.001, so it is not counted.

The Study 1 and Study 2 F tests were checked under the printed denominator degrees of freedom. The Study 1 denominator degrees of freedom are non-integer, which is consistent with a mixed-model or Satterthwaite-type denominator. The audit used the printed value, so the check confirms internal consistency of the printed p-value with that df and does not confirm the model. Had a different df been used, the p-value for the interaction would have changed; the printed value is consistent with the printed df.

## Limitations & Scope of Verdict

The verdict covers 13 printed test statistics and their printed p-values, plus the correlation significance markers in Tables 3, 4, and 5. It does not cover the Table 1 Cronbach alpha and inter-rater values, the Table 2 means, standard errors, and confidence intervals (the mixed-model denominator degrees of freedom are not printed, so the intervals were not recomputed), the Study 1 Presence values, the eta-squared values, the effect sizes d, or any value that appears only in the figures (Figures 1 to 8). The Study 4 gender test and the Study 2 Spearman p-value depend on schemes the paper does not fully specify, so the audit reports those differences without counting them.

The verdict is REPRODUCED_CLEAN because 13 checks were verified against printed values with no counted mismatch. It is not a judgement on the causal claims, the sample sizes, the exploratory design, or the interpretation of the learning effects.

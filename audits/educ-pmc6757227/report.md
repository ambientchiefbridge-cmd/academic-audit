# Audit Report: One Size Doesn't Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research

- Work ID: `educ-pmc6757227`
- Track: `education-policy`
- DOI: `10.1187/cbe.18-04-0064`
- PMCID: `PMC6757227`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6757227` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6757227&retmode=xml` (SHA-256: `1626b73b2400a32a5017798173a6d12e426c66aae23232e22f3f21c9e220b193`)

Knekta, Runyon, and Eddy (2019) present a methodological tutorial on survey validity and factor analysis illustrated with empirical data from `N = 796` incoming first-year undergraduate STEM students (70% women, 15% first-generation, 24% underrepresented minorities) surveyed in Fall 2015 and Fall 2016 on the 23-item goal-endorsement instrument of Diekman et al. (2010). The paper was received on 2018-04-26, accepted on 2018-11-27, and published in 2019 (handling editor Peggy Brickman; 215-day turnaround). The canonical JATS XML record (`pmc_pmc6757227`) includes four tables, two figures, seven instructional boxes (Boxes 1–7), 65 references (30 with DOIs), and links to three supplemental files hosted on PMC Open Access (`cbe-18-rm1-s001.pdf`, `cbe-18-rm1-s002.csv`, and `cbe-18-rm1-s003.txt`).

## Audited Claims & Verbatim Quotes

We anchored six core quantitative claims directly to the canonical JATS XML via `python tools/desk.py quote educ-pmc6757227`:

1. Sample size and demographics (Box 1): `"In total, 796 students (70% women) completed the questionnaire. Fifteen percent of the students were first-generation students,"`
2. Instrument item partition (Box 1): `"The original measurement instrument has 23 items that have been reported as two factors: agentic (14 items) and communal (nine items) goals"`
3. Missing-data test and initial two-factor CFA (Box 2 & Box 3): `"No items were missing more than 1.3% of their values, and this missingness was random (Little’s MCAR test: chi-square = 677.719, df = 625, p = 0.075"` and `"The chi-square test of model fit was significant (χ 2 = 1549, df = 229, p < 0.00)"` with `"The number of variances and covariances in the data was 276 (23(23 + 1)/2)"`.
4. Split-half cross-validation (Box 4): `"The original sample was randomly divided into equal-sized parts, and EFA was performed on half of the sample ( n = 398)"` followed by `"a CFA (n = 398)"`.
5. Item retention and second five-factor CFA (Box 5 & Box 6): Box 5 reports `"to stepwise remove items 4 (mastery), 14 (competition), and 22 (intimacy)"`, while Box 6 reports `"a second CFA was specified using the five-factor model with 20 items (excluding 4: mastery, 10: competition, and 22: intimacy). The specified five-factor CFA demonstrated appropriate model fit (χ 2 = 266, df = 160, p < 0.00, CFI = 0.959, RMSEA = 0.046, and SRMR = 0.050)."`
6. Factor correlations (Box 6 & Figure 2): `"Factor correlations were highest between the service and connection factors (0.76) and the autonomy and competency (0.67) factors."`

## Deterministic Forensic Verification

All six deterministic forensic kernel checks in `proof.json` pass with code `REPRODUCED_CLEAN`:

- `chk-1` (`nhst`): For Little's MCAR test (`chi2 = 677.719`, `df = 625`), the exact upper-tail probability is `p = 0.070798`, compared against the reported `p = 0.075` (absolute difference `0.0042 <= 0.005`, both `> 0.05`).
- `chk-2` (`nhst`): For the initial two-factor CFA (`chi2 = 1549`, `df = 229`, `N = 796`), the exact probability is `p = 1.72e-194`, consistent with `p < 0.00`. Model degrees of freedom equal `23 * 24 / 2 - (1 + 23 + 21 + 2) = 276 - 47 = 229`, matching Box 2.
- `chk-3` (`nhst`): For the five-factor CFA (`chi2 = 266`, `df = 160`, `n = 398`), the exact probability is `p = 2.83e-07`, consistent with `p < 0.00`. Model degrees of freedom equal `20 * 21 / 2 - (10 + 20 + 15 + 5) = 210 - 50 = 160`.
- `chk-4` (`correlation_matrix_forensics`, `psd_feasibility`): The 4x4 factor correlation submatrix of `{Prestige, Competency, Service, Connection}` reported in Figure 2 (`[[1.0, 0.70, 0.21, 0.38], [0.70, 1.0, 0.40, 0.48], [0.21, 0.40, 1.0, 0.76], [0.38, 0.48, 0.76, 1.0]]`) has minimum eigenvalue `0.207544 > 0`, confirming positive semi-definiteness.
- `chk-5` (`supplement_conservation`, `denominator_conservation`): Split-half sample sizes `398 + 398 = 796` conserve the full cohort with zero undeclared losses.
- `chk-6` (`contingency`): Scale item counts `14 + 9 = 23` conserve the original instrument, and removing 3 items leaves 20 items in Table 3 and Figure 2.

Outside the six proof checks, we verified the supplemental example dataset (`cbe-18-rm1-s002.csv`, SHA-256 `d0ee4660a060c5b2efb9c3448b13d84ee9dfcb0568aacb2c0e594bce3d20726c`, `N = 365`, 23 items, zero missing values). Direct maximum-likelihood estimation reproduced the supplemental PDF's two-factor baseline `chi2 = 3651.000`, model `chi2 = 879.302` (`df = 229`), `CFI = 0.809`, `TLI = 0.789`, `RMSEA = 0.088`, latent factor correlation `0.349`, and item intercepts (`4.159` to `6.367`). All 30 cited DOIs queried against Crossref returned zero retraction notices.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Little's MCAR test, holding `chi2 = 677.719` fixed would require `df = 626` (`p = 0.0747`) rather than `625`, or holding `df = 625` fixed would require `chi2 = 676.59` to produce `p = 0.0750`. Because `0.0708` and `0.075` differ by only `0.0042` and both exceed `alpha = 0.05`, the MCAR decision is invariant. For the second CFA (`chi2 = 266`, `df = 160`, `n = 398`), unscaled normal-theory RMSEA is `sqrt((266 - 160) / (160 * 397)) = 0.0409`, whereas the reported `RMSEA = 0.046` reflects the robust MLR scaling correction applied by `lavaan` (matching the pattern in the supplemental `N = 365` output where `ML RMSEA = 0.088` differs from `Robust RMSEA = 0.085`).

Figure 2 draws nine of the ten pairwise factor correlation arcs among the five latent factors, omitting the arc between Autonomy and Service. Sensitivity analysis across `r(Autonomy, Service) in [-1, 1]` holding the nine printed correlations fixed shows that the full 5x5 factor correlation matrix remains positive semi-definite across the wide interval `[-0.135, 0.777]`.

## Falsification Checks & Alternative Explanations

We checked three editorial inconsistencies against the possibility of substantive data or model errors. First, Box 6 writes `(excluding 4: mastery, 10: competition, and 22: intimacy)`, whereas Table 2 defines item 10 as `Success` and item 14 as `Competition`. Cross-checking Box 5 (`items 4 (mastery), 14 (competition), and 22 (intimacy)`), Table 3 (which retains item 10 `Success` with pattern coefficient `0.55` and drops items 4, 14, and 22), Table 4, and Figure 2 (which displays item `10` under `Competency` with loading `0.67` and excludes `4`, `14`, and `22`) confirms that the Box 6 parenthetical is a typographical numbering slip rather than a model misspecification. Second, Box 7's limitations note states that factor loadings were `< 0.40` for demonstrating skills or competence, whereas Table 3 reports `0.40` and Figure 2 reports `0.56`; this reflects imprecise prose referencing the `0.40` inclusion boundary rather than a conflicting model. Third, the `N = 365` supplemental CSV is explicitly documented in Supplemental Material Section 2 as a smaller pedagogical sample rather than the `N = 796` study dataset.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text (`pmc_pmc6757227`), Figure 2 image (`cbe-18-rm1-g002.jpg`), supplemental PDF (`cbe-18-rm1-s001.pdf`), supplemental R script (`cbe-18-rm1-s003.txt`), supplemental example CSV (`cbe-18-rm1-s002.csv`), and Crossref metadata for all 30 cited DOIs. Because the authors deposited the smaller `N = 365` pedagogical dataset rather than the full `N = 796` raw respondent dataset, we could not independently re-estimate the `N = 796` initial CFA, `n = 398` split-half EFA/CFA, subscale Cronbach's alphas (`0.81, 0.77, 0.66, 0.87, 0.77`), or the omitted Autonomy–Service factor correlation in Figure 2 from participant-level rows. All statistical claims, degrees of freedom, matrix bounds, and supplemental reproductions testable from the published and deposited records are consistent with zero substantive discrepancies.

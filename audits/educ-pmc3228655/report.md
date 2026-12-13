# Audit Report: The C.R.E.A.T.E. approach to primary literature shifts undergraduates' self-assessed ability to read and analyze journal articles, attitudes about science, and epistemological beliefs

- Work ID: `educ-pmc3228655`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-03-0027`
- PMCID: `PMC3228655`
- PMID: `22135371`
- Journal: `CBE life sciences education` (Vol. 10, Issue 4, pp. 368–378, Winter 2011)

## Target Work & Canonical Source Anchors

- `pmc_pmc3228655` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3228655&retmode=xml` (SHA-256: `03f4e9bfd6a6bc85e18c7ed6c5638b83b933de3e2db936a400dd39ae137d2d9c`)

Hoskins, Lopatto, and Stevens (2011) evaluate pre- to post-semester shifts on an anonymous, student-coded Likert survey across seven iterations (2005–2009) of an upper-level undergraduate biology elective at the City College of New York (CCNY) using the C.R.E.A.T.E. (Consider, Read, Elucidate hypotheses, Analyze and interpret data, Think of the next Experiment) primary-literature curriculum. Class size averaged 27 students (range 19–32; approximately 189 total enrollees across seven sections), with 65% female students and 61% African American, Hispanic, or Native American students.

The authors report accruing 140 cases for seven summary items (Table 2) and 155 cases for 52 skill and attitude statements scored on a 1–5 Likert scale. Fourteen repetitious or low-communality items were set aside, leaving 38 items: 13 epistemological and attitude items (Table 5) and 25 items analyzed via principal component analysis (PCA) with varimax rotation, from which six factors spanning 24 items were retained (Table 3; Cronbach's alpha 0.35 to 0.75). Pretest and posttest comparisons are reported via paired-difference t-tests and standardized mean-difference effect sizes in Table 4 (six PCA factors) and Table 6 (epistemological and attitude variables), followed by a stepwise multiple linear regression predicting posttest reading confidence (`df = 3, 126`, corresponding to `N = 130` complete cases). In the JATS editorial metadata, the manuscript was received on 2011-03-18, revised on 2011-06-09, accepted on 2011-07-05 (109-day review turnaround), and released on PMC on 2011-12-01 under handling editor Diane K. O'Dowd.

## Audited Claims & Verbatim Quotes

Sample accrual and scoring rules are stated in Methods and Results:

> "Class size averaged 27 students (range: 19-32). Seven iterations of the course are included in this study." (`.//body`)

> "Postcourse, all surveys for which both 'pre' and 'post' copies were available were scored on a five-point scale, with 'strongly agree' = 5 and 'strongly disagree' = 1." (`.//body`)

> "Following the accrual of 140 cases for the summary items and 155 cases for the skill and attitude items, the data were used to improve the usefulness of the survey." (`.//body`)

Table 4 reports pretest and posttest means (SDs), significance levels, and `Mean difference/SD of the difference` (`d_z`) for the six summed factor scales:

> "Posttest mean (SD) Statistical significance Mean difference/SD of the difference a 1 15.5 (3.6) 19.2 (2.9) p < 0.001 0.93 2 13.6 (2.5) 16.4 (2.1) p < 0.001 1.00 3 13.6 (2.2) 16.2 (2.4) p < 0.001 0.84" (`.//table-wrap[@id='T4']`)

> "4 13.2 (2.5) 15.8 (2.3) p < 0.001 0.96 5 13.5 (2.3) 16.2 (2.1) p < 0.001 0.97 6 12.6 (1.7) 14.0 (1.3) p < 0.001 0.74" (`.//table-wrap[@id='T4']`)

Table 6 reports pretest and posttest means (SDs), significance levels, and `d_z` for the six-item `Certain knowledge` sum, the two-item `Innate ability` sum, and five individual attitude items:

> "Certain knowledge 19.7 (2.2) 20.7 (2.7) p < 0.001 0.40 Innate ability 7.5 (1.7) 8.1 (1.5) p < 0.001 0.36 Creativity 4.1 (0.85) 4.4 (0.73) p < 0.001 0.30 Sense of scientists 3.1 (0.93) 3.8 (0.77) p < 0.001 0.70 Sense of motives 3.6 (0.95) 4.0 (1.0) p < 0.001 0.31 Known outcomes 4.0 (0.82) 4.3 (0.81) p < 0.001 0.30 Collaboration 4.4 (0.73) 4.6 (.66) p < 0.006 0.22" (`.//table-wrap[@id='T6']`)

The stepwise regression result for Summary Item 1 (posttest reading confidence) states:

> "A stepwise multiple regression analysis indicated that a model with three significant predictors, the scores relating to Decoding Primary Literature, the first factor in Table 3 (standardized coefficient 0.33; p < 0.01); the scores relating to Thinking Like a Scientist, the fifth factor in Table 3 (standardized coefficient 0.27; p < 0.01); and the pretest reading confidence level (standardized coefficient 0.17; p < 0.02), significantly predicted posttest reading confidence (r = 0.58; df = 3, 126; p < 0.05)." (`.//body`)

## Deterministic Forensic Verification

All ten checks recorded in `proof.json` evaluate cleanly (`REPRODUCED_CLEAN`), and an exhaustive sweep of all 26 pre- and post-course mean/SD pairs across Tables 4 and 6 confirms zero arithmetic impossibilities at `N = 130`, `N = 140`, and `N = 155`:

1. **Bounded-scale SPRITE MILP (`chk-1` through `chk-5`)**: Using integer item-count bounds implied by Tables 3 and 5 (`[5, 25]` for Factor 1, `[3, 15]` for Factor 6, `[6, 30]` for `Certain knowledge`, and `[1, 5]` for single-item attitude outcomes `Sense of scientists` and `Collaboration`), the MILP solver found exact integer response histograms reproducing each reported mean and SD at `N = 155` (for example, `Collaboration` posttest `4.6 (0.66)` is satisfied by `{1: 2, 3: 2, 4: 57, 5: 94}`, and `Sense of scientists` posttest `3.8 (0.77)` is satisfied by `{1: 8, 2: 7, 4: 140}`).
2. **GRIM and GRIMMER (`chk-6`, `chk-7`)**: Integer-sum and sum-of-squares parity checks confirm exact feasibility across all 26 cells of Tables 4 and 6. For Factor 1 posttest (`19.2`, SD `2.9`, `N = 155`), `sum_y = 2969` and `sum_y2 = 58123` satisfy `sum_y2 ≡ sum_y (mod 2)` with exact sample SD `2.851616` (rounding to `2.9`).
3. **Regression & F-test consistency (`chk-8`)**: With `r = 0.58` (`R^2 = 0.3364`) and `df = (3, 126)` (`N = 130`), the implied omnibus statistic is `F(3, 126) = 21.2911`, corresponding to `p = 3.20e-11 < 0.05`. For the smallest predictor (`beta = 0.17`, reported `p < 0.02`), minimum standard error under `VIF = 1` is `sqrt((1 - 0.3364) / 126) = 0.07257`; within two-decimal rounding (`beta <= 0.1749`), `t_max = 2.410` yields `p = 0.0174 < 0.02`.
4. **Editorial timeline and text integrity (`chk-9`, `chk-10`)**: The JATS peer-review history spans 109 days from receipt (`2011-03-18`) through revision (`2011-06-09`) to acceptance (`2011-07-05`), and full-text screening shows zero LLM prompt-residue hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two sensitivity surfaces govern the interpretation of Tables 4 and 6 without access to student-level microdata: implied pre-post correlation bounds and two-decimal rounding of the paired effect size `d_z`.

For any paired difference `Δ = mean_post - mean_pre` and reported `d_z = Δ / SD_diff`, the implied pre-post Pearson correlation is:

`r_pre_post = (SD_pre^2 + SD_post^2 - (Δ / d_z)^2) / (2 * SD_pre * SD_post)`

Evaluating this identity across all 13 rows in Tables 4 and 6 yields strictly positive, physically valid correlations ranging from `+0.097` (Factor 3, Active Reading) to `+0.495` (Certain knowledge). None of the 13 rows implies `|r| > 1` or requires negative within-subject covariance.

On `Collaboration` in Table 6 (`4.4 (0.73)` to `4.6 (0.66)`, `d_z = 0.22`, reported `p < 0.006`), substituting exact unrounded `d_z = 0.2200` at `N = 155` yields `t = 0.22 * sqrt(155) = 2.739` (`df = 154`, two-tailed `p = 0.00689`), which exceeds `0.006` by `0.00089`. However, `d_z` is printed to two decimal places (`[0.215, 0.225)`). Across that rounding interval at `N = 155`, any unrounded `d_z >= 0.2241` produces `t >= 2.790` and two-tailed `p < 0.006` (e.g., `d_z = 0.2249` yields `t = 2.800`, `p = 0.00577 < 0.006`). Similarly, if the sample size for Table 6 exceeded `N = 160` (still within the ~189 enrolled students across seven sections), even `d_z = 0.2200` gives `p < 0.006` (at `N = 170`, `t = 2.868`, `p = 0.00465`).

## Falsification Checks & Alternative Explanations

Before classifying any candidate tension as a defect, we tested four benign explanations:

1. **Sample size conservation across analyses**: Methods reports ~189 total enrolled students (`7 * 27`), Results reports `155` cases for skill/attitude items and `140` cases for summary items, and the regression reports `df = (3, 126)` (`N = 130`). Because the regression combines Summary Item 1 with Table 3 and Table 5 postcourse scores, listwise deletion across the smaller `N = 140` summary-item pool naturally explains the drop to `N = 130` complete cases.
2. **Rounding width in `Collaboration` (`p < 0.006`) and regression `beta = 0.17` (`p < 0.02`)**: As shown in the sensitivity analysis above, both p-value inequalities are satisfied within standard two-decimal rounding of `d_z` (at `N = 155`) and `beta` (at `N = 130`).
3. **One-decimal mean precision in GRIM/GRIMMER**: With `N >= 130` and 1-decimal means, `1 / N < 0.008 < 0.05` (the half-ULP rounding width), so GRIM is non-constraining unless values approach scale boundaries; SPRITE MILP confirms that even the tightest posttest ceiling (`Factor 6` at `14.0` out of `15` and `Collaboration` at `4.6` out of `5`) has exact integer solutions.
4. **PCA item accounting**: Of 25 items entering PCA, 24 appear in the six named factors of Table 3, consistent with the authors' statement that two split, uninterpretable factors were set aside.

## Limitations & Scope of Verdict

This audit is bounded to the canonical JATS XML text, tables, and editorial metadata (`PMC3228655`). Neither raw student survey microdata nor supplementary correlation matrices were archived with the article. Consequently, the PCA factor loadings, varimax rotation variance explained (`64%`), exact Cronbach's alpha calculations in Table 3 (`0.35–0.75`) and `Certain knowledge` (`0.66`), and exact regression predictor collinearity (VIFs) cannot be recomputed from first principles. Furthermore, automated reference-retraction screening (`citation_integrity_leads`) encountered an upstream `HTTP 429` rate limit during precheck, leaving automated retraction lookup for the 24 reference DOIs unexecuted. All verifiable arithmetic, bounded-scale feasibility, regression omnibus consistency, timeline chronology, and text-integrity checks pass cleanly within standard rounding tolerances.

# Audit Report: The Impact of Broadly Relevant Novel Discoveries on Student Project Ownership in a Traditional Lab Course Turned CURE

- Work ID: `educ-pmc6829067`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-06-0113`
- PMCID: `PMC6829067`
- Journal: *CBE—Life Sciences Education* (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6829067` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6829067&retmode=xml` (SHA-256: `d47b0f311bf6483b66b058fdf4c0d394c62eb46785d2bf53c908235ab42724c2`)

Cooper, Blattman, Hendrix, and Brownell (2019) compared two implementations of an upper-division undergraduate immunology laboratory course taught by the same instructor at Arizona State University across three Spring semesters. In Spring 2016, students enrolled in a traditional laboratory course characterizing wild-type C57Bl/6J mice (`n = 32` consenting participants out of `40` enrolled, `80.0%`). In Spring 2017 and Spring 2018, the course operated as a Course-based Undergraduate Research Experience (CURE) in which students characterized a mutant mouse strain (`n = 72` consenting participants out of `94` enrolled, `76.6%`, combined total `N = 104`). During the final week of each term, students completed the 17-item Laboratory Course Assessment Survey (LCAS; Collaboration summed 6–24, Iteration summed 6–36, Discovery/Relevance summed 5–30), a single 10-point item measuring agreement that they conducted scientific research (`1` to `10`) with an open-ended explanation, and the 16-item Project Ownership Survey (POS; Cognitive Ownership summed 10–50, Emotional Ownership summed 6–30). Cross-checks also consulted the publisher-hosted supplemental file (`cbe-18-ar57-s001.pdf`) to inspect full t-test degrees of freedom and demographic covariate regressions.

## Audited Claims & Verbatim Quotes

Two primary claims exhibited deterministic discrepancies against the stated sample sizes and reported model statistics, while seven additional quantitative claims across Table 3, Table 4, and the Results text reproduced cleanly:

1. **Table 4, Model B (Emotional Ownership), Collaboration predictor (`pmc_pmc6829067`, `.//table-wrap[@id='T4']`):**

> "type: CURE (reference: traditional) -1.74 1.38 -0.14 0.21 -0.94 1.36 -0.09 0.49 Collaboration 0.48 0.17 0.24 <0.01 0.41 0.13 0.24 0.02 Iteration 0.15 0.09 0.15 0.102 0.09 0.09 0.11 0.32 Discovery/relevance"

2. **Traditional lab agreement on conducting scientific research (`pmc_pmc6829067`, `.//body`):**

> "Compared with students in the traditional lab course (M = 6.71, SD = 2.66), students in the CURE (M = 8.57, SD = 1.69) were also more likely to agree with"

3. **Participant sample size and regression specification (`pmc_pmc6829067`, `.//body`):**

> "Thirty-two of the 40 students (80.0%) enrolled in the 2016 traditional lab course, and 72 of the 94 students (76.6%) enrolled"

> "The full models that we tested were model A: cognitive ownership ∼ course type + collaboration + iteration + discovery/relevance; and model B: emotional ownership ∼ course type + collaboration + iteration + discovery/relevance."

4. **Table 4 Model A predictors, scale outcomes, and Table 3 coded proportions (`pmc_pmc6829067`, `.//table-wrap[@id='T4']`, `.//body`, `.//table-wrap[@id='T3']`):**

> "Discovery/relevance 0.64 0.13 0.59 <0.0001 0.41 0.13 0.45 <0.01 Adjusted R 2 0.51 0.33"

> "CURE students reported significantly higher cognitive ownership (M = 40.71, SD = 5.89) than students in the traditional lab course (M = 36.72, SD = 5.24,"

> "Students described working to answer a novel or broadly relevant research question. 0.0 (0) 54.4****(31)"

## Deterministic Forensic Verification

All checks were evaluated deterministically in `tools/verify_audit.py`:

- **Check 1 (`c1_nhst_table4_model_b_collab`, `nhst`, `MINOR_NHST_DRIFT`):** In Table 4 Model B, Collaboration reports unstandardized `B = 0.41`, `SE B = 0.13`, standardized `beta = 0.24`, and `p = 0.02`. With `N = 104` (`32 + 72`) and `5` estimated regression parameters (intercept plus four predictors), residual degrees of freedom are `df = 99`. The ratio `t = 0.41 / 0.13 = 3.1538` yields a two-tailed `p = 0.002134`, deviating from the reported `p = 0.02` by `0.017866` (`9.4x` ratio). The discrepancy does not cross `alpha = 0.05` but would cross `alpha = 0.01` and `alpha = 0.005`.
- **Check 2 (`c2_grim_trad_scires`, `grim`, `ARITHMETIC_IMPOSSIBILITY`):** The single-item scientific research rating uses a 1-to-10 integer response scale (`items_per_score = 1`). Under the only stated group sample size for the traditional lab cohort (`n = 32`), `M = 6.71` implies a score sum of `214.72`. Adjacent integer sums yield `214 / 32 = 6.6875` (rounds to `6.69`) and `215 / 32 = 6.71875` (rounds to `6.72`), leaving `6.71` unreachable.
- **Checks 3–9 (`REPRODUCED_CLEAN`):** Seven additional checks across the same JATS XML verified cleanly. In Table 4 Model A, Discovery/relevance (`B = 0.64, SE = 0.13, t = 4.9231, df = 99`) gives `p = 3.34e-6 < 0.0001`, and Collaboration (`B = 0.48, SE = 0.17, t = 2.8235, df = 99`) gives `p = 0.00574 < 0.01`. Under GRIMMER and exact MILP SPRITE on summed integer scales, CURE Cognitive Ownership (`n = 72`, `M = 40.71`, `SD = 5.89`, range `10–50`), Traditional Cognitive Ownership (`n = 32`, `M = 36.72`, `SD = 5.24`, range `10–50`), CURE Discovery/Relevance (`n = 72`, `M = 26.54`, `SD = 3.18`, range `5–30`), and Traditional Emotional Ownership (`n = 32`, `M = 17.84`, `SD = 4.15`, range `6–30`) all admit exact integer sample witnesses. In Table 3, the 2x2 table for reporting novel or broadly relevant research questions (`0/27 = 0.0%` vs `31/57 = 54.4%`) satisfies margin conservation and yields `p <= 0.0001` under both Pearson chi-square and Fisher exact tests.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two distinct numerical mechanisms explain the observed discrepancies without implying data irregularities in the underlying student responses:

For **Table 4 Model B Collaboration**, pooling the published group means and standard deviations (`n1 = 32, n2 = 72`) reproduces the reported standardized coefficients across all eight predictor slots in Table 4 (`B * SD(X) / SD(Y)` gives `0.239` vs reported `0.24` for Model B Collaboration and `0.447` vs `0.45` for Model B Discovery/relevance), confirming `N = 104` and `B = 0.41`. Because Model A and Model B regress onto the identical predictor matrix `X`, the ratio of standard errors `SE_B / SE_A` equals the ratio of residual standard deviations across every predictor: `1.36 / 1.38 = 0.986` for Course type, `0.09 / 0.09 = 1.00` for Iteration, `0.13 / 0.13 = 1.00` for Discovery/relevance, and `3.16 / 3.19 = 0.991` for the intercept. That constant factor implies Model B Collaboration had a true `SE B` near `0.17` (consistent with `0.18` in supplemental Table S7), which gives `t = 0.41 / 0.17 = 2.41` and `p = 0.0177` (rounding to `0.02`, matching the single asterisk in Figure 5B). The printed `0.13` in Table 4 duplicates the Discovery/relevance `SE B` entry directly below it.

For **Traditional lab scientific research agreement (`M = 6.71`)**, supplemental Table S4 reports `Welch df = 40.75` and `t = 3.59` for the comparison between traditional lab (`M = 6.71, SD = 2.66`) and CURE (`M = 8.57, SD = 1.69`). Across `[2.655, 2.665]` and `[1.685, 1.695]`, `n1 = 32` and `n2 = 72` produce `Welch df` in `[42.41, 42.64]` and `t` in `[3.615, 3.669]`, missing both printed statistics. By contrast, `n1 = 31` and `n2 = 72` produce `Welch df` in `[40.71, 40.92]` and `t` in `[3.567, 3.620]`, uniquely bracketing `df = 40.75` and `t = 3.59`, while `208 / 31 = 6.7097` rounds to `6.71`. This indicates one undisclosed item-level missing response in the traditional lab cohort (`n = 31`).

## Falsification Checks & Alternative Explanations

We tested benign statistical alternatives for both findings before recording them:

- **Rounding bounds:** For Table 4 Model B Collaboration, `B` in `[0.405, 0.415)` and `SE B` in `[0.125, 0.135)` restrict `t` to `(3.000, 3.320)` and two-tailed `p` (`df = 99`) to `(0.00126, 0.00342)`, which never reaches `0.02`.
- **Tailedness and model adjustment:** A one-tailed test gives `p = 0.00107`, widening the gap. No Bonferroni or heteroskedasticity-robust adjustment is stated in Methods, and Model B Discovery/relevance lists identical `B = 0.41` and `SE B = 0.13` with `p < 0.01` in the same column, ruling out a uniform correction.
- **Scale granularity and attrition disclosures:** The scientific research item is explicitly described as a single 10-point integer item (`items_per_score = 1`). Table 3's footnote notes that `99` of `104` students (`95.2%`) answered the open-ended explanation without reporting group-level missingness (`n = 31` vs `32`) for the quantitative rating in Methods, Results, or Table S4.
- **Independent checks on remaining statistics:** All 12 group means and SDs in the main text pass GRIM, GRIMMER, and SPRITE MILP once `n1 = 31` is recognized for the scientific research item, and Table 2 demographic percentages match integer counts over `32` and `72` under half-up rounding.

## Limitations & Scope of Verdict

This audit relies on summary statistics, test tables, and text from the canonical PMC JATS XML (`PMC6829067`), supplemented by inspection of the publisher-hosted supplemental PDF (`cbe-18-ar57-s001.pdf`) and figure images. Individual-level raw survey files were not deposited alongside the article, so exact regression standard errors and missing-response patterns cannot be re-estimated from raw participant rows. Within those evidentiary bounds, the confirmed findings reflect localized reporting and transcription discrepancies (`SE B` in Table 4 Model B and undisclosed single-item missingness for `M = 6.71`) and do not overturn the paper's primary directional comparisons between CURE and traditional lab cohorts.

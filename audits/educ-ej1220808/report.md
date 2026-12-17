# Audit Report: educ-ej1220808

## Target Work & Canonical Source Anchors

This audit examines Faruk Polatcan and Nurullah Sahin, "The Effect of Secondary School Students' Writing Tendencies and Self-Efficacy on Writing Attitudes: A Structural Equation Modeling," published in Journal of Language and Linguistic Studies, 15(2), 739-753 (2019), indexed by ERIC as EJ1220808. The paper reports a cross-sectional survey of secondary school students in Erzurum, Turkey, during the 2018-2019 academic year, applying three Turkish-adapted Likert instruments and estimating three confirmatory factor analyses (CFAs) followed by a 10-indicator, 3-factor structural equation model (SEM) in SPSS 22 and AMOS 24.

No DOI or PubMed Central identifier appears in the catalog or published PDF. All evidence comes from the canonical 15-page ERIC open-access PDF (`pdf_educ-ej1220808`, retrieved from `https://files.eric.ed.gov/fulltext/EJ1220808.pdf`, SHA-256 `9ad9c68ea66a08fe778b3791b8e4a7bbaccd1ddd2fa853712e12eb021c0c452f`). No public dataset, SPSS syntax file, or AMOS script accompanies the article. All parametric SEM and counterfactual OLS recalculations therefore operate directly on published sufficient statistics in Table 1 (`N = 290`, 10 subscales), Table 2, and Section 3 text.

Confirmed headline and sample-accounting discrepancies reverse the paper's structural model acceptability claim and conflict with its conclusion that writing self-efficacy shows no positive statistical effect on writing attitude. Figure 1 summarizes these findings alongside the Table 1 composite counterfactual.

![Deterministic SEM fit, sample conservation, and counterfactual OLS summary](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Five specific numerical, model-fit, and tabular claims govern the empirical conclusions:

1. SEM global fit and stated RMSEA threshold (Section 2.3, p. 746 / PDF p. 8; Section 3, p. 748 / PDF p. 10): "CFI, GFI and AGFI values are close to 1 and RMSEA values are below 0.08 and this can be considered as an acceptable compliance" (p. 746) and "determine the effect of writing tendency and self -efficacy on writing attitudes was χ 2 : 4.14, sd: 32, RMSEA: 0.07, CFI: 0.89, GFI: 0.88, AGFI: 0,80." (p. 748).

2. Sample size and grade-level partition (Abstract, p. 739 / PDF p. 1; Section 2.1, p. 743 / PDF p. 5; Oz, p. 753 / PDF p. 15): "on 290 students; 153 (52.8%) were females and 137 (47.2%) were males" (p. 743), paired with "Twenty of the students were in the 5th grade, 30 were in the 6th grade, 104 were in the 7th grade and 122 were in the 8th grade." (p. 743; identically in Turkish on p. 753: "toplam 290 öğrenciyle yürütülmüştür. Öğrencilerin 20’si 5. sınıf, 30’u 6. sınıf, 104’ü 7. sınıf ve 122’si 8. sınıf").

3. Bivariate subscale correlation matrix (Table 1, p. 747 / PDF p. 9): 10x10 Pearson correlation table across Confidence (`Co`), Continuity (`C`), Passion (`P`), Interest (`I`), Perception (`Pe`), Contribution (`Con`), Writing Skill Awareness (`WSA`), Writing Psychology (`WP`), Personal Progress (`PP`), and General Progress (`GP`), annotated with `*0.05, **0.01`.

4. Structural regression coefficients and sign reporting (Figure 5 and Table 2, p. 748 / PDF p. 10): Row 1 reports "Attitude 1.06 3.11 0.50 6.22 ***", while Row 2 reports "Attitude 0.02 -0.02 0.12 -0.15 0.87". Figure 5 prints standardized path `-0.02` (`-.02`) on Self-efficacy -> Attitude and `1.06` on Tendency -> Attitude, whereas Results text states "writing attitude was positively but not significantly influenced by the writing self - efficacy (β: 0.02, p <0.05) and that this result was not statistically significant (p>.005)." (p. 748).

5. Unrelated editorial and copy-editing text leaks (pp. 744-749 / PDF pp. 6-11): Section 2.2.2 writes "As a result of EFA, it was determined that 40 of the 30 items are positive, 10 of them are negative" (p. 744). Pages 745-746 mislabel the Writing Self-Efficacy and Writing Attitude CFAs as "reading self-efficacy scale" and "reading attitude scale" 13 times. Page 749 retains three complete paragraphs of author style-guide instructions inside Section 3 ("The Results section presents the study’s findings. Results should be clear and concise... Avoid vertical rules.").

## Deterministic Forensic Verification

Closed-form algebraic and matrix checks split cleanly into two confirmed impossibilities or conservation failures and five clean structural or arithmetic baselines:

1. SEM RMSEA mathematical impossibility (`chk_sem_rmsea_impossibility`): At `df = 32` and `N = 290`, literal `chi2 = 4.14` yields `chi2 < df`, so exact RMSEA equals `0.000` under both `N - 1` and `N` denominators (`min_abs_error = 0.070 > 0.015`). Even under the AMOS `CMIN/DF` mislabeling interpretation (`chi2 = 4.14 * 32 = 132.48`), closed-form RMSEA is `0.10424` (`0.10406` under `N`), which still differs from `0.07` by `0.03406 > 0.015`, violates the conventional `0.10` poor-fit ceiling, and contradicts the paper's own `< 0.08` acceptability criterion (`p. 746`).

2. Sample grade conservation mismatch (`chk_sample_grade_conservation`): Across Abstract, Methods, and Turkish Oz, students are counted as `290` (`153` female + `137` male = `290`), yet grade counts sum to `20 + 30 + 104 + 122 = 276`, leaving `14` students (`4.8%`) unaccounted for.

3. Sex percentages (`chk_gender_contingency_clean`): Female and male shares reconcile cleanly (`153 / 290 = 52.76%` -> `52.8%`; `137 / 290 = 47.24%` -> `47.2%`; sum = `290`).

4. Table 1 correlation matrix and significance stars (`chk_table1_psd_clean` plus NHST audit): All `45` off-diagonal Pearson correlations (`N = 290`, `df = 288`) produce a strictly positive definite `10x10` matrix (minimum eigenvalue `0.210135`, determinant `0.013935`, zero infeasible `3x3` principal minors). Every single star marker matches `df = 288`: `r = 0.08` (`p = 0.174`, unmarked), `r = 0.13*` (`p = 0.0269 < 0.05`), `r = 0.16**` (`p = 0.0063 < 0.01`), and the remaining 42 entries (`r >= 0.20`, `p < 0.001`, marked `**`).

5. Table 2 unstandardized ratio (`chk_regression_wt_clean`) and reliability bounds (`chk_cronbach_alpha_wt_clean`): Row 1 Estimate `3.11` divided by SE `0.50` equals Critical Ratio `6.22`, proving that Table 2 column 3 (mislabeled "Standardized Estimation (Estimate)") holds unstandardized AMOS estimates while column 2 holds standardized betas. Writing Tendency Cronbach's alpha values (`0.88` overall across `21` items; `0.89`, `0.78`, `0.74` sub-factors) satisfy standard upper bounds (`<= 1.0`).

6. Sufficient-statistics sandbox re-execution (`chk_reexecution_table1_sem_and_ols` in `repro.py`): Maximum-likelihood SEM fit on Table 1 (`N = 290`, `df = 32`) reproduces Figure 5 loadings, `CFI = 0.8903` (reported `0.89`), `GFI = 0.8847` (reported `0.88`), `AGFI = 0.8019` (reported `0.80`), latent correlation `0.7016` (Figure 5 `0.70`), and structural paths `beta(WT -> WA) = 1.0678` (Table 2 `1.06`) and `beta(WSE -> WA) = -0.0279` (Figure 5 `-.02`), while returning `chi2 = 162.55`, `CMIN/DF = 5.080`, `RMSEA = 0.1188`, and negative disturbance variance `var(e11) = -0.0760` (`R2 = 1.0991 > 1.0`).

## Counterfactual Mechanism & Sensitivity Analysis

Why does Writing Self-Efficacy (`WSE`) reverse from strong positive bivariate correlations with all Attitude indicators (`r = 0.31` to `0.46`, `p < 0.001` in Table 1) to `beta = -0.02` (`CR = -0.15, p = 0.87`) inside the latent SEM, and how did Table 2 publish `+0.02`?

Two mechanisms operate together. First, discriminant validity collapses between the Passion (`P`, Tendency) and Interest (`I`, Attitude) subscales: their cross-construct correlation `r(P, I) = 0.77` exceeds every within-construct correlation in Writing Tendency (`Co-C = 0.16`, `Co-P = 0.36`, `C-P = 0.42`) and every within-construct correlation in Writing Attitude (`I-Pe = 0.47`, `I-Con = 0.57`, `Pe-Con = 0.62`). In unconstrained AMOS maximum likelihood, forcing `WT -> WA` to explain that `0.77` cross-construct link alongside `r(WT, WSE) = 0.70` drives standardized `beta(WT -> WA)` above `1.0` (`1.06` / `1.068`, `var(e11) = -0.076`), squeezing out `WSE` into slight negative suppression (`-0.02` / `-0.028`).

Second, testing a counterfactual unit-weighted composite OLS regression directly from Table 1 correlations (`N = 290`, `df = 287`) yields zero-order composite correlations `r(WT, WA) = 0.6662`, `r(WSE, WA) = 0.6100`, and `r(WT, WSE) = 0.5314`. Multiple OLS estimation produces `R2 = 0.5351` (`F(2, 287) = 165.20`), standardized `beta(WT -> WA) = 0.4767` (`SE = 0.0475, t = 10.03, p = 1.66e-20`), and standardized `beta(WSE -> WA) = 0.3566` (`SE = 0.0475, t = 7.51, p = 7.69e-13`). Removing the Heywood latent over-extraction reverses H2 from an insignificant negative parameter (`-0.02`, `p = 0.87`) to a positive, highly significant predictor (`+0.357`). Separately, Table 2 column 2 dropped the minus sign from Figure 5 (`-.02` printed as `0.02`), causing Abstract, Turkish Oz, Results (`beta: 0.02, p <0.05 ... p>.005`), and Discussion prose to describe a positive sign contradicted by Figure 5, Estimate `-0.02`, and `CR = -0.15`.

## Falsification Checks & Alternative Explanations

All findings were pressure-tested against alternative statistical conventions:

1. `CMIN/DF` vs. `chi2` labeling across models: Checking the three CFA models (pp. 744-746) shows the authors systematically printed `CMIN/DF` (`chi2 / df`) under the `chi2` symbol. Computing `chi2 = ratio * df` gives `430.22` (`RMSEA = 0.0674` vs. reported `0.06`) for Writing Tendency (`df = 186`), `1504.70` (`RMSEA = 0.0603` vs. `0.06`) for Self-Efficacy (`df = 734`), and `569.77` (`RMSEA = 0.0723` vs. `0.07`) for Attitude (`df = 227`). While this `CMIN/DF` convention explains the CFA figures, applying it to the main SEM (`CMIN/DF = 4.14`, `df = 32`, `chi2 = 132.48`, `N = 290`) still produces `RMSEA = 0.10424`, failing both `0.07` and `< 0.08`. Achieving `RMSEA = 0.07` at `CMIN/DF = 4.14` would require `N = 642`, more than double the study sample.

2. Missing-grade sensitivity for RMSEA: Testing `N = 276` (the grade sum) instead of `N = 290` worsens `CMIN/DF = 4.14` RMSEA slightly to `0.1069` and leaves all Table 1 star calls unchanged.

3. `p < 0.05` / `p > .005` prose typo: Results prose (`p. 748`) prints "(β: 0.02, p <0.05) and that this result was not statistically significant (p>.005)." Because the same sentence explicitly concludes H2 was "not statistically significant" (matching Table 2 `p = 0.87`), this parenthetical represents an editorial inequality slip rather than a significance-flipping claim and was excluded from NHST error scoring.

4. Covariance vs. rounded correlation difference: Table 1 ML SEM (`chi2 = 162.55`) differs slightly from de-divided `4.14 * 32 = 132.48` because Table 1 rounds correlations to 2 decimals, yet both yield `CFI = 0.89`, `GFI = 0.88`, `AGFI = 0.80`, `beta = 1.06` (`-0.02`), and unacceptable `RMSEA > 0.10`.

## Limitations & Scope of Verdict

Because raw respondent microdata from the 290 questionnaires (or AMOS `.amw` / SPSS `.sav` files) were not archived, item-level factor analyses (CFAs on 21, 40, and 23 items) and exact unstandardized covariance scaling cannot be re-estimated from raw responses. Examination of Figure 3 (`p. 745`) shows negative item loadings (`-0.19` to `-0.32`) and an improper `1.06` loading on `o6`, and Figure 4 (`p. 746`) displays unstandardized rather than standardized weights, but raw item covariance matrices are absent. All primary verdict determinations rest exclusively on closed-form identities, published sufficient statistics in Table 1, and verbatim text/table anchors inside the canonical PDF. Additional editorial defects, including `4` uncited bibliography entries (`Bas & Sahin, 2012`; `Demir, 2014`; `Gunes, Kusdemir & Bulut, 2017`; `Hogg & Vaughan, 2011`), one missing bibliography entry (`Tufekcioglu, 2010`), "reading" scale mislabeling (`pp. 745-746`), and residual author-guideline prose (`p. 749`), are recorded strictly as documentary observations outside mathematical scoring.

## License & AI-Assistance Disclosure

Data, structured assertions, and quantitative tables in `proof.json` and `manifest.json` are dedicated to the public domain under CC0-1.0. Narrative text in `report.md` and code in `repro.py` are licensed under Apache-2.0. This audit was generated with assistance from an automated AI auditing workflow (`antigravity-hourly`) and verified deterministically against the canonical ERIC source PDF using the repository's forensic verification suite.

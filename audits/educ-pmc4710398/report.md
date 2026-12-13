# Audit Report: The Laboratory Course Assessment Survey: A Tool to Measure Three Dimensions of Research-Course Design

- Work ID: `educ-pmc4710398`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-03-0073`
- PMCID: `PMC4710398`
- Journal: CBE life sciences education (2015)

## Target Work & Canonical Source Anchors

Corwin, Runyon, Robinson, and Dolan (2015) developed and validated the 17-item Laboratory Course Assessment Survey (LCAS) across 16 undergraduate biology laboratory courses at 11 U.S. institutions to measure three dimensions of course-based undergraduate research experiences (CUREs): collaboration (6 items, 4-point frequency scale, range 6-24), discovery and relevance (5 items, 6-point agreement scale, range 5-30), and iteration (6 items, 6-point agreement scale, range 6-36; total score range 17-90). The Methods section reports 213 total student participants, of whom 187 completed at least 80% of the survey for exploratory factor analysis (EFA), and 176 had complete data for the Table 2 polychoric correlation matrix. For known-groups comparisons (Table 4), students with complete item responses on each scale from courses classified as CUREs versus traditional laboratory courses were compared using Welch-adjusted independent-samples t tests.

Canonical source anchor used in this audit:

- `pmc_pmc4710398` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4710398&retmode=xml` (SHA-256: `df5dd81e01d2b0b5d91b4c6350e977f221d687e5c3064adb1abfe7a8a18a3f07`). Editorial JATS timestamps record submission on 2015-03-25, revision on 2015-06-24, acceptance on 2015-07-22 (119-day turnaround), and publication on 2015-12-01.

## Audited Claims & Verbatim Quotes

All claims below were anchored directly to the canonical JATS XML via `tools/desk.py quote`:

1. **Sample size in Methods vs. Table 1**:
   > "The participants in this study were 213 undergraduate students enrolled in 16 different biology laboratory courses at 11 colleges and universities in the United States."
2. **Table 1 EFA sample gender percentage (`n = 187`)**:
   > "% graduates with biology majors Sample size 212 187 115 141 134 133 100 Men 60 (28.3%) 58 (31.1%) 37 (32.2%) 43 (30.5%) 42 (31.3%) 41 (30.8%) 40.4 Women 128 (60.4) 125 (66.8) 76 (66.1) 96"
3. **Table 1 Iteration scale race/ethnicity percentage (`n = 134`)**:
   > "7 (3.7) 1 (0.9) 1 (0.7) 1 (0.7) 1 (0.8) 7.0 Not reported 29 (13.7) 6 (3.2) 2 (1.7) 5 (3.5) 2 (0.7) 2 (1.5) 2.9 a Participants who responded to at least 80% of the LCAS scale items were included"
4. **Table 2 Polychoric Correlation Matrix (`n = 176`) and Table 3 Cronbach's alpha**:
   > "Table 2. Polychoric correlation matrix for the LCAS a Item number C1 C2 C3 C4 C5 C6 DR1 DR2 DR3 DR4 DR5 I1 I2 I3 I4 I5 I6"
   > "Cronbach's alpha 0.8 0.82 0.85"
5. **Table 4 Known-Groups Welch t-tests and Cohen's d**:
   > "Collaboration scale 21.11 3.20 20.87 4.02 128.06 0.40 >0.05 0.07 6-24 Discovery scale 24.35 4.04 20.77 5.82 104.37 3.64 <0.001 0.71 5-30 Iteration scale 28.71 4.15 26.53 7.00 95.91 2.47 <0.05 0.39 6-36 LCAS total score 75.10 8.67 68.15 14.76 85.70 3.05 <0.01 0.13 17-90"
   > "CURE students ( M = 75.10, SD = 8.67) had significantly higher total ratings than traditional lab students ( M = 68.15, SD = 14.76; t (85.70) = 3.05, p < 0.01, d = 0.13)."

## Deterministic Forensic Verification

Ten deterministic kernel checks were executed in `proof.json`, alongside analytical summary-statistic checks of Table 4:

- **Table 1 Contingency Percentage Impossibilities (`chk_t1_efa_gender_pct`, `chk_t1_iter_race_pct`)**: Both checks confirm `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In the EFA column (`n = 187`), `58 / 187 = 31.0160%`, which rounds to `31.0%` rather than `31.1%`; moreover, no integer denominator `D` yields `58 / D = 31.1%` to one decimal place (`58 / 186 = 31.18%`, `58 / 187 = 31.02%`). In the Iteration scale column (`n = 134`), `Not reported` race/ethnicity is listed as `2 (0.7%)`, whereas `2 / 134 = 1.4925%` (`1.5%`). All other 34 percentages in Table 1 match exact `count / N` rounding to one decimal place.
- **Table 4 NHST Verification (`chk_t4_total_nhst`, `chk_t4_discovery_nhst`, `chk_t4_iteration_nhst`, `chk_t4_collab_nhst`)**: Using the reported Welch `t` and `df` pairs directly, all four p-value inequality thresholds return `REPRODUCED_CLEAN`: Collaboration `t(128.06) = 0.40` yields `p = 0.6898` (`> 0.05`); Discovery `t(104.37) = 3.64` yields `p = 0.000426` (`< 0.001`); Iteration `t(95.91) = 2.47` yields `p = 0.01528` (`< 0.05`); and LCAS total `t(85.70) = 3.05` yields `p = 0.003045` (`< 0.01`).
- **Table 2 Polychoric Matrix PSD & Table 3 Alpha (`chk_t2_polychoric_psd`, `chk_t3_cronbach_alpha`)**: The 17 x 17 polychoric correlation matrix in Table 2 is strictly positive definite (`min_eigenvalue_raw = 0.085577`, zero impossible 3 x 3 principal minors), and its first four eigenvalues (`7.3775`, `2.2811`, `1.3051`, `0.9582`) match the reported three-factor Kaiser retention criterion. Table 3 Cronbach's alpha values (`0.8`, `0.82`, `0.85`) satisfy internal-consistency bounds.
- **Table 4 GRIM/GRIMMER/SPRITE (`chk_t4_total_cure_grimmer`, `chk_t4_total_trad_sprite`)**: Every reported mean and SD across Table 2 (`n = 176`) and Table 4 (`n = 55` to `73`) is feasible under GRIM, GRIMMER, and bounded MILP (SPRITE).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, the `0.7%` value for `Not reported` race/ethnicity (`count = 2`, `n = 134`) matches `1 / 134 = 0.746%` (`0.7%`) in the immediately preceding row (`Other: 1 (0.7%)`) and contrasts with `2 (1.5%)` in the adjacent Discovery/relevance column (`n = 133`). Replacing `0.7%` with `1.5%` brings the Iteration race/ethnicity percentage sum from `99.1%` to `99.9%`. In the EFA column (`n = 187`), reporting `31.1%` instead of `31.0%` raises the gender percentage sum (`31.0 + 66.8 + 2.1 = 99.9%`) to exactly `100.0%`. Additionally, Methods reports `213` participants whereas Table 1's `Total sample` column lists `212` (`60 + 128 + 24 = 212`; `85 + 13 + 18 + 60 + 7 + 29 = 212`).

In Table 4, recomputing Welch's `t`, Welch-Satterthwaite `df`, and Cohen's `d` directly from the published group sample sizes, means, and SDs across maximal two-decimal rounding perturbations (`+/- 0.005`) reveals three numerical discrepancies alongside exact agreement on all four `df` values:

1. **Discovery scale (`n1 = 72`, `M1 = 24.35`, `SD1 = 4.04` vs. `n2 = 61`, `M2 = 20.77`, `SD2 = 5.82`)**: Computed Welch `df = 104.30` (bounds `[104.15, 104.44]`) matches reported `104.37`, and unpooled `d = 0.715` (`[0.712, 0.717]`) matches reported `0.71`. However, computed Welch `t = 4.048` (bounds `[4.033, 4.064]`) diverges from reported `t = 3.64` (`p = 0.000099` vs. `0.000426`; both `< 0.001`).
2. **Iteration scale (`n1 = 72`, `M1 = 28.71`, `SD1 = 4.15` vs. `n2 = 62`, `M2 = 26.53`, `SD2 = 7.00`)**: Computed Welch `df = 95.96` (`[95.84, 96.08]`) matches reported `95.91`, and pooled `d = 0.386` (`[0.384, 0.388]`) matches reported `0.39`. However, computed Welch `t = 2.148` (`[2.137, 2.160]`) diverges from reported `t = 2.47` (`p = 0.0342` vs. `0.0153`; both `< 0.05`).
3. **LCAS total score (`n1 = 60`, `M1 = 75.10`, `SD1 = 8.67` vs. `n2 = 55`, `M2 = 68.15`, `SD2 = 14.76`)**: Computed Welch `df = 85.71` (`[85.66, 85.76]`) matches reported `85.70`, and computed Welch `t = 3.044` (`[3.038, 3.049]`) aligns closely with reported `3.05`. Yet reported Cohen's `d = 0.13` (repeated in Results prose) diverges sharply from pooled `d = 0.581` (`[0.579, 0.582]`) and unpooled `d = 0.574` (`[0.573, 0.575]`). At `n1 = 60` and `n2 = 55`, an effect size of `d = 0.13` corresponds to `t = 0.70` (`p = 0.48`), not `t = 3.05` (`p < 0.01`).

## Falsification Checks & Alternative Explanations

Several benign explanations were tested before classifying discrepancies:

1. **Missingness and subgroup denominators in Table 1**: Table 1 column counts sum exactly to each column header (`212`, `187`, `115`, `141`, `134`, `133`), ruling out omitted "missing" rows inside those columns. For `58 (31.1%)`, no integer denominator `D` yields `31.1%`, ruling out an alternative denominator such as `186` or `188`.
2. **Welch df adjustment in Table 4**: Methods and Table 4 footnote `a` explicitly specify Welch's `df` adjustment for unequal variances. All four reported `df` values (`128.06`, `104.37`, `95.91`, `85.70`) match the Welch-Satterthwaite formula to within `0.11` `df`, ruling out Student's `df` or undisclosed sample exclusions as explanations for the `t` discrepancies on Discovery and Iteration.
3. **Polychoric vs. Pearson Cronbach's alpha**: Computing standardized alpha from Table 2's polychoric correlations yields `0.887` (C), `0.849` (DR), and `0.881` (I), exceeding Table 3's reported `0.8`, `0.82`, and `0.85`. Because polychoric correlations for skewed 4-point and 6-point ordinal items routinely exceed Pearson correlations, this difference reflects standard polychoric-versus-Pearson estimation rather than an arithmetic error.
4. **Total-score mean vs. sum of scale means**: In Table 4, `21.11 + 24.35 + 28.71 = 74.17` differs from total `75.10` because complete-case sample sizes differ between subscales (`n = 73, 72, 72`) and the full 17-item total (`n = 60`), as disclosed in footnote `a`.

## Limitations & Scope of Verdict

This audit relies exclusively on the canonical JATS XML of Corwin et al. (2015) and its published tables (`Table 1` through `Table 4`). Individual-level survey microdata, the initial 55-item bank, and course-level nesting identifiers are not included in the JATS XML, so EFA factor loadings, FIML imputation on 3.17% missing item responses, and cluster-robust standard errors could not be re-estimated directly. The confirmed machine-verified defects are restricted to the two percentage arithmetic mismatches in Table 1, while the Table 4 Welch `t` discrepancies on Discovery and Iteration and the fourfold understatement of Cohen's `d` (`0.13` vs. `0.58`) on LCAS total score do not alter any statistical significance threshold or the paper's substantive conclusion that the LCAS distinguishes CUREs from traditional laboratory courses.

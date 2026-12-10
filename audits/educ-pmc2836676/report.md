# Audit Report: Female teachers' math anxiety affects girls' math achievement

- Work ID: `educ-pmc2836676`
- Track: `education-policy`
- DOI: `10.1073/pnas.0910967107`
- PMCID: `PMC2836676`
- Journal: Proceedings of the National Academy of Sciences of the United States of America

## Target Work & Canonical Source Anchors

- `pmc_pmc2836676` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2836676&retmode=xml` (SHA-256: `c7aa9123bf468975215f007ad321f09bfd70d60a775772686289bc7a6c9ab610`)

Beilock, Gunderson, Ramirez, and Levine (2010) studied whether female early-elementary teachers' math anxiety relates to students' math achievement over a school year and whether students' gender ability beliefs mediate that relation. The sample comprised 17 female teachers (12 first-grade and 5 second-grade teachers across five public elementary schools; mean teaching experience 13 years, SD = 9.20) and 117 students (65 girls and 52 boys; 40 girls and 38 boys in first grade, 25 girls and 14 boys in second grade). Teachers completed the 25-item short Mathematics Anxiety Rating Scale (sMARS) and the 26-item Content Knowledge for Teaching Mathematics measure during the last two months of the school year. Students completed the Applied Problems subtest of the Woodcock-Johnson III Tests of Achievement and a gender-neutral drawing task assessing traditional gender ability beliefs during the first three months and last two months of the school year. The PNAS article was received for review on September 23, 2009, approved on December 17, 2009, and published in early 2010. All audit checks anchor to the canonical PubMed Central JATS XML snapshot (`pmc_pmc2836676`).

## Audited Claims & Verbatim Quotes

All claims and numeric tuples were extracted verbatim from `pmc_pmc2836676` using `desk.py quote`:

1. Teacher and student sample counts (`body`): `"impact on girls’ math achievement. The research reported here assessed the math anxiety of 17 first- and second-grade female teachers from a large midwestern urban school district. The math achievement of the students (52 boys"` and `"participated. The number of girls and boys was fairly evenly distributed across the two grades (girls: 40 first graders and 25 second graders; boys: 38 first graders and 14 second graders) and including grade as a factor did not alter"`
2. Overall gender comparisons (`sec[@id='s2']` and `sec[@id='s3']`): `"differences in math achievement at either the beginning [ t (115) = 0.18, P = 0.86] or end [ t (115) = 0.44, P = 0.66] of the school year."` and `"was done to account for a marginally significant difference in age as a function of gender [ F (1,115) = 3.47, P = 0.065]."`
3. End-of-year and beginning-of-year 2x2 ANOVA interactions (`sec[@id='s1']`): `"confirmed common gender ability beliefs [a student gender × gender ability belief interaction; F (1,113) = 3.79, P = 0.05]."` and `"achievement at the beginning of the school year [no gender × gender ability belief interaction; F (1,113) = 2.11, P = 0.15; girls: Don’t Confirm: M = 101.44, SE = 1.86; Confirm: M = 99.0, SE = 2.74; boys: Don’t Confirm:"`
4. Subgroup sizes and 95% confidence intervals (`sec[@id='s1']`): `"(girls: Confirm: n = 20; Don’t Confirm: n = 45; Boys: Confirm: n = 16; Don’t Confirm: n = 36)"`, `"[M = 107.84, SE = 1.61; 95% confidence interval (CI): 104.66-111.03; Cohen’s d = 0.66]"`, `"(M = 107.69, SE = 1.62; 95% CI: 104.49-110.90; d = 0.37)"`, and `"(Don’t Confirm: M = 106.14, SE = 1.80; Confirm: M = 109.25, SE = 2.69; 95% CI: 103.92-114.58)"`
5. Girls' end-of-year correlations and Fig. 1 mediation regressions (`sec[@id='s1']`): `"the lower was the girls’ ( r = -0.28, P = 0.022)"`, `"fall along traditional gender lines ( r = 0.28, P = 0.022)"`, `"the lower was their math achievement ( r = -0.28, P = 0.025)"`, `"(β = -0.21, t = -2.17, P = 0.034)"`, `"(β = 0.31, t = 2.22, P = 0.030)"`, `"(β = -0.23, t = -2.81, P = 0.007)"`, and `"(β = -0.19, t = -2.24, P = 0.029)"`.

## Deterministic Forensic Verification

Twelve deterministic forensic checks in `proof.json` evaluated the paper across five independent test families, and all twelve returned `REPRODUCED_CLEAN`.

Five NHST checks verified all reported F- and t-statistics with explicit degrees of freedom against `N = 117` students. For the two-group gender tests (`df = 117 - 2 = 115`), `t(115) = 0.18` yields exact two-tailed `p = 0.85747` (reported `0.86`), `t(115) = 0.44` yields `p = 0.66076` (reported `0.66`), and `F(1, 115) = 3.47` yields `p = 0.06504` (reported `0.065`). For the four-cell 2x2 factorial ANOVAs (`df2 = 117 - 4 = 113`), `F(1, 113) = 2.11` yields `p = 0.14911` (reported `0.15`), and `F(1, 113) = 3.79` yields `p = 0.05404` (reported `0.05`).

Two contingency conservation checks confirmed exact cell-to-margin arithmetic. The Fig. 2 gender-by-belief breakdown (`[[20, 45], [16, 36]]`) sums exactly to `65` girls, `52` boys, `36` confirming students, `81` non-confirming students, and `117` total participants (`chi2 = 0.0, p = 1.0`). The grade-by-gender breakdown (`[[40, 25], [38, 14]]`) sums to `65` girls, `52` boys, `78` first graders, `39` second graders, and `117` participants.

Three regression-consistency checks evaluated the reported end-of-year 95% confidence intervals using `df_resid = 113` (`t_crit = 1.98118`). Recomputed bounds were `[104.6503, 111.0297]` for non-confirming girls (reported `104.66-111.03`), `[104.4805, 110.8995]` for boys overall (reported `104.49-110.90`), and `[103.9206, 114.5794]` for confirming boys (reported `103.92-114.58`), matching within 0.01 rounding.

One correlation-matrix positive-semidefiniteness check evaluated the 3x3 girls' end-of-year correlation matrix (`[[1.0, 0.28, -0.28], [0.28, 1.0, -0.28], [-0.28, -0.28, 1.0]]`), yielding minimum eigenvalue `0.72 > 0` with zero perturbation required. One p-curve check across the four significant mediation t-statistics in Fig. 1 (`t = -2.17, 2.22, -2.81, -2.24`) found exact p-values of `0.0339`, `0.0301`, `0.0066`, and `0.0288`, with `p_left_skew = 0.635` and `p_inadequate_33 = 0.251`, indicating no fragility anomaly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the audited NHST tests, rounding sensitivity explains every minor decimal gap without altering any statistical inference. In the end-of-year 2x2 ANOVA, `F(1, 113) = 3.79` implies an exact two-sided `p = 0.05404`; because the authors formatted interaction p-values to two decimal places (`0.05` and `0.15`), `0.05404` rounds down to `0.05`. Reconstructing the Type III interaction F-statistic directly from the four reported end-of-year cell means (`102.5`, `107.84`, `109.25`, `106.14`) and the implied pooled residual SD (`SE * sqrt(n) = 10.76` to `10.80` across all four cells) gives `F(1, 113) = 3.77` (`p = 0.0548`), confirming internal consistency between the cell summaries and the omnibus F-test. To cross strictly below `p = 0.05` at `(1, 113)` degrees of freedom, the F-statistic would need to reach at least `3.925`.

In the Fig. 2 estimated marginal means, boys overall (`M = 107.69, SE = 1.62`) reflects the unweighted cell average `(109.25 + 106.14) / 2 = 107.695` and pooled marginal SE `10.80 / 2 * sqrt(1/16 + 1/36) = 1.6225`, matching standard SPSS ANOVA estimated-marginal-means output rather than a weighted sample mean (`107.10`). For the girls' bivariate correlations (`df = 63`), `r = +/-0.28` is reported to two decimals, spanning underlying unrounded values in `[-0.285, -0.275]` (`p` from `0.0214` to `0.0266`), which encompasses both `P = 0.022` and `P = 0.025`.

## Falsification Checks & Alternative Explanations

We tested benign alternative explanations across every audited check family before finalizing `REPRODUCED_CLEAN`. First, apparent differences between the reported `P = 0.05` on `F(1, 113) = 3.79` and `p_exact = 0.05404`, as well as between `P = 0.022` and `P = 0.025` for `r = +/-0.28`, were evaluated under two-decimal reporting of the test statistics and found completely consistent with half-ULP rounding (`0.005` for two-decimal p-values; `0.005` on `r` at `n = 65`). Second, the discrepancy between boys' weighted sample mean (`107.10`) and the reported overall mean (`107.69, SE = 1.62`) was verified against the unweighted ANOVA estimated marginal mean formula (`107.695, SE = 1.6225`). Third, in the beginning-of-year 2x2 ANOVA, pooled residual SDs inferred from `SE * sqrt(n)` match at `12.24` to `12.25` for three cells and `12.48` for non-confirming girls (`SE = 1.86` vs `1.825`), which sits within minor rounding or heterogeneous-cell variance tolerance and reproduces the reported `F(1, 113) = 2.11` (`p = 0.1490`). Fourth, all degrees of freedom match complete-case sample sizes (`N = 117` overall, `n = 65` girls) with no undisclosed exclusions.

## Limitations & Scope of Verdict

This audit establishes internal arithmetic, distributional, and matrix-algebraic consistency across all published statistics extractable from the canonical PNAS JATS XML (`pmc_pmc2836676`). Several layers remain outside scope because they are absent from the XML record: raw student-level and teacher-level microdata were not publicly deposited, no supporting code repository was linked, and external PNAS Supporting Information (`SI Methods`) PDFs referenced in the text were not bundled in `source_snapshot.json`. In addition, the paper reports no discrete-item scale means and standard deviations with sufficient decimal precision to run GRIM or GRIMMER granularity checks, and it contains no structured `<table-wrap>` elements or ClinicalTrials.gov registry entries. Consequently, this clean verification applies strictly to the consistency of the reported test statistics, sample counts, estimated marginal means, confidence intervals, and correlation bounds, without re-executing hierarchical linear models on classroom-nested raw data.

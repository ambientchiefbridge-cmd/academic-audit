# Audit Report: Development and Evaluation of the Tigriopus Course-Based Undergraduate Research Experience: Impacts on Students' Content Knowledge, Attitudes, and Motivation in a Majors Introductory Biology Course

- Work ID: `educ-pmc5132369`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-11-0228`
- PMCID: `PMC5132369`
- Journal: CBE life sciences education (2016)

## Target Work & Canonical Source Anchors

- `pmc_pmc5132369` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5132369&retmode=xml` (SHA-256: `2a7d43ed6762b2b619ed560884b0a7f10edf24b389f5393d64510f75c73e4b09`)

Olimpo, Fisher, and DeChenne-Peters (2016) evaluate a novel introductory biology course-based undergraduate research experience (CURE) using *Tigriopus californicus* in Spring 2015 (`n = 125`, reported as `97%` of the sampled population) against a matched comparison cohort from the Fall 2014 traditional laboratory (`n = 125`; total `N = 250`). Students were matched one-to-one on class standing, major, gender, minority status, and first-generation status, and within `± 5` units on precollegiate index score (`t(248) = 0.065, p = 0.948`). Outcome measures comprised four summative exams (50-item multiple-choice assessments), pre/post shifts on CLASS-Bio (7 scales) and BMQ (5 scales), and an end-of-term Student Perceptions of Learning Gains (SPLG) survey administered to the `n = 125` CURE participants (Supplemental Material `supp_15.4.ar72_CombinedSupMats.pdf` provides the demographic questionnaire, SPLG survey items, and Supplemental Tables S1–S5).

## Audited Claims & Verbatim Quotes

1. **Table 1 Class Standing Percentages (`n = 125` per arm)**:
   > "Participants ( n = 125; 97% of sampled population) represented a convenience sample consisting of all students enrolled in an introductory cell..."
   > "This resulted in exact matching on all factors excluding index score ( Table 1 )."
   > "non-CURE participants Category CURE participants (%) Non-CURE participants (%) Class standing Freshman 55.4 55.4 Sophomore 34.4 34.4 Junior 6.3 6.3 Senior 3.9 3.9 Index score a 103.9 (12.6) 104.0"

2. **SPLG Friedman Test Degrees of Freedom (`k = 3` items)**:
   > "...and three Likert-item questions (Supplemental Material) adapted from Kloser et al. (2013)..."
   > "research question of interest; and 3) confidence in interpreting and presenting one’s findings. Results were significant (χ 2 (4) = 37.54, p < 0.001), indicating a statistical difference in mean rank between categories."

3. **STEM vs. Non-STEM BMQ MANOVA (`n = 50` vs. `n = 75`)**:
   > "Results from a MANOVA procedure revealed no statistically significant differences between STEM ( n = 50) and non-STEM ( n = 75) individuals who had participated in the CURE on either the CLASS-Bio or BMQ diagnostics ( F CLASS-Bio (7,117) = 0.57, p = 0.783, Wilk’s Λ = 0.97, η p 2 = 0.03; F BMQ (5,119) = 0.95, p = 0.445, Wilk’s Λ = 0.96, η p 2 = 0.04; Figure 3 ; p ≥ 0.139 for all planned comparisons)."

4. **Table 5B Autonomy Learning Percentage (`n = 125`)**:
   > "...with collaboration (23.2% of participants) and autonomy (15.5% of participants) cited thereafter."
   > "Theme: autonomy Percentage of student responses within theme: 15 a" (Table 5B footnote: `n = 125`).

5. **Clean Control Anchors**:
   > "revealed no statistically significant, between-cohort difference in index score ( t (248) = 0.065, p = 0.948)."
   > "on the first and third midterm assessments ( F (4,245) = 3.20, p = 0.014, Wilk’s Λ = 0.95, η p 2 = 0.06; Table 4 )."
   > "F (7,242) = 4.27, p < 0.001, Wilk’s Λ = 0.89, η p 2 = 0.11" (CLASS-Bio MANOVA) and "F (5,244) = 5.23, p < 0.001, Wilk’s Λ = 0.90, η p 2 = 0.10" (BMQ MANOVA).
   > "confidence in developing scientific questions or hypotheses (M = 1.95, SD = 0.73) and designing experimental protocols to test those hypotheses (M = 1.95, SD = 0.66, p = 0.742)" and "interpreting and presenting their results (M = 2.17, SD = 0.66)".

## Deterministic Forensic Verification

Ten deterministic kernel checks in `proof.json` yield four confirmed findings and six verified clean controls:

| Check ID | Type | Reported Value(s) | Deterministic Recompute | Kernel Verdict |
| --- | --- | --- | --- | --- |
| `chk_table1_class_standing_pct` | `contingency` | `55.4%, 34.4%, 6.3%, 3.9%` (`n=125`) | `0.8%` step; `69/125=55.2%`, `8/125=6.4%`, `5/125=4.0%` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk_friedman_df_mismatch` | `nhst` | `chi2(4) = 37.54, p < 0.001` (`k=3`) | `expected_df = k - 1 = 2` (`p = 7.05e-9`) | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_stem_bmq_manova_nhst` | `nhst` | `F(5, 119) = 0.95, p = 0.445` | `p = 0.45153` (`delta = 0.00653`) | `MINOR_NHST_DRIFT` |
| `chk_table5b_autonomy_pct` | `contingency` | `15.5%` in text (`n=125`) | `19/125 = 15.2%` (Table 5B: `15%`), `20/125 = 16.0%` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk_index_score_ttest_clean` | `nhst` | `t(248) = 0.065, p = 0.948` | `p = 0.94823` (and `|t| = 0.0650` from `M, SD`) | `REPRODUCED_CLEAN` |
| `chk_exam_manova_clean` | `nhst` | `F(4, 245) = 3.20, p = 0.014` | `p = 0.01383`, `df2 = 250 - 5 = 245` | `REPRODUCED_CLEAN` |
| `chk_classbio_manova_clean` | `nhst` | `F(7, 242) = 4.27, p < 0.001` | `p = 0.000181`, `Lambda = 0.8901` | `REPRODUCED_CLEAN` |
| `chk_bmq_manova_clean` | `nhst` | `F(5, 244) = 5.23, p < 0.001` | `p = 0.000140`, `Lambda = 0.9032` | `REPRODUCED_CLEAN` |
| `chk_splg_q1_grimmer_clean` | `grimmer` | `n=125, M=1.95, SD=0.73` | `sum = 244, sum_sq = 542` (`SD = 0.72797`) | `REPRODUCED_CLEAN` |
| `chk_splg_q3_sprite_clean` | `sprite_milp` | `n=125, [1, 5], M=2.17, SD=0.66` | Exact MILP distribution feasible | `REPRODUCED_CLEAN` |

Beyond the ten anchored kernel checks, an auxiliary cross-check of Table 4 (`n_group = 125`) compared the reported univariate `F` statistics (`10.29`, `2.29`, `3.88`, `3.86`) and `p`-values (`0.002`, `0.132`, `0.049`, `0.051`) against one-way `F(1, 248)` values implied by Table 4's own means and SDs (`11.398`, `2.540`, `4.298`, `4.266`; `p = 0.00085`, `0.11225`, `0.03919`, `0.03992`). Every reported `F` in Table 4 is uniformly scaled by `0.903`, even though the reported Cohen's `d` values (`0.43`, `0.20`, `0.27`, `0.26`) match `(M2 - M1)/SD_pooled` (`0.427`, `0.202`, `0.262`, `0.261`) and Supplemental Tables S3 and S4 match one-way `F(1, 248)` to three decimal places (`F_comp / F_rep = 0.995` to `1.014`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a denominator of `n = 125`, each participant equals exactly `0.8%` (`100 / 125`), so all true one-decimal percentages must terminate in `.0`, `.2`, `.4`, `.6`, or `.8` with zero rounding ambiguity. Every other demographic row in Table 1 (`40.0%`, `9.6%`, `30.4%`, `60.0%`, `28.0%`, `72.0%`, `31.2%`, `68.8%`) and all 18 major percentages in Supplemental Table S1 follow exact `0.8%` increments (`50, 12, 38, 75, 35, 90, 39, 86`). By contrast, Table 1's class-standing percentages (`55.4%`, `34.4%`, `6.3%`, `3.9%`) differ from the nearest `n = 125` multiples (`55.2% = 69/125`, `34.4% = 43/125`, `6.4% = 8/125`, `4.0% = 5/125`). Exhaustive search over denominators `1 <= d <= 1000` shows that no integer denominator below `d = 285` (`[158, 98, 18, 11]`) reproduces `[55.4, 34.4, 6.3, 3.9]` simultaneously. Similarly, in the SPLG learning-theme text, `15.5%` implies `19.375` students at `n = 125`, whereas `19/125 = 15.2%` rounds to the integer `15` printed in Table 5B (`15.5%` would round to `16`).

For the Friedman test on `k = 3` SPLG Likert items, `df = k - 1 = 2` gives `p = 7.05e-9` at `chi2 = 37.54`, while the reported `df = 4` gives `p = 1.39e-7`; both remain well below `0.001`, so the statistical conclusion is invariant. For `F_BMQ(5, 119) = 0.95`, the sensitivity interval over all unrounded `F` values in `[0.945, 0.955]` produces `p` in `[0.44840, 0.45467]`, which lies strictly above the reported `p = 0.445` (`F = 0.9606` would be needed to yield `p = 0.445`). For Table 4's exam scores, multiplying the simple two-group `F(1, 248)` values by `0.903` (corresponding either to an effective per-arm sample size of `n_eff ≈ 112.9` or an unstated variance/model factor of `1.107`) reproduces `10.29`, `2.29`, `3.88`, and `3.86`, shifting the Final Exam `p`-value from `0.0399` across `0.05` to `0.051`.

## Falsification Checks & Alternative Explanations

We systematically evaluated benign explanations before classifying any discrepancy:

1. **Pre-exclusion or missing-data denominator in Table 1**: Methods states `n = 125` (`97%` of the sampled population, implying `128–129` total students). Even `N = 128` (`71/128 = 55.5%`, `44/128 = 34.4%`, `8/128 = 6.3%`, `5/128 = 3.9%`) still cannot produce `55.4%`, and Methods explicitly specifies exact matching across both `n = 125` cohorts on every demographic factor except index score.
2. **Additional items in the Friedman test**: Supplemental Material (`supp_15.4.ar72_CombinedSupMats.pdf`, p. 17) reproduces the complete five-question SPLG survey: items 1–2 are open-ended text prompts and only items 3–5 are Likert-scale items (`1 = Strongly Agree` to `5 = Strongly Disagree`). Thus `k = 3` is fixed by the instrument, and `df = 4` cannot arise from extra Likert items.
3. **Two-decimal statistic rounding on NHST**: Precheck flagged the GTA instructor MANOVA (`F(108, 1680) = 0.97, p = 0.575`) because unrounded `F = 0.97` gives `p = 0.5693` (`delta = 0.00566`). However, rounding `F` in `[0.965, 0.975]` yields `p` in `[0.55503, 0.58360]`, which covers `0.575` (exact match at `F = 0.9675`); we therefore classify that test as benign rounding rather than a defect. Likewise, Kruskal-Wallis item 2 (`chi2(1) = 0.05, p = 0.833`; asymptotic `p = 0.8231`) is not classified as a defect because SPSS exact/Monte Carlo tests on heavily tied 5-point ordinal data can deviate from the asymptotic chi-square approximation. By contrast, `F_BMQ(5, 119) = 0.95, p = 0.445` uses Rao's continuous `F` distribution and falls outside `[0.945, 0.955]` rounding bounds.
4. **Unstated covariate in Table 4**: Although Table 4's `F` statistics (`0.903 * F_univariate`) and `Exam 3` (`p = 0.049` vs. `0.04998` at `df2 = 248`) diverge from simple unadjusted two-group ANOVA, an unstated covariate or blocking adjustment in SPSS (not reported in Methods or Table 4 footnotes) could alter `F` without changing `M` and `SD`, so Table 4 is documented descriptively rather than claimed as an arithmetic impossibility.

## Limitations & Scope of Verdict

This audit inspected the canonical PMC JATS XML (`PMC5132369`), the accompanying S3 supplemental PDF (`supp_15.4.ar72_CombinedSupMats.pdf`), and all summary tables and statistical tests reported in text. Raw student-level microdata for exams, CLASS-Bio, BMQ, and SPLG responses are not publicly deposited, precluding full re-execution of the multivariate covariance matrices, Cronbach's alpha (`0.847`, `0.852`), and the Table 4 univariate `F`-ratio scaling (`0.903`). All findings strictly reflect deterministic arithmetic and distributional comparisons against the published record without implying author intent.

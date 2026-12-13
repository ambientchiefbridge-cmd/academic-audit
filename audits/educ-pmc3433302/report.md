# Audit Report: Multiple-choice exams: an obstacle for higher-level thinking in introductory science classes

- Work ID: `educ-pmc3433302`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-11-0100`
- PMCID: `PMC3433302`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3433302` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3433302&retmode=xml` (SHA-256: `09868bbcc24553ea8e965aa11c01c7749e81e9e3bdd8e07e0ab5d71314c921d3`)

Stanger-Hall (2012) compared two Spring 2009 sections of an introductory biology course taught by the same instructor using either multiple-choice exams only (MC section, 282 consenting students, 242 completing the final exam, 172 completing all four surveys) or mixed multiple-choice and constructed-response exams (MC+SA section, 192 consenting students, 164 completing the final exam, 121 completing all four surveys). Students were not randomly assigned; start-of-semester self-reported GPA was recorded for 231 MC and 155 MC+SA students. For gender comparisons, 323 students with unambiguous first names were coded as male (N = 141: 78 MC, 63 MC+SA) or female (N = 182: 117 MC, 65 MC+SA). The manuscript was received 2011-11-16, accepted 2012-05-22, and published in *CBE Life Sciences Education* 11(3):294–306 (PMC release 2012-09-01). No raw microdata tables or deposited code scripts accompany the XML record, so this audit verifies internal arithmetic conservation and analytical test-statistic consistency across the published JATS XML text and Tables 2 through 7.

## Audited Claims & Verbatim Quotes

Methods definition of reported summary statistics and gender partitioning (`PMC3433302_fullText.xml`, `.//body`):

> "For all variables we report means and standard error of the mean (mean ± SEM). All reported statistical results are based on two-tailed tests and significance levels of p < 0.05."

> "their start-of-semester GPA, and 195 students were identified (based on their first names) as male ( N = 78) or female ( N = 117). A total of 242 students finished the class (took the final exam)."

> "their start-of-semester GPA, and 128 students were identified (based on their first names) as male ( N = 63) or female ( N = 65). A total of 164 students finished the class (took the final exam)."

> "other cultures) were not coded, and these students were not included in this analysis. The final gender sample size was N = 323 ( N = 195 in MC class and N = 128 in MC+SA class)."

Table 4 aggregate gender rows (`.//table-wrap[@id='T4']`):

> "Male (141) 3.25 ± 0.039 67.10 ± 0.39 63.95 ± 1.13 67.80 ± 0.93 69.19 ± 0.95 64.88 ± 1.14 Female (182) 3.29 ± 0.029 64.18 ± 0.78 64.34 ± 0.97 64.14 ± 0.82 66.05 ± 0.86 60.14 ± 0.93"

Table 6 exam-format-by-gender subgroup rows (`.//table-wrap[@id='T6']`):

> "MC male (78) 3.31 ± 0.017 65.05 ± 1.16 60.54 ± 1.54 66.05 ± 1.16 1.129 ± 0.02 MC female (117) 3.34 ± 0.034 62.56 ± 1.0 62.18 ± 1.22 62.64 ± 1.04 1.036 ± 0.21 MC + SA male (63) 3.16 ± 0.066 69.63 ± 1.40 68.17 ± 1.51 69.94 ± 1.4 1.037 ± 0.17 MC + SA female (65) 3.32 ± 0.053 64.18 ± 0.78 68.23 ± 1.5 66.83 ± 1.22 1.003 ± 0.025"

Clean NHST quotes (`PMC3433302_fullText.xml`, `.//body`) and secondary nonparametric table quotes (`.//table-wrap[@id='T3']`, `.//table-wrap[@id='T7']`):

> "This was not significantly different from the MC class (χ 2 = 2.117, p = 0.347)."

> "significantly more than the students in the MC section (χ 2 = 12.131, p (2) = 0.0023)."

> "students in both sections responded very similarly (χ 2 = 0.196, p (2) = 0.907)"

> "how they valued learning on all learning levels (Spearman's rho = 0.263, p < 0.001, N = 335)."

> "MC by gender 4,001 0.751 4,030 0.167 48,203 0.437 3,325 0.001*"

> "Passive 172 121 10,249 0.824 10,101 0.665 10,708.5 0.668 11,264.5 0.224 Active 172 121 11,264.5 <0.05*"

## Deterministic Forensic Verification

Two confirmed subgroup arithmetic violations and seven clean control checks are recorded in `proof.json`:

1. **Female Final Exam Composite (`chk_01_female_fe_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`)**: Combining `MC female` (`n = 117`, `mean = 62.56`, `SEM = 1.0`, `SD = 10.8167`) and `MC + SA female` (`n = 65`, `mean = 64.18`, `SEM = 0.78`, `SD = 6.2886`) conserves `N = 182` exactly, but yields a weighted mean of `63.139%` rather than Table 4's `64.18%` (a `1.0414` percentage-point discrepancy against a `0.01` rounding limit) and a pooled ANOVA SD in `[9.4591, 9.4695]` rather than `10.5228` (`0.78 * sqrt(182)`).
2. **Male Final Exam Composite Dispersion (`chk_02_male_fe_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`)**: Combining `MC male` (`n = 78`, `mean = 65.05`, `SEM = 1.16`, `SD = 10.2448`) and `MC + SA male` (`n = 63`, `mean = 69.63`, `SEM = 1.40`, `SD = 11.1122`) reproduces `N = 141` and Table 4's weighted mean (`67.096%` vs `67.10%`). However, Table 4 reports `SEM = 0.39` (`SD = 4.6310`), which is less than half the minimum mathematically feasible ANOVA pooled SD range `[10.8399, 10.8517]` (`SEM ≈ 0.913`).
3. **Clean Controls (`chk_03` through `chk_09`, `REPRODUCED_CLEAN`)**: Using the exact same `SEM * sqrt(N)` conversion and subgroup partitions, `Female CR total` (`64.34 ± 0.97`, pooled SD range `[13.1001, 13.1120]` vs `13.0860`), `Female MC total` (`64.14 ± 0.82`, `[10.9196, 10.9311]` vs `11.0624`), and `Male CR total` (`63.95 ± 1.13`, `[13.4046, 13.4170]` vs `13.4180`) all satisfy both weighted-mean and ANOVA pooled-SD conservation cleanly. Four in-text NHST claims (`chi2 = 2.117, df = 2 -> p = 0.34698`; `chi2 = 12.131, df = 2 -> p = 0.00232`; `chi2 = 0.196, df = 2 -> p = 0.90665`; `rho = 0.263, N = 335 -> p = 1.05e-6`) also reproduce cleanly.

Outside the kernel schemas, additional arithmetic anomalies appear in the tables and prose: (a) in Table 4, female GPA (`N = 176`, `3.29 ± 0.029`) lies strictly below both `MC female` (`3.34`) and `MC + SA female` (`3.32`) in Table 6, which cannot occur for any non-negative subgroup split; (b) in Table 4, `MC + SA` FE total (`N = 164`, `67.34 ± 0.13`, implied `SD = 1.665`, sum of squares `451.8`) violates the within-group variance lower bound from `MC + SA male` alone (`62 * 11.112^2 = 7,656`); (c) in Table 7, `MC by gender` CR total (`n1 = 78`, `n2 = 117`) reports `Mann-Whitney U = 48,203` (`p = 0.437`), which exceeds the theoretical maximum `n1 * n2 = 9,126` by 5.28-fold and exceeds the total rank sum `195 * 196 / 2 = 19,110`; (d) in Table 3, `Active` before exam 1 (`n1 = 172`, `n2 = 121`) reports `U = 11,264.5` (identical to the `Passive` before final exam cell directly above it, `p = 0.224`) alongside `p < 0.05*`, whereas `U = 11,264.5` corresponds to `z = 1.202`, two-tailed `p = 0.229`; and (e) two transcription typos appear in text (`U = 1104.5` vs Table 5 `11,047`, and Kruskal-Wallis `1206` vs `1.206` for `p = 0.547`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk_01_female_fe_subgroup`, inspection of Tables 4 and 6 reveals an exact cell-copy pattern: Table 6's `MC + SA female (65)` FE total (`64.18 ± 0.78`) is character-for-character identical to Table 4's aggregate `Female (182)` FE total (`64.18 ± 0.78`). Because `FE total` is the weighted composite of `CR total` (`68.23%`) and `MC total` (`66.83%`), the true `MC + SA female` FE total must lie between `66.83%` and `68.23%` (matching the pattern in the other three Table 6 rows). Algebraic inversion from Table 4's `64.18%` and `MC female`'s `62.56%` yields `((182 * 64.18) - (117 * 62.56)) / 65 = 67.096%` (`67.10%`), which sits directly between `66.83%` and `68.23%`. For `chk_02_male_fe_subgroup`, reproducing Table 4's `Male (141)` FE mean (`67.10%`) from `65.05 ± 1.16` and `69.63 ± 1.40` requires an aggregate `SD` in `[10.8399, 10.8517]`, corresponding to `SEM` between `0.9128` and `0.9138` rather than the printed `0.39`. No plausible rounding perturbation (`±0.005` or `±0.05` in means or SEMs) bridges either gap.

## Falsification Checks & Alternative Explanations

Before classifying the two discrepancies as confirmed arithmetic impossibilities, four benign explanations were tested:

1. **Missingness or excluded students**: Table 4 footnote `a` discloses smaller sample sizes only for GPA (`129` male, `176` female), not for final exam scores; the text explicitly confirms all `242` MC and `164` MC+SA students took the final exam and `195 + 128 = 323` (`141` male, `182` female) formed the gender sample. Moreover, `Female CR total`, `Female MC total`, and `Male CR total` on the exact same rows conserve `N = 182` and `N = 141` cleanly, ruling out missingness.
2. **Standard deviation vs. standard error confusion**: The Methods explicitly state `mean ± SEM`, and the clean controls (`Female CR`, `Female MC`, `Male CR`) confirm that `±` values scale by `sqrt(N)` under ANOVA variance decomposition. Even if `0.39` were read as SD rather than SEM, `SD = 0.39` is even further below `10.84`.
3. **1-decimal vs. 2-decimal rounding**: Even widening `MC female` `SEM = 1.0` to `±0.05` yields a maximum feasible female pooled SD of `9.87`, still below `10.5228`, and mean rounding (`±0.01%`) cannot account for a `1.0414` percentage-point gap.
4. **Typographical decimal drops**: While `KW = 1206` (`1.206` gives `p = 0.54717`) and `U = 1104.5` (Table 5 `11,047` gives `p = 0.0321`) have straightforward typographical explanations and are therefore excluded from defect findings in `proof.json`, neither `64.18 ± 0.78` in Table 6 nor `0.39` in Table 4 nor `48,203` in Table 7 can be reconciled by decimal-point placement.

## Limitations & Scope of Verdict

This audit is bounded strictly to the canonical JATS XML of `PMC3433302` (`Tables 1–7` and main text). Raw student-level exam scores, survey responses, and SPSS output files were not deposited, and the three PDF supplemental files (sample exam items, essay handout, and grading rubric) contain instructional examples rather than raw datasets. Consequently, the audit cannot determine whether Table 4's `64.18 ± 0.78` or Table 6's `64.18 ± 0.78` was the original computed value (though algebraic bounds strongly point to `67.10%` for `MC + SA female`), nor can it recompute the ANCOVA `F`-statistics (`85.0`, `8.27`, `29.33`) without exact covariate `df2` or individual-level data. The confirmed findings establish localized transcription and aggregation errors in Tables 4 and 6 without overturning the paper's primary between-section comparisons on final exam performance (`67.34%` vs `63.82%`, `U = 23,622`, `p = 0.001`).

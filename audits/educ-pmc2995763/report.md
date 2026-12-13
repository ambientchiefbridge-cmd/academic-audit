# Audit Report: A diagnostic assessment for introductory molecular and cell biology

- Work ID: `educ-pmc2995763`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-04-0055`
- PMCID: `PMC2995763`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc2995763` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2995763&retmode=xml` (SHA-256: `956a55e5bfd242f2971baf220110f6c08019b0b0a63847bb1a50eeef78484b4d`)

Shi et al. (2010), "A Diagnostic Assessment for Introductory Molecular and Cell Biology" (*CBE Life Sciences Education*, 9(4): 453-461; received 2010-04-08, accepted 2010-08-30, PMC release 2010-12-01), introduces and validates the 24-item Introductory Molecular and Cell Biology Assessment (IMCA). Following qualitative development via 41 student interviews and 25 faculty expert reviews (10 on a 43-question pilot version and 15 on the final 24-question version), the authors administered the final 24-item instrument as a pre- and posttest to `1,337` students who completed both tests across three institutions (`n = 671` in-class at the University of Colorado Boulder and a small liberal arts college across Fall 2008 and Fall 2009; `n = 666` online at a second public research university), alongside `n = 28` teaching and learning assistants (`18` TAs and `10` LAs) and `n = 25` faculty experts. All quantitative verification in this audit is anchored exclusively to the canonical JATS XML snapshot (`pmc_pmc2995763`).

## Audited Claims & Verbatim Quotes

We audited the sample-size conservation, cross-table subgroup arithmetic, discrete-item mean granularity (GRIM), and corpus integrity across Methods, Table 4, and Table 5 using Gate-A verbatim anchors extracted via `desk.py quote`:

> "diagnostic tests to evaluate student misunderstanding, we created an instrument consisting of 24 multiple-choice questions that are as free of scientific jargon as possible and that include distracters reflecting" (`.//body`)

> "Subsequently, 1337 students took the current version of the IMCA, as both pre- and posttests. ... Students in another large introductory biology course at a different public research university (n = 666) also took both the pre- and posttests." (`.//body`)

> Table 4 (`Mean pretest, posttest, and learning gain scores for students, TAs/LAs, and biology faculty experts`): `Students | 671 b | 42.1 (± 0.6) | 70.5 (± 0.6) | 50.1 (± 1.0)` and `Students | 666 c | 44.2 (± 0.6) | 57.8 (± 0.7) | 22.9 (± 0.9)`, plus `TAs/LAs | 28 | 76.2 (± 1.9) d | 86.7 (± 1.5) d | 40.6 (± 4.7)` and `Biology experts | 25 | NA e | 95.4 (± 1.4) f | NA` (`.//table-wrap[@id='T4']`).

> Table 5 (`Mean scores of students who took the pretest and posttest online`):
> - `10 min`: Pretest `31.5 ± 2.1 (34)`, Posttest `42.3 ± 2.1 (47)`
> - `20 min`: Pretest `40.3 ± 2.7 (256)`, Posttest `57.8 ± 1.2 (227)`
> - `30 min`: Pretest `46.8 ± 2.8 (218)`, Posttest `60.9 ± 1.1 (252)`
> - `40 min`: Pretest `49.2 ± 2.8 (112)`, Posttest `60.6 ± 1.9 (106)`
> - `>40 min`: Pretest `51.0 ± 1.8 (46)`, Posttest `54.2 ± 2.7 (34)` (`.//table-wrap[@id='T5']`).

## Deterministic Forensic Verification

Running the deterministic verification kernels in `tools/verify_audit.py` yields two confirmed cross-table arithmetic inconsistencies between Table 4 and Table 5 (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` in `chk-1` and `chk-2`) alongside four clean control checks (`REPRODUCED_CLEAN` in `chk-3` through `chk-6`).

First, in `chk-1` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`), the five Table 5 online posttest time-spent strata sum to `47 + 227 + 252 + 106 + 34 = 666`, matching Table 4 (`n = 666`) with zero missing students. Converting each stratum's standard error to standard deviation via `SD = SE * sqrt(n)` gives `[14.40, 18.08, 17.46, 19.56, 15.74]` and a pooled total SD of `18.32%` (`SE = 0.71%`), which matches Table 4's `SE = 0.7%` (`SD = 18.06%`). However, the sample-weighted posttest mean across Table 5 is `(47*42.3 + 227*57.8 + 252*60.9 + 106*60.6 + 34*54.2) / 666 = 38,721.9 / 666 = 58.141%` (`58.1%`), whereas Table 4 reports `57.8 (± 0.7)%`. The `0.341` percentage-point gap exceeds the maximum combined 1-decimal rounding tolerance of `0.10` percentage points (`[58.091%, 58.191%]` vs. `[57.750%, 57.850%]`).

Second, in `chk-2` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`), the five Table 5 online pretest strata sum to `34 + 256 + 218 + 112 + 46 = 666` and yield a weighted pretest mean of `29,446.6 / 666 = 44.214%`, matching Table 4's `44.2%`. However, converting the Table 5 pretest standard errors (`[2.1, 2.7, 2.8, 2.8, 1.8]`) into subgroup standard deviations yields `[12.24%, 43.20%, 41.34%, 29.63%, 12.21%]`. By the exact ANOVA sum-of-squares decomposition (`SS_total = SS_within + SS_between`), the pooled cohort SD across `666` students must lie within `[37.743%, 38.708%]` (nominal `38.225%`, corresponding to `SE = 1.481%`). Table 4 instead reports `SE = 0.6%` (`SD = 15.484%`, or at most `16.774%` at the `0.65%` rounding ceiling). The implied pooled variance (`1,461.16`) is `6.10` times the variance implied by Table 4 (`239.76`).

Third, in `chk-3` through `chk-6`, discrete-item GRIM checks (`items_per_score = 24`) confirm that the in-class pretest (`n = 671`, `42.1%` from `6,780 / 16,104 = 42.101%`), in-class posttest (`n = 671`, `70.5%` from `11,353 / 16,104 = 70.498%`), and online pretest (`n = 666`, `44.2%` from `7,065 / 15,984 = 44.200%`) are arithmetically feasible, and full-text screening (`llm_prompt_residue`) records zero LLM generation artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1` (online posttest weighted mean), holding all five subgroup sizes `[47, 227, 252, 106, 34]` fixed, reproducing Table 4's `57.8%` would require reducing the total percentage-point sum across the `666` students from `38,721.9` to `38,494.8`, a deficit of `227.1` percentage points. Even perturbing every Table 5 mean downward by the full `0.05` half-ULP rounding margin yields `58.091%`, still `0.241` percentage points above the `57.85%` upper rounding bound for `57.8%`. Notably, the `20 min` stratum in Table 5 posttest is itself `57.8 ± 1.2 (227)`, identical to the value `57.8` printed in Table 4; alternatively, a single typographical shift of `-0.90` percentage points in the largest posttest bin (`n = 252`, printed as `60.9%` versus `60.0%`) would reconcile the two tables.

For `chk-2` (online pretest pooled dispersion), Table 4's `SE = 0.6%` (`SD = 15.48%`) matches the dispersion scale of the in-class cohort (`n = 671`, `SE = 0.6%`, `SD = 15.54%`), the online posttest (`n = 666`, `SE = 0.7%`, `SD = 18.06%`), and the outer two bins of Table 5 pretest (`n = 34` with `SD = 12.24%`; `n = 46` with `SD = 12.21%`). By contrast, the middle three pretest bins (`n = 256, 218, 112`) show `SE = 2.7, 2.8, 2.8`, implying `SD = 43.20%, 41.34%, 29.63%`. If the true within-bin SDs in those three bins were approximately `14.5%` to `15.5%`, their SEs would have been `0.9%` (`n = 256`), `1.0%` (`n = 218`), and `1.4%` (`n = 112`), which together with `SS_between` would produce a pooled total `SE` of `0.6%`.

## Falsification Checks & Alternative Explanations

We tested benign explanations before classifying `chk-1` and `chk-2` as confirmed arithmetic defects, and we explicitly withheld defect classification where a plausible benign explanation existed:

1. **Sample mismatch or missingness between Table 4 and Table 5**: Ruled out. Methods identifies the online cohort as `n = 666`, Table 4 labels the row `666^c` ("Posttest administered online for participation points"), Table 5's caption reads "Mean scores of students who took the pretest and posttest online", and both columns of Table 5 sum identically to `666` (`34+256+218+112+46 = 666`; `47+227+252+106+34 = 666`). Moreover, Table 5's pretest weighted mean (`44.214%`) and posttest pooled SE (`0.710%`) match Table 4 (`44.2%` and `0.7%`).
2. **Rounding and population-vs-sample SD**: Ruled out. Both `chk-1` and `chk-2` were evaluated using conservative `sd_decimals = 0` (`±0.5` SD padding) and 1-decimal mean rounding (`±0.05` per stratum). Replacing `n - 1` with `n` changes Table 5 pretest pooled SD from `38.225%` to `38.198%`, leaving the `6.10x` variance discrepancy intact.
3. **Excluded GRIM edge cases (`TAs/LAs` and `Biology experts`)**: Under exact 24-item integer raw scoring, `TAs/LAs` posttest `86.7%` (`n = 28`, denominator `672`, closest integers `582/672 = 86.607%` and `583/672 = 86.756%`) and `Biology experts` `95.4%` (`n = 25`, denominator `600`, closest integers `572/600 = 95.333%` and `573/600 = 95.500%`) fail strict 24-item GRIM. However, Methods states that `10` of the `25` experts reviewed the 43-question pilot version while `15` took the final 24-question version, introducing mixed item denominators. For `TAs/LAs` (`n = 28`), pre-rounding individual student percentages to integer or 1-decimal percentages before averaging (`2428/28 = 86.714%`) or a single skipped item (`k/23`) can reproduce `86.7%`. Both were therefore excluded as defect findings under our falsification protocol.
4. **NHST and reliability checks**: Exact `t` values for Table 4 pairwise comparisons (e.g., in-class vs. online posttest `70.5 ± 0.6` vs. `57.8 ± 0.7`, `t = 13.77`, `p < 0.001`; TAs/LAs vs. experts `86.7 ± 1.5` vs. `95.4 ± 1.4`, `t = 4.24`, `p < 0.001`) are consistent with the reported one-way ANOVA Tukey post hoc thresholds (`p < 0.05`). Reported `χ²` comparisons (`p > 0.05`) and normalized learning gain `<g>` (`22.9 ± 0.9%`, `50.1 ± 1.0%`, `40.6 ± 4.7%`) are student-level ratios and cannot be inverted solely from cohort mean percentages without individual pre/post score pairs.

## Limitations & Scope of Verdict

This audit is restricted to the published JATS XML (`PMC2995763`) and its embedded summary tables (`Table 1`–`Table 5`). Student-level microdata, raw item-response matrices, the Supplemental Material PDF (`supp_9_4_453__1.pdf` containing the 24 IMCA questions), and item-level `P`/`D` tables underlying `Figure 1` and `Figure 2` were not available in tabular form for re-execution. The confirmed findings establish exact mathematical inconsistencies between Table 4 and Table 5 within the published online cohort (`n = 666`); they do not evaluate the underlying psychometric validity of the 24 IMCA items or attribute cause beyond the observable printed arithmetic.

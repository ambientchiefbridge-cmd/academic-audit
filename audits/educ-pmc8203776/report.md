# Audit Report: First-year students' math anxiety predicts STEM avoidance and underperformance throughout university, independently of math ability

- Work ID: `educ-pmc8203776`
- Track: `education-policy`
- DOI: `10.1038/s41539-021-00095-7`
- PMCID: `PMC8203776`
- Journal: NPJ science of learning (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc8203776` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8203776&retmode=xml` (SHA-256: `9f37888c7a1260edf706f26133338fd64c40db445dcfc98fbd4c4f360c85d96e`)
- Supplementary Information PDF (contextual cross-check): `https://pmc-oa-opendata.s3.amazonaws.com/PMC8203776.1/41539_2021_95_MOESM1_ESM.pdf`
- Public OSF Data Deposit (contextual cross-check): `https://osf.io/bctyg/?view_only=9ce7dd98a8464f1db2af1a40eb0336e7/` (`Data.csv`, `N = 183`)

Daker et al. (2021) conducted a four-year prospective longitudinal study of first-year undergraduates at the University of Western Ontario (`N = 186` recruited in their first semester; `3` excluded for non-first-year status or missing more than one-third of attention checks, yielding an analytic sample of `N = 183`, including `117` female participants, mean age `18.55`, SD `0.41`). First-semester Math Anxiety (sMARS), objective Math Ability (mental arithmetic across four operations), Trait Anxiety (TAI), Verbal Working Memory (automated reading-span), and Gender were linked to four-year university transcripts (`% STEM Courses`, `STEM Grades`, `non-STEM Grades`, and `Semesters Absent`, with `35` students missing at least one semester of transcript data). The manuscript was received `2020-12-03`, accepted `2021-04-24` (`142`-day turnaround), and published `2021-06-14`.

## Audited Claims & Verbatim Quotes

All Gate-A canonical quotes in `proof.json` are anchored verbatim to the JATS XML `pmc_pmc8203776`:

1. **Table 1B Verbal Working Memory row (`xpath: .//table-wrap[@id='Tab1']`)**:
   > "Verbal Working Memory -.004 .021 -.20 .841 -.031 .242 .542 .48 .655 .068"
   Table 1 footnote:
   > "For both models, df = 174. Table 1A adjusted R 2 = .347. Table 1B adjusted R 2 = .554."
2. **Table 1A and 1B primary Math Anxiety estimates (`xpath: .//sec[@id='Sec2']` and `.//table-wrap[@id='Tab1']`)**:
   > "Math Anxiety robustly predicted unique variance in % STEM Courses ( β = -.325, t (174) = -4.20, p = 4E - 5, Cohen’s d = -.637), but Math Ability did not ( β = .129, t (174) = 1.91, p = .058, Cohen’s d = .290)."
   > "we found that Math Anxiety predicted unique variance in STEM Grades ( β = -.225, t (174) = -3.45, p = 7E - 4, Cohen’s d = -.524) and that Math Ability did not ( β = .086, t (174) = 1.53, p = .129, Cohen’s d = .232)."
3. **Secondary Moderation Model (`xpath: .//sec[@id='Sec2']`)**:
   > "but did moderate the relation between Math Anxiety and STEM Grades ( β = -.140, t (173) = -2.90, p = .004, Cohen’s d = -.441)."
4. **Zero-Order Correlations (`xpath: .//sec[@id='Sec2']`)**:
   > "Math Ability and Math Anxiety were negatively correlated [ r (181) = -.346, p = 2E - 6; this and all other statistical tests presented are two-sided]."
   > "we found no significant relationship between the two [ r (181) = .119, p = .107]."
   > "a 13.1% decrease in % STEM Courses [ r (181) = -0.390, p = 5E - 8] and a 3.47 point drop in STEM Grades [ r (181) = -0.324, p = 8E - 6]."
   > "an 8.1% increase in % STEM Courses [ r (181) = 0.241, p = 0.001] and a 3.00 point boost in STEM Grades [ r (181) = 0.280, p = 1E - 4]."
5. **Descriptive Course Totals (`xpath: .//sec[@id='Sec2']` vs `.//sec[@id='Sec9']`)**:
   > "Given that students took an average of 36.13 courses over four years, this corresponds to a reduction of 3.93 STEM courses over four years of university, or about 1 course per year."
   > "Of the total of 6211 courses taken by all students in our sample, 52 of those courses (0.8%) were repeated courses, and a total of 34 out of 183 students (18.6%) repeated a course at least once."

## Deterministic Forensic Verification

Seven deterministic checks were executed against `pmc_pmc8203776` in `proof.json`:

- **`chk_table1b_vwm_nhst` (`nhst`, `MINOR_NHST_DRIFT`)**: In Table 1B (DV: `STEM Grades`, `df = 174`, `N = 183` with `9` parameters), Verbal Working Memory reports `B = .242`, `SE = .542`, `t = .48`, `p = .655`, and `d = .068`. Recomputing the two-sided p-value from `t(174) = 0.48` yields `p = 0.631830`, which differs from the reported `p = .655` by `0.023170` (exceeding the `0.005` three-decimal NHST drift threshold without crossing `alpha = 0.05`).
- **`chk_table1a_math_anxiety_nhst` (`nhst`, `REPRODUCED_CLEAN`)**: For `t(174) = -4.20`, the exact two-sided p-value is `4.255e-5`, matching reported `p = 4E-5` (`abs_p_delta = 2.55e-6`).
- **`chk_table1b_math_anxiety_nhst` (`nhst`, `REPRODUCED_CLEAN`)**: For `t(174) = -3.45`, the exact two-sided p-value is `0.000703`, matching reported `p = 7E-4` (`abs_p_delta = 3.41e-6`).
- **`chk_moderation_nonstem_nhst` (`nhst`, `REPRODUCED_CLEAN`)**: For `t(173) = -2.90`, the exact two-sided p-value is `0.004216`, matching reported `p = .004` (`abs_p_delta = 0.000216`) and `df = 183 - 10 = 173`.
- **`chk_zero_order_corr_ma_stem` (`nhst`, `REPRODUCED_CLEAN`)**: For `r = -0.390` at `df = 181` (`N = 183`), the exact two-sided p-value is `4.83e-8`, rounding to `5E-8`.
- **`chk_corr_matrix_4x4_psd` (`correlation_matrix_forensics`, `REPRODUCED_CLEAN`)**: The 4x4 zero-order correlation matrix across Math Anxiety, Math Ability, `% STEM Courses`, and `STEM Grades` has minimum eigenvalue `0.545813 > 0` and is strictly positive definite.
- **`chk_focal_p_curve` (`evidential_fragility`, `REPRODUCED_CLEAN`)**: Across the four focal significant regression t-tests (`t = -4.20`, `-3.45`, `-3.25`, `-2.90`), median exact `p = 0.001044`, `p_right_skew = 2.93e-5`, `p_left_skew = 0.999989`, and `p_inadequate_33 = 0.997158`.

Two additional contextual observations were documented during full-text and supplement review:
1. **Course-count arithmetic mismatch**: In Results, `183` students averaging `36.13` courses implies `6,611.79` total courses, whereas Methods (`STEM Grades`) reports a total of `6,211` courses (`33.94` per student), a `400.79`-course difference consistent with a single-digit transcription typo (`6211` vs `6612`).
2. **Supplementary Tables S3 and S4 label shift**: In `41539_2021_95_MOESM1_ESM.pdf`, Supplementary Tables 3 and 4 insert `Non-STEM Grades` in row 2 and shift the predictor labels in rows 2–7 down by one row relative to the numeric estimates (`B`, `SE`, `t`, `p`, `d`), as confirmed against Table 1 and direct OLS re-estimation on the OSF `Data.csv`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1B, the Verbal Working Memory row provides all five statistics needed for exact internal algebraic cross-checking (`B = .242`, `SE = .542`, `t = .48`, `p = .655`, `d = .068`, `df = 174`). Computing the Wald ratio directly from the printed coefficient and standard error gives `t = 0.242 / 0.542 = 0.446494` (which rounds to `0.45`, not `0.48`). Under `df = 174`, `t = 0.446494` yields a two-sided p-value of `0.655795` (matching `p = .655` within rounding of `B` and `SE`) and Cohen's `d = 2 * 0.446494 / sqrt(174) = 0.067698` (matching `d = .068`). Independent OLS estimation on the authors' deposited OSF `Data.csv` (`N = 183`) produces `B = 0.24242`, `SE = 0.54203`, `t = 0.44724`, `p = 0.65523`, and `d = 0.06781`. By contrast, had the true t-statistic been `0.48`, the corresponding two-sided p-value would be `0.631830` and Cohen's `d` would be `0.07278` (`.073`). Therefore, `t = .48` in Table 1B is explained as a single-cell typographical error for `.45`.

## Falsification Checks & Alternative Explanations

Before classifying `chk_table1b_vwm_nhst` as `MINOR_NHST_DRIFT`, all benign statistical explanations were tested and ruled out:
1. **Rounding bounds**: Allowing `B` in `[0.2415, 0.2425)` and `SE` in `[0.5415, 0.5425)` constrains `B / SE` to `[0.44516, 0.44783]`, which cannot round to `0.48`. Allowing `p` in `[0.6545, 0.6555)` requires `|t|` in `[0.4469, 0.4483]` at `df = 174`.
2. **One-sided vs. two-sided testing**: The authors explicitly state in Results that "this and all other statistical tests presented are two-sided", and one-tailed `t(174) = 0.48` gives `p = 0.3159`, which is further from `.655`.
3. **Alternative covariates, robust SEs, or missingness**: Every other coefficient, SE, `t`, `p`, and `d` in Table 1A and Table 1B reproduces to three decimals from standard unadjusted OLS on `Data.csv` (`N = 183`, `df = 174`), ruling out robust/clustered standard errors or hidden exclusions.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text (`pmc_pmc8203776`), all `27` in-text and Table 1 test statistics, the 4x4 main-text correlation matrix, and the focal regression p-curve, with contextual cross-checks against the open-access supplement PDF and OSF `Data.csv`. Bootstrap mediation models in Figure 2 (`10,000` iterations) and raw per-course transcript records (not included in `Data.csv`) were not re-executed. Because the confirmed discrepancy is confined to a single non-significant covariate t-statistic (`t = .48` vs `0.447`, `p = .6318` vs `.655`) without changing any hypothesis test decision, the paper's substantive findings regarding first-semester math anxiety and four-year STEM participation and grades remain intact.

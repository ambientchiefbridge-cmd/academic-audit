# Audit Report: Healthy lifestyle behaviours are positively and independently associated with academic achievement: An analysis of self-reported data from a nationally representative sample of Canadian early adolescents

- Work ID: `educ-pmc5533436`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0181938`
- PMCID: `PMC5533436`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5533436` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5533436&retmode=xml` (SHA-256: `e0efb98ec562e2aa6d386a7cc2bf33781c769ebfccc16a73c28c2215f5b0dcf0`)

This study by Faught et al. (2017) is a secondary cross-sectional analysis of Cycle 7 (2014) of the Canadian Health Behaviour in School-aged Children (HBSC) survey across 13 provinces and territories, focusing on students in Grades 6 through 10 (ages 11 to 15). Out of 29,837 survey participants (77% student response rate), 28,608 students (96%) with complete academic achievement data were retained for analysis using sampling weights and mixed-effects logistic regression clustered by school and province. The manuscript was received on 2017-03-16, accepted on 2017-07-10, and published on 2017-07-28 (116-day turnaround) under handling editor David Meyre.

## Audited Claims & Verbatim Quotes

- **Methods sample retention (`.//sec[@id='sec006']`)**:
  > "There was a 77% student response rate for the HBSC survey, resulting in 29,837 student participants [ 24 ]. After excluding students without complete information for academic achievement, 28,608 (96%) students were considered"
- **Methods statistical model (`.//sec[@id='sec006']`)**:
  > "Mixed-effects logistic regression was employed given that the proportional odds assumption required for ordinal logistic regression was violated. Bootstrapping techniques were employed to address the complex sampling design of the survey."
- **Table 3 Physical Activity, Multivariable (`.//table-wrap[@id='pone.0181938.t003']`)**:
  > "3-5 days 0.77 (0.72, 0.84) 0.89 (0.80, 0.99) 0-2 days 0.49 (0.45, 0.54) 0.65 (0.54, 0.77)"
- **Table 3 Diet Factors, Multivariable (`.//table-wrap[@id='pone.0181938.t003']`)**:
  > "Junk Foods and Drinks 0.72 (0.70, 0.74) 0.74 (0.70, 0.77) Vegetables, Pulses, and Fruit 1.37 (1.33, 1.42) 1.22 (1.17, 1.28) Healthy Eating Habits 1.71 (1.66, 1.77) 1.55 (1.48, 1.63)"
- **Table 3 Screen Time, Multivariable (`.//table-wrap[@id='pone.0181938.t003']`)**:
  > "2-4 hours 1.23 (1.08, 1.41) 1.24 (1.00, 1.53) 4-7 hours 1.02 (0.88, 1.19) 1.25 (1.00, 1.50) >7 hours 0.60, 0.54, 0.67) 0.89 (0.73, 1.09)"
- **Table 3 BMI Group, Multivariable (`.//table-wrap[@id='pone.0181938.t003']`)**:
  > "Overweight 0.74 (0.66, 0.83) 0.86 (0.77, 0.95) Obese 0.56 (0.51, 0.62) 0.68 (0.59, 0.79)"

## Deterministic Forensic Verification

Six independent deterministic checks executed against the canonical JATS XML all returned `REPRODUCED_CLEAN`:

1. **`chk_sample_retention` (`contingency`)**: Verified `28,608 / 29,837 = 0.958810` (`95.88%`), which rounds to the reported `96%` retention rate with `1,229` excluded records (`28,608 + 1,229 = 29,837`).
2. **`chk_multivar_pa_0_2d` (`regression_consistency`)**: Converted multivariable Physical Activity 0-2 days `OR = 0.65 (0.54, 0.77)` to log-odds `beta = -0.430783`, `CI = [-0.616186, -0.261365]`, implied `SE = 0.090516`. Reconstructed CI `[-0.6082, -0.2534]` matches within `0.0080` log units (`ci_tol = 0.03`).
3. **`chk_multivar_junk_food` (`regression_consistency`)**: Converted multivariable Junk Foods and Drinks `OR = 0.74 (0.70, 0.77)` to `beta = -0.301105`, `CI = [-0.356675, -0.261365]`, implied `SE = 0.024314`. Reconstructed CI `[-0.3488, -0.2534]` matches within `0.0080` log units.
4. **`chk_multivar_healthy_eating` (`regression_consistency`)**: Converted multivariable Healthy Eating Habits `OR = 1.55 (1.48, 1.63)` to `beta = 0.438255`, `CI = [0.392042, 0.488580]`, implied `SE = 0.024627`. Reconstructed CI `[0.3900, 0.4865]` matches within `0.0021` log units.
5. **`chk_multivar_screen_4_7h` (`regression_consistency`)**: Tested the largest log-scale asymmetry in Table 3, multivariable Screen Time 4-7 hours `OR = 1.25 (1.00, 1.50)`, giving `beta = 0.223144`, `CI = [0.000000, 0.405465]`, implied `SE = 0.103435`. Reconstructed CI `[0.0204, 0.4259]` differs from reported log-bounds by `0.0204`, within the kernel tolerance `ci_tol = 0.03`.
6. **`chk_multivar_bmi_obese` (`regression_consistency`)**: Converted multivariable BMI Obese `OR = 0.68 (0.59, 0.79)` to `beta = -0.385662`, `CI = [-0.527633, -0.235722]`, implied `SE = 0.074467`. Reconstructed CI `[-0.5316, -0.2397]` matches within `0.0040` log units.

Additionally, across all 24 univariable and multivariable OR/CI pairs in Table 3, every point estimate lies inside its reported 95% confidence interval, and all eight categorical distributions in Table 2 sum to `100.0%` (with Screen Time summing to `100.1%` under 1-decimal rounding across four categories).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under a standard Wald logistic regression interval, $\text{OR} = \sqrt{\text{CI}_{\text{low}} \cdot \text{CI}_{\text{high}}}$ up to two-decimal rounding ($\pm 0.005$ on each displayed value). For 23 of the 24 OR/CI rows in Table 3, the reported OR matches the geometric midpoint $\sqrt{\text{CI}_{\text{low}} \cdot \text{CI}_{\text{high}}}$ within $\pm 0.008$. For multivariable Screen Time 4-7 hours (`OR = 1.25`, `95% CI [1.00, 1.50]`), the geometric midpoint is $\sqrt{1.00 \times 1.50} = 1.2247$ ($\Delta = +0.0253$ on the OR scale, or $0.0204$ on the $\ln(\text{OR})$ scale). If a symmetric Wald interval had been produced around an unrounded $\text{OR} \approx 1.249$, a symmetric rounded CI would be `(1.04, 1.50)` or `(1.00, 1.56)`. However, the $0.0204$ log-scale shift remains within the kernel's `0.03` tolerance and is consistent with bootstrap confidence intervals or boundary rounding at `1.00`.

## Falsification Checks & Alternative Explanations

We checked all candidate anomalies across the manuscript to rule out false positives before finalizing `REPRODUCED_CLEAN`:
- **Bootstrap variance estimation**: Methods explicitly state that bootstrapping was used to address complex survey clustering, which can produce minor log-scale asymmetry in confidence limits such as Screen Time 4-7 hours (`1.25 [1.00, 1.50]`).
- **Minor narrative cross-reference and formatting slips**: Several prose passages in Results and Discussion diverge slightly from Table 3 without affecting the underlying regression table: Results paragraph 2 attributes the univariable `OR = 1.37` (Table 3 Vegetables, Pulses, and Fruit) to Healthy Eating Habits (`1.71` in Table 3) and labels `OR = 1.23 [95% CI: 1.08, 1.41]` as Multivariable when Table 3 lists `1.23 (1.08, 1.41)` under Univariable (`1.24 [1.00, 1.53]` Multivariable); Results paragraph 3 writes `[95% CI 0.56, 0.77]` for multivariable physical activity 0-2 days where Table 3 prints `(0.54, 0.77)`; Discussion rounds multivariable ORs `0.65` and `1.55` informally to `"33% reduced odds"` and `"50% increased odds"`; Table 3 omits the opening parenthesis in `0.60, 0.54, 0.67)`; and Table 3's title mentions ordinal logistic regression despite Methods stating that mixed-effects binary logistic regression was used after proportional-odds violation. None of these represent mathematical impossibilities or decision-flipping errors.
- **Weighted percentages in Table 2**: Because Table 2 reports survey-weighted percentages without unweighted subgroup integer counts, GRIM and integer-denominator checks do not apply to Table 2 cells.

## Limitations & Scope of Verdict

This audit verified the published JATS XML (`PMC5533436`) for sample-retention arithmetic, Table 2 marginal percentage sums, and Table 3 odds-ratio and 95% confidence-interval consistency. No raw HBSC Cycle 7 microdata, analysis scripts, or regression standard errors were deposited in public repositories (data are third-party controlled-access upon application to the Canadian HBSC team), and the sole reported p-value (`p < 0.001` for the clustering likelihood ratio test) omits the underlying test statistic. Accordingly, this `REPRODUCED_CLEAN` verdict confirms internal arithmetic and interval consistency within the published manuscript and does not independently re-estimate models from raw survey microdata.

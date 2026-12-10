# Audit Report: A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers

- Work ID: `educ-pmc6007776`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-04-0066`
- PMCID: `PMC6007776`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc6007776` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6007776&retmode=xml` (SHA-256: `ffd1e6e2020f982974ef1a6a2f2ffcb0c63c15d1438cf192703934355d8726ab`)

Estrada, Hernandez, and Schultz (2018) report a 6-year prospective longitudinal panel study drawn from 1,420 minority science students recruited across 50 U.S. universities starting in Fall 2005 (received April 17, 2017; accepted October 19, 2017; published 2018; handling editor Jose Herrera; funded by NIGMS NIH HHS). After excluding 184 graduate students and 221 participants without usable junior- or senior-year survey data, the analytic sample comprises N = 1,015 undergraduates (mean baseline age 21.49 years, SD = 3.58; 72% female; 47.0% African American, 40.3% Hispanic/Latino/Latina, 12.7% other backgrounds). Using weighted least-squares structural equation modeling (WLSMV in Mplus 7.11) with 14 auxiliary missing-data variables, the authors test whether mentorship quality and semesters of research experience predict tripartite integration model of social influence (TIMSI) constructs and 4-year post-graduation career choices (N = 694 coded outcomes).

## Audited Claims & Verbatim Quotes

Eight quantitative claims and tables were extracted from the canonical JATS XML (`pmc_pmc6007776`):

1. **Table 1 control covariate significance (`Ethnic = Asian` -> `Science efficacy (intercept)`)**:
   > `-0.02 (0.05) -0.01 (0.03) -0.18 (0.08)* 0.17 (0.12) 0.02 (0.14) -0.01 (0.18) -0.01 (0.17) Ethnic = Asian -0.12 (0.05) 0.02 (0.04) -0.04 (0.09) -0.04 (0.23) 0.08 (0.14) 0.08 (0.17) -0.19 (0.19) Ethnic` (`.//table-wrap[@id='T1']`, footnote `*p <= 0.05; **p <= 0.01; ***p <= 0.001`)

2. **Methods panel exclusion percentage (`78%` vs `1,420 - 184`)**:
   > `A longitudinal panel of 1420 minority science students (undergraduate and graduate) was recruited from 50 universities across the United States.` ... `this paper consists of students who completed the surveys in their junior and senior years (78% of the full panel, i.e., removed graduate students, n = 184). Of this subsample, the small number of participants who did not provide any usable data in their junior or senior years (n = 221) were not included in the analysis. The final analytic sample (N = 1015)` (`.//body`)

3. **Model fit and focal SEM parameters (`pmc_pmc6007776`)**:
   > `Model fit was acceptable (χ 2 [ df = 123] = 188.80, p < 0.001; RMSEA = 0.02, 90% CI [0.01, 0.03]; CFI = 0.94), and the model constraint on science identity growth slope variance did not worsen model fit (Δχ 2 [ df = 3] = 3.30, p = 0.35).` (`.//body`)
   > `Research experience (0 vs. 2 semesters) 0.13 (0.04)** 0.01 (0.02) 0.24 (0.05)*** 0.34 (0.10)*** 0.27 (0.10)** -0.23 (0.11)* -0.13 (0.12)` (`.//table-wrap[@id='T1']`)
   > `Science identity (intercept) 0.50 (0.21)* -0.04 (0.21) -0.53 (0.23)*` (`.//table-wrap[@id='T1']`)
   > `indirect effect Mentor quality→Science identity (Intercept)→STEM career = 0.14, 95% CI [0.01, 0.35]` (`.//body`)
   > `STEM-related careers ... n = 302; medical/clinical career ... n = 197; other profession ... n = 195). Two graduate student raters (kappa = 0.99) coded participant responses ( N = 694)` (`.//body`)

## Deterministic Forensic Verification

Running the eight checks in `proof.json` against `pmc_pmc6007776` confirms two discrepancies alongside six exact clean reproductions:

- **`chk-1` (`nhst`, `DECISION_P_MISMATCH`)**: In Table 1, `Ethnic = Asian` predicting `Science efficacy (intercept)` reports `b = -0.12 (SE = 0.05)` with no significance asterisk, indicating `p > 0.05` under the table footnote (`*p <= 0.05`). The Wald statistic `z = -0.12 / 0.05 = -2.400` yields an exact two-tailed `p = 0.01640`, crossing the `alpha = 0.05` threshold (`abs_p_delta = 0.0336` relative to `0.05`).
- **`chk-2` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Subtracting `n = 184` excluded graduate students from the 1,420-student full panel leaves 1,236 undergraduates (`1236 / 1420 = 87.04%`), which contradicts the reported `78%` by 9.04 percentage points. The final analytic sample (`1236 - 221 = 1015`) equals `71.48%` of 1,420 (`82.12%` of 1,236), so `78%` does not match any step in the reported flow.
- **`chk-3` to `chk-8` (`REPRODUCED_CLEAN`)**: All five reported chi-square tests (`Little's MCAR chi2(1009) = 1180.42`, `p = 0.00014`; `Model 1 chi2(123) = 188.80`, `p = 0.00013`; `delta-chi2(3) = 3.30`, `p = 0.3476`; `Model 2 chi2(123) = 190.39`, `p = 0.00009`; `Model 3 chi2(123) = 186.81`, `p = 0.00018`), all 21 focal Table 1 path cells (including `0.50 (0.21)*` at `z = 2.381, p = 0.0173` and `0.24 (0.05)***` at `z = 4.800, p = 1.59e-6`), the bootstrap indirect effect (`0.14` inside `95% CI [0.01, 0.35]`), and the career coding partition (`302 + 197 + 195 = 694`) reproduce exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, two-decimal rounding of `b` in `[-0.125, -0.115)` and `SE` in `[0.045, 0.055)` produces a minimum possible `|z| = 0.115 / 0.055 = 2.0909`, corresponding to a maximum possible two-tailed `p = 0.03654` (`p = 0.0368` under `t` with `df = 980`, or `p = 0.0416` even at `df = 50`). Thus no valid rounding of `-0.12 (0.05)` yields `p > 0.05`. Reproducing a non-significant `p > 0.05` result would require an unrounded `|b| <= 0.098` at `SE = 0.05`, or `SE >= 0.0613` at `b = -0.12`. By contrast, two other Table 1 control cells (`Carnegie = Master's (medium programs)` on `Science identity` at `-0.16 (0.08)`, unstarred, `p = 0.0455`, rounding range `[0.0278, 0.0682]`; and `Ethnic = Hispanic/Latino/Latina` on `Science identity` at `0.07 (0.04)*`, `p = 0.0801`, rounding range `[0.0321, 0.1486]`) fall within 2-decimal rounding bounds and are not flagged.

For `chk-2`, achieving `78%` of the 1,420-student baseline panel requires retaining `0.78 * 1420 = 1108` participants (312 excluded rather than 184). The reported `78%` figure is consistent with a two-digit transposition of `87%` (`1236 / 1420 = 87.04%`).

## Falsification Checks & Alternative Explanations

For `chk-1`, three alternative explanations were evaluated and ruled out against the paper's Methods and Table 1:

1. **Multiple-testing adjustment**: The Model Fit section states explicitly that parameter estimates were evaluated at an unadjusted `0.05` alpha level because the authors tested a small pre-specified model. In the same Table 1, `Baseline GPA` predicting `Other career` (`-0.36 (0.15)*`) has the identical ratio `|z| = 2.400` and carries `*`, while six other estimates with smaller `|z|` (`1.75` to `2.38`) also carry `*`.
2. **One-tailed vs. two-tailed testing or sign convention**: Negative control coefficients in Table 1 routinely carry `*` (`-0.25 (0.12)*`, `-0.18 (0.08)*`, `-0.23 (0.11)*`, `-0.36 (0.15)*`, `-0.53 (0.23)*`). A one-tailed test would yield `p = 0.0082`, reinforcing significance.
3. **Standardized vs. unstandardized parameter testing**: Table 1 reports unstandardized WLSMV estimates, where Mplus evaluates `Est./S.E.` against a standard normal distribution; delta-method `STDYX` scaling would shift `|z|` by only a few percent (`~2.35`), leaving `p` near `0.02`.

For `chk-2`, the adjacent text explicitly supplies all three subtraction terms (`1420 - 184 - 221 = 1015`), ruling out an unstated intermediate exclusion.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML (`pmc_pmc6007776`) and cross-checked the publisher figure (`cbe-17-ar9-g002.jpg`) and supplemental PDF (`cbe-17-ar9-s001.pdf`); raw participant microdata and Mplus input/output logs were not publicly archived. Neither confirmed finding invalidates the paper's substantive focal conclusions: `chk-1` affects a demographic control covariate (`Ethnic = Asian`) rather than mentorship, research experience, or TIMSI career pathways, and `chk-2` reflects an intermediate percentage discrepancy while the final analytic sample (`N = 1,015`) reconciles arithmetically (`1420 - 184 - 221 = 1015`). Separately, one summary sentence in Results states that `"only quality mentorship positively predicted linear growth in science efficacy"`, which conflicts with Table 1 (`-0.04 (0.03)`), Figure 2, Table 2, Results text, and the Discussion, where mentorship did not significantly predict efficacy growth.

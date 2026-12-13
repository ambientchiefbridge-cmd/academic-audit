# Audit Report: Red Light, Purple Light! Results of an Intervention to Promote School Readiness for Children From Low-Income Backgrounds

- Work ID: `educ-pmc6817624`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.02365`
- PMCID: `PMC6817624`
- Journal: Frontiers in psychology (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6817624` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6817624&retmode=xml` (SHA-256: `c6945a108704680112a98801cae14f13ea99fa325dea83c546a58e60bd6814fe`)

McClelland et al. (2019) report a cluster-randomized controlled trial of the Red Light, Purple Light (RLPL) circle-time self-regulation intervention across 13 Head Start classrooms led by 8 teachers in the Pacific Northwest of the United States. Five full-day teachers (each leading two half-day sessions) and three half-day teachers were block-randomized at the teacher level into three conditions: Business-As-Usual control (BAU, 3 classrooms), Self-Regulation only (SR, 5 classrooms), and Self-Regulation plus embedded math and literacy content (SR+, 5 classrooms). At fall pre-test (Time 1), 188 children were eligible; 157 children contributed at least partial data at spring post-test (Time 2, 17% attrition: BAU N = 37, SR N = 59, SR+ N = 61, Any Treatment N = 120). Editorial metadata in the JATS XML records receipt on 2019-05-03, acceptance on 2019-10-04, and publication on 2019-10-22 (154-day turnaround). The Data Availability Statement notes that individual-level datasets are restricted by the Oregon State University IRB and are not publicly deposited.

## Audited Claims & Verbatim Quotes

All quotes below were extracted verbatim from `pmc_pmc6817624` via `tools/desk.py quote`:

1. **Table 2 baseline Fall PENS (Preschool Early Numeracy Skills Screener)**:
   > `(22.86) t (142) = 0.65 0.13 Fall PENS 6.71 (5.26) 4.59 (4.32) 4.69 (4.31) 4.64 (4.29) t (151) = 2.35 ∗∗ 0.46 Spring PENS 8.94 (5.69) 8.75 (5.87) 8.69 (5.20) 8.72 (5.51) t (139) = 0.20 0.04 b`
   Footnote b:
   > `the BAU group and both treatment groups combined (Any Treatment). † p < 0.10, ∗ p < 0.05, ∗∗ p < 0.01, ∗∗∗ p < 0.001.`
2. **Table 2 baseline Fall Day-Night Stroop**:
   > `= 0.67 0.13 Fall Day-Night 15.63 (11.44) 18.72 (9.31) 18.73 (9.68) 18.73 (9.46) t (151) = 1.62 † 0.31 Spring Day-Night 21.6 (10.34) 22.09 (9.45) 23.38 (8.85) 22.75 (9.13) t (146) = 0.63`
3. **Table 2 Gender and Fall ELL-Status**:
   > `0.03 Gender 0.59 0.51 0.43 0.47 χ 2 (1) = 2.66 Fall ELL-Status 0.05 0.36 0.30 0.33 χ 2 (1) = 10.76 ∗∗∗ Parent Education 12.26 (1.43) 10.13 (3.23) 11.62 (1.31) 10.83 (2.61) t (68) = 2.26 ∗ 0.60`
4. **Participants attrition test**:
   > `in the post-test session were more likely to be younger than children who did participate, t (184) = 3.10, p = 0.002. All of the analyses described below were conducted using the data from the 157 children who`
5. **Results prose vs Table 3 (Literacy Any Treatment)**:
   Results text:
   > `difference in their early literacy skills compared to the BAU group at post-test (β = 0.01, p = 0.924). As shown in Figure 1C , when examining the intervention groups individually, neither the`
   Table 3 (`BAU versus Any Treatment`, Literacy column):
   > `Parent Education 0.22 0.06 < 0.001 -0.05 0.05 0.374 0.01 0.13 0.924 Intervention a 0.09 0.07 0.082 0.31 0.14 0.05 0.003 0.38 0.01 0.05 0.401 0.03 BAU versus SR`
   Table 3 footnote a:
   > `data structure (robust clustered standard errors). a P -values for Intervention effects are one-tailed tests.`
6. **Results prose Self-Regulation 95% confidence intervals (SR+ vs SR)**:
   > `Table 3 , gains in self-regulation for the SR+ group over the BAU group were larger ( M = 6.93 points, Cohen’s d = 0.32, 95% CI: -0.26 - 0.76) with a trend for a significant difference over and`
   > `0.11, p = 0.066), whereas estimated gains on the HTKS-R in the SR group were smaller ( M = 5.41 points, Cohen’s d = 0.25, 95% CI: -0.11 - 0.75), and were not significantly different from the BAU`

## Deterministic Forensic Verification

Ten deterministic kernel checks in `proof.json` were executed against `pmc_pmc6817624` via `tools/verify_audit.py`:

- **Confirmed NHST threshold flip (`chk_nhst_fall_pens`)**: Table 2 reports `t(151) = 2.35**` for baseline Fall PENS, where footnote b defines `**` as `p < 0.01`. Exact analytical evaluation of the Student t-distribution (`df = 151`, two-tailed) yields `p = 0.02006726`, which exceeds `0.01` (`abs_p_delta = 0.01006726`). At the published `alpha = 0.01` star threshold, `nhst` returns a threshold flip. At the conventional `alpha = 0.05` level, the baseline difference remains statistically significant (`p = 0.0201 < 0.05`), so covariate adjustment for Fall PENS in Table 3 remains warranted.
- **Verified within-guard NHST check (`chk_nhst_fall_daynight`)**: Table 2 reports `t(151) = 1.62†` for baseline Fall Day-Night (`†p < 0.10`). Exact two-tailed evaluation yields `p = 0.10731884` (`abs_p_delta = 0.00731884`), which falls inside the kernel's `2 * half_ulp = 0.01` guard at `p_decimals = 2` and `alpha = 0.05` (no significance flip at `0.05`, and an undisclosed one-tailed test gives `p = 0.053659 < 0.10`).
- **Verified clean NHST checks (`chk_nhst_attrition_age`, `chk_nhst_parent_edu`, `chk_nhst_fall_htks`)**: Attrition age `t(184) = 3.10` gives exact two-tailed `p = 0.00223944` (matching reported `p = 0.002` within 3-decimal rounding). Table 2 `Parent Education` `t(68) = 2.26*` (`p = 0.02702819 < 0.05`) and `Fall HTKS` `t(142) = 2.10*` (`p = 0.03749704 < 0.05`) match their `*` (`p < 0.05`) thresholds.
- **Verified clean 2x2 contingency table (`chk_contingency_fall_ell`)**: Reconstructing the Fall ELL-Status counts from Table 2 proportions (`BAU`: `2/37 = 0.0541 -> 0.05`; `SR`: `21/59 = 0.3559 -> 0.36`; `SR+`: `18/61 = 0.2951 -> 0.30`; `Any Treatment`: `39/120 = 0.3250 -> 0.33`) yields `[[2, 35], [39, 81]]`, giving uncorrected `chi2(1) = 10.7598` (`p = 0.001037`), matching reported `chi2(1) = 10.76***`.
- **Verified clean subgroup conservation (`chk_subgroup_age`)**: On Age (`df = 155`, `N = 157` complete observations), pooling `SR` (`N = 59`, `M = 52.84`, `SD = 5.49`) and `SR+` (`N = 61`, `M = 51.04`, `SD = 6.45`) produces a weighted mean of `51.925` and an exact ANOVA within-plus-between pooled SD range of `[6.0344, 6.0458]`, matching `Any Treatment` (`N = 120`, `M = 51.92`, `SD = 6.04`).
- **Verified clean correlation matrix, Carlisle test, and text integrity (`chk_corr_psd`, `chk_baseline_carlisle`, `chk_llm_residue`)**: The Table 1 `14 x 14` pairwise correlation matrix is strictly positive definite (`lambda_min = 0.1493`). The correlation-adjusted Carlisle-Stouffer test across six baseline continuous covariates gives `Z = 1.3186` (`p = 0.1873`). Full-text screening for unquoted LLM boilerplate returned zero hits.

In addition, cross-table and prose arithmetic checks outside those scalar kernels identified three reporting discrepancies:
1. **Literacy prose vs Table 3 p-value (`p = 0.924` vs `0.401`)**: For `BAU versus Any Treatment` on Literacy, the Results prose states `(beta = 0.01, p = 0.924)`, whereas Table 3 reports `beta = 0.01, SE = 0.05, P-value = 0.401` (one-tailed; two-tailed `z = 0.20` implies `p = 0.8415`). The value `0.924` matches the `Parent Education` row directly above `Intervention` in the same Literacy column (`beta = 0.01, SE = 0.13, P-value = 0.924`).
2. **Self-Regulation 95% CI swap (`SR+` vs `SR`)**: Results prose pairs `SR+` (`d = 0.32`, Table 3 `SE = 0.07`) with `95% CI: -0.26 - 0.76` (midpoint `0.25`, width `1.02`) and `SR` (`d = 0.25`, Table 3 `SE = 0.09`) with `95% CI: -0.11 - 0.75` (midpoint `0.32`, width `0.86`). Pre-test pooled HTKS-R SD (`~21.74`) confirms `d = 6.93 / 21.74 = 0.32` for `SR+` and `d = 5.41 / 21.74 = 0.25` for `SR`, and Table 3 confirms `SR` has the larger SE (`0.09` vs `0.07`), indicating that the two 95% CI intervals were transposed between `SR+` and `SR` in the prose.
3. **Table 2 Gender `chi2(1) = 2.66`**: Table 2 footnote b defines difference tests as `BAU` vs `Any Treatment`, yet the 2x2 table (`BAU` `22/37 = 0.59` vs `Any Treatment` `56/120 = 0.47`) gives `chi2(1) = 1.8514` (`p = 0.1736`), whereas the 3-group omnibus table (`BAU` `22/37`, `SR` `30/59`, `SR+` `26/61`) gives `chi2(2) = 2.6629` (`p = 0.2641`), matching `2.66` with `df = 2` rather than `df = 1`.
4. **Minor precision notes**: `SR+` Math reports `p = 0.003` in prose vs `0.004` in Table 3, and `Missing Data` reports `10%` post-test missingness for HTKS-R (`N = 157`) while Table 2 `Spring HTKS` reports `df = 145` (`N_obs = 147`, `10` missing children = `6.37%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a two-tailed Student t-test with `df = 151` (`Fall PENS`, `N_obs = 153`), the critical threshold for `p < 0.01` is `|t| >= 2.6088`. The reported `t = 2.35` lies `0.2588` below this threshold, yielding `p = 0.020067` (nearly twice `0.01`). Even under an undisclosed one-tailed test, `t(151) = 2.35` gives `p = 0.010034`, still above `0.01` (`|t| >= 2.3514` is required for one-tailed `p < 0.01`). Similarly, for `Fall Day-Night` (`df = 151`), two-tailed `p < 0.10` requires `|t| >= 1.6550`, `0.0350` above the reported `1.62`. On `Gender`, no 2x2 table with `N_BAU <= 37` and `N_Trt <= 120` matching the reported proportions `0.59` and `0.47` yields `chi2 = 2.66`; only the 3-group `BAU / SR / SR+` comparison (`df = 2`) produces `2.6629`.

## Falsification Checks & Alternative Explanations

We tested benign statistical explanations before classifying any discrepancy:

1. **Tailedness and rounding**: Unlike Table 3, Table 2 does not disclose one-tailed testing, and baseline differences occur in both directions (`BAU > Treatment` on Fall PENS and HTKS; `BAU < Treatment` on Fall Day-Night). Even if a one-tailed p-value from unrounded `t = 2.354` (`p = 0.00994`) had been read for `Fall PENS` and `t = 1.62` (`p = 0.0537`) for `Fall Day-Night`, standard two-tailed reporting requires `*` (`p < 0.05`) for `Fall PENS` and no marginal flag (`p = 0.1073`) for `Fall Day-Night`.
2. **Clustered standard errors or Welch correction**: Table 2 explicitly prints `df = 151 = 153 - 2`, matching unadjusted equal-variance Student t-tests rather than classroom-clustered models (`df <= 12`) or Welch-Satterthwaite fractional `df`. Recomputing Student `t` from Table 2 means and SDs (`6.71 (5.26)` vs `4.64 (4.29)`) across `n1 = 33..37` yields `t = 2.33–2.41` (`p = 0.0169–0.0209`), confirming `p > 0.01`.
3. **GRIM/GRIMMER on integer scales**: Evaluating `BAU Fall Day-Night` (`M = 15.63, SD = 11.44`) and `BAU Fall PENS` (`M = 6.71, SD = 5.26`) at nominal `N = 37` fails GRIM, but `df = 151` proves 4 observations are missing across the two arms, and `N = 35` and `N = 34` are both GRIM- and GRIMMER-feasible. Those integer checks were therefore cleared under disclosed missingness.
4. **OLS vs FIML differences**: Solving OLS directly from Table 1 pairwise correlations reproduces Table 3 standardized betas within `0.002–0.084`, consistent with Table 3 using FIML under heavy `Parent Education` missingness (`df = 68`, `N_obs = 70`).

## Limitations & Scope of Verdict

This audit relies solely on the canonical JATS XML (`pmc_pmc6817624`); raw child-level data, Stata `.do` scripts, and model log files are not publicly available under the study's IRB restriction. Consequently, FIML path-model estimates and clustered standard errors in Table 3 could not be re-executed from microdata. The confirmed NHST threshold error (`Fall PENS t(151) = 2.35**`), together with the borderline `Fall Day-Night t(151) = 1.62†` (`p = 0.1073`), Gender `df` mismatch, Literacy `p = 0.924` transcription error, and transposed HTKS-R confidence intervals, reflect localized table-marking and reporting inconsistencies rather than reversals of the study's primary intervention conclusions (where Math gains on PENS remain `p <= 0.016` and Literacy remains null).

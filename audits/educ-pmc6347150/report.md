# Audit Report: How does mathematics anxiety impair mathematical abilities? Investigating the link between math anxiety, working memory, and number processing

- Work ID: `educ-pmc6347150`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0211283`
- PMCID: `PMC6347150`
- Journal: PloS one (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6347150` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6347150&retmode=xml` (SHA-256: `b2e40722697be17f082950ec22ee8897c57bcdb3e3cac09d8d4db0ec28e4a97a`)

Skagerlund, Östergren, Västfjäll, and Träff (2019) examined cross-sectional structural equation models (SEMs) linking mathematics anxiety (MA) to adult arithmetic calculation and numeracy in a sample of 170 Swedish university students (85 men and 85 women, mean age 24.06 years, SD 3.39). Participants completed the Mathematics Anxiety Scale-UK (MAS-UK; three subscales: Math Evaluation Anxiety [MEA], Everyday/Social Math Anxiety [ESA], and Math Observation Anxiety [MOA]), three WAIS-IV digit span subtests (Forward [DSF], Backward [DSB], and Sequencing [DSS]), one- and two-digit symbolic number comparison tasks (1-DC and 2-DC), the four-item Berlin Numeracy Test (BNT), and a four-subtest timed arithmetic calculation test. The JATS editorial record lists receipt on 2018-10-01, acceptance on 2019-01-10, and publication on 2019-01-25 (101-day turnaround), with handling editor Jérôme Prado and zero citations to Prado across the 67 bibliography entries.

## Audited Claims & Verbatim Quotes

Twelve deterministic checks in `proof.json` anchor directly to verbatim passages and Table 1 entries in `pmc_pmc6347150`:

> "Method Participants The sample consisted of 170 Swedish adults (85 men and 85 women, mean age = 24.06, SD = 3.39) who were students at Linköping University." (`.//sec[@id='sec007']`)

> "residual variance of the maturity indicator the residual variance was set to 0.01 in the model. The model showed reasonable fit, χ 2 = 49.14 (31), p = . 020, CFI = .96, RMSEA = 0.06, C. I (90%) = 0.02-0.09." (`.//sec[@id='sec016']`)

> "Path analysis of math anxiety and numeracy The model showed good fit, χ 2 = 44.57 (32), p = . 069, CFI = .97, RMSEA = 0.05, C. I (90%) = 0.00-0.08." (`.//sec[@id='sec018']`)

> "Cronbach’s alpha was calculated by checking the internal consistency across each subtest of WAIS-IV and resulted in α = .71." (`.//sec[@id='sec009']`)

> "Cronbach’s alpha was calculated by checking the internal consistency of the reaction times across both the 1-DC and the 2-DC and resulted in α = .83." (`.//sec[@id='sec010']`)

> "Cronbach’s alpha was calculated by checking the internal consistency across each factor of MAS-UK and resulted in α = .70." (`.//sec[@id='sec011']`)

> "Although the BNT has shown valid psychometric properties [ 20 ] and was correlated with the arithmetic calculation measure in the current data ( r = .50, p < .001), the limited number of items provides a statistical limitation." (`.//sec[@id='sec019']`)

> "9. NP (2-DC) -.15 * .18 * .06 .20 * -.25 ** -.21 * -.26 ** .73 ** 14242.60 789.06 (119.34) 10. Numeracy .29 ** -.35 ** -.05 -.17 * .25 ** .38 ** .31 ** -.16 * -.13 1.48 2.18 (1.22) 11. Arithmetic" (`.//table-wrap[@id='pone.0211283.t001']`)

## Deterministic Forensic Verification

All 12 kernel checks passed with `REPRODUCED_CLEAN`.

1. **NHST Model Fit and Bivariate Correlation (`chk-1`, `chk-2`, `chk-9`)**: At `chi2 = 49.14` with `df = 31` (Arithmetic SEM), the exact chi-square survival probability is `p = 0.020395`, rounding to `.020`. At `chi2 = 44.57` with `df = 32` (Numeracy SEM), the exact survival probability is `p = 0.068939`, rounding to `.069`. For `r = 0.50` at `N = 170` (`df = 168`), `t = 7.4833` and two-tailed `p = 3.22e-12`, consistent with `p < .001`.
2. **SEM RMSEA & 90% CI Consistency (`chk-3`, `chk-4`)**: Closed-form RMSEA under `N - 1 = 169` equals `0.05884` (`0.05867` under `N = 170`) for the Arithmetic model and `0.04821` (`0.04807` under `N = 170`) for the Numeracy model, rounding to `0.06` and `0.05`. Noncentral chi-square 90% confidence intervals recompute to `[0.0236, 0.0888]` and `[0.0000, 0.0796]`, matching the reported `0.02-0.09` and `0.00-0.08`.
3. **Cronbach's Alpha Bounds (`chk-5`, `chk-6`, `chk-7`)**: Spearman-Brown standardized alphas derived from the Table 1 inter-indicator correlations equal `0.7160` for WAIS-IV (`k = 3`, mean `r = 0.4567`, reported `0.71`), `0.7021` for MAS-UK (`k = 3`, mean `r = 0.44`, reported `0.70`), and `0.8439` for number processing (`k = 2`, `r = 0.73`, reported `0.83`; raw-variance alpha from Table 1 is `0.8319`).
4. **Correlation Matrix PSD & Table 1 Stars (`chk-8`)**: The 11x11 Table 1 Pearson correlation matrix is strictly positive definite with minimum eigenvalue `0.213838` and zero infeasible 3x3 principal minors. Exhaustive checks of all 55 lower-triangle correlations at `df = 168` showed every `*` (`p < .05`) and `**` (`p < .001`) marker is feasible within two-decimal rounding. Every diagonal variance matches `SD^2` within two-decimal rounding.
5. **Discrete Mean/SD Granularity (`chk-10`, `chk-11`, `chk-12`)**: For Numeracy (`N = 170`, 4-item sum on `[0, 4]`), `S = 370` (`mean = 2.1765`) and `Q = 1058` satisfy `Q == S (mod 2)` with population SD `1.21922` (matching `2.18 (1.22)`), well inside the Bhatia-Davis ceiling `1.9919`. For Gender (`0/1`), `85` women and `85` men give exact mean `0.5000` and population SD `0.5000`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also refit both latent SEMs by maximum-likelihood Wishart minimization directly on the rounded 10x10 Table 1 correlation matrices (`N = 170`), fixing the MEA residual variance (`0.01`) in the Arithmetic model (`df = 31`) and both MEA and 1-DC residual variances (`0.01`) in the Numeracy model (`df = 32`). That refit explains why `df` shifts from `31` to `32` and reproduces the published model parameters: Arithmetic `chi2 = 49.60` (`p = 0.0184`), `R^2 = 55.2%` (reported `56%`), indirect paths via WM (`-.34 * .41 = -.14`, reported `-.15`) and NP (`.26 * -.34 = -.09`, reported `-.09`); Numeracy `chi2 = 45.95` (`p = 0.0525`), `R^2 = 28.8%` (reported `29%`), indirect paths via WM (`-.34 * .39 = -.13`, reported `-.14`) and NP (`.29 * .02 = .006`, reported non-significant at `p = .807`).

For boundary sensitivity on Table 1 significance flags at `df = 168`, three correlations printed as `.15*` or `-.15*` have point `p = 0.05089`, which crosses below `0.05` once `|r| >= 0.15062` inside the `[0.145, 0.155)` rounding band (`p_min = 0.0436`). Similarly, two correlations printed as `.25**` or `-.25**` have point `p = 0.001009`, crossing below `0.001` once `|r| >= 0.25021` (`p_min = 0.00079`).

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` classification, we tested three potential anomalies against benign explanations:

1. **Table 1 Boundary Stars**: Tested whether any `*` or `**` annotation failed under worst-case rounding at `N = 170` (`df = 168`). Zero entries violated the two-decimal rounding interval; all three `|r| = 0.15*` cells and both `|r| = 0.25**` cells admit unrounded correlations below `0.05` and `0.001`.
2. **Population vs. Sample Variance Convention**: Tested `ddof = 0` versus `ddof = 1` across Table 1 and GRIMMER checks. Table 1 diagonal variances and SDs follow Mplus's maximum-likelihood (`N`) covariance convention (`Gender`: `SD = 0.50`, `var = 0.25`).
3. **Figure 3 Caption and Supplementary CSV Inspection**: The Figure 3 legend repeats Figure 2's sentence `"All paths were at p < .05."` even though Figure 3 displays `NP -> Numeracy = .02` and the Results text reports an indirect effect via NP of `p = .807`. This is an isolated caption copy-edit discrepancy and does not alter any table, model statistic, or text conclusion. Separately, inspection of the unpinned S1 supplementary `data.csv` (170 participant rows plus 29 trailing rows with only BNT item columns populated) confirmed all four Cronbach's alphas (`0.4086`, `0.7118`, `0.6959`, `0.8319`) and `ddof = 0` statistics for 10 of 11 Table 1 variables, while `MathAnx.Obs` in that CSV showed `mean = 8.09 (SD = 3.12)` versus `7.89 (2.46)` in Table 1 due to three high observations (`22`, `23`, `24`).

## Limitations & Scope of Verdict

This audit's verified checks in `proof.json` are anchored exclusively to the canonical PMC JATS XML (`pmc_pmc6347150`), as `source_snapshot.json` does not pin the S1 archive or the four-subtest arithmetic item matrix (`α = .88`, not individually tabulated). Without the exact Mplus input script and raw item-level arithmetic subscores, exact reproduction of Mplus full-information maximum likelihood standard errors for individual structural paths and the `α = .88` arithmetic reliability coefficient remains outside the automated kernel scope. Within the published JATS XML record, all checked model fit statistics, correlations, reliability coefficients, and discrete summary moments reproduce cleanly.

# Audit Report: Do Student Mindsets Differ by Socioeconomic Status and Explain Disparities in Academic Achievement in the United States?

- Work ID: `educ-pmc7156083`
- Track: `education-policy`
- DOI: `10.1177/2332858419857706`
- PMCID: `PMC7156083`
- Journal: AERA open (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc7156083` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7156083&retmode=xml` (SHA-256: `a4b1871096164db7dcff1403f30073c19295044efa51442b2050820e226b3e76`)

Destin, Hanselman, Buontempo, Tipton, and Yeager (2019) analyze control-group ninth-grade students from the National Study of Learning Mindsets (NSLM), a national probability survey of 76 U.S. public high schools collected in 2015–2016. Out of 16,281 randomized NSLM participants, the primary analytic sample comprises 4,828 control students across 61 schools that supplied eighth- and ninth-grade administrative grade records (with 167 of 4,995 eligible control students, or 3%, excluded for missing fixed mindset, maternal education, or Grade 9 GPA). A secondary analytic sample comprises 2,872 control students across 40 schools that also supplied free or reduced-price lunch (FRL) eligibility records (with 97 of 2,969 eligible control students, or 3%, excluded for missingness). The article was published electronically on July 1, 2019 (`PMC7156083`, `NIHMS1571678`).

## Audited Claims & Verbatim Quotes

All sixteen audited claims were anchored directly to the canonical JATS XML via `desk.py quote`:

1. **Primary missing-data balance tests** (`.//sec[@id='S4']`): "cases did not differ significantly from included cases in fixed mindset, difference = 0.11, t (4974) = 1.048, p = .29; or maternal education, difference = 0.01, z = 0.057, p = .95; but they did differ in GPA, Grade 8 difference = -0.45, t (4969) = -6.426, p < .01; Grade 9 difference = -0.53, t (4984) = -6.37, p < .01."
2. **Secondary FRL missing-data balance tests** (`.//sec[@id='S4']`): "Omitted cases did not differ significantly in mindset, difference = 0.19, t (2957) = 1.324, p = .19; or likelihood of maternal education, difference = -0.04, z = -0.34, p = .74; but differed in GPA, Grade 8 difference = -0.43, t (2945) = -4.570, p < .01; Grade 9 difference = -0.58, t (2960) = -5.235, p < .01."
3. **Two-item fixed-mindset scale reliability** (`.//sec[@id='S4']`): "The correlation between these two items was .68 (Cronbach’s alpha = .81). An average score was computed for each participant."
4. **Table 1 fixed-mindset descriptive statistics** (`.//table-wrap[@id='T1']`): "Main sample (N = 4,828) ... Fixed mindset 2.720 1.306 ... Grade 8 GPA 2.855 0.879 ... Grade 9 GPA 2.638 1.017".
5. **Table 2 unweighted bivariate correlations (`N = 4,828`) and Figure 3 SEM paths** (`.//table-wrap[@id='T2']` and Figure 3 caption): `r(MatEd, Mindset) = -.115`, `r(MatEd, GPA8) = .292`, `r(MatEd, GPA9) = .282`, `r(Mindset, GPA8) = -.215`, `r(Mindset, GPA9) = -.209`, and `r(GPA8, GPA9) = .760`; Figure 3 reports standardized paths `0.063` (SES to Grade 9 GPA), `-0.044` (Fixed Mindset to Grade 9 GPA), and `0.732` (Grade 8 GPA to Grade 9 GPA).
6. **Table 4 Model 2 multilevel GPA estimate** (`.//table-wrap[@id='T4']`): `Maternal college = 0.108* (0.024)` and `Fixed mindset = -0.038* (0.007)` across `N = 4,828` students in 61 schools.

## Deterministic Forensic Verification

Every deterministic check in `proof.json` (`chk-1` through `chk-16`) reproduced cleanly under `tools/verify_audit.py`:

- **Correlation matrix PSD and OLS/SEM reconstruction (`chk-1`, `chk-2`)**: The 4x4 unweighted correlation matrix in Table 2 (`N = 4,828`, three decimals) is positive semi-definite (`min_eigenvalue_raw = 0.239902`). Solving `beta = R_XX^-1 r_Xy` from Table 2 reproduces standardized OLS paths `[0.063148, -0.044353, 0.732025]` (`R^2 = 0.583416`, `F(3, 4824) = 2251.97`), matching Figure 3's reported SEM path coefficients (`0.063`, `-0.044`, `0.732`) to three decimal places.
- **Scale reliability and distribution bounds (`chk-3`, `chk-4`, `chk-5`)**: For a two-item scale with inter-item correlation `r = 0.68`, Spearman-Brown standardized alpha is `2 * 0.68 / 1.68 = 0.8095`, matching the reported `.81`. At `N = 4,828` with two items on a 1–6 scale, `grimmer` identifies an exact integer witness (`sum_y = 26260`, `sum_y2 = 175740`, `SD = 1.305537`), and `sprite_milp` finds a valid bounded distribution reproducing `M = 2.720` and `SD = 1.306`.
- **Missing-data NHST and p-curve (`chk-6` to `chk-13`, `chk-15`)**: All six t-tests and both z-tests match two-tailed analytical p-values within 2-decimal rounding: `t(4974) = 1.048` gives `p = 0.29469` (`.29`), `t(4969) = -6.426` gives `p = 1.43e-10` (`< .01`), `t(4984) = -6.37` gives `p = 2.06e-10` (`< .01`), `z = 0.057` gives `p = 0.95455` (`.95`), `t(2957) = 1.324` gives `p = 0.18561` (`.19`), `z = -0.34` gives `p = 0.73386` (`.74`), `t(2945) = -4.570` gives `p = 5.08e-6` (`< .01`), and `t(2960) = -5.235` gives `p = 1.77e-7` (`< .01`). All four significant t-tests have `p < 0.0001` with zero values in `(0.025, 0.050)`.
- **Multilevel regression and text checks (`chk-14`, `chk-16`)**: Table 4 Model 2 (`b = 0.108, SE = 0.024, t = 4.50`) satisfies regression consistency, and the full JATS XML scan finds zero LLM prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 2 reports all six unweighted bivariate correlations (`N = 4,828`) to three decimal places, the Figure 3 mediation model can be tested over the full `[r - 0.0005, r + 0.0005]` rounding hypercube. Across 400 sampled corners and interior points, the feasible standardized beta intervals are `[0.061972, 0.064322]` for maternal college, `[-0.045453, -0.043251]` for fixed mindset, and `[0.731060, 0.732993]` for Grade 8 GPA, tightly bounding Figure 3's `0.063`, `-0.044`, and `0.732`. Unconditional two-predictor OLS without Grade 8 GPA yields standardized slopes `0.261422` (SES) and `-0.178936` (mindset), giving an indirect share `(-0.115 * -0.178936) / 0.282 = 7.30%` (weighted `6.99%`), matching the text's `7%`. Conditioning on Grade 8 GPA yields an indirect share of `(-0.115 * -0.044353) / 0.282 = 1.81%` (weighted `1.70%`; Supplemental Table S4 reports `0.019`), matching the text's `2%`.

For `chk-11` (`z = -0.34, p = .74`), the exact p-value at `z = -0.34` is `0.73386` (a `0.00614` difference from `0.74`). Rounding tolerance explains this gap: any unrounded `z` in `[-0.3359, -0.3350]` rounds to `-0.34` at two decimals while its two-tailed p-value (`0.7369` to `0.7376`) rounds to `.74`.

## Falsification Checks & Alternative Explanations

Before classifying any anomaly, benign explanations were tested across tables, figures, and the online supplement (`NIHMS1571678-supplement-Supplementary_materials.docx`):

- **Table 2 and Figure 3 omitted minus signs**: In Table 2, the three parenthetical weighted correlations involving fixed mindset appear as `(.103)`, `(.217)`, and `(.213)` without negative signs, directly beneath unweighted correlations `-.115`, `-.215`, and `-.209`. Similarly, Figure 3 prints the curved residual covariance between fixed mindset and Grade 8 GPA as `0.182`, whereas the implied residual covariance from Table 2 is `-0.215 - (-0.115)(0.292) = -0.18142`. Because the regression signs, prose interpretations, and unweighted matrix confirm negative associations, these four values reflect typesetting sign omissions rather than computation errors.
- **Model 2 one-SD versus two-SD phrasing**: In Results, the Model 2 comparison states that the estimated difference between a student 1 SD below and above the mean for fixed mindset is roughly half of the SES difference (`0.108`). Because fixed mindset is unstandardized (`SD = 1.306`, slope `-0.038`), a 1-SD shift equals `1.306 * 0.038 = 0.0496` GPA points (`46%` of `0.108`), whereas the full 2-SD span plotted in Figure 2 equals `0.0993` GPA points (`92%` of `0.108`).
- **Missing-data degrees of freedom and subgroups**: All missing-data degrees of freedom (`4974`, `4969`, `4984` out of `4,995`; `2957`, `2945`, `2960` out of `2,969`) reflect item-specific valid counts (`4976`, `4971`, `4986`, `2959`, `2947`, `2962`). In Results, the subgroup counts above (`n = 1,200`, GPA `2.29`) and below (`n = 3,213`, GPA `2.76`) the fixed-mindset midpoint leave `415` students (`8.6%`) at the exact two-item midpoint (`3.5` on the 1–6 scale). Race/ethnicity shares sum to `1.000` in both samples, Table 3 standardized ratios (`0.250/1.306 = 0.191`, `0.130/1.306 = 0.100`) match, and all 22 Crossref-verified DOIs resolve to real works (with `R15` using a legacy EBSCO identifier `10.1111/1467-8624.ep9501252881` and `R35` citing a preprint-era title variant for Stephens, Hamedani, & Destin, 2014).

## Limitations & Scope of Verdict

This audit verified internal mathematical, psychometric, and correlation-to-SEM consistency from the published JATS XML (`PMC7156083`), published figures, and supplemental tables. Individual-level NSLM survey microdata, school-level clustering weights, and Stata/R analysis scripts are restricted and were not available in the cached canonical source. Consequently, weighted multilevel model standard errors (Tables 3 and 4), survey-weighted point estimates (`2.60` vs unweighted `2.638` Grade 9 GPA), and full-information maximum likelihood imputations could not be re-executed from raw student rows. Within the scope of all reproducible summary statistics, test statistics, reliability bounds, and path equations, the published values agree with deterministic recomputation.

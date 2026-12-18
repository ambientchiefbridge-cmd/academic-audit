# Audit Report: The influences of daily experiences of awe on stress, somatic health, and well-being: a longitudinal study during COVID-19.

- Work ID: `psyc-pmc10248986`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-023-35200-w`
- PMCID: `PMC10248986`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc10248986` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10248986&retmode=xml` (SHA-256: `1b8c1fcad958e7f86a6f90ac472109bac426a8e02ebcb54efc9d3f394f97dfd8`)

The paper reports two daily-diary samples recruited in May 2020: 269 community adults (Sample 1) and 145 healthcare professionals (Sample 2), each followed for a 22-day diary with baseline and post-diary well-being measures. Daily-level effects are estimated with multilevel models (Tables 3 and 5). Between-person effects on post-diary (T2) well-being are estimated with four nested models per sample (Table 4 for Sample 1 with 212 or 208 observations, Table 6 for Sample 2 with 113 or 111 observations). The table footnotes state that all estimates are standardized. The canonical source is the PMC JATS XML listed above; every quote below was extracted with `desk.py quote` and is stored as a `source_locator` in `proof.json`.

## Audited Claims & Verbatim Quotes

The primary Sample 1 claim reads: "We found that awe across the 22 days predicted greater well-being after the diary ( β = 0.46, p < 0.001)". The matching Sample 2 claim reads: "We found that awe across the 22 days predicted greater T2 well-being ( β = 0.60, p < 0.001)". The Sample 2 Model 4 statement reads: "When adding positive emotions to the model, the effect of awe became marginal ( p = 0.07)". The Table 4 row quoted for Model 1 is "Awe 0.46 0.33 to 0.58 7.42 < 0.001", with "Observations 212" and "0.208/0.204" for R2 and adjusted R2. The Table 6 row is "Awe 0.60 0.46 to 0.75 8.00 < 0.001", with "Observations 113" and "0.366/0.360". The Table 4 Model 4 positive-emotions row is "Positive Emotions 0.30 0.13 to 0.46 3.48 0.001", and the Table 6 Model 4 awe row ends "0.19 - 0.02 to 0.41 1.82 0.072".

## Deterministic Forensic Verification

Three `regression_consistency` checks were sealed, all REPRODUCED_CLEAN. Printed values are labelled printed; everything else is derived by me. Residual degrees of freedom are not printed for the between-person models, so no df value could be bound to a source cell; the kernel ran the comparisons that do not need df.

1. Table 4 Model 1 (awe only, n = 212). The kernel compared t with R2 under the single-predictor identity: 7.42 squared over (7.42 squared + 210) is 0.2077 (derived), against 0.208 (printed). It also confirmed that the printed beta lies inside the printed CI. Outside the kernel, the SE implied by beta over t is 0.0620 (derived), giving a CI of 0.338 to 0.582 (derived, df 210) against 0.33 to 0.58 (printed). The square root of 0.208 is 0.456 (derived), which rounds to the printed standardized beta of 0.46.
2. Table 6 Model 1 (awe only, n = 113). The identity gives R2 = 64 / 175 = 0.3657 (derived) against 0.366 (printed). Outside the kernel, the implied SE is 0.0750 and the derived CI is 0.451 to 0.749 (df 111) against 0.46 to 0.75 (printed). The square root of 0.366 is 0.605 (derived), consistent with the printed 0.60.
3. Table 4 Model 4, positive emotions. With about 203 residual df the t and normal references give nearly the same p, so the check uses a normal reference. The normal two-sided p from t = 3.48 is 0.0005 and the t(203) p is 0.0006 (derived); both round to the printed 0.001. The normal CI from beta over t is 0.131 to 0.469 (derived) against 0.13 to 0.46 (printed), and the CI-derived t is 3.58 (derived).

Checks 1 and 2 are the substantive core: they test independent printed statistics (t against R2) in two separate samples. Check 3 tests t against p and the CI. Table 6 Model 4 awe (t 1.82, p 0.072) was run but not sealed: with df = 106 the derived p is 0.0716, which matches, but a normal reference gives 0.069, which does not, and the df cannot be bound to a printed cell. In total I ran 20 Table 4 and Table 6 rows through the same kernel with assumed df; 18 reproduce and the two exceptions are described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a single-predictor model, t and R2 are tied by R2 = t^2 / (t^2 + df). A printed R2 of 0.208 with n = 212 would be reproduced by any t between about 7.41 and 7.44 (derived); the printed 7.42 sits inside. For Sample 2, a printed R2 of 0.366 needs t between about 8.00 and 8.01 (derived); the printed 8.00 sits inside. The kernel's R2 tolerance is 0.03, which would accept t between about 6.74 and 8.10 for Sample 1 and between about 7.49 and 8.53 for Sample 2 (derived); the printed values agree far more tightly than that, to the third decimal of R2. For check 3 the t-based p stays between 0.0006 and 0.0007 for any df from 100 to 210, so it rounds to 0.001 throughout. For the unsealed Table 6 Model 4 awe row the derived p is 0.0716 at df 106, 0.0718 at df 100 and 0.0702 at df 210, and with t at its rounding limits (1.815 to 1.825) and df 106 it spans 0.0708 to 0.0724 (derived); the printed 0.072 is reproduced under the assumed df, and the text value of 0.07 under all of them. The df dependence is why that row is reported here rather than sealed.

Table 6 Model 4 awe is the row nearest a threshold. The printed t of 1.82 differs from the CI-derived t of 1.75 (derived). With beta and both CI bounds moved to their rounding limits, the derived t spans 1.667 to 1.841 (derived), so the printed 1.82 is within rounding.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Results sentence for its model and the table footnote stating that all estimates are standardized. Degrees of freedom are not printed for the between-person models; I used observations minus predictors minus one, and checked that the p comparisons hold across the plausible df range.

The two Table 6 DPES-Awe rows (beta 0.01, CI -0.14 to 0.16, t 0.11 in Model 3 and 0.09 in Model 4) return a CI-SE mismatch when run with beta fixed at exactly 0.01, because 0.01 / 0.11 gives an SE of 0.091 and a CI of -0.170 to 0.190 (derived). The kernel does not widen this comparison for rounding of beta. A coefficient of 0.0083 (Model 3) or 0.0068 (Model 4), both of which print as 0.01, with SE 0.0757 from the printed CI half-width, reproduces both the printed t and the printed CI. The discrepancy is therefore explained by rounding of a near-zero coefficient, and these rows are recorded as explained in the inventory. They contain negative printed bounds, which the kernel cannot bind from this source, so they could not be sealed in either direction.

## Limitations & Scope of Verdict

The verdict covers the three sealed rows and the 20 between-person rows run through the kernel. It does not cover the daily-level multilevel models in Tables 3 and 5, which use random slopes and Satterthwaite degrees of freedom and were not refit; their printed t, df and p values were not tested. Rows whose printed values are negative were run in Python but not sealed. The descriptive statistics in Tables 1 and 2 and the online supplemental cleaning details were not examined. No individual-level data were available. The verdict describes the arithmetic agreement of printed values only.

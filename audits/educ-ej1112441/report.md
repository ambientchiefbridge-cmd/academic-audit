# Audit Report: Adaptation of the Science, Technology, Engineering, and Mathematics Career Interest Survey (STEM-CIS) into Turkish

- Work ID: `educ-ej1112441`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Eurasian Journal of Educational Research

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1112441` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1112441.pdf` (SHA-256: `1c88b79f2548656dd2a11baf763100f7897fd3eb975b8544aaad6885d7d15a76`)

The work is Koyunlu Unlu, Dokme and Unlu (2016), Eurasian Journal of Educational Research, issue 63, pages 21 to 36. Before any check, the title and author list on the cached PDF's first pages were compared with the work's title in the cached priority profile. They match, so the cached PDF is the intended document.

The study translates and adapts a 44-item STEM career interest survey (four subscales of 11 items) into Turkish. Four items, one per subscale, were removed after expert review, leaving 40 items in four subscales of 10. The sample is 1,033 students in grades 5 to 8 at 18 middle schools: 164, 214, 447 and 208 by grade, and 569 female and 464 male. A separate sample of 34 students supports the test-retest and criterion-validity analyses. The PDF has 16 pages. Printed journal page numbers are PDF page plus 20, and the journal pages are used below.

## Audited Claims & Verbatim Quotes

The paper's primary validity claim is that the adapted scale "has criterion validity" with the Interest in Science Scale. The CFA paragraphs state that the fit indices show "an acceptably good fit" for the scale. The four subscale fit statements were audited against the printed ratios and sample size:

- Science (PDF p. 7): "(χ 2/df=3.86, GFI=0.95, AGFI=0.91, NFI=0.83, CFI=0.83 and, RMSEA=0.53)"
- Technology (PDF p. 7): "(χ2/df=2.14, GFI=0.95, AGFI=0.92, NFI=0.86, CFI=0.91, and RMSEA=0.33)"
- Engineering (PDF p. 8): "(χ2/df=2.27, GFI=0.96, AGFI=0.94, NFI=0.91, CFI=0.94, and RMSEA=0.35)"
- Mathematics (PDF p. 9): "(χ 2/df=3.96, GFI=0.94, AGFI=0.90, NFI=0.85, CFI=0.88, and RMSEA=0.54)"

The reliability claim for the mathematics subscale appears twice. The Abstract (PDF p. 2) reads "0.90 for its mathematics sub-dimension". The Results (PDF p. 11) reads "90 for the mathematics sub -dimension". The criterion-validity sentence (PDF p. 10) reads "(n=34, r=.47, p<.001)".

## Deterministic Forensic Verification

Six kernel checks were run and all six were sealed: four `clinical_psych_algebra` checks in `sem_cfa_fit_consistency` mode, one `claim_consistency` check in `matched` mode, and one `nhst` correlation check for criterion validity. Each recomputation is listed with its printed and derived inputs.

Printed values are the ratios chi2/df, the RMSEA values, the sample sizes, the alpha values, and r, n and p for criterion validity. Derived values are the degrees of freedom, the chi-square values (ratio times df), and every recomputed RMSEA, p and rounding bound. No value was read off a figure image. The figures were not opened, and the factor loading ranges are taken from the text.

Degrees of freedom were derived from the stated model. Each subscale is a single-factor model on 10 indicators, giving 55 moments minus 20 free parameters, minus one df for each error covariance the text lists. Science has four covariances (df 31), technology four (df 31), engineering three (df 32), and mathematics five (df 30). The RMSEA depends only on the ratio and N, not on df, so the result does not depend on this derivation (checked for df from 20 to 40).

| Subscale | Printed chi2/df | Derived df | Derived chi2 | Printed RMSEA | Recomputed RMSEA, N-1 | Recomputed RMSEA, N | Printed / 10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Science | 3.86 | 31 | 119.66 | 0.53 | 0.05264 | 0.05262 | 0.053 |
| Technology | 2.14 | 31 | 66.34 | 0.33 | 0.03324 | 0.03322 | 0.033 |
| Engineering | 2.27 | 32 | 72.64 | 0.35 | 0.03508 | 0.03506 | 0.035 |
| Mathematics | 3.96 | 30 | 118.80 | 0.54 | 0.05356 | 0.05353 | 0.054 |

The sample size is N = 1,033, the full sample printed for the study. Rounding the printed ratio by plus or minus 0.005 moves the N-1 values within these ranges: science 0.05260 to 0.05269, technology 0.03316 to 0.03331, engineering 0.03501 to 0.03515, mathematics 0.05351 to 0.05360. All four printed RMSEA values fall far outside these ranges. Each of the four checks failed and each is sealed as a separate check.

The mathematics alpha check compares 0.90 (Abstract, two decimals) with 90 (Results, no decimals). The gap is 89.10, against a combined half-unit tolerance of 0.505, so it fails and is sealed.

Criterion validity was recomputed as a correlation test with df = 32, derived from the printed n = 34. The derived t is 3.012. The two-tailed p is 0.00504, and the rounding range for r over 0.465 to 0.475 gives p between 0.00453 and 0.00559. The one-tailed p is 0.00252. Neither tailedness gives the printed p < .001. The smallest n that gives a two-tailed p below .001 at r = .47 is 46, and at n = 34 the r would need to be about 0.539. The printed significance at alpha 0.05 and 0.01 is unchanged. This row is sealed as `chk-6` (MINOR_NHST_DRIFT). Its df is derived as the printed n = 34 less the constant 2; the constant comes from the correlation test and not from the paper.

Row counts: 6 rows were recomputed and 6 were sealed: the four RMSEA rows, the alpha row and the criterion-validity row. All six miss their thresholds. Near-threshold rows: none. Count-only rows reconcile exactly and are listed in the inventory as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed RMSEA equals ten times the value implied by its printed chi2/df ratio and N = 1,033, to two decimal places. A one-place decimal shift reproduces all four printed values from the implied values: 0.0526 gives 0.53, 0.0332 gives 0.33, 0.0351 gives 0.35, and 0.0536 gives 0.54. The bundle cannot determine which number the authors intended. The printed values would be correct only if N were about 11 (N minus 1 of about 10 for every subscale), which is far below the 34 students the paper reports in its smallest analysis.

Under N = 34, the smallest sample in the paper, the recomputed RMSEA values would be 0.294 (science), 0.186 (technology), 0.196 (engineering) and 0.299 (mathematics). These are also far from the printed values. For the alpha row, the value 90 reproduces 0.90 only if it is read as a percentage. The paper prints every other alpha on the 0 to 1 scale.

## Falsification Checks & Alternative Explanations

For each RMSEA row, the three required fields were completed: model fit or raw survey status, scale and sorting disclosure, and the methods quote. For the alpha row, the matched-context and alternative-explanation fields were completed.

The alternatives tested are these. First, the N-1 and N denominators agree to four decimals and give the same verdict. Second, the RMSEA is unchanged for every df from 20 to 40 under the printed ratio, so the unstated df does not change the result. Third, a sample of 34 instead of 1,033 still fails for every subscale. Fourth, the percent reading of the alpha value would make the two values agree. The paper does not state that scale, and the other alphas in the same list are on the 0 to 1 scale, so this reading is recorded as an alternative and not cleared. Fifth, a one-place decimal shift in the printed RMSEA values is consistent with all four values. It is a transcription hypothesis, not a denominator, df or correction alternative, so it is recorded and the four rows stay sealed as findings.

For the criterion row, the one-tailed and two-tailed readings both fail the printed p < .001. A larger n would be needed (46 or more), and the paper prints n = 34 for this analysis in both its English and Turkish text. The significance decision at .05 and .01 is unchanged.

## Limitations & Scope of Verdict

The verdict covers the printed numbers only. The item-level responses, the raw correlations and the figure images were not available, so the Table 1 corrected item-total correlations, the t-values and the reliability coefficients could not be recomputed. The Table 1 t-values have no printed group sizes, so their degrees of freedom are unstated. The test-retest coefficients have no printed p-value. The loadings are taken from the text and not from the figures.

The chi-square values and the degrees of freedom are not printed. The df was derived from the stated single-factor structure with the stated error covariances. The RMSEA findings do not depend on that derivation, because the RMSEA depends on the printed ratio and N alone.

The audit does not assess whether the instrument is valid or reliable in any broader sense. It records that four printed fit values, one printed alpha and one printed p-value threshold do not match the other numbers the paper prints.

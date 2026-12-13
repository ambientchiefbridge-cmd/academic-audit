# Audit Report: Using the UTAUT model to understand students' usage of e-learning systems in developing countries

- Work ID: `educ-pmc8122219`
- Track: `education-policy`
- DOI: `10.1007/s10639-021-10573-5`
- PMCID: `PMC8122219`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc8122219` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8122219&retmode=xml` (SHA-256: `03f17631f00f665e6c8096b5770a29d0e5610f623b576e9e232a15711bbb6f87`)

Abbad (2021) applies a modified Unified Theory of Acceptance and Use of Technology (UTAUT) model without demographic moderators to examine undergraduate students' behavioral intention (`IU`) and self-reported actual use (`AU`) of Moodle at Hashemite University in Jordan. Paper-based questionnaires comprising 24 items on a seven-point Likert scale across six constructs (performance expectancy `PE`, effort expectancy `EE`, social influence `SI`, facilitating conditions `FC`, behavioral intentions `IU`, and usage behavior `AU`) were distributed to 400 students, yielding 380 returned questionnaires and a final analytic sample of `N = 370` after excluding 10 incomplete responses. The article was received on `2020-12-08`, accepted on `2021-04-30`, and published online on `2021-05-15` (143-day editorial turnaround). Confirmatory factor analysis (CFA) and structural equation modeling (SEM) were conducted in AMOS 24 after eliminating six indicators (`PE4`, `EE4`, `SI1`, `SI2`, `FC4`, and `AU1`), leaving 18 indicators across six factors.

## Audited Claims & Verbatim Quotes

Nine deterministic checks were anchored directly against the canonical JATS XML:

1. **CFA Model Fit (Table 4 & Abstract)**:
   - Table 4 (`Tab4`): `"Statistics of Model Fit Goodness-Fit Indexes Recommended Value Result Model CMIN /df ≤ 3.00 1.370 Goodness-of-fit index (GFI) ≥ 0.90* 0.896 Incremental fit index (IFI) ≥ 0.90 0.969 Adjusted"` and `"Comparative fit index (CFI) ≥ 0.90 0.968 Root mean square error of approximation (RMSEA) ≤ 0.08 0.050 *GFI ≥ 0.8 According to Forza and Filippini ( 1998 ) and Greenspoon and Saklofske ( 1998 )"`.
   - Abstract (`abstract`): `"Data were collected from 370 undergraduate students and analysed using structural equation modelling techniques."`
   - Methodology (`Sec6`): `"In total, 400 questionnaires were distributed and 380 responses were received, of which 10 were excluded due to missing data."`
2. **Factor Correlation Matrix (Table 6)**:
   - Table 6 (`Tab6`): `"Table 6 Factor Correlations FC SI EE PE IU AU FC 1 SI 0.155 1 EE 0.823 0.183 1 PE 0.476 0.323 0.666 1 IU 0.654 0.285 0.531 0.63 1 AU 0.651 0.326 0.676"` and `"0.823 0.695 1"`.
3. **SEM Path Tests (Table 8)**:
   - Table 8 (`Tab8`): `"IU <--- SI .135 .090 1.496 .135 Not Sig. IU <--- EE .318 .108 2.944 .003 Sig. IU <--- PE .506 .151 3.345 *** Sig. AU <--- FC .309 .089 3.459 *** Sig. AU <--- IU .451 .092 4.906 *** Sig."`
4. **Reliability Coefficients (Table 5)**:
   - Table 5 (`Tab5`): `"Effort Expectancy (EE) EE1 0.771 0.594 0.663 0.855 0.852"` and `"Behavioural Intentions (IU) IU1 0.812 0.659 0.672 0.891 0.888"`.

## Deterministic Forensic Verification

1. **CFA Fit Consistency (`clinical_psych_algebra` / `sem_cfa_fit_consistency`)**: Table 4 reports `CMIN/df = 1.370`, `GFI = 0.896`, `AGFI = 0.852`, `CFI = 0.968`, `IFI = 0.969`, and `RMSEA = 0.050`. For an 18-indicator, 6-factor CFA (`171` sample moments, `51` free parameters), the exact degrees of freedom are `df = 120`, which is independently corroborated to three decimal places by the reported AGFI identity: `1 - (171 / 120) * (1 - 0.896) = 0.8518` (reported `0.852`). At `df = 120`, `CMIN/df = 1.370` implies `chi2 = 164.4`. Given `N = 370`, the closed-form AMOS RMSEA formula yields `sqrt((1.370 - 1) / 369) = 0.03167` (or `0.03162` using `N` in the denominator), both rounding to `0.032`. The reported `RMSEA = 0.050` diverges from the exact analytical value by `0.01833`, exceeding the kernel's `0.015` materiality threshold (`PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY`).
2. **Correlation Matrix Feasibility (`correlation_matrix_forensics` / `psd_feasibility`)**: The 6x6 factor correlation matrix in Table 6 is strictly positive definite (`min_eigenvalue = +0.07393`, `det = 0.01284`, `REPRODUCED_CLEAN`).
3. **Path Test NHST Consistency (`nhst`)**: Treating AMOS critical ratios (`C.R. = Estimate / S.E.`) as standard normal `z`-statistics yields exact two-tailed p-values of `0.13465` (`C.R. = 1.496`, reported `0.135`), `0.00324` (`C.R. = 2.944`, reported `0.003`), `0.00082` (`C.R. = 3.345`, reported `***`), `0.00054` (`C.R. = 3.459`, reported `***`), and `9.30e-7` (`C.R. = 4.906`, reported `***`), all `REPRODUCED_CLEAN`.
4. **Construct Reliability & Cronbach's Alpha (`clinical_psych_algebra` / `cronbach_alpha_bounds`)**: All indicator `R^2`, factor `AVE`, and composite reliability (`CR`) values in Table 5 match the reported standardized loadings to three decimal places. Cronbach's alpha values for `IU` (`0.888` vs implied `0.891`) and `EE` (`0.852` vs implied `0.855`) align within `0.003` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In single-group AMOS maximum-likelihood SEM, RMSEA is uniquely determined by `CMIN/df` and sample size `N` via `RMSEA = sqrt(max(0, (CMIN/df - 1) / (N - 1)))`, independent of `df`. Across the entire 3-decimal rounding box for `CMIN/df` in `[1.3695, 1.3705]` at `N = 370`, exact RMSEA spans `[0.03164, 0.03169]`. Reproducing the reported `RMSEA = 0.050` (within 3-decimal rounding `[0.0495, 0.0505]`) under `CMIN/df = 1.370` would require an effective sample size of `N = 149` (range `[146, 152]`), less than half of the stated 370 participants. Conversely, holding `N = 370` fixed, obtaining `RMSEA = 0.050` would require `CMIN/df = 1.9225` (`chi2 = 230.7` at `df = 120`).

## Falsification Checks & Alternative Explanations

All benign explanations for the Table 4 discrepancy and for secondary numerical patterns were tested and documented:

- **Alternative denominators, missingness, or subgroups**: Using `N` rather than `N - 1` changes RMSEA only from `0.03167` to `0.03162`; using `N = 380` (prior to excluding 10 incomplete surveys) lowers RMSEA further to `0.03125`. No subgroup of size `146–152` is analyzed in CFA (Table 2 lists Male `154`, Age 21–23 `147`, Business `142`, and the pilot pre-test had `N = 45`, which would give `RMSEA = 0.0917`). Multi-group estimation is ruled out because the Limitations section explicitly states that demographic moderators were not modeled, and a 2-group (`0.0448`) or 3-group (`0.0550`) denominator still would not yield `0.050`.
- **Structural vs. CFA correlation matrix (`Table 6` vs. `Table 7`)**: Computing unconstrained OLS regressions directly from Table 6 yields `R^2 = 0.428` for `IU` and `0.551` for `AU`, differing from Table 7's `R^2 = 0.477` and `0.599`. That difference has a benign structural explanation: Table 6 reports unconstrained CFA factor correlations, whereas the structural model (Figure 3) constrains `FC -> IU = 0` and direct exogenous paths to `AU = 0`, altering the model-implied `r(FC, IU)` from `0.654` to approximately `0.47–0.49` under full-information SEM. Accordingly, Table 6 vs. Table 7 is not flagged as a defect.
- **Cronbach's alpha differences (`SI` and `FC`)**: In Table 5, `SI` (`alpha = 0.817` vs `CR = 0.787`) and `FC` (`alpha = 0.741` vs `CR = 0.870`) diverge from the retained-item CFA loadings. Because six items (`PE4`, `EE4`, `SI1`, `SI2`, `FC4`, `AU1`) were dropped during CFA refinement, Cronbach's alpha may plausibly have been computed on the initial 4-item scales prior to item deletion; these are therefore treated as benignly explained rather than defects.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML full text (`PMC8122219`), as raw survey microdata and the AMOS `.amw` input/output files are not publicly deposited. While the Table 4 discrepancy between `CMIN/df = 1.370`, `N = 370`, and `RMSEA = 0.050` is deterministically established under the closed-form AMOS RMSEA definition, the available text does not distinguish whether the mismatch arose from a transcription error in `CMIN/df` or `RMSEA`, or from reporting `RMSEA` from an earlier unrefined specification alongside `CMIN/df` from the final 18-item CFA.

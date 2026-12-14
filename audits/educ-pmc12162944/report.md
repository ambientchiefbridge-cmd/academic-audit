# Audit Report: Adaptation and validation of the Berkeley Expressivity Questionnaire among Chinese international students in Malaysian higher education

- Work ID: `educ-pmc12162944`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1600302`
- PMCID: `PMC12162944`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc12162944` (`jats_xml`), the full text of PMC12162944. The article reports an adaptation of the Berkeley Expressivity Questionnaire (BEQ) for Chinese international postgraduate students at a Malaysian public university. The main study recruited 300 participants. The total sample was randomly split into an exploratory factor analysis subsample (n = 100) and a confirmatory factor analysis subsample (n = 200). The analysis sequence is Rasch modelling, then CFA of the original three-factor model (M1), then EFA, then CFA of a revised four-factor model (M3), with an EFA-derived three-factor model (M2) also tested. The text also describes a pilot phase of 110 participants, discussed against Rasch sample-size guidance.

Precheck found eight tables, one figure, no supplement files, no trial registration numbers and no flagged retracted references. The citation-integrity lookup returned HTTP 429 (too many requests) and checked zero references, so the reference list was not screened for retractions by this audit.

## Audited Claims & Verbatim Quotes

The sample split is stated in the Methods: "Accordingly, the total sample (N = 300) was randomly partitioned into an EFA subsample (n = 100) and a CFA subsample (n = 200)."

The abstract gives a different sample size for the confirmatory step: "This new structure was subsequently validated through confirmatory factor analysis (N = 300), yielding superior model fit indices compared to alternative models."

Table 3 reports the outer measurement model. The printed row values are M1: chi2/df 7.778, p 0.0000, CFI 0.789, TLI 0.740, SRMR 0.166, RMSEA 0.184 (90 percent CI 0.170 to 0.198). M2: chi2/df 6.273, p 0.0000, CFI 0.836, TLI 0.798, SRMR 0.097, RMSEA 0.162 (CI 0.148 to 0.177). M3: chi2/df 1.176, p 0.1476, CFI 0.995, TLI 0.993, SRMR 0.029, RMSEA 0.030 (CI 0.000 to 0.053).

Table 7 reports outer loadings, Cronbach alpha, composite reliability, average variance extracted (AVE) and VIF for the four subscales. Table 8 reports the Fornell-Larcker diagonal and HTMT ratios.

## Deterministic Forensic Verification

Three checks were run with the repository kernel (`clinical_psych_algebra`, mode `sem_cfa_fit_consistency`), one for each Table 3 model. Each check takes the printed chi2/df ratio, sets df to 1 (RMSEA depends only on chi2/df and N, so this representation is algebraically equivalent), and uses the CFA subsample size of 200.

For M1 the N-denominator value is 0.18409, which rounds to the printed 0.184. For M2 it is 0.16237, which rounds to the printed 0.162. For M3 it is 0.02966, which rounds to the printed 0.030. All three reproduce under the N denominator, with the kernel returning REPRODUCED_CLEAN for each. The N minus one denominator gives 0.18455 (rounds to 0.185) for M1 and 0.16278 (rounds to 0.163) for M2, so it does not reproduce the printed M1 and M2 values. The paper does not state which denominator it uses, but it states that the CFA models were fitted in Mplus 8, whose RMSEA formula divides by N rather than N minus one. The check therefore rests on the N-denominator convention, which matches the stated software, and this dependence is disclosed rather than treated as a finding.

Values were derived from printed Table 3 entries and the printed sample split. None was read from a figure image.

Derived, not counted as checks: using Table 7 loadings, the AVE values recompute as 0.8027 (NE), 0.8743 (PI), 0.8391 (NI) and 0.9019 (PE), matching printed 0.803, 0.874, 0.839 and 0.902. Composite reliability recomputes as 0.9421, 0.9542, 0.9543 and 0.9650, matching printed 0.942, 0.954, 0.954 and 0.965. The square roots of these AVEs (0.896, 0.935, 0.916, 0.950) match the Fornell-Larcker diagonal in Table 8. These are recomputations, but no kernel mode computes them, so they are reported here rather than as sealed checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity to sample size is large. The printed RMSEA values reproduce at n = 200 and do not reproduce at the N = 300 stated in the abstract. At n = 300 with the N denominator, the values are 0.15031 (M1), 0.13258 (M2) and 0.02422 (M3), against printed values of 0.184, 0.162 and 0.030. At n = 110 (the pilot size in the text) the values would be 0.24823, 0.21894 and 0.04000. These are derived values, computed to show the dependence on n, not claims about the authors' data.

The denominator sensitivity is smaller. Moving from N to N minus one at n = 200 changes RMSEA by 0.00046 for M1, 0.00041 for M2 and 0.00008 for M3. Only the M1 and M2 shifts cross a rounding boundary at three decimals.

Discrepancies seen but not counted. First, the abstract's N = 300 for the confirmatory step conflicts with the Methods' CFA subsample of n = 200. The printed RMSEA values are consistent with n = 200, not 300, so the abstract wording is the discrepancy. This was not counted as a finding because the paper may use "N = 300" to refer to the full analytic sample in the abstract, and the text does not say that the Table 3 models were fitted in the n = 200 subsample. Second, the Bartlett test in Table 4 has df = 120, which corresponds to 16 items, while Tables 5 and 7 show 14 items after two deletions listed in Table 6. The Bartlett statistic (1379.813) was not recomputed because it requires the correlation matrix. Third, Table 2 gives the item-level MNSQ confidence intervals as nearly identical across items, with bounds such as (0.73, 1.27); the sample size and formula behind these intervals are not stated, so they were not recomputed.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the RMSEA agreement is that the paper used the N minus one convention and the printed values carry small errors. Under that convention M1 and M2 differ from the printed values by 0.00055 and 0.00078 respectively, which is more than the half-unit rounding bound. The N denominator is therefore the convention under which the printed values are internally consistent, and the paper does not rule out this convention, so the difference is not counted as a finding.

The Methods state the CFA subsample size but do not state, model by model, which sample each Table 3 model was fitted in; the checks assume all three were fitted in the n = 200 subsample. A second alternative is that the CFA was run on the full sample of 300, with the reported chi2/df values computed differently. Under n = 300 none of the three RMSEA values reproduces, so this alternative would require the printed RMSEA values to come from a different computation than the printed chi2/df values. The paper does not describe such a computation.

The CFI, TLI and SRMR values were not recomputed, because CFI and TLI need the baseline model chi-square, which is not printed. The p value for M3 (0.1476) was not checked because the model degrees of freedom are not printed. The RMSEA confidence intervals were not recomputed because they require the noncentral chi-square procedure and the degrees of freedom.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to three deterministic checks: the RMSEA recomputation for each of the three Table 3 models, each at n = 200 under the N-denominator convention. These checks use printed chi2/df ratios and the printed sample split. No raw data were available, and the data availability statement was not checked against the journal's data deposit. The verdict does not address the Rasch analysis, the factor-structure choice, the reliability, AVE and composite-reliability values in Table 7 (not recomputed), or the cultural interpretation the authors give. The N = 300 versus n = 200 wording is unresolved from the text and is reported as an open question rather than resolved by this audit.

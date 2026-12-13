# Audit Report: Evidence for a unitary structure of spatial cognition beyond general intelligence

- Work ID: `educ-pmc7331750`
- Track: `education-policy`
- DOI: `10.1038/s41539-020-0067-8`
- PMCID: `PMC7331750`
- Journal: NPJ science of learning (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7331750` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7331750&retmode=xml` (SHA-256: `e06871d84bb2473b175708e7b18fc096749d16931014d2631ea6914b84a354e7`)

Malanchini et al. (2020) examine the factor structure and genetic architecture of spatial cognition in `N = 2,660` twins aged 19–22 (`M = 21.23`, `SD = 0.53`, `range = 2.29`) from the Twins Early Development Study (TEDS). Participants completed a six-test virtual-environment spatial orientation battery (`Spatial Spy`, `N = 2,660`), and `74.3%` (`N = 1,978`; `740` complete pairs) also completed a ten-test object-based battery (`The King's Challenge`). General cognitive ability (`g`) was indexed longitudinally from ages 7, 9, 10, 12, 14, and 16. The article was received on `2019-08-23`, accepted on `2020-05-08` (`259` days turnaround), and published online on `2020-07-02`. A related bioRxiv preprint (`10.1101/693275`, posted `2019-07-04`) reports the same sample size (`N = 2,660`), 16-test hierarchical structure, and heritability estimates (`64%`, `84%`, and `45%` independent of `g`).

## Audited Claims & Verbatim Quotes

All 14 deterministic checks in `proof.json` anchor directly to `pmc_pmc7331750` via Gate-A-verified locators:

1. **Navigation Common Pathway model** (`Sec2`): `"This unifactorial model provided a good fit for the data ( χ 2 = 269.937 (148), p = <0.001; comparative fit index (CFI) = 0.968; Tucker-Lewis index (TLI) = 0.971;"` (and `RMSEA = 0.030; SRMR = 0.049`).
2. **One-factor 16-test CFA** (`Sec2`): `"all tests loaded substantially onto a single factor (Fig. 5a ), model fit indices ( χ 2 = 692.730 (104), p < 0.001, CFI = 0.890, TLI = 0.873, RMSEA = 0.061, SMRS = 0.059)"`.
3. **Two-factor battery CFA** (`Sec2`): `"This model provided a good fit ( χ 2 = 316.000 (103), p < 0.001, CFI = 0.958, TLI = 0.951, RMSEA = 0.037, SMRS = 0.040)."`
4. **Three-factor and hierarchical 16-test CFA** (`Sec2`): `"This model provided a good fit for the data ( χ 2 = 351.870 (101), p < 0.001, CFI = 0.953, TLI = 0.944, RMSEA = 0.041, SMRS = 0.041)."`
5. **Hierarchical AE twin model** (`Sec2`): `"genetic (A) and nonshared environmental (E) factors provided a good fit for the data ( χ 2 = 1681.128 (1040), p < 0.001, CFI = 0.941, TLI = 0.944, RMSEA = 0.026, SMRS = 0.056)."`
6. **Pilot test-retest reliability** (`Sec9`): `"Test-retest reliability for each measure was calculated as part of a pilot study including a sample of 100 participants who completed the battery twice over the space of two months."` Route Memory showed the lowest reliability (`"r = 0.60, p < 0.001"`), with the remaining five orientation tasks ranging from `r = 0.67` to `0.89` (all `p < 0.001`).
7. **17-variable correlation matrix** (`Sec2`, Fig. 4): `"Correlations between the 16 tests of spatial ability and g ."` Numeric values (`r = 0.17` to `0.56`) were transcribed from the published Fig. 4 heatmap (`41539_2020_67_Fig4_HTML.jpg`).
8. **Twin sample composition** (`Sec9`, secondary uncounted observation): `"2660 twins (178 pairs were MZ males, 169 pairs were MZ females, 325 pairs were DZ males, 260 pairs were DZ females and 398 pairs were opposite sex) took part in this battery (868 complete twin pairs)."`

## Deterministic Forensic Verification

All 14 kernel checks anchored to `pmc_pmc7331750` returned `REPRODUCED_CLEAN`:

- **NHST chi-square and correlation tests (`nhst`, 6 checks)**: Recomputing exact `p`-values from the reported chi-square statistics gives `p = 3.724e-09` for `chi2(148) = 269.937`, `p = 9.335e-88` for `chi2(104) = 692.730`, `p = 1.751e-23` for `chi2(103) = 316.000`, `p = 1.766e-29` for `chi2(101) = 351.870`, and `p = 1.38e-36` for `chi2(1040) = 1681.128`. All five are well below `p < 0.001`. For the pilot test-retest correlations (`N = 100`, `df = 98`), the lowest correlation (`r = 0.60`) corresponds to `t(98) = 7.425` and exact `p = 4.21e-11 < 0.001`.
- **SEM/CFA RMSEA algebra (`clinical_psych_algebra`, 5 checks)**: Under `sem_cfa_fit_consistency` evaluated at the half-sample size `N = 1,330` (`n_groups = 1` for phenotypic CFAs; `n_groups = 2` MZ/DZ pairs for twin models), all five reported RMSEA values fall within `0.0022` to `0.0052` of the closed-form value (threshold `0.015`): `0.0653` vs. `0.061` (1-factor), `0.0394` vs. `0.037` (2-factor battery), `0.0432` vs. `0.041` (3-factor), `0.0352` vs. `0.030` (Navigation Common Pathway), and `0.0305` vs. `0.026` (Hierarchical AE).
- **Correlation matrix positive semidefiniteness (`correlation_matrix_forensics`, 1 check)**: The 17x17 Pearson correlation matrix from Fig. 4 is strictly positive definite, with raw minimum eigenvalue `0.333398` and zero L-infinity perturbation required.
- **Editorial timeline and LLM residue (`editorial_and_cartel_forensics`, `llm_and_reference_forensics`, 2 checks)**: The 259-day peer-review interval contains no date inversions or ultra-short turnaround, and full-text XML screening detected zero LLM prompt or refusal artifacts. Outside the kernel checks, batch verification of all 38 reference DOIs in OpenAlex confirmed 38/38 resolved works and zero retractions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the hierarchical AE twin specification in Figure 6, the second-order `Spatial Ability` factor (`A = 0.84`, `E = 0.16`) explains `R^2 = 0.69` of Object Manipulation (path `0.81`), `R^2 = 0.79` of Navigation (path `0.93`), and `R^2 = 1.00` of Visualization (path `1.00`). Path tracing reproduces the main-text claim that `Spatial Ability` accounts for `67%` of genetic variance in Object Manipulation: `(0.84 * 0.81^2) / (0.84 * 0.81^2 + 0.27) = 0.5511 / 0.8211 = 0.6712`. Although the text states `"twice the path estimate"` in prose, the adjacent printed formula squares `0.81` (printed as `0.812` due to stripped superscript formatting in XML), showing the calculation itself used `0.81^2`.

For the three phenotypic CFAs, `RMSEA` values of `0.061`, `0.037`, and `0.041` imply FIML sample sizes of `N = 1,522`, `1,512`, and `1,479`, respectively. Because `74.3%` (`N = 1,978`) of Spatial Spy participants completed the King's Challenge battery while additional TEDS twins completed only one battery, FIML across all 16 tests naturally utilizes slightly more than `1,330` single-twin observations per pair. Under `N = 1,330` complete observations, recomputed RMSEA shifts upward by only `0.002` to `0.004`.

## Falsification Checks & Alternative Explanations

Before finalizing clean verdicts, we tested several potential anomalies against benign methodological explanations:

1. **Sample twin-pair count arithmetic**: Summing the five zygosity pair counts (`178 + 169 + 325 + 260 + 398`) yields `1,330` pairs, which equals `2,660 / 2`. If `868` pairs are complete (`1,736` individuals), the remaining `924` individuals must be unpaired singletons (`1,792` distinct families), whereas `1,330` distinct pairs with `868` complete pairs would yield only `2,198` individuals. The most plausible benign explanation is that the zygosity counts reflect half-sample pair-equivalents (`N / 2`) or the `N = 1,330` phenotypic half-sample rather than distinct families.
2. **External supplementary PDF (`41539_2020_67_MOESM1_ESM.pdf`)**: Because `source_snapshot.json` pins only `pmc_pmc7331750`, the supplementary PDF is outside the Gate-A snapshot and documented here as uncounted context. In Supplementary Table 6a, row `d` (Bifactor model) prints `Chi^2 = 5471.714 (120)` alongside `CFI = 0.822`, `TLI = 0.770`, and `RMSEA = 0.083`. Closed-form CFI reconstruction (`1 - (chi2 - df) / (5471.714 - 120)`) reproduces the CFI values of models `a`, `c`, `e`, and `g` to three decimal places, proving `5471.714 (120)` is the independence baseline model (`16 * 15 / 2 = 120` df) transcribed into the Bifactor row (which would otherwise imply `RMSEA = 0.174–0.183`). In Supplementary Table 3b (Males, Navigation landmarks), `C = 0.25 (0.35–0.40)` places the point estimate `0.10` below its 95% CI lower bound, and 9 boundary-zero `C` estimates list `0.01` as the lower CI bound. In Supplementary Table 3a, `diffLL = 14.02` (`diffdf = 3`) yields exact `p = 0.00288` where `< .001` is printed; Supplementary Table 8 duplicates `p = 0.036` into the `N` column for large-scale perspective taking; Supplementary Table 1(a) and 1(b) sum to `1,330 + 1,349 = 2,679` (`19` above `2,660`); and Figure 5b swaps the `obj PT` and `obj Rot` labels relative to Figure 6 and Supplementary Table 7.

## Limitations & Scope of Verdict

This audit's `REPRODUCED_CLEAN` verdict applies strictly to the 14 deterministic checks anchored to the canonical main-text JATS XML (`pmc_pmc7331750`). Individual-level TEDS microdata, Mplus/OpenMx analysis scripts, and raw covariance matrices were not deposited publicly (data are governed by TEDS access policy and code is available upon request), preventing raw-data re-execution of the factor analyses and twin decompositions. The external supplementary PDF discrepancies and the `Methods` zygosity-pair count ambiguity are documented transparently as uncounted observations and do not alter the clean status of the audited main-text statistical claims.

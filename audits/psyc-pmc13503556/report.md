# Audit Report: The role of perceived burdensomeness and thwarted belongingness in suicide disclosure likelihood: a social network perspective.

- Work ID: `psyc-pmc13503556`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyt.2026.1877025`
- PMCID: `PMC13503556`
- Journal: Frontiers in psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc13503556` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13503556&retmode=xml` (SHA-256: `a1c87e780a3b14c8fcc7b11ee568de798e398151f007a36c23435b0d6bae005f`)

The target is a social network survey study published in Frontiers in Psychiatry. The Methods report a sample of N = 111 adults with an affective or psychotic disorder, with a mean age of 54.7 years and 78.2% women. Each participant described network structure, network quality, and support, and rated the likelihood of disclosing future suicidal thoughts to each network member. The paper contains four tables and one figure. This audit uses the JATS full text anchored above. The JATS metadata lists receipt on 2026-05-09, acceptance on 2026-07-24, and publication on 2026-08-11. The metadata contains no data deposit URL. One supplement file was located in the cache and was not retrieved or used.

## Audited Claims & Verbatim Quotes

The audited claims are the correlation coefficients and p-values printed in the Results text and in Tables 2 and 3. The Results state that perceived burdensomeness (PB) and thwarted belongingness (TB) were correlated with likelihood to disclose as "PB r = -.36, p <.001; TB r = -.50, p <.001", and that the depression-adjusted partial correlations were "PB r = -.25, p = .010; TB r = -.43, p <.001". Table 2 prints "Contact frequency r=-.20, p= .035*" and "Closeness r=-.25, p= .008*" in the PB column. Table 3 prints "Closeness r=.42, p< .001**" for the likelihood outcome. The Methods sentence describing the analysis is "Correlations evaluated relationships among social network features, perceived burdensomeness and thwarted belongingness, and likelihood to disclose future suicidal thoughts."

## Deterministic Forensic Verification

Each correlation was checked with the `nhst` kernel using test type r. The kernel computes t = |r| sqrt(df / (1 - r^2)) and a two-sided p from the Student t distribution. The stated sample is N = 111. Zero-order correlations use df = 109 (N - 2). The depression-adjusted partial correlations use df = 108 (N - 3), since one covariate is removed.

| Check | Source | Printed r | df | Printed p | Recomputed p | Result |
|---|---|---|---|---|---|---|
| chk-1 | Results, PB with likelihood | -.36 | 109 | <.001 | 0.000104 | consistent |
| chk-2 | Results, TB with likelihood | -.50 | 109 | <.001 | 2.31e-8 | consistent |
| chk-3 | Results, TB, depression-adjusted | -.43 | 108 | <.001 | 2.76e-6 | consistent |
| chk-4 | Table 2, PB, contact frequency | -.20 | 109 | .035 | 0.0353 | consistent at 3 decimals |
| chk-5 | Table 2, PB, closeness | -.25 | 109 | .008 | 0.00814 | consistent at 3 decimals |
| chk-6 | Table 3, closeness with likelihood | .42 | 109 | <.001 | 4.45e-6 | consistent |

The printed r and p values are copied from the paper. The recomputed p values are derived from the printed r and the stated N. No value was read off the figure image. Rounding bounds were computed by moving each printed r by plus or minus 0.005. Under that movement, chk-1 gives p between 8.2e-5 and 1.3e-4, chk-2 between 1.6e-8 and 3.3e-8, chk-3 between 2.0e-6 and 3.7e-6, chk-4 between 0.0309 and 0.0403, chk-5 between 0.0069 and 0.0096, and chk-6 between 3.3e-6 and 5.9e-6. For chk-4 and chk-5, the printed three-decimal p matches at the printed r, but the rounding range of r alone is wider than the printed p.

Not counted, partial correlation PB: the depression-adjusted correlation for PB printed as r = -.25, p = .010 recomputes to p = 0.00844 at df 108. The printed .010 is reached only when r is at the small-magnitude edge of its rounding interval, near -.245, where p = 0.0099. This value was left out of the verdict. It is not a defect claim, because the paper describes the adjustment only as partial correlations adjusted for depression, so the method cannot be confirmed.

Not counted, Table 1 denominators: the percentages imply several denominators. Gender 23 (20.9%) and race 75 (68.2%) imply a denominator of 110, while 23/111 = 20.7%. Current suicidal ideation 42 (37.8%) and past suicidal ideation 93 (83.8%) imply 111. Past suicide attempt 32 (30.5%) implies 105, and the primary diagnosis 63 (63.0%) implies 100. The Results and Methods text reports no missing-data counts, so the paper does not explain these denominators. Item-level missingness is a plausible benign explanation, so this was not counted as a defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual here is the sample size. Each check was recomputed at smaller N to see which printed values depend on N = 111. At N = 110 (df 108), chk-4 recomputes to 0.0362, which prints as .036 rather than the printed .035. chk-5 recomputes to 0.00844 at N = 110, which still prints as .008. At N = 105 (df 103), chk-4 gives 0.0408 and chk-5 gives 0.0101, so both differ from their printed values. chk-1, chk-2, chk-3, and chk-6 remain below their printed bounds at every N tested. The printed Table 2 p-value for contact frequency therefore matches the stated N = 111, and that match is sensitive to N. The printed values for the other five checks are not sensitive to the N values tested.

A one-tailed reading is ruled out for chk-4. Its one-tailed p would be 0.0177, which does not match the printed .035. Two-tailed tests are therefore the only reading that reproduces the printed value.

## Falsification Checks & Alternative Explanations

Each check carries the Methods sentence describing the correlation analysis as its methods quote. Three alternative explanations were considered.

First, correlations could have been computed on pairwise subsamples smaller than 111. Table 1 denominators suggest item-level missingness. The sensitivity results show that chk-4 would not reproduce at N = 110, and chk-5 would not reproduce at N = 105. The pairwise N used for Tables 2 and 3 is not reported, so this explanation is not excluded for those tables.

Second, the depression-adjusted correlations could have been estimated by a method other than the Pearson partial formula, such as a multilevel model. The Methods describe only correlations and multilevel mediation models. This would explain why the adjusted PB value in the Results is not reproduced at the printed r, which is the uncounted item above.

Third, the Table 1 denominators could reflect a different analytic sample for each variable. This is the most likely benign explanation for the differing denominators, and it is consistent with the sensitivity results above.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six correlation statistics from the Results text and Tables 2 and 3. It assumes N = 111 and two-tailed tests. It does not cover the multilevel mediation path coefficients in Table 4, which were not recomputed. It does not cover the Supplementary path coefficients referenced in the Table 4 footnotes, because the located supplement was not retrieved. It does not evaluate raw survey data, which were not found in the metadata, or the study design, measurement instruments, or causal interpretation. The uncounted partial-correlation value and the Table 1 denominators are reported above as discrepancies and are not defect claims.

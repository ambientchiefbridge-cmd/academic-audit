# Audit Report: Medical mistrust and COVID-19 vaccine attitudes and behavior: Findings from a population-based cohort study in Michigan.

- Work ID: `appl-pmc11700294`
- Track: `applied-econ`
- DOI: `10.1016/j.jvacx.2024.100600`
- PMCID: `PMC11700294`
- Journal: Vaccine: X

## Target Work & Canonical Source Anchors

- `pmc_pmc11700294` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11700294&retmode=xml` (SHA-256: `f7186e86a0a7cd4b51c2f35e35ee6daa864cf4cf34af73260ee6a7142b6abb3f`)

The target is a cohort report in Vaccine: X by a Michigan research group, published 2024-12-10 according to the JATS metadata. It uses a population-based sample of Michigan adults with PCR-confirmed SARS-CoV-2 infection from the Michigan COVID-19 Recovery Surveillance Study, 2020 to 2023. The cross-sectional attitudes model uses n = 3865 at baseline. The prospective uptake model uses n = 3741 at follow-up. The JATS editorial metadata give received 2024-04-03, accepted 2024-12-09 and published 2024-12-10. The cached XML contains five tables and no figures, so every value audited here is printed in a table or in the abstract. No figure image was read. The article prints no trial registration identifier. Precheck found no retraction, correction or external scrutiny flag for the target. The reference-level retraction screen returned HTTP 429 and checked zero references, so that screen is incomplete. The article lists one supplementary file. It was not retrieved into the cache and was not read.

## Audited Claims & Verbatim Quotes

The audit covered the printed risk ratios and confidence intervals that the abstract and Tables 3 to 5 report. Each sealed row is a ratio with a printed 95% confidence interval. The verbatim table text below is taken from the JATS XML through the quote extraction tool.

- Table 3, unadjusted and adjusted uptake risk ratios: `Medical Mistrust Index (range: 1-4) -0.71*** -0.64*** 0.81*** 0.83*** (-0.78, -0.63) (-0.71, -0.56) (0.78, 0.84) (0.80, 0.86)`
- Table 4, vaccines-available stratum: `Medical Mistrust Index (range: 1-4) 0.93* 0.94† 0.55*** 0.52*** (0.87, 0.99) (0.89, 1.00) (0.44, 0.70) (0.41, 0.67)`
- Table 5, race and ethnicity strata: `Medical Mistrust Index 0.95 0.80*** 0.99 0.88* (0.80, 1.11) (0.77, 0.83) (0.89, 1.10) (0.79, 0.98)`
- Abstract: "adjusted risk ratio: 0.83, 95 % CI: 0.80, 0.86"

Every printed value in these claims is read from the table or abstract text. No value was taken from a figure.

## Deterministic Forensic Verification

Rows run: five log-scale confidence interval midpoint checks (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Rows sealed: five. All five are sealed as REPRODUCED_CLEAN. No check failed. The verdict is limited to these ratio intervals.

The derived values below were computed from the printed bounds. The geometric midpoint of a symmetric Wald interval on the log scale is the square root of the product of its bounds. The Wald p-value is derived from the interval width and is not a printed value.

| Check | Printed RR (95% CI) | Derived geometric midpoint | Difference from printed RR | Derived z | Geometric-midpoint range over rounding bounds |
| --- | --- | --- | --- | --- | --- |
| chk-1, Table 3 unadjusted uptake | 0.81 (0.78, 0.84) | 0.8094 | -0.0006 | -11.15 | 0.8044 to 0.8144 |
| chk-2, Table 3 adjusted uptake | 0.83 (0.80, 0.86) | 0.8295 | -0.0005 | -10.10 | 0.8245 to 0.8345 |
| chk-3, Table 5 NH White uptake | 0.80 (0.77, 0.83) | 0.7994 | -0.0006 | -11.66 | 0.7944 to 0.8044 |
| chk-4, Table 4 vaccines available, adjusted | 0.52 (0.41, 0.67) | 0.5241 | +0.0041 | -5.22 | 0.5190 to 0.5293 |
| chk-5, Table 5 Hispanic uptake | 0.95 (0.80, 1.11) | 0.9423 | -0.0077 | -0.61 | 0.9373 to 0.9474 |

Rows 1 to 4 agree with their printed values across the full rounding range. Row 5 agrees only at the outer edge of that range. Its printed 0.95 needs both printed bounds to sit near the far end of their rounding intervals. The gap of 0.0077 is below the kernel tolerance of two half-units at two decimals, which is 0.01, so the kernel was run on it as a sealed row.

Rows examined but not sealed, with reasons:

- Table 3 linear coefficients for positive vaccine attitudes (unadjusted -0.71 and adjusted -0.64). The printed CI midpoints are -0.705 and -0.635, which round to the printed values. The article prints no standard error, t statistic or p-value for these coefficients, and the significance stars cannot be bound to a numeric p-value. CI containment alone is not substantive, so these rows were not sealed.
- Table 3 adjusted attitudes coefficient for ages 55 to 64, printed as -0.30** with CI (-0.45, -0.14). The derived Wald z is -3.79 and the derived p is about 0.00015. The table footnote defines *** as p < 0.001 and ** as p < 0.01. The printed star is therefore one level below the three-star threshold. The footnote thresholds are one-sided, and this p-value also satisfies p < 0.01, so no numeric p is printed that a kernel can bind. This is recorded as a star-labeling observation and not as a sealed discrepancy.
- Table 4 vaccines-unavailable stratum (n = 943), adjusted MMI ratio 0.94 with printed dagger, CI (0.89, 1.00). The derived Wald p is 0.037 at the printed values. Across the rounding bounds it ranges from 0.013 to 0.081. The dagger requires 0.05 or more and below 0.10, which is possible within the bounds but cannot be settled from the printed values.
- Table 3 Hispanic uptake ratio 1.10 with dagger, CI (1.00, 1.22). The derived p is 0.060, with a range of 0.039 to 0.087 across the rounding bounds, which is consistent with the dagger.
- Table 2 two-group rows. For sex at follow-up, the printed means are 1.87 (0.02) and 1.89 (0.01). The derived difference is -0.02, t is -0.89 and p is 0.37, against a printed p of 0.339. Across the rounding bounds the derived p ranges from 0.18 to 0.65, so the printed value is consistent. The baseline sex row (p = 0.930) and the vaccination uptake row (printed p < 0.001, derived t = -10.4) are also consistent. These rows were not sealed because the standard-error estimator for weighted means is not stated.
- Table 2 multi-category p-values (age, race and ethnicity, education, income, insurance, comorbidity, severity). The footnote says t-tests of subgroup means were used, but it does not state the omnibus test for a variable with more than two levels, so these rows are not deterministic.
- Table 1 and Table 2 are weighted means and percentages. Subgroup conservation checks are not applied to survey-weighted means. The baseline race and ethnicity percentages sum to 100.1 and the follow-up column sums to 100.0, which is within the rounding tolerance of four one-decimal cells. Table 1 prints no counts, so no count reconciliation was possible.
- Table 5 subgroup sizes. The four baseline strata sum to 3865 and the four follow-up strata sum to 3741, matching the printed totals. These are count-only sums, which are not substantive.
- Table 4 subgroup sizes of 943 and 800 have no printed total to reconcile against.

Row counts. Rows run: five sealed kernel checks plus the hand-derived rows listed above. Rows sealed: five. Rows that miss their printed value: none. Rows that sit near a threshold: the Table 5 Hispanic ratio (row 5), the Table 4 unvaccinated 0.94 dagger row, and the Table 3 55 to 64 age star row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three stages: the canonical JATS table text, the log-scale midpoint kernel check, and the verdict. For the five sealed rows, the printed ratio and the derived geometric midpoint differ by no more than 0.0077. Under the kernel tolerance of two half-units at two decimals (0.01), no row flags. The value that would reproduce the printed Hispanic ratio exactly is 0.95, which requires both printed bounds to sit near the outer edge of their rounding intervals. A printed ratio of 0.94 would reproduce the derived midpoint of 0.9423 more closely. Neither value changes the sign or the direction of the reported association, because all five intervals lie entirely on one side of 1.00 except the Hispanic interval, which contains 1.00 and is not sealed as an effect claim.

The sensitivity question is whether a different interval method would change these midpoints. The abstract states that the uptake model is a modified Poisson regression with robust standard errors. Robust Poisson intervals are usually computed on the log scale and are symmetric there, so the geometric midpoint identity applies. If the authors used an asymmetric or bootstrap interval, the midpoint identity would not hold, and the five sealed rows would need to be rerun under that method. The article does not state which interval method was used for the ratios in Tables 3 to 5, so this possibility is recorded as an assumption.

## Falsification Checks & Alternative Explanations

The required falsification field for each sealed row is a methods quote. The abstract text states the uptake model: "modified Poisson regression with robust standard errors to estimate prospective associations between MMI and vaccination uptake." That statement supports the symmetric log-scale interval assumption used by the kernel.

Benign alternatives considered. First, rounding of printed values to two decimals can move a midpoint by up to half a unit. The rounding-bound ranges in the table above show that rows 1 to 4 are inside the range and row 5 is inside it only at its edge. Second, a different denominator or weighting does not change the arithmetic of a printed interval, because the check uses only the printed ratio and bounds. Third, the Hispanic stratum has 184 follow-up participants and 221 baseline participants. The article reports no asymmetric interval method, so the symmetric log-scale check was applied as written.

Two alternatives could not be tested. The Table 5 footnotes list covariates for the attitudes model only, so the adjustment set for the stratified uptake ratios is not stated. The supplementary file was not read, so any analysis detail placed there is outside this audit.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five printed ratio intervals whose midpoints were recomputed from the printed bounds. It does not cover the regression coefficients in Table 3, whose standard errors are not printed. It does not cover the Table 2 multi-category p-values, the omnibus tests, or any conservation identity on survey-weighted means. The supplementary file was not read. The reference-level retraction screen was incomplete because of an HTTP 429 response, so the citation status of the references was not checked. The audit does not assess the study design, the measurement of medical mistrust, the choice of covariates, or whether the associations are causal. The verdict describes only whether the printed ratio intervals are arithmetically consistent at their printed precision.

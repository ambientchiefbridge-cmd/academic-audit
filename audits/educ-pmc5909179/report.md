# Audit Report: A Linear Empirical Model of Self-Regulation on Flourishing, Health, Procrastination, and Achievement, Among University Students

- Work ID: `educ-pmc5909179`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2018.00536`
- PMCID: `PMC5909179`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5909179` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5909179&retmode=xml` (SHA-256: `01d8d81ef4240828b99902064aa598cc84d0deccff96b511a17a8eff1546ce71`)

The study is a cross-sectional survey of 363 college students in Bogota, Colombia (101 men and 262 women), published in 2018. It measured self-regulation, flourishing, a health inventory, procrastination and reasons to procrastinate, and a self-reported academic performance item. The analysis uses bivariate Pearson correlations (Table 2), a confirmatory factor model and a structural equation model with standardized paths (Tables 3 to 5). Model 2 is the paper's definitive model. The full text was taken from the JATS XML cached for this audit. The supplementary material and the original publisher PDF were not retrieved.

## Audited Claims & Verbatim Quotes

Four claims in the Results text were compared with printed table values. Each is sealed as a `claim_consistency` check with `matched` mode in `proof.json`.

1. Bivariate correlation of self-regulation and health. The Results text states: "significant association between self-regulation (SR), flourishing (FL) (0.390), and health (0.435) on both the physical (0.367) and psychological (0.361) components (See Table 2 )." Table 2 prints 0.453 in the HEAL row, SR column. The other three values in the sentence match Table 2.
2. Standardized direct effect of age on academic performance. The Results text states: "negatively and significantly relationship with the latent variable academic performance (PERF) (-0.13)." Table 4 prints -0.584 in the PERF row, Age column. The bivariate correlation of age and performance in Table 2 is -0.133.
3. Standardized indirect effect of self-regulation on dedication. The Results text states: "self-regulation (SR) was a significant positive predictor (0.222) of dedication , (0.199) average and (0.161) planning." Table 5 prints 0.123 in the DEDICATION row, SR column, and 0.199 in the AVERAGE row.
4. Bivariate correlation of flourishing and psychological health. The Results text states: "flourishing (FL) showed to be significantly associated with health (0.421) (both components, 0.458, and 0.421)". Table 2 prints 0.458 in the physical health row and 0.231 in the PSYC row, FL column.

The text values for the remaining paths from Table 4 and the indirect effects from Table 5 reproduce at the precision printed in the text.

## Deterministic Forensic Verification

Kernel runs. The five starred correlations in Table 2 were run through the `nhst` r-test with df = 361 (N = 363 minus 2). All five pass: r = 0.129 gives p = 0.01391 (printed *), r = 0.116 gives p = 0.02711 (printed *), r = -0.103 gives p = 0.04989 (printed *), r = 0.149 gives p = 0.00444 (printed **), and r = -0.133 gives p = 0.01120 (printed *). The r = -0.103 value sits at the boundary: with the printed rounding of r (plus or minus 0.0005), p lies between 0.04879 and 0.05102, so the star cannot be confirmed or rejected at the printed precision. The kernel reports it as reproduced.

The SEM RMSEA check (`clinical_psych_algebra`, `sem_cfa_fit_consistency`) was run on both models. Table 3 prints chi-square values with a decimal comma (588,606 and 563,884), which were read as 588.606 and 563.884. For Model 1 (df 218), the recomputed RMSEA is 0.06853 with N - 1 and 0.06843 with N; the printed value is 0.078. For Model 2 (df 220), the recomputed RMSEA is 0.06571 with N - 1 and 0.06562 with N; the printed value is 0.060. The kernel's own materiality threshold is 0.015, and neither difference exceeds it, so both runs report REPRODUCED_CLEAN and neither is sealed. The Model 1 difference is the larger one, but Model 1 is not the paper's definitive model.

Claim comparisons. The four matched comparisons above were run through the kernel and fail. Each compares two printed values for the same quantity. The combined half-unit tolerance is 0.001 for the correlation, 0.0055 for the age path at two decimals, and 0.001 for the indirect effect and for the second correlation. The gaps are 0.018, 0.454, 0.099 and 0.190 respectively.

Product check on Table 5. The paper states that an indirect effect is the product of two effects. Using the printed performance path SR to PERF of 0.403, the loadings in Table 4 imply SR to DEDICATION = 0.403 x 0.495 = 0.199 (derived; range 0.199 to 0.200) and SR to AVERAGE = 0.403 x 0.306 = 0.123 (derived; range 0.123 to 0.124). The PROCR column of the same Table 5 agrees with those loadings: PRO to PERF of -0.630 times 0.495 gives -0.312 for DEDICATION against printed -0.311, and times 0.306 gives -0.193 for AVERAGE against printed -0.193. The SR column values for DEDICATION and AVERAGE in Table 5 therefore appear to be exchanged relative to those loadings. This is a reading of the printed values, not a statement about how the authors produced them.

Other products that reproduce. SR to HEALTH through FL: 0.448 x 0.495 = 0.2218 (printed 0.222). SR to PHY: (0.533 + 0.2218) x 0.634 = 0.4785 (printed 0.479). SR to PSYC: (0.533 + 0.2218) x 0.451 = 0.3404 (printed 0.340). FL to PHY: 0.495 x 0.634 = 0.3138 (printed 0.314). FL to PSYC: 0.495 x 0.451 = 0.2232 (printed 0.223). SR to PLANIFICATION: 0.403 x 0.400 = 0.1612 (printed 0.161). SR to PERF through PRO: -0.639 x -0.630 = 0.4026 (printed 0.403).

Counts in the participant description. Sex (101 and 262), program (249, 39, 37, 27, 11), year (127, 106, 96, 24, 10), day and night study (290 and 73), dedication (265 and 98) and university (217 and 146) each sum to 363. The printed percentages reproduce to their printed decimals. These were recomputed by hand and passed. They are not counted as sealed checks.

Rows run and counts. Kernel runs: 5 nhst r-tests (5 reproduced), 2 RMSEA runs (2 reproduced), 4 matched comparisons (4 mismatches, all sealed). Hand recomputations: every text value that quotes Table 2, 4 or 5, and the 6 participant count splits (sex, program, year, day or night, dedication, university). Sealed checks: 4, all CLAIM_CONSISTENCY_MISMATCH.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the correlation, the text value would match Table 2 only if it read between 0.4525 and 0.4535. For the age path, the text value would match Table 4 only if it read between -0.5845 and -0.5835 at three decimals, which is far from the printed -0.13. For flourishing and psychological health, the text value would match only at 0.231. For the indirect effect, the text value would match Table 5 only if it read 0.123 (within 0.001), and it would match the product of the printed coefficients only at 0.199 (for dedication) or 0.123 (for average).

The sign and significance statements in the text are unchanged under the printed table values. Both correlations remain positive and significant at p below 0.001, although the one between flourishing and psychological health is about half as large in the table. The age path remains negative and significant in both the text and the table. The dedication indirect effect remains positive under either value. The paper's stated hypotheses concern self-regulation with flourishing, health and procrastination, and procrastination with performance. The Table 2 and Table 4 values for those relationships reproduce at the text precision, so the four sealed values do not change the direction of any hypothesis.

The pattern is a text-to-table mismatch in two correlations, one path and one indirect effect. The product check suggests that the two Table 5 SR values for dedication and average were swapped, which is a table-labelling question that the paper does not address.

## Falsification Checks & Alternative Explanations

Correlation (0.435 against 0.453). The two values describe the same pair of variables in the same 363 students, and the text cites Table 2 as its source. A different health measure or a different sample is not named anywhere in the sentence or the Methods. The gap is 18 times the tolerance, and the two values differ by exchanging two digits. The correlation is significant under either value, so the inference does not change.

Age path (-0.13 against -0.584). The text value equals the bivariate correlation of -0.133 from Table 2 rounded to two decimals. That suggests the sentence may have quoted the bivariate figure rather than the path. The rerun with -0.133 in place of -0.13 still differs from Table 4 by 0.451. The table value also cannot be confirmed from the printed correlations, because the structural coefficients are model-implied. The check therefore compares the text with the table and does not assert which one is correct.

Dedication indirect effect (0.222 against 0.123). The text value equals the printed indirect effect of self-regulation on health, so the sentence may have repeated that value. If the DEDICATION and AVERAGE rows of Table 5 were exchanged, the dedication value would be 0.199, which still differs from 0.222 by 0.023. Under every reading of the printed values, the text and the table disagree for this quantity.

Flourishing and psychological health (0.421 against 0.231). The sentence says "both components", and the preceding sentence lists the components as physical and then psychological. The first value, 0.458, is the physical row of Table 2. The second equals the total-health correlation printed just before the bracket, so the total may have been repeated. No reading of the bracket as two components gives 0.421 in Table 2.

Checks not sealed. The kernel's RMSEA threshold of 0.015 was not exceeded for either model. The starred correlation -0.103 sits at the 0.05 boundary and reproduces. The Table 2 note says that all correlations without a star are significant at p < 0.001. At N = 363, six unstarred values do not reach that level (derived): 0.142 (p = 0.0067), -0.162 (0.0020), 0.167 (0.0014), -0.168 (0.0013), -0.170 (0.0011) and -0.127 (0.0155). The paper prints no degrees of freedom for these tests, so the kernel inputs cannot be bound to the source and the rows are not sealed. In Table 3, Model 2 prints RFI 0.955 above NFI 0.952. By definition RFI is below NFI whenever the null model has more degrees of freedom than the fitted model; no kernel mode tests these indices, so this is also unsealed.

Other items not sealed and the reason. Table 5 prints -0.78 for REBELLION in the PERF column with two decimals, while the other values in that column have three; the product of the printed age path and loading, -0.132 x 0.591 = -0.078 (derived), suggests a missing zero, but the column is headed PERF and no kernel check compares a cell with a product, so it is unsealed. Table 5 prints -0.067 and -0.048 in the PROCR column for the physical and psychological health rows. These imply a PRO to HEALTH total of about -0.106 (derived), which Table 4 does not print, so the rows cannot be reproduced from the printed paths. The age groups in the Design paragraph (18 to 24 and 25 to 41) do not cover the reported range of 16 to 53, and no counts by group are printed, so they are not testable. The text's flourishing-to-health rounding of 0.495 as 0.49 is within the printed rounding tolerance and is not a finding.

## Limitations & Scope of Verdict

The audit covers the text, Tables 1 to 5 and the Figure 1 caption as cached from the JATS XML. Figure 1 was not read as an image. The supplementary material and the original publisher PDF were not retrieved. Raw data and analysis scripts are not available, so the structural coefficients cannot be recomputed from data. The deterministic checks use only printed statistics: the r-test for the starred correlations, the closed-form RMSEA, and matched comparisons of values printed in two places. The verdict is limited to those printed values. The four sealed mismatches concern two correlations, one structural path and one indirect effect. They are inconsistencies between places in the paper, and the audit does not determine which printed value is correct. None of them reverses the sign of a relationship named in the hypotheses.

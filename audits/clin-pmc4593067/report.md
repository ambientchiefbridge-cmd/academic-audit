# Audit Report: Marked gender differences in progression of mild cognitive impairment over 8 years

- Work ID: `clin-pmc4593067`
- Track: `clinical-trials` (ADNI-1 mild cognitive impairment cohort)
- DOI: `10.1016/j.trci.2015.07.001`
- PMCID: `PMC4593067`
- Journal: Alzheimer's & Dementia (New York, N.Y.), 2015

## Target Work & Canonical Source Anchors

The target is a secondary analysis of 398 adults with mild cognitive impairment (141 female, 257 male) from the Alzheimer's Disease Neuroimaging Initiative-1 (ADNI-1), followed for up to eight years. It reports mixed-effects models of change in ADAS-Cog and CDR-SB, with terms for sex, APOE epsilon-4 allele count, baseline cognition, age, education and curvature over time. The canonical source is the PMC JATS XML for PMC4593067, cached as `PMC4593067_fullText.xml`. Its SHA-256 is recorded in `source_snapshot.json`. The article prints four tables: Table 1 (baseline characteristics by sex with P values), Table 2 (mixed-effects model for ADAS-Cog rate of change), Table 3 (standard deviations of subject-specific slopes and curvatures), and Table 4 (the same model for CDR-SB). The trial registration cited is ADNI, NCT00106899; the cached registry record was not compared with any outcome statement, because the paper makes none. The cached record contains no supplement. The figures (median change plots) were not read as data.

## Audited Claims & Verbatim Quotes

The sample claims were checked first. The Methods state "398 MCI subjects (141 females and 257 males)". Table 1 prints n = 257 for males and n = 141 for females, which sum to 398 (derived).

The main results claim is that women progressed faster on ADAS-Cog and CDR-SB. The Results state:

> "Quadratic fit for change over time was significant for both ADAS-Cog (P = .001) and CDR-SB (P = .004), and the additional acceleration in women was 100% for ADAS-Cog and 143% for CDR-SB."

The Table 2 and Table 4 printed coefficients were checked against their standard errors and t-values, row by row. The Results P values for the quadratic terms (.001 and .004) match Table 2 and Table 4 baseline-curvature rows (.001 and .004).

The APOE statement in the Methods is:

> "APOE allele genotyping of all subjects was executed using DNA extracted from peripheral blood cells"

and the sample statement is:

> "In total, 398 MCI subjects from ADNI-1 were included."

The Table 1 APOE row prints 41.24% for males and 41.84% for females.

The Results give the ADAS-Cog acceleration a second time, with a different value:

> "Female gender contributed an additional 95.7% to baseline curvature."

They also state "The annual change in women was 0.91 CDR-SB points versus 0.59 points in men."

## Deterministic Forensic Verification

Three checks record discrepancies.

1. ADAS-Cog acceleration in women (`chk-cc-adas-acceleration`). The Abstract prints 100% and the Results print 95.7% for the same quantity. Table 2 gives 0.090/0.094 = 95.7% (derived), which supports the Results.
2. Annual CDR-SB change in women (`chk-cc-cdrsb-annual-change-women`). The Results print 0.91. Table 4 gives 0.595 + 0.325 = 0.920 (derived). The same sum for ADAS-Cog, 1.519 + 1.179 = 2.698, matches the printed 2.7.
3. Male APOE share (`chk-grim-apoe-male`). Table 1 prints 41.24% with n = 257. 106 of 257 is 41.245%, which prints as 41.25, and no other count is closer (derived).

Rows run: all 22 coefficient rows of Table 2 and Table 4 (11 each). Each row was checked as a regression_consistency check with the printed coefficient, standard error and t-value. For each row, the printed t-value lies within the range that the printed coefficient and standard error allow under their printed rounding (derived). All 22 checks reproduce. The checks are substantive because each row prints its standard error and t-value.

Coefficient checks sealed: 22 (`chk-tbl2-*` and `chk-tbl4-*`), all REPRODUCED_CLEAN. Each names the Methods quote "a mixed-effects model was used to model the effect of gender on cognitive decline" as its methods quote.

Table 1 count and mean checks: the sex split sums to 398 (derived). Age and education P values of .03 are consistent with a two-sample t-test under either a pooled or a Welch variance assumption (derived). The MMSE P value of .19 is inside the rounding range of the printed means and SDs (derived range roughly .16-.20). The test form is not stated, so these were not sealed as checks.

Table 2 and Table 4 P values: the printed P values agree with normal-reference two-sided P values to rounding (derived). The degrees of freedom of the mixed-effects model are not printed, so these were not sealed.

Table 3 gives standard deviations with no n or test, so no kernel applies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The male APOE percentage would be 41.25% if the count is 106, which changes only the last printed digit. The annual CDR-SB change in women would be 0.92, a difference of 0.01 points per year.

The Abstract's ADAS-Cog figure would be 96% at whole-percent precision, 4.3 points below the printed 100% in the Results' own terms. The CDR-SB figure of 143% matches 0.033/0.023 = 143.5% (derived; range 138-149%). The printed coefficients give a range of 94.7-96.8% for ADAS-Cog, so rounding of the coefficients does not reach 100%.

None of the three changes the sign or size of a printed coefficient.

## Falsification Checks & Alternative Explanations

Falsification of the 22 sealed checks: each row was rerun under the two alternatives the paper leaves open, namely the printed coefficient with the lower and upper rounding bounds of its standard error and the t-value taken as the reported value. In all 22 rows the printed t-value remains inside the resulting range. No alternative changes a check outcome.

The methods quote required for REPRODUCED_CLEAN is the Methods sentence stating that a mixed-effects model was used to model the effect of gender on cognitive decline, with covariates. It states the model type, which is the model the checks reproduce.

Falsification of the three discrepancies:
1. ADAS-Cog acceleration. A different model was considered as the source of 100%. The Abstract and Results print the same 143% for CDR-SB, so both sentences report the same pair of ratios. The Abstract may have rounded 95.7 loosely, but it does not mark the value as approximate.
2. Annual CDR-SB change. Rounding of the coefficients allows a sum from 0.919 to 0.921, which rounds to 0.92. Truncation would give 0.91 and also explains the printed 0.59 for men (0.595), but the ADAS-Cog value of 2.7 is rounded, not truncated.
3. Male APOE share. Truncation of 41.245 gives 41.24, which is a plausible explanation. The female 41.84% (59 of 141, 41.844%) fits rounding and truncation alike. The Methods state that all subjects were genotyped, so a smaller denominator is not indicated.

Not sealed, with reasons:
1. Table 1 P values for age, education and MMSE: the test form is not stated. The printed values agree with the derived ranges to rounding.
2. Table 2 and Table 4 P values: the degrees of freedom are not printed. The normal reference agrees to rounding.
3. The Abstract gives P = .001 for the faster ADAS-Cog progression in women, and Table 2 and the Results give "<.001" for the female effect. A P value just below .001 may round to .001, so this was not counted.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML and the printed tables and sentences in it. The PDF was not compared with the XML. No supplement was present in the cache. The ADNI microdata were not accessed, and no model was refitted. The sealed checks test internal consistency of printed coefficients, standard errors and t-values, which is a necessary but not sufficient test of the model. They do not test whether the model is specified correctly, whether the covariates are the right ones, or whether the APOE and curvature terms are estimated without bias.

The verdict is FINDING_CONFIRMED because three printed values do not match the paper's own counts, coefficients or text. The headline impact is recorded as does_not_affect_headline: the female effects on rate and curvature keep their printed signs and sizes, and Table 2 supports the smaller acceleration figure.

Counts: 25 checks run, 25 sealed. 22 reproduce and 3 record discrepancies.

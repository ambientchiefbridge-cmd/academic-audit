# Audit Report: Temporal trends and disparities of population attributable fractions of modifiable risk factors for dementia in China

- Work ID: `nutr-pmc11170192`
- Track: `nutrition-epi`
- DOI: `10.1016/j.lanwpc.2024.101106`
- PMCID: `PMC11170192`
- Journal: The Lancet regional health. Western Pacific

## Target Work & Canonical Source Anchors

- `pmc_pmc11170192` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11170192&retmode=xml` (SHA-256: `1730ebe6aad4c0c096788ef6986a3eaa217859c60037d8e22433f25f1fac943b`)

The target is a 2024 time-series study in The Lancet Regional Health Western Pacific. It uses the China Health and Retirement Longitudinal Study (CHARLS), covering 75,214 person-waves from survey waves 2011, 2013, 2015 and 2018. It estimates population attributable fractions (PAFs) for 12 modifiable risk factors for new-onset dementia, using the Lancet Commission framework, and reports trends by sex, socio-economic status and rural-urban location. Table 1 gives the risk-factor definitions. Table 2 gives counts and percentages by wave, with chi-square p-values, for the socio-demographic factors and the modifiable risk factors.

Precheck (`desk.py precheck`) found two tables, nine figures and one supplement, with no retracted references, no trial registration identifiers and no prior scrutiny notices. The citation integrity lookup returned HTTP 400, so the reference list was not checked. The JATS source contains no middle-dot decimals, so the middle-dot release rule does not apply. The flattened JATS shows some symbols as a question mark (for example, the age threshold in Table 2 appears in the flattened text as a symbol that the quote tool renders as a greater-than-or-equal sign). The quotes in the proof are copied from verified tool output.

Every number in this report is one of three kinds. Printed values are copied from Table 2 or the text. Derived values are computed from printed values. No value was read from a figure image, and no supplementary file was used.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Table 2, the wave totals that the text reports (75,214 person-waves), and the chi-square test that the Table 2 footnote names. The table quotes below are the rows that carry the printed counts. The footnote states that the socio-demographic factors and the unweighted modifiable risk factors are presented as counts with percentages, and that the p-values come from the chi-square test. That footnote is the methods basis for the checks. The main-text PAF estimates were not audited, because their inputs are not printed in the main text.

## Deterministic Forensic Verification

Kernel checks run: five. Kernel checks sealed: five. All five returned REPRODUCED_CLEAN.

1. Table 2 wave totals partition the sample: 16,207 + 18,356 + 20,878 + 19,773 = 75,214. Result: consistent, difference 0.
2. Table 2 wealth quintiles, 2011: 3329 + 3295 + 3188 + 2976 + 3419 = 16,207. Result: consistent, difference 0.
3. Table 2 wealth quintiles, 2018: 4763 + 3290 + 3937 + 3834 + 3949 = 19,773. Result: consistent, difference 0.
4. Table 2 Age (>=65) by wave: 3788 + 5272 + 6231 + 7401 = 22,692. Result: consistent, difference 0.
5. Table 2 Physical inactivity by wave: 2923 + 3028 + 4967 + 11,363 = 22,281. Result: consistent, difference 0.

Sibling run, required before counting any conservation check. I ran the same check on every row of Table 2. For each of the 20 binary rows, the four wave counts sum to the printed All column, with differences of 0 in all 20 cases. Every printed percentage reproduces at one decimal as count divided by the wave denominator (or the All denominator for the All column). The four wave wealth partitions each sum to their wave total, and the printed quintile percentages reproduce. No sibling check failed, so no failure list is needed. The five sealed checks above are a subset of this run. The sibling run was done by hand. Only the five listed rows are sealed as separate kernel checks.

Hand-checked, not sealed. I recomputed the Table 2 chi-square p-values for three rows. I used an unweighted Pearson chi-square with no continuity correction, across the four waves. Sex (female) gives p = 0.31750, which rounds to the printed 0.318. This row is at the rounding boundary and passes by 0.0000045, so it is listed as near threshold. Urban gives p = 0.40763, which rounds to the printed 0.408. Low education gives p = 0.46186, which rounds to the printed 0.462. For the remaining rows, the printed p-values are <0.001 and the recomputed values are far below that. These p-values were not sealed. The contingency kernel needs every derived cell bound to a printed token, and the wave totals appear with thousands separators that the binding rule cannot subtract.

Hand-checked trend intervals, not counted. For 11 printed APC estimates with symmetric 95% CIs in the Results text, the CI midpoint matches the printed APC within printed rounding. These are CI containment checks only, which are not substantive, so they are not counted.

Discrepancies seen but not counted. Each item has a reason.

A. Missing data. The Methods state that missing values range up to 23.5% for wealth status. Table 2 has no missing category, and the wealth quintiles sum exactly to each wave total. The printed table does not say whether it uses the original or the imputed data. Both readings reconcile arithmetically, so this was not counted.

B. Primary PAF values. The overall PAF of 45.36% in 2011 and 52.46% in 2018, and the individual weighted PAF values in the text, cannot be recomputed from the printed main text. The formula is printed, but the relative risks, the communality from Appendix S1, and the Monte Carlo draws are not printed. The PAF trend values appear in Figures 1 to 9, which were not read. This was not counted because the inputs are not in the paper's main text.

C. Large wave-to-wave shifts in two rows. Physical inactivity rises from 23.8% in 2015 to 57.5% in 2018. Air pollution falls from 78.7% in 2015 to 59.6% in 2018. Table 1 gives no definition for physical inactivity and states that no definition was provided for air pollution. The text attributes part of the age shift to an ageing cohort but does not discuss these two rows. The arithmetic for both rows reconciles, so this is an observation, not a kernel failure.

D. Sex row rounding. The sex chi-square p-value sits at the rounding boundary, as described above. It was not counted because it matches at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed partition, the kernel tests whether the printed subgroup counts sum to the printed total, after declared missing or excluded counts. In all five checks the declared missing count is zero, because the table prints no missing category. The counterfactual for each check is the total implied by the subgroup counts, and in every case it equals the printed total. The printed total is therefore the counterfactual value, with a difference of 0. No change to any count is needed to reconcile the table.

For the sex p-value, the recomputed chi-square p is 0.317504. The printed value 0.318 is its rounding at three decimals. A one-person change in the 2011 female count moves the recomputed p-value to 0.31221 or 0.32283, so the printed 0.318 is reproduced only by the exact published counts. This sensitivity was computed by hand, and the row was not sealed.

For the physical inactivity row, the 2018 value is 11,363 of 19,773, which is 57.47 percent and rounds to the printed 57.5. A count of 11,363 is therefore the value that reproduces the printed percentage. No alternative count is implied by the percentage.

## Falsification Checks & Alternative Explanations

The most important alternative explanation concerns the missing-data statement. If Table 2 used only complete cases, the wealth quintile counts would sum to less than the wave totals, because the Methods report up to 23.5% missing for wealth. They do not. So either Table 2 uses the imputed dataset, or the wave totals include the missing cases. Both readings reconcile the printed arithmetic, but the printed table does not decide between them. This is the main reason the missing-data discrepancy was not counted.

A second alternative is weighting. The Methods state that CHARLS sampling weights were applied to the estimates. The Table 2 footnote states that the modifiable risk factor counts are unweighted. The printed percentages reproduce from unweighted counts, and the chi-square p-values reproduce unweighted for the three rows I checked. The printed Table 2 is therefore consistent with its footnote. A weighted percentage would not reproduce from these counts.

A third alternative concerns independence. The sample is 75,214 person-waves, so many individuals appear in more than one wave. A chi-square test across waves treats each observation as independent, which a panel design does not satisfy. The test reproduces arithmetically, but its independence assumption is not met by a repeated-measures sample. This is a methods limitation, not a numeric failure, and it does not change any sealed result.

For the physical inactivity and air pollution shifts, a measurement change between waves is a benign explanation that the paper does not document. The table gives no definition for physical inactivity, and the air pollution definition is also missing. These shifts are recorded as an observation and are not counted.

## Limitations & Scope of Verdict

The verdict covers five denominator checks on the printed counts of Table 2, and the hand-checked consistency of the rows that carry the printed counts. It does not cover the PAF estimates, the individual weighted PAFs, the subgroup PAF comparisons, or the trend estimates in the text, because their inputs (relative risks, communality and the Monte Carlo draws) are not in the main text. It does not cover Figures 1 to 9, which were not read. It does not cover the supplementary material, which includes Appendix S1, Appendix S2, Table S1 and Figures S7 to S62, because none of those was retrieved and none is needed for the sealed checks. The reference list was not checked because the lookup failed.

REPRODUCED_CLEAN means that the five sealed partition checks reproduce from the printed counts. It does not mean that the PAF results are verified, and it does not mean that the table's missing-data treatment is known. Discrepancies A through D are recorded above with the reasons they were not counted. The question of whether Table 2 uses imputed or complete-case data is one the authors can settle directly.

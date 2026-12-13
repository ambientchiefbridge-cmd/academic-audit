# Audit Report: Phase 2b Controlled Trial of M72/AS01 E Vaccine to Prevent Tuberculosis

- Work ID: `appl-pmc6151253`
- Track: `applied-econ`
- DOI: `10.1056/nejmoa1803484`
- PMCID: `PMC6151253`
- Journal: New England Journal of Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6151253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6151253&retmode=xml` (SHA-256: `f8e004a599b205fa1900cc11bb39e9a81dd92867dd513c26f5b093267b7af7c6`)
- `ctgov_nct01755598` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01755598` (SHA-256: `b43e293b5dba016f5d6cfc194d7dece03bed0bca1c38a09fd2e96f50aad4c3ad`)
- `ctgov_nct02097095` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02097095` (SHA-256: `f0466e133217f730ddcfd71aa275b4e8fb038ca1a6c0239ef32b863347e47465`)

The target is a randomized, double-blind, placebo-controlled phase 2b trial of the M72/AS01E tuberculosis vaccine in HIV-negative adults with latent Mycobacterium tuberculosis infection, conducted in Kenya, South Africa and Zambia. The paper reports the primary analysis after a mean follow-up of 2.3 years. Its primary endpoint is vaccine efficacy (VE) against bacteriologically confirmed pulmonary tuberculosis under case definition 1, analyzed in the according-to-protocol (ATP) efficacy cohort with an unadjusted Cox model.

The registry record NCT01755598 lists an actual enrollment of 3575, which matches the paper's count of randomized participants. The cached record for NCT02097095 is a biological-sample sub-study with an actual enrollment of 3253; it was not used in any check here.

The figure for the trial flow (Figure 1) and the Kaplan-Meier curves (Figure 2) are image files that are not in the cached text source. Values were not read off any image. Supplementary Tables S1 through S7 are not in the cache, so the immunogenicity data and the interaction tests reported only in the supplement were not checked.

## Audited Claims & Verbatim Quotes

The audited claims are the primary VE of 54.0 percent with a 90 percent interval of 13.9 to 75.4 and a p-value of 0.04, the total-vaccinated VE of 57.0 percent with p = 0.03, the sensitivity analysis VE of 70.3 percent with p = 0.02, and the second case definition VE of 58.3 percent with p = 0.05. The paper states the primary success criterion as a 90 percent lower limit above zero.

Quoted strings from the source, kept short and taken from the tables or the abstract:

- Table 2, ATP first definition row: `54.0 (13.9-75.4)`, `54.0 (2.9-78.2)`, `0.04`, with counts `10`, `3707.03`, `22`, `3747.43`.
- Table 2, total vaccinated efficacy row: `57.0 (19.9-76.9)`, `57.0 (9.7-79.5)`, `0.03`, with counts `10`, `4301.70`, `23`, `4253.72`.
- Results text on the sensitivity analysis: `VE was 70.3% (90% CI 31.3-87.1%; p=0.02)`.
- Results text on the second case definition: `95% CI -0.5-82.7; p=0.05`.

The methods text states that VE was analyzed with a Cox model and Wald p-value, which is the basis the paper gives for each p-value. This is the methods quote used in every check.

## Deterministic Forensic Verification

Five checks were run. The point estimates, standard errors and p-values were recomputed from the printed case counts and person-years with a Wald test on the log rate ratio. This is a Poisson rate-ratio approximation, not the paper's Cox model, so each derived value is compared with the printed value within a stated tolerance.

Check 1 (`nhst`, primary endpoint p-value). With 10 vaccine-arm cases over 3707.03 person-years and 22 placebo cases over 3747.43 person-years, the derived rate ratio is 0.4595 (VE 54.05 percent, derived). The derived log-scale standard error is 0.3814, and the derived z statistic is -2.0389. The two-sided p-value is 0.0415 (derived). The printed p = 0.04 is within 0.005 of this value. Person-years are printed to two decimals, and a half-unit change in either denominator leaves the p-value at 0.0415 to four decimals.

Check 2 (`regression_consistency`, primary 90 percent interval). Using the derived log rate ratio (-0.7776) and derived standard error (0.3814), and the t critical value of 1.6453 at 3281 residual df (the verifier's method), the expected 90 percent limits on the log scale are -1.4051 and -0.1501 (derived). The printed limits, converted from VE to the hazard-ratio scale, are -1.4024 and -0.1497 on the log scale, so the largest difference is 0.0027 on that scale. Back-transformed, the derived VE limits are 13.94 and 75.47 percent against printed values of 13.9 and 75.4. The differences of 0.05 to 0.06 percentage points are consistent with the difference between the Cox and rate-ratio estimators, but this was not resolved. The implied standard error from the printed 95 percent interval is 0.3811 on the log scale (derived), against 0.3814 from the counts.

Check 3 (`nhst`, total vaccinated efficacy p-value). With 10 cases over 4301.70 person-years and 23 cases over 4253.72 person-years, the derived VE is 57.01 percent and the derived two-sided p is 0.0258. The printed p = 0.03 is within 0.005. The printed VE of 57.0 percent matches the derived value to one decimal place.

Check 4 (`nhst`, sensitivity analysis p-value). With 5 vaccine-arm cases over 3709.42 person-years and 17 placebo cases over 3751.23 person-years, the derived VE is 70.26 percent, the derived z is -2.3834, and the two-sided p is 0.0172 (derived). The text reports p = 0.02, within 0.005.

Check 5 (`nhst`, second case definition p-value). With 7 vaccine-arm cases and 17 placebo cases over the same person-years as the primary analysis, the derived VE is 58.36 percent, the derived z is -1.9508 and the two-sided p is 0.0511 (derived). The text reports p = 0.05. The derived VE is 0.06 percentage points above the printed 58.3. The derived 95 percent lower limit is -0.41 percent against a printed -0.5; the difference is attributed in this report to the Cox estimator and not resolved.

Other values were recomputed and matched or approximately matched printed values. Rates per 100 person-years reproduce to one decimal (0.27 and 0.59 for the primary arms, derived from 10/3707.03 and 22/3747.43). Table 4 risk ratios reproduce: 1.48 for unsolicited symptoms, 2.68 for causally related unsolicited symptoms, 1.89 for grade 3 symptoms and 6.56 for causally related grade 3 symptoms (all derived from the printed counts and cohort sizes of 1786 and 1787). The stated risk of at least one false significant result across 14 subgroups, 51 to 77 percent, equals 1 minus 0.95 to the 14th and 1 minus 0.90 to the 14th (derived 51.2 and 77.1 percent).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The figure shows how the 90 percent lower limit of VE changes as the vaccine-arm case count changes from 8 to 13, holding the placebo count at 22 and the printed person-years fixed. All values in the figure are derived, not printed. At the printed count of 10, the derived lower limit is 13.95 percent. At 12 vaccine-arm cases it is 0.50 percent, still above zero. At 13 cases it is -6.2 percent, below zero. The two-sided p-value crosses 0.05 between 10 cases (p = 0.0415) and 11 cases (p = 0.065), so under this analysis the primary p-value is sensitive to a single case.

Changing the placebo count shifts the result in the same direction. With 21 placebo cases instead of 22, the derived two-sided p is 0.057 and the VE is 51.9 percent. With 23 placebo cases, the derived p is 0.030 and the VE is 56.0 percent. The primary success criterion, a lower 90 percent limit above zero, therefore depends on the count being no more than 12 in the vaccine arm at the printed person-years.

The sensitivity analysis restricted to participants with at least two positive tests yields a derived VE of 70.26 percent and p = 0.0172. The second case definition yields p = 0.0511. The paper cites these two analyses as support for the primary result, and both are reproduced above; the second definition sits at the 0.05 boundary. Rounding bounds: person-years are printed to two decimals, and moving each denominator by 0.005 changes the derived primary p-value by less than 0.0001. Case counts are integers and are not subject to rounding.

The derived rate-ratio VE and the printed Cox VE differ by at most about 0.1 percentage points in the primary, total-vaccinated and second-definition analyses. Differences are larger in small subgroups. In the female subgroup, the derived VE is 27.6 percent against a printed 27.4 percent, and the derived two-sided p is 0.55 against a printed 0.52, so the subgroup p-values were not counted as checks.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed VE reflects the Cox hazard ratio, not a rate ratio. This is consistent with the 0.05 to 0.06 point differences in VE and the small differences in the lower limits, but it was not tested directly. The verified checks use the rate-ratio Wald method and the tolerances stated above, and they do not depend on the Cox estimator to reproduce the printed p-values.

The second alternative is that the participant denominators differ between tables. Table 2 gives the total vaccinated efficacy cohort as 1785 vaccine and 1783 placebo, a total of 3568. The abstract and Table 4 give 1786 vaccine and 1787 placebo, a total of 3573, and the Results text states that 3,573 received at least one dose. The ATP footnote lists 285 eliminations, and 3568 minus 285 equals the printed ATP total of 3283, while 3573 minus 285 would give 3288. The paper does not explain the five-participant difference between the total vaccinated efficacy count and the count of participants who received a dose. This discrepancy was not counted, because none of the five checks uses the cohort counts; they use case counts and person-years only.

The third discrepancy concerns the subgroup table. In Table 3, the vaccine-arm subgroup counts for smoking and for diabetes each sum to 1622 rather than the printed overall 1623. The placebo-arm BCG-history subgroups sum to 1642 rather than 1660. The no-BCG row carries the marker for one blinded case in both arms, and the placebo BCG rows sum to 23 cases if that blinded case is assigned to placebo, against an overall placebo count of 22. The table does not allow this assignment to be resolved. The vaccine-arm person-years in those subgroups sum to 3704.4 against 3707.03 overall, consistent with the one-participant gap. These are counting discrepancies in subgroup tables and were not counted.

The fourth discrepancy concerns deaths. The text reports nine trauma-related deaths in the placebo arm, while the Table 4 injury row lists eight. The Table 4 line for a blinded stab-wound case may account for the difference, but the paper does not say so. This was not counted.

The fifth point concerns the sample-size calculation. The methods state that 21 cases were required for 80 percent power to detect a VE of 70 percent with a two-sided 10 percent significance level. The standard Schoenfeld formula for a hazard ratio of 0.30 with equal allocation gives 17.1 events under those inputs, and 21.7 events at a two-sided 5 percent level. The planning formula is not stated, so the calculation is ambiguous and was not counted.

The sixth point concerns the second case definition p-value. The printed value of 0.05 is consistent with the derived 0.0511 but sits on the rounding boundary. The paper reports the total vaccinated second-definition result as below 0.05 in Table 2, and the derived p-value for that row is 0.0456, which is consistent with the table.

The seventh point is the limited primary-endpoint margin. The verdict does not depend on the margin being large, but the success criterion is met only up to 12 vaccine-arm cases at the printed person-years. This is reported as a sensitivity fact, not as a defect.

## Limitations & Scope of Verdict

The verdict covers five checks on printed case counts, person-years and printed p-values for the efficacy analyses. It does not verify the Cox model itself, because individual-level data are not available. The derived p-values and intervals use a rate-ratio approximation, and the reproduction tolerances above reflect that approximation.

The verdict does not cover the immunogenicity analyses, the safety percentages beyond the Table 4 risk ratios, the subgroup p-values except as noted, the exploratory interaction tests reported in Supplementary Table S4, the piecewise analysis by period, or the sample-size inputs beyond the arithmetic above. Figures 1 and 2 were not read. The 2.3-year mean follow-up was checked only as a ratio of person-years to participants (derived 2.28 vaccine and 2.26 placebo), which is consistent.

The paper states that the subsequent analysis at three years is reported separately. This audit covers only the primary analysis as published here. The discrepancies in cohort denominators and subgroup counts were not counted, and they should be read as open questions about the published tables rather than as established errors.

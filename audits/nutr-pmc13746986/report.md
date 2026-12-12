# Audit Report: Global Prognostic Impact of Substance Use in Alcohol-Associated Hepatitis

- Work ID: `nutr-pmc13746986`
- Track: `nutrition-epi`
- DOI: `10.1111/acer.70397`
- PMCID: `PMC13746986`
- Journal: Alcohol, Clinical and Experimental Research

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC13746986 (`pmc_pmc13746986`), cached by the desk tooling. The study is a prospective multicenter cohort of 814 hospitalized adults with alcohol-associated hepatitis enrolled at 38 centers in 13 countries between 2015 and 2024. Severe AH (MELD of 21 or more) accounts for 700 patients and moderate AH for 114. The primary outcome is all-cause mortality by active substance use, analyzed with Fine-Gray subdistribution hazard models that treat liver transplantation as a competing event. The paper reports 210 deaths (25.8 percent) and 35 transplants (4.3 percent) over a median follow-up of 80 days.

The supplementary material (Table S1 country distribution and Table S2 exploratory BMI model) was not available in the cache. The eCRF raw data are not public. The Fine-Gray coefficients and the Table 3 confidence intervals therefore cannot be re-estimated, and the checks below are limited to the printed summary values.

## Audited Claims & Verbatim Quotes

The abstract states that "In multivariable analysis, active cannabis use independently predicted higher mortality (sHR 2.49, 95% CI 1.52-4.09; p < 0.001)." The Results and Table 3 print the same estimate. The Methods state that "Results were reported as subdistribution hazard ratios (sHRs) with 95% confidence intervals (CIs)."

Table 2 reports active cannabis use as "Cannabis 50 (6.1%) 1 (0.9%) 49 (7.0%) 0.012" and active cocaine use as "Cocaine 45 (5.5%) 1 (0.9%) 44 (6.3%) 0.019." The Results text repeats "Active cannabis use was 0.9% in moderate versus 7.0% in severe AH (p = 0.012)." The Methods say that categorical variables were compared with "χ 2 or Fisher's exact test."

Table 1 lists the race/ethnicity rows as "Non-Hispanic White 41 (5.0%) 4 (4.4%) 37 (5.2%) < 0.001 Hispanic 413 (50.8%) 29 (25.4%) 384 (54.9%)." The Table 1 note gives observation counts as "*722; †737; ‡792; §774; ¶772; 797; ††732" and states that "The following symbols indicate the total number of observations available for each variable." The education rows are "Early childhood education 24 (3.3%) 1 (0.95%) 23 (3.7%) < 0.001."

## Deterministic Forensic Verification

Three checks were counted. An uncounted observation on the moderate and severe race counts printed in Table 1 is described first. The printed moderate column sums to 113 (4 + 29 + 2 + 78 + 0 + 0), against a printed moderate N of 114. The severe column sums to 700, matching its printed N. The printed moderate non-Hispanic White share of 4.4 percent does not match the printed count of 4 over the printed N of 114, which gives 3.51 percent. The other moderate-column percentages (for example 29 of 114 = 25.4 percent and 78 of 114 = 68.4 percent) reproduce on the same denominator. Because a single missing race value explains the column sum and a transcription-level slip in one share explains the 4.4 percent, this is recorded as an observation and not as a finding.

The first counted check is an nhst recomputation of the cannabis hazard estimate. The auditor derived z = 3.613 from the printed sHR of 2.49 and the printed CI of 1.52 to 4.09, using ln(2.49) divided by a standard error of 0.2528 (computed as (ln 4.09 minus ln 1.52) over 2 times 1.96). The two-tailed p-value is 0.0003, consistent with the printed p < 0.001. The derived z is marked as a derived value, not a printed one. Printed rounding of the hazard ratio and CI limits gives a Wald p between 0.00028 and 0.00033. This check reproduces (REPRODUCED_CLEAN).

The second counted check is a contingency recomputation of the Table 2 cannabis row. Using the printed moderate count (1 of 114) and severe count (49 of 700), the uncorrected Pearson chi-square is 6.375 with p = 0.0116, which rounds to the printed 0.012. This check reproduces (REPRODUCED_CLEAN). The cocaine row gives an uncorrected chi-square p of 0.0191, which matches the printed 0.019. The continuity-corrected test gives 0.0206 for cannabis, and Fisher's exact test gives 0.0059, so the printed values correspond to the uncorrected Pearson test.

The third counted check is a contingency recomputation of the education rows. The printed Overall row totals (24, 155, 344, 199) equal the sums of the printed moderate and severe counts in each row. The Pearson chi-square on the 4 by 2 table is 39.63 with 3 degrees of freedom, p = 1.3 x 10^-8, consistent with the printed p < 0.001 (REPRODUCED_CLEAN).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the race row replaces the printed moderate count of 4 with no alternative value; the auditor's calculation shows what the printed 4.4 percent would require. A share of 4.4 percent needs about 4 of 91 patients, and 4 of 114 is 3.51 percent. The moderate column would sum to 114 if the printed count were 5, but then the overall count of 41 would become 42 and the overall share of 5.0 percent would not reproduce on a denominator of 813, so the auditor did not treat 5 as the correct value. The counterfactual does not identify which printed element is wrong.

The sensitivity of the cannabis p-value to rounding was computed across all combinations of the printed hazard ratio and CI limits at their printed precision. The Wald p-value ranges from 0.00028 to 0.00033, all below 0.001. The Table 2 chi-square p-values were tested against the uncorrected, continuity-corrected, and Fisher variants. The cannabis and cocaine p-values reproduce only under the uncorrected variant (0.0116 and 0.0191), while Fisher's exact test gives 0.0059 and 0.0138. Heroin, with three cases in total, reproduces at 0.3338 under the uncorrected test, against 0.3644 under Fisher's exact test, and the printed 0.334 matches the uncorrected form.

## Falsification Checks & Alternative Explanations

The race discrepancy has three candidate explanations. The first is a transcription error in the moderate count or share. The second is missing race data for one moderate patient, which would lower the column sum to 113 and the overall sum to 813; the overall share of 5.0 percent for non-Hispanic White (41 of 813 = 5.04 percent) and the overall percentages across all race rows do reproduce on 813, so a single missing race value is consistent with the overall column. The third is that the moderate share was calculated on a different base. The share of 4.4 percent cannot be reproduced on any base near 114, so the missing-data explanation alone does not account for the printed share. The remaining share mismatch is a single-cell, transcription-level discrepancy with plausible benign explanations, and the severe-column shares show similar small slips, so the race cell is not counted as a finding.

Several other printed values differ slightly from recomputation and were not counted. The sex p-value of 0.126 does not match the uncorrected chi-square (0.119), the continuity-corrected test (0.162), or Fisher's exact test (0.150) on the printed 8 of 114 and 84 of 700. The multivariable cocaine estimate of 1.19 (95% CI 0.79 to 1.80) implies a Wald p-value between about 0.39 and 0.42 at printed precision, against the printed 0.383. The diabetes p-value is 0.002 in Table 1 and 0.003 in the Results text; the uncorrected chi-square gives 0.0024 and the continuity-corrected test gives 0.0037. The age p-value is 0.638 in Table 1 and 0.640 in the text. The univariable age hazard ratio is 1.01 in Table 3 and 1.0168 in the text, which would round to 1.02. The severe-column shares for non-Hispanic White (37 of 700 shown as 5.2 percent) and African American (29 of 700 shown as 4.2 percent) also differ from 5.3 and 4.1 percent. None of these discrepancies changes a reported significance decision.

The Discussion describes an effect on "90-day mortality," while the primary outcome in Methods and the Results is all-cause mortality over a median follow-up of 80 days. The Discussion also describes the sHR of 2.49 as a "2.49-fold increased risk of death," although a subdistribution hazard ratio is not a risk ratio. These are interpretive statements and were not audited as numerical claims.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on three counted checks: the cannabis hazard estimate, the Table 2 cannabis row, and the education rows. The moderate-column race cell (count 4, share 4.4 percent, column sum 113 against N 114) is reported as an uncounted observation; it does not show that the cohort analysis is wrong, and it does not change any reported association. The Fine-Gray coefficients, the proportional-hazards diagnostics, the Kaplan-Meier curves, and the Table S1 and Table S2 values were not recomputed because the underlying patient-level data and supplements were not in the cache.

The checks rely on printed summary values with stated rounding bounds. The derived z for the cannabis estimate is computed from the printed CI rather than read from a printed test statistic. The chi-square checks use the uncorrected Pearson form because it reproduces the printed values; that choice is inferred from the printed numbers, while the Methods name Fisher's exact test where appropriate. This verdict does not evaluate the choice of covariates, the proportional-hazards handling, the competing-risk model specification, or the causal interpretation of the cannabis association.

# Audit Report: Deupirfenidone (LYT-100) in post-acute sequelae of SARS-CoV-2 with respiratory complications.

- Work ID: `clin-pmc12278312`
- Track: `clinical-trials`
- DOI: `10.1183/23120541.01142-2024`
- PMCID: `PMC12278312`
- Journal: ERJ open research

## Target Work & Canonical Source Anchors

The target is a Phase II, randomised, double-blind, placebo-controlled trial of deupirfenidone 750 mg twice daily versus placebo for 91 days in adults with post-acute sequelae of SARS-CoV-2 infection and respiratory complications after hospital treatment for COVID-19 (ClinicalTrials.gov NCT04652518). The article reports 185 patients randomised and treated (95 deupirfenidone, 90 placebo) and 177 in the modified intention-to-treat population (92 deupirfenidone, 85 placebo). The primary endpoint is the change from baseline to day 91 in six-minute walk distance.

The canonical source is the PMC JATS XML for PMC12278312, cached with the SHA-256 digest listed in the anchor inventory. The two registry records cached for this work are NCT04652518 and NCT05321420; the second record belongs to the Phase IIb trial cited in the Discussion and was not used for any check. No sealed check uses the NCT04652518 record. Its posted baseline results were read as background for the age row and are described in the Counterfactual section.

Precheck found two tables, four figures and one supplement. The supplement was not retrieved, so no check depends on it. Precheck surfaced no retraction, expression of concern or public critique. The count and percentage lead script returned three leads; all three are resolved in the Falsification section.

## Audited Claims & Verbatim Quotes

The audit covers Table 1 (baseline characteristics), Table 2 (treatment-emergent adverse events), the Results text on respiratory support and demographics, and the abstract figures on age, sex, discontinuation and Dyspnoea-12.

Table 1 row quoted in full: "Age, years 56.6 (12.1) 52.7 (132.5)". The eligibility sentence in the Methods reads "Eligible patients were aged 18-80 years with a positive SARS-CoV-2 test". The Results text reads "Overall mean (sd) age was 54.7 (12.4) years, and 110 (62.1%) patients were male", and the respiratory-support sentence reads "All patients received some type of respiratory support for COVID-19: low-flow O 2 , 76 (42.9%); other high-flow O 2 , 44 (24.9%); HFNO, 35 (19.8%); NIV, 13 (7.3%); and MV, 9 (5.1%)."

The abstract reads "The mean age was 54.5 years, 62.7% were male and 10.7% had prior mechanical ventilation." The abstract also reads "8.6% for deupirfenidone and 2.4% for placebo" for discontinuations possibly related to treatment. The Dyspnoea-12 Results read "LS mean difference: 0.01 (95% CI -1.58-1.60); p=0.99". The statistical analysis states "sample sizes of 84 per arm (total=168) provided 85% power".

## Deterministic Forensic Verification

Six checks were sealed. One is a failing kernel check, chk-t1-placebo-age-sd (sprite_milp, BOUNDED_DISTRIBUTION_INFEASIBLE). Five are contingency checks that reproduce: chk-t1-categorical-rows, chk-t2-grade-partition, chk-t2-main-block, chk-t2-gt5pct-block and chk-t1-respiratory-partition. Across those five contingency checks the kernel compared 42 printed percentages with their counts and denominators (8 in Table 1, 7 in the grade rows, 12 in the main block, 10 in the block above 5%, and 5 in the respiratory-support row). Every printed percentage reproduced at its printed precision.

The sprite check tests the placebo age row: n = 85, mean 52.7, SD 132.5, on the integer range 18 to 80 stated in the Methods. No distribution on that range can have that SD. The kernel returned infeasible.

Items that were examined and not sealed are listed in the Limitations section with the reason for each. They are the between-arm 6-minute walk p value, the two abstract figures for age and sex, the two abstract figures for discontinuation, the Dyspnoea-12 p values, the sample-size power statement, and the CONSORT figure. Each is untested because the printed values do not determine the calculation the paper relies on, or the population is not stated.

Hand recomputations from the printed Table 1 values were also run. The weighted mean age is 54.73, consistent with the printed 54.7. The pooled SD with the placebo SD read as 12.5 is 12.41, printed as 12.4. The pooled days-since-discharge SD is 27.90, matching the text value 27.9. The pooled days-from-diagnosis mean is 57.16 and SD 27.85, against text values 57.1 and 27.8. The 57.16 value differs from 57.1 by 0.06, within the two half-unit tolerance for a weighted mean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a mean of 52.7 on the range 18 to 80, the largest possible population SD is the Bhatia-Davis bound sqrt((52.7 - 18)(80 - 52.7)) = 30.78. The sample-SD bound for n = 85 is 30.96. The printed SD of 132.5 is about four times either bound. Both values were computed from the printed mean and the stated range; neither is printed in the article.

The bound does not depend on the integer assumption. Any age distribution on a continuous range would give the same conclusion. To make an SD of 132.5 possible with mean 52.7, the range would need to be at least 265 years wide, since the largest SD for a bounded variable is half its range. No plausible age range for adults in a clinical trial produces that width.

The printed overall SD of 12.4 is reproduced when the placebo SD is read as 12.5. Placebo SDs from 12.45 to 12.55 also round the pooled value to 12.4. With the printed 132.5 the pooled SD would be 91.97, which is inconsistent with the printed overall value. The value that reproduces the printed text is therefore a placebo SD near 12.5, and the results posted for NCT04652518 agree: they list a placebo age of 52.7 with an SD of 12.49 for 85 participants, 56.6 (12.14) for deupirfenidone and 54.7 (12.43) overall. The sealed check does not depend on that record.

No figure image was used for any number in this report. Every number in this section is printed in the article, computed from printed values as described above, or taken from the posted NCT04652518 results where stated.

## Falsification Checks & Alternative Explanations

The first alternative is a different age range in the analysed sample. The Methods state eligibility of 18 to 80 years, and the Results report no enrolled participant outside that range. Even the widest range a trial could plausibly use, for example 0 to 120, cannot produce an SD of 132.5 with a mean of 52.7. The alternative therefore does not remove the finding.

The second alternative is a different SD definition. The sample and population SDs differ by the factor sqrt(85/84), about 1.006. Using the sample-SD bound of 30.96 instead of the population bound does not change the conclusion, since 132.5 is more than four times that bound.

The third alternative is a different population for the row. The row is printed under the two arm headings with n = 92 and n = 85, and the overall SD in the text is 12.4. No second population is described for the age row.

The first two leads concern 62 (83.8%) and 49 (66.2%) for the deupirfenidone arm in the CT text. Over 71 patients these would be 87.3% and 69.0%. Over 74 they reproduce exactly, and the text states that CT was available for 74 deupirfenidone patients. Both leads are explained by the stated denominator and are not findings.

The third lead is the fragment "4/5, 0%" in the phrase "grade 4/5, 0% versus 1.1%". It is a severity label, not a percentage, and it is explained by the grade 4 and grade 5 rows in Table 2.

The Dyspnoea-12 p values were checked against the printed CI limits. The CI for the physical item, -0.96 to 1.09, is not symmetric about the printed point estimate of 0.10. The p of 0.90 matches the CI midpoint of 0.065 under a normal approximation, and does not match the printed estimate, which would give p of about 0.85. The p values depend on a standard error that is not printed, so they are not sealed.

## Limitations & Scope of Verdict

The verdict rests on one failing check in a Table 1 baseline row and on five contingency checks that reproduce. The failing check concerns the placebo age row only. The headline result, no difference from placebo in six-minute walk distance, is not tested by any sealed check, because the between-arm difference, its standard error and the mixed-model covariance are not printed.

The supplement (01142-2024.SUPPLEMENT) was not retrieved, so statements that depend on supplementary tables are outside the audit. The CONSORT figure was not read from the image; the arm totals in its caption match Table 1 and Table 2.

The 6-minute walk p value of 0.70 was not sealed. The arm-level least-square means, 44.3 and 48.8 m, and their standard errors of 10.0 m each imply a difference of -4.5 m. The p of 0.70 is consistent with a standard error for the difference near 11.5 m, which the paper does not print. Treating the two standard errors as independent gives a standard error near 14.1 m and a p of about 0.75. Neither number is printed, so the calculation is untested.

The abstract gives 62.7% male and a mean age of 54.5 years. Table 1 gives 110 males (62.1%) and a mean of 54.7 in the ITT population of 177. The figure 62.7% equals 116 of 185 (the safety population) and also 111 of 177, so it does not identify the population. No table prints a sex count for the 185. The 10.7% prior-ventilation figure reproduces from the ITT counts (19 of 177). The mean age and sex figures are reported as inconclusive because the abstract does not state which population they describe.

The discontinuation figures of 8.6% and 2.4% have no printed count or denominator. Over the printed arm sizes of 95 and 90 they do not reproduce (8 of 95 gives 8.4%, 9 of 95 gives 9.5%; 2 of 90 gives 2.2%, 3 of 90 gives 3.3%). They reproduce only with bases the paper does not state, for example 8 of 93 or 2 of 83. They are untested.

The power statement of 85% for 84 per arm, SD 75 m and a 30 m difference is about 74% under an independent two-sample t approximation; 114 per arm would be needed for 85%. The repeated-measures model with a baseline covariate alters the variance, and the correlation it assumes is not stated. The printed power is therefore not deterministic.

# Audit Report: Triple hormone receptor agonist retatrutide for metabolic dysfunction-associated steatotic liver disease: a randomized phase 2a trial.

- Work ID: `clin-pmc11271400`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03018-2`
- PMCID: `PMC11271400`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11271400` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11271400&retmode=xml` (SHA-256: `194a3a0567c4076f03316d69400a98dcdbf5c6d1e519b20aa92111a618c2d5c5`)
- `ctgov_nct04881760` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04881760` (SHA-256: `f2e06b8840ea77c6f87c3969adc05c64896509241fb5eff82db3cded25a5e857`)

The target is a randomized, double-blind, placebo-controlled substudy of the phase 2 obesity trial NCT04881760. Ninety-eight participants with MASLD and liver fat of 10% or more by MRI-PDFF were randomized to placebo (n = 19), retatrutide 1 mg (n = 20), 4 mg (n = 19), 8 mg (n = 22) or 12 mg (n = 18), with the primary endpoint at week 24 and a secondary endpoint at week 48. The main study enrolled 338 participants. The analysis below uses the JATS full text anchored above, including Table 1, Table 2 and the Results text. The publisher PDF was not used. The registry record was not compared with the published outcomes, and the supplementary files and figure images were not retrieved.

## Audited Claims & Verbatim Quotes

Five claim groups were audited. Each is linked to the sealed check that tests it in `proof.json`.

1. Participant flow in Results: "Of these 338, 98 (29.1%) met the inclusion criterion of 10% or greater liver fat content by magnetic resonance imaging proton density fat fraction". The check `txt-main-study-share-98-of-338` tests 98 against the 338 denominator printed in the same sentence.
2. Completion by arm in Results: "The substudy was completed by 11 participants (58%) in the placebo group and by 18 (90%), 15 (80%), 17 (77%) and 15 (83%) participants in the retatrutide 1 mg, 4 mg, 8 mg and 12 mg groups, respectively." Checks `txt-completion-pass-cells` and `txt-completion-4mg-80pct` test the four pass cells and the 4 mg cell separately.
3. Overall completion in Results: "Overall, 76 (77.6%) participants completed the substudy and 71 (72.4%) participants completed the substudy on treatment". Check `txt-overall-completion-76-71`.
4. Table 1 baseline demographics (Overall column and arm columns) and the Results sentence on baseline characteristics. Nine contingency checks cover five Table 1 categorical blocks (sex, ethnicity, race, BMI category and HbA1c above 5.7%) and four Results statements (the completion counts, the overall completion counts, and the 98 of 338 participant-flow sentence), using the printed counts, percentages and denominators.
5. Safety and biomarker sentences in Results and Discussion: "Two participants treated with retatrutide (2.5%) experienced a total of three serious adverse events" and "Only seven participants (7.1%) had either a FIB-4 index higher than 1.3 or an ELF score higher than 9.8". Neither is sealed. The first uses a denominator of 79, the sum of four printed arm sizes, which a two-operand binding cannot express. The second prints its count as a word. Both are recomputed by hand in the verification section below.

Table 1 continuous rows (age, weight, BMI, waist circumference, HbA1c, systolic and diastolic blood pressure, hepatic fat fraction) are tested as raw, unadjusted subgroup means with pooled standard deviations. Each row is quoted in `proof.json` with its table locator.

## Deterministic Forensic Verification

Seventeen checks were run and all seventeen were sealed. Nine are contingency checks and eight are subgroup weighted-mean conservation checks. Fifteen reproduce cleanly. Two contingency checks return CONTINGENCY_MARGIN_IMPOSSIBILITY, and both are sealed as FINDING_CONFIRMED discrepancies with a Tier 2 severity.

Values in this section are of three kinds. Printed values are numbers the paper states. Derived values are arithmetic on printed values, such as the denominator 79 for the four retatrutide arms, which is the sum of the printed arm sizes 20, 19, 22 and 18. Values read from a figure image are not used anywhere in this report.

Percentages. The sealed checks cover 55 printed percentages: 47 in Table 1 and 8 in the Results text. Of these, 53 reproduce exactly at the printed precision and 2 do not. Two further Results percentages, 2.5% and 7.1%, were not sealed and reproduce by hand (2 / 79 = 2.53%, and 7 / 98 = 7.14%). Every Table 1 percentage reproduces from its printed count and its printed arm size (19, 20, 19, 22 or 18) or the total of 98. The two failures are listed below.

- Participant flow: 98 of 338 is 28.994%, which rounds to 29.0%. The text prints 29.1%. The difference is 0.1 percentage point, one unit at the printed precision, so it falls outside the half-unit rounding tolerance. Sealed as check `txt-main-study-share-98-of-338`.
- Completion at 4 mg: 15 of 19 is 78.947%, which rounds to 79%. The text prints 80%. Sealed as check `txt-completion-4mg-80pct`.

Counts and totals. The five arm completion counts (11, 18, 15, 17 and 15) sum to the printed total of 76. The Table 1 count rows sum exactly to the printed totals of 46, 41, 2, 96, 1, 30, 33, 34 and 31, and the BMI category and race columns each sum to the printed arm size.

Weighted means and pooled SDs. The eight continuous rows of Table 1 each reproduce. Weighted means were computed from the five arm means and printed arm sizes, and pooled sample SDs from the arm means, SDs and sizes. Computed values (printed in brackets): age 46.57 [46.6], weight 110.26 [110.2], BMI 38.41 [38.4], waist circumference 118.33 [118.3], HbA1c 5.58 [5.6], systolic BP 124.93 [124.9], diastolic BP 81.38 [81.4], hepatic fat fraction 19.13 [19.1]. Pooled SDs: 12.00 [12.0], 18.57 [18.6], 5.16 [5.2], 13.39 [13.4], 0.379 [0.38], 14.65 [14.6], 10.27 [10.3], 6.87 [6.9]. The largest gap is weight, where the exact weighted mean (110.26) differs from the printed 110.2 by 0.06. The printed 110.2 lies inside the rounding-bound interval of 110.21 to 110.31 that results from the rounded arm means, so it is within tolerance. Every sibling row was run, and no row fails.

P values. Two chi-squared p values reproduce from the printed counts: race (uncorrected chi-squared on the 2 by 5 table, p = 0.5425, printed 0.543) and BMI category (p = 0.7409, printed 0.741). Both are sealed as passing checks. The race value sits at the rounding boundary, so it is listed among the near-threshold rows below.

Not sealed. The chi-squared p values for sex (printed 0.859) and ethnicity (printed 0.725) reproduce when the male and non-Hispanic counts are taken as the arm size minus the printed female or Hispanic count, giving 0.8591 and 0.7251. The complementary counts are not printed, so no check was sealed on them. The printed p for HbA1c above 5.7% (0.569) has the same limitation. The eight Overall P values for continuous rows are one-way analysis-of-variance p values and no kernel mode takes summary-level ANOVA. Recomputed from arm means and SDs, the point values are 0.433 (printed 0.438), 0.819 (0.820), 0.634 (0.627), 0.609 (0.605), 0.549 (0.556), 0.700 (0.699), 0.528 (0.533) and 0.120 (0.130). Each printed value lies inside the interval obtained from 20,000 uniform draws across the half-unit rounding bounds of every arm mean and SD (for example, 0.106 to 0.135 for hepatic fat and 0.416 to 0.451 for age). These are consistent but were not sealed.

Results text that matches Table 2. Several Results statements were checked by hand against Table 2 and agree with the printed values: fasting insulin falls by up to 70.9% at 48 weeks, C-peptide by up to 50.5%, HOMA2-IR (insulin) by up to 69.3% and HOMA2-IR (C-peptide) by up to 54.5%; triglycerides fall by more than 40% at 8 and 12 mg (41.1% and 49.4%); K-18 falls by up to 49.6% at 48 weeks; pro-C3 falls by up to 26.4% at 24 weeks at 12 mg; beta-hydroxybutyrate at 48 weeks has P = 0.003 for 12 mg; baseline K-18 values range from 263.5 to 310.9, printed as 263 to 311. These are not sealed as claim-consistency checks because they are single-value statements.

Table 2 and correlation coefficients. Table 2 carries 66 P-value labels and 32 liver-fat correlation coefficients. None is sealed. The P values come from a mixed model for repeated measures, as stated in Methods, and the cached table carries no test statistic, standard error or degrees of freedom, so the printed values cannot be recomputed deterministically. The correlation coefficients are described in Methods as Spearman correlations or power-model estimates, so a Pearson test is not identified and no n is printed for them. Their P values were therefore not tested with the nhst kernel. The Results text also gives correlations with the body weight, waist and visceral fat, and these are not in a table, so they were not tested either.

Threshold statement. One Results statement about significance does not match the printed Table 2 values. The Results sentence on fasting insulin says the reduction at 48 weeks is significant at P < 0.01 for doses 4 mg or greater, but the table prints P = 0.029 for 4 mg at week 48. The matched-claim check compares two printed values, not a threshold against a value, so this mismatch is reported here and not sealed. The Discussion says pro-C3 fell significantly with all doses. That agrees with Table 2 if either visit counts: 1 mg is significant at week 48 (P < 0.001) but not at week 24 (P = 0.359), and 12 mg at week 24 but not at week 48 (P = 0.089).

Liver fat percentages. The 24-week and 48-week proportions of participants with liver fat below 5% (27%, 52%, 79% and 86% at 24 weeks), the 30%, 50% and 70% response proportions, and the body-weight, waist and visceral fat percentage changes are not in a table in the cached text. Their denominators are not printed, and the binary endpoints were analysed with multiple imputation. They were not sealed. The 43.9% and 78.6% MRI availability figures reproduce as 43 and 77 of 98, but those counts are not printed, so no check was sealed.

Rows run and sealed: 17 run, 17 sealed. Rows that miss: 2 (both sealed as findings). Rows near a threshold: race chi-squared p (0.5425 against 0.543) and BMI category chi-squared p (0.7409 against 0.741), both sealed and passing. Also near the 0.05 cutoff is the Table 2 K-18 value at 8 mg and 24 weeks (P = 0.0478 as printed), which is not a sealed check and is consistent with the Results text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 338 denominator, the printed 29.1% is reproduced by the count 98 over 337 (98 / 337 = 29.080%). Changing the printed 338 to 337 would close the gap. The paper prints 338 in the same sentence, and the Methods section repeats 98 of 338. Taken as printed, the denominator gives 29.0%. The result is therefore a single-digit discrepancy in the percentage or the denominator, and the check was sealed as printed.

For the 4 mg completion cell, the count 15 over 19 gives 78.9%. No integer count out of 19 gives 80%: 15.1 to 15.3 would be needed. The only integer pair from the printed arm sizes that gives 80.0% is 16 of 20, and 20 is the size of the 1 mg arm, not the 4 mg arm. Taking 16 instead of 15 would also change the printed total from 76 to 77, which does not match the printed total. The count 15 is consistent with the printed total of 76 and with the other four completion counts, so the printed percentage is the value that does not reproduce.

Neither sensitivity analysis moves the reported liver-fat, body-weight or biomarker results, which are not computed from these two numbers.

## Falsification Checks & Alternative Explanations

For both findings, the alternative explanations were tested in turn. A rounding explanation fails: the 29.1% differs from the exact 29.0% by 0.1 percentage point, and the 80% differs from 78.9% by more than the half-unit tolerance at whole-number precision. A missing-data explanation does not apply to the completion or participant-flow counts, because the Results text states that the efficacy analysis set includes all randomized substudy participants. A subgroup-denominator explanation does not apply, because the arm sizes printed in Table 1 sum to the printed total of 98 and the paper gives the completion counts per arm. A denominator change is the only alternative that clears the 29.1% figure: 337 in place of 338 gives 29.1%. The paper prints 338 in the same sentence and in Methods, so the printed denominator is used and the discrepancy stands.

The Table 1 pass checks were tested against the same alternatives. The percentages reproduce on the arm sizes, so no alternative denominator is needed. The weighted means and SDs reproduce on the printed arm sizes, and each sibling variable was run. The Methods statement that efficacy analyses used all randomized participants with no imputation for continuous outcomes is the basis for treating the Table 1 arm sizes as the analysis denominators.

Two Results percentages were not sealed. The 2.5% serious adverse event share uses a denominator of 79, the sum of the four retatrutide arm sizes (20, 19, 22 and 18). The paper does not print that total. The stated 2.5% reproduces on any denominator from 79 to 81 (2 / 79 = 2.53%, 2 / 80 = 2.50%, 2 / 81 = 2.47%), so the retatrutide total is an assumption, not a finding either way. The 7.1% FIB-4 or ELF share reproduces on the printed total of 98 (7 / 98 = 7.14%), but its count is printed as the word seven, which cannot be bound to a numeric input.

Correlation coefficients are not tested. Methods state Spearman or power-model estimates, and no Pearson test is identified. The alternative explanation that the coefficients are Pearson correlations on a printed n is not ruled out by the text, so no kernel check was run on them.

## Limitations & Scope of Verdict

The verdict covers the 17 sealed checks and the two findings they contain. It does not cover the mixed-model P values in Table 2, the correlation coefficients, the figure-based response proportions, the Extended Data tables (which carry no counts in the cached text), or the registry outcomes, which were not compared. The verdict also does not assess the trial's conclusions, the choice of endpoints, the sample-size assumptions, or any claim about the main study that was not restated in this substudy.

The two findings are small. Each is a single printed percentage in the Results text, and neither is an efficacy or biomarker estimate. The headline result of the paper, a reduction in liver fat at 24 weeks with retatrutide compared with placebo, rests on mixed-model estimates that the paper's methods do not allow to be recomputed from the printed values, so it is outside what this audit can test.

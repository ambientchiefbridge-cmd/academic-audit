# Audit Report: Discontinuation or downtitration of guideline-directed medical therapy for heart failure after changes in kidney function.

- Work ID: `appl-pmc13806051`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0363674`
- PMCID: `PMC13806051`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13806051` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13806051&retmode=xml` (SHA-256 recorded in the source snapshot)

The target is a PLOS ONE article indexed as PMC13806051. The design is a retrospective cohort built from electronic health records at NYU Langone Health, covering new prescriptions for an ACE inhibitor or ARB, ARNI, MRA, or SGLT2 inhibitor between April 1, 2021 and June 30, 2024. The authors identified 6,954 new prescriptions among 4,335 individuals with a baseline kidney measurement. Of these prescriptions, 4,417 (63.5%) had a follow-up eGFR within the specified window and form the primary analytic sample. The primary exposure is the change in eGFR at first follow-up, in four decline bands against a no-change-or-improvement reference, and the outcome is discontinuation or downtitration within three months. The primary model is a generalized linear mixed-effects logit model with patient-level random effects.

The canonical source is the PMC JATS XML listed above. The ten supplementary files recorded by the precheck, and the figure images (Fig 1 and Fig 2), were not used. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The primary claims are the adjusted odds ratios and 95% confidence intervals for the eGFR decline bands. The text reports that "An eGFR decline of 20-30% was associated with 1.53 higher odds (95% CI 1.17-2.00)" and that an eGFR decline of 30% or more "was associated with 3.36 higher odds (95% CI 2.55-4.42)". For the multiple-GDMT stratum, the text reports that a decline of 30% or more "was associated with 2.70 higher odds (95% CI 1.92-3.80)". The Methods state that "we used generalized linear mixed-effects models with a logit link function, adjusting for the covariates listed above".

Table 1 prints, for the overall column, age as 68.3 (14.5), female sex as 1401 (31.7%), and neighborhood SES as 55.8 (5.04). The group values behind these are printed in the same table, with row N values of 1712, 1021, 735, 488, and 461, and an overall N of 4417. The sex row carries a p-value printed as "<0.001".

## Deterministic Forensic Verification

Six checks were counted. Three are log-scale midpoint checks on printed odds ratios (table_ratio_and_subgroup, mode log_ratio_ci_midpoint). Two are weighted-mean and pooled-SD conservation checks on Table 1 (subgroup_weighted_mean_conservation), one for age and one for neighborhood SES. One is a 2 by 5 contingency check on the sex counts in Table 1.

For the odds ratios, the geometric midpoint of each printed interval is compared with the printed ratio. The 20-30% decline band gives 1.5297 (derived), which rounds to the printed 1.53. The 30% or more band gives 3.3572 (derived), which rounds to 3.36. The multiple-GDMT 30% or more band gives 2.7011 (derived), which rounds to 2.70. All three pass.

For Table 1 age, the five group sizes sum to 4,417 (derived). The n-weighted mean of the group means is 68.27 (derived), which rounds to the printed 68.3. The pooled SD implied by the group means and SDs lies between 14.41 and 14.52 (derived), which contains the printed 14.5. For neighborhood SES, the n-weighted mean is 55.76 (derived), which rounds to the printed 55.8, and the implied pooled SD of 5.03 to 5.05 (derived) contains the printed 5.04.

For sex, the female counts (557, 288, 218, 155, and 183) sum to 1,401 (derived), which matches the printed overall female count. The uncorrected chi-square on the 2 by 5 table is 21.32 with 4 degrees of freedom, giving p = 0.00027 (derived), which is consistent with the printed p < 0.001. All six checks reproduce, and the verdict rests on them.

Odds ratios printed for the class-specific and stratified analyses in the text, such as the ACE inhibitor or ARB stratum (OR 12.98, 95% CI 3.82 to 55.12), were also run through the same kernel rule. The log-scale asymmetry was small relative to the wide intervals, and the kernel reported no anomaly. These were not added as counted checks, because the verdict rests on the six checks above.

Discrepancies observed but not counted. The Limitations section states that 35% of prescriptions were not associated with a follow-up kidney measurement. The Results give 1,294 prescriptions with no follow-up lab ordered (18.6%) and 1,243 with a follow-up ordered but not obtained (17.9%). Together these are 2,537 of 6,954 prescriptions, or 36.5% (derived). The 35% figure is close to an individual-level share: 1 minus 2,834 divided by 4,335 gives 34.6% (derived). The paper's wording describes prescriptions, so the stated figure and the printed counts do not match at the prescription level. No kernel mode covers this count-to-percentage claim, so it is not counted.

The Results also describe 4,335 individuals as having a mean age of 69 and 31% female, while Table 1 describes 4,417 prescriptions with an overall mean age of 68.3. These are different units, and no mismatch is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four eGFR-change bands against the no-change-or-improvement reference, with the printed adjusted odds ratios and intervals. Derived values are the log-scale midpoints listed above. The paper adjusts for age, sex, race and ethnicity, insurance, the neighborhood SES index, other concurrent GDMT, and baseline eGFR. The adjustment set is not re-estimated here, so the sensitivity of the odds ratios to adjustment is not computed.

For the primary contrasts, reproduction depends on the printed intervals being symmetric on the log scale. The three midpoint checks confirm this to within the two-decimal rounding of the printed inputs.

The sex p-value is sensitive to the test used. Under the uncorrected Pearson test, p = 0.00027 (derived). The paper does not state whether a continuity or other correction was applied. A different test would change the p-value, but the printed bound of p < 0.001 is consistent with the uncorrected result.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods quote required for its REPRODUCED_CLEAN verdict. The odds-ratio checks test only whether the printed ratio sits at the log-scale midpoint of the printed interval. They do not re-estimate the mixed model, and the paper's p-values for the odds ratios are not printed, so no p-to-CI decision check was possible.

Alternative explanations for the discrepancy about 35% of prescriptions include a typographical reference to the individual-level figure, or a reference to a different denominator. The paper does not say which applies. The printed counts are the only basis for the prescription-level value computed above.

Selection into the analytic sample is a substantive limitation the paper discloses. The 4,417 prescriptions are conditional on a follow-up eGFR being obtained, and the authors report that follow-up testing differed by age, sex, insurance, and SES. The reproduced estimates describe that conditional sample, not all prescriptions.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers six checks: three odds-ratio midpoint checks, two Table 1 weighted-mean and pooled-SD checks, and one sex contingency check. It does not cover the mixed-model estimates, the stratified and sensitivity analyses, the potassium analysis, the multinomial selection model, or the Welch ANOVA for baseline eGFR, none of which can be recomputed from the printed summaries. Race-ethnicity and insurance p-values are not checked, because the table prints only some categories (White, Black, and Hispanic; Medicare and Commercial) and the omitted categories are needed for the omnibus test.

The figure images and ten supplementary files were not checked. The odds ratios are treated as printed in the text. The discrepancy about the 35% follow-up figure is recorded above and is not counted. The paper is observational from a single health system, and the report draws no conclusion about the clinical appropriateness of any prescribing decision.

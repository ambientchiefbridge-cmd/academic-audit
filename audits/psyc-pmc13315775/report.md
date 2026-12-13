# Audit Report: Associations of excessive sleepiness with sleep apnea physiological endo-phenotypes: the multi-ethnic study of atherosclerosis.

- Work ID: `psyc-pmc13315775`
- Track: `psych-behavior`
- DOI: `10.1093/annalsats/aaoag078`
- PMCID: `PMC13315775`
- Journal: Annals of the American Thoracic Society

## Target Work & Canonical Source Anchors

- `pmc_pmc13315775` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13315775&retmode=xml` (SHA-256: `5b80857ed0df4288bb32f6fc31a2c9bbebc255f8e35ade9c38cf4dad5a22a056`)

The target is a cross-sectional analysis of 1783 participants from the Sleep Study of the Multi-Ethnic Study of Atherosclerosis (MESA), enrolled at Exam 5 (2010 to 2013). The paper relates excessive daytime sleepiness (Epworth Sleepiness Scale above 10, EDS) to polysomnographic sleep apnea endo-phenotypes, using Poisson regression with robust standard errors to report prevalence ratios (PRs). Table 1 gives characteristics for the full sample and by sex. Table 2 compares participants with and without EDS and names the test used in its footnote. Tables 3 to 5 report PRs. The PMC JATS full text was the only source used for printed numbers. No ClinicalTrials.gov record applies, because the precheck found no NCT identifier.

## Audited Claims & Verbatim Quotes

The audit covered three kinds of printed numbers. The first kind is the sex-stratified rows of Table 1, where the female and male means and SDs were pooled and compared with the overall column. The second is the Table 2 comparison of age between the EDS and non-EDS groups. The text states "There were no differences in age, sex, smoking status, or CVD," and the table prints 69.0 (9.1) for the group with ESS of 10 or less (n = 1538) and 66.9 (8.9) for the group with ESS above 10 (n = 245), with p = .61 and footnote a naming a t-test of means. The third is a single PR interval from Table 3 (hypoxic burden, Model 1, 1.28 with 95% CI 1.10 to 1.51).

The sentence "Table 1 presents the sample characteristics overall and stratified by sex" was used as the methods reference for the Table 1 checks. The sentence "We fitted Poisson regression models with a log link and robust (sandwich) standard errors" was used for the PR check. The paper's sample-flow sentence states that 2237 enrolled participants were reduced by exclusions for oral airway devices, nocturnal oxygen or CPAP (n = 95), missing sleepiness (n = 24), and total sleep time under 2 hours (n = 11), leaving 1783. The text also says the analysis required an AHI above 5, but no count is printed for that step.

## Deterministic Forensic Verification

One check is a DECISION_P_MISMATCH finding, which is provisional. Four checks are REPRODUCED_CLEAN.

chk-age-ess-ttest-p (nhst, verdict DECISION_P_MISMATCH, provisional): the stat is not printed, so it is derived from the printed means, SDs and group sizes with the pooled-variance t formula, giving t = 3.3648 on 1781 df. The two-sided p is 0.00078 (derived). The printed p is 0.61. The printed significance decision (not significant) differs from the derived decision (significant at alpha 0.05). Welch's t gives 3.420 on 330.6 df and p = 0.00071 (derived), and the one-sided pooled p is 0.00039 (derived). Neither variant, nor either tail, reproduces 0.61.

chk-age-sex-pooling (REPRODUCED_CLEAN): the female and male rows of Table 1 (n = 921 and 862) give a derived weighted mean of 68.652 against the printed total of 68.7. The derived pooled SD range is 9.045 to 9.145 against the printed 9.1.

chk-bmi-sex-pooling (REPRODUCED_CLEAN): the sex rows (29.5 SD 6.2; 28.3 SD 4.5) give a derived weighted mean of 28.920 against the printed 28.9, and a derived pooled SD range of 5.421 to 5.531 against the printed 5.5.

chk-sleeptime-sex-pooling (REPRODUCED_CLEAN): the sex rows for average sleep time (406 SD 78; 378 SD 90) give a derived weighted mean of 392.463 minutes against the printed 392, and a derived pooled SD range of 84.57 to 85.73 against the printed 85.

chk-hb-m1-ci-midpoint (REPRODUCED_CLEAN, weak): the printed log-scale midpoint of 1.28 (1.10 to 1.51) is 1.2888 (derived), with a rounding band of 1.2838 to 1.2939 (derived). The check is consistent but sits at the rounding boundary.

Derived sanity checks that were not counted as substantive: the two sex rows of Table 1 sum to the printed total of 1783 (921 + 862); the Table 2 group sizes sum to 1783 (1538 + 245); the weighted mean of the Table 2 age means (68.71) agrees with the Table 1 total of 68.7; 245/1783 = 13.7%, which prints as 14%; and 921/1783 = 51.7%, as printed in the Results. The Table 2 sex chi-square (male by ESS group, uncorrected) gives p = 0.531 (derived), matching the printed .53.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The age finding turns on the size of the printed mean difference relative to its standard error. The printed means differ by 2.10 years, and with SDs near 9 and group sizes of 1538 and 245, the standard error of the difference is about 0.61 years (derived). A two-sided p of 0.61 requires |t| of about 0.510 (derived), which corresponds to a mean difference of about 0.32 years at these SDs (derived). Under the printed rounding of each mean (plus or minus 0.05), the mean difference lies between 2.0 and 2.2 years (derived), and the two-sided p lies between 0.00043 and 0.00138 (derived). Rounding of the SDs (plus or minus 0.05 each) moves the p only between 0.00073 and 0.00084 (derived).

The printed means are not in doubt on internal grounds. The weighted average of the two Table 2 means is 68.71 (derived), which agrees with the printed Table 1 total of 68.7. If the printed means were wrong, the total would also need to change. So the single cell that disagrees with the rest of the printed numbers is the p-value, whose stated test (unadjusted two-sample t-test, per footnote a) does not depend on any covariate. The counterfactual is therefore: a p of about 0.0008 would be the value consistent with the printed means, SDs and group sizes under the stated test, while 0.61 would require a mean difference near 0.3 years.

The table footnote names the t-test and the Methods describe covariate adjustment only for the PR models in Tables 3 to 5. An adjusted comparison of age by EDS status could give a different p, but no such model is printed or described for Table 2, and the footnote rules it out on its face. The counterfactual of a race-adjusted or sex-adjusted difference cannot be computed from the printed material.

## Falsification Checks & Alternative Explanations

The age finding was tested against the falsification fields required for DECISION_P_MISMATCH. Model adjustment: the footnote defines the Table 2 test as an unadjusted t-test of means, and the Methods describe covariate-adjusted models only for the PR analyses. Tailedness: both two-sided (0.00078) and one-sided (0.00039) pooled p-values are far from 0.61, so the mismatch does not depend on the tail choice. Methods quote: the paper's Results sentence "There were no differences in age, sex, smoking status, or CVD" is a restatement of the printed p, so it is consistent with 0.61 but does not by itself supply a computation. The alternative explanations considered were a different variance treatment (Welch, which does not reproduce 0.61), a df choice (no df from 2 to 1781 reproduces 0.61 at these means), a one-sided test (0.00039), and rounding of inputs (range 0.00043 to 0.00138). None reproduces 0.61.

The following discrepancies were observed and are not counted as findings:

1. Event duration total SD. Table 1 prints 4.1 for the total SD of event duration. The sex-specific rows (SD 4.1 and 5.3, n = 921 and 862) imply a total SD of at least 4.67 (derived), and the ESS rows (SD 5.0 and 4.0, n = 1538 and 245) imply at least 4.82 (derived) and a centre near 4.89. A single printed cell that is contradicted by the other cells falls under the single-cell typo exclusion, so it is recorded and not counted. This is the discrepancy most likely to be disputed, and it is flagged for review.
2. Total mean of N3 sleep. Table 1 prints 9.8 (SD 8.9) for N3 percentage. The sex rows (12.6 for female, 7.1 for male, with n = 921 and 862) give a derived weighted mean of 9.941, with a rounding band of 9.891 to 9.991 (derived). The printed total would need the female share of the N3-available sample to be about 49.1 percent (derived), against 51.7 percent of the full sample. A small undisclosed set of participants without N3 data could explain this, so it is not counted.
3. Table 1 percentage denominators. Smoking status prints 130 (7) and 1641 (93), which sum to 1771 rather than 1783; the printed percentages reproduce only at a denominator of 1771 (derived 7.3 and 92.7). Hypertension prints 1024 (58), which is 57.4 percent of 1783 and reproduces only near a denominator of 1766 (derived). Diabetes prints 364 (21), which is 20.4 percent of 1783 and reproduces near 1733 (derived). The paper does not disclose these missing counts, so they are not counted.
4. Race percentage in Table 2. White prints 580 (37) in the ESS of 10 or less column (n = 1538). 580/1538 = 37.7 percent (derived), which is 0.21 point beyond the printed-precision bound. The column sums to 100 with this cell at 37. Because it sits at the tolerance boundary and the column is consistent with a rounding convention, it is not counted.
5. Other p-values where the decision does not change. The race chi-square prints .001, while the derived chi-square with 3 df is 13.63 and p = 0.0035. BMI prints .01 for a t-test, while the derived two-sided p is about 0.0001. Loop gain prints .01, with a derived p of about 0.0001. Each derived p is significant at 0.05 as printed, so these are not counted.
6. Arousal intensity p = .14 is consistent with the printed means only if their rounding absorbs a difference of about 0.06, which is within the rounding range of 0.1. This is consistent and is not a discrepancy.
7. Sample flow. 2237 minus 95, 24 and 11 gives 2107 (derived), not 1783. The AHI above 5 criterion would account for the 324 difference, but no count is printed for that step. Not counted.
8. The precheck Carlisle baseline lead on the Table 1 sex strata is not applicable. Sex strata in an observational cohort are not randomized, so Carlisle's randomization-based method does not apply. Sex differences in BMI and sleep-stage measures give small p-values. Not counted.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED is provisional and is based only on printed values. The finding rests on the derived t statistic, computed from printed means, SDs and group sizes, because the paper does not print a t value. It does not use patient-level data, which were not available, and it does not use the supplementary tables, which were not in the cache. The finding does not state why the printed p-value differs from the derived value. It states only that the printed p is not reproduced from the printed summary statistics under the test named in the footnote. The four clean checks support internal consistency of Table 1 and one PR interval, and they do not cover the Table 3 to Table 5 estimates beyond that interval. Figure 1 was not used for any number. All derived values were computed from printed table values, and each rounding band is stated where it is used. The reviewer should assess discrepancy 1 (event duration SD) and the age finding together, because both depend on whether the printed total and split values are coherent.

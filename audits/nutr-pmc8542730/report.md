# Audit Report: nutr-pmc8542730

## Plain-language summary

This audit examined quantitative reporting and registry alignment in the machine-learning cluster analysis of beta-blocker efficacy across 15 659 patients with heart failure in sinus rhythm or atrial fibrillation (DOI 10.1016/S0140-6736(21)01638-X, PMC8542730). Four deterministic checks verified Table 1 sex counts and one-decimal percentages, Table 2 all-cause mortality odds ratios for overall sinus rhythm and atrial fibrillation cluster AF2, and alignment with the registered observational meta-analysis NCT00832442. All verified values reproduced cleanly.

## Target Work & Canonical Source Anchors

The study pooled participant-level records from nine randomised controlled trials (n=15 659 after exclusions from 18 240 total participants across contributing cohorts) and applied neural network-based variational autoencoders and hierarchical clustering separately within sinus rhythm (n=12 822) and atrial fibrillation (n=2837) strata. We inspected the Europe PMC JATS XML full text and ClinicalTrials.gov API v2 record NCT00832442 (observational meta-analysis, additionally registered under PROSPERO CRD42014010012).

## Audited Claims & Verbatim Quotes

In Table 1, sex counts across the sinus rhythm (n=12 822) and atrial fibrillation (n=2837) groups are women 3185 (24.8%) and 523 (18.4%) totalling 3708 (23.7%), and men 9637 (75.2%) and 2314 (81.6%) totalling 11 951 (76.3%) out of 15 659 patients. In Table 2, all-cause mortality in the combined sinus rhythm group (SR all) was 1121/6276 (17.9%) on placebo vs 907/6546 (13.9%) on beta blockers, yielding an odds ratio of 0.74 (95% CI 0.67 to 0.81; p<0.0001). Within atrial fibrillation cluster AF2, mortality was 50/338 (14.8%) on placebo vs 29/321 (9.0%) on beta blockers, giving an odds ratio of 0.57 (95% CI 0.35 to 0.93; p=0.023). Notice that the Abstract prints median overall age as 65 years whereas Results and Table 1 print 64 years (IQR 55 to 72), a minor text discrepancy outside integer contingency arithmetic.

## Deterministic Forensic Verification

1. Contingency verification of Table 1 baseline sex distribution ([3185, 523] women and [9637, 2314] men): row totals (3708 and 11 951), column totals (12 822 and 2837), grand total (15 659), and all six one-decimal percentages reproduce identically.
2. Log-scale confidence interval check for sinus rhythm all-cause mortality (OR 0.74, 95% CI 0.67 to 0.81, p<0.0001): geometric midpoint equals 0.737 with log-asymmetry z of 0.0928 and implied Wald p value of 4.97e-10, consistent with p<0.0001.
3. Log-scale confidence interval check for cluster AF2 all-cause mortality (OR 0.57, 95% CI 0.35 to 0.93, p=0.023): geometric midpoint equals 0.571 with log-asymmetry z of 0.0037 and implied Wald p value of 0.0242.
4. Registry alignment check against NCT00832442 (observational IPD meta-analysis, planned pooled sample 18 240, analysed 15 659 after LVEF/missing-data exclusions detailed in Figure 1): analysed-to-registered ratio is 0.859 with aligned mortality endpoint and zero retrospective-registration flags.

## Counterfactual Mechanism & Sensitivity Analysis

All tested table totals and mortality odds ratio bounds reproduced without arithmetic drift; sensitivity inspection confirms that the minor Abstract-versus-Table 1 median age difference (65 vs 64 years) lies in continuous descriptive summary text and does not alter any event denominator, cluster count, or odds ratio estimate.

## Falsification Checks & Alternative Explanations

Clustering reproducibility relies on participant-level baseline variables that are not publicly redistributed in XML tables, and continuous baseline variables (age, LVEF, BMI) were reported as medians and IQRs rather than parametric means and standard deviations. Observational registration under NCT00832442 and PROSPERO CRD42014010012 accounts for missing-data exclusions documented in Figure 1.

## Limitations & Scope of Verdict

Clustering reproducibility relies on individual-patient variables that are not publicly redistributed in XML tables, and continuous baseline variables (age, LVEF, BMI) were reported as medians and IQRs rather than parametric means and standard deviations. All audited mortality ratios and contingency totals remain internally consistent.

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)

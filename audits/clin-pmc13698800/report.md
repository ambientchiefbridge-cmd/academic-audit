# Audit Report: Incorporating Objective Behavioral and Biological Measures in a Large-Scale Decentralized Mobile Health Trial for Depression: Randomized Controlled Trial.

- Work ID: `clin-pmc13698800`
- Track: `clinical-trials`
- DOI: `10.2196/92589`
- PMCID: `PMC13698800`
- Journal: JMIR mental health

## Target Work & Canonical Source Anchors

- `pmc_pmc13698800` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13698800&retmode=xml` (SHA-256: `2bfc0f9fcb5ec1d8c7a92c758f850f52492976d936fced36940e10520dec08c2`)
- `ctgov_nct05183867` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05183867` (SHA-256: `307b5a1017506e4f76a443764d6e07fb8446e3c4d2abd6fe9081ab72d8281600`)

This bundle audits a 2026 JMIR Mental Health methods article describing the Behavior, Biology, and Well-being (BeWell) decentralized trial of the Healthy Minds Program app (NCT05183867). The paper reports data-collection methods, data completion and quality, and binary logistic regressions predicting completion and quality. The verification used the PMC JATS full text as the primary source. The ClinicalTrials.gov record is cached with the bundle, but no registry comparison check was run, so the registry record contributes no verified result. Figures and the Multimedia Appendix tables are not in the cached source and were not read.

## Audited Claims & Verbatim Quotes

The completion table footnote states: "(99.43) — — — — 867/869 (99.77) Microbiome (WGS) f 793/794 (99.87) — — — — 793/793 (100) a This table displays the amount of high-quality data out of the total number of returned data at each time point, with corresponding percentages in parentheses. b Data were not collected at that time point."

The Results report 971 retained participants out of 1156 enrolled, printed as 84%. Recomputed, 971/1156 is 84.00%.

The screening PHQ-9 summary reads: "White (861/1123, 76.67%), non-Hispanic (1003/1124, 89.23%), and women (869/1151, 75.50%). At screening, the sample had a mean PHQ-9 score of 10.67 (SD 4.90), indicating moderate depressive symptoms. Clinical interviews [ 32 ] determined that 69.55%" The reporting convention for the regressions reads: "were completed or of high quality at either week 4 or at 17-week follow-ups, respectively. Results of regression analyses were reported in terms of odds ratios (ORs) with 95% CIs. Data from duplicate enrollees were excluded (n=5) from all analyses. Ethical Considerations"

Three odds ratios were checked against their printed confidence intervals: "or week 17 follow-up questionnaires (OR 1.67, 95% CI 1.13-2.48; P =.01), behavioral tasks (OR 1.56, 95% CI 1.08-2.23; P =.02), and biological tasks (OR 1.58, 95% CI 1.18-2.11; P =.002). College graduates, compared" (behavioral completion, college graduates), "college, were significantly more likely to complete week 4 or week 17 follow-up questionnaires (OR 1.67, 95% CI 1.13-2.48; P =.01), behavioral tasks (OR 1.56, 95% CI 1.08-2.23; P =.02), and biological tasks (OR 1.58," (questionnaire completion, college graduates), and "1.13-2.48; P =.01), behavioral tasks (OR 1.56, 95% CI 1.08-2.23; P =.02), and biological tasks (OR 1.58, 95% CI 1.18-2.11; P =.002). College graduates, compared to participants who reported not having graduated from" (biological completion, college graduates).

## Deterministic Forensic Verification

Printed values are counts and percentages from Table 1, odds ratios with confidence intervals and P values from the text, and the PHQ-9 mean and SD. Derived values are the complements N minus n, log-scale CI midpoints, and Wald P values implied by the printed intervals. Six checks were executed with the repository verifiers for contingency tables, log-ratio intervals, and GRIMMER feasibility. All six returned REPRODUCED_CLEAN.

- chk-1 (contingency, questionnaire completion across five time points): printed N values 1025, 956, 941, 1001, and 946 match the row totals. Recomputed percentages are 98.732, 98.640, 98.618, 98.501, and 97.886, which print as 98.73, 98.64, 98.62, 98.50, and 97.89.
- chk-2 (contingency, 18 behavioral and biological cells in Table 1): every printed percentage reproduces at two decimals. Example: 1056/1121 is 94.2016 and prints as 94.20.
- chk-3 to chk-5 (log-ratio CI midpoints): for OR 1.56 (1.08 to 2.23), the log-scale midpoint is 1.5518, and under the printed rounding of the point estimate and both bounds the admissible midpoint range is 1.5466 to 1.5572. The Wald P implied by the printed interval is 0.0162 (printed .02). For OR 1.67 (1.13 to 2.48) the midpoint is 1.6743 and the implied P is 0.0105 (printed .01). For OR 1.58 (1.18 to 2.11) the midpoint is 1.5779 and the implied P is 0.0020 (printed .002).
- chk-6 (GRIMMER): with n=1156, mean 10.67, SD 4.90, and integer totals bounded 0 to 27, a feasible integer distribution exists. The kernel returned no anomaly.

Not counted: the UW-Madison quality odds ratio in Table 2, printed as 1.04 (0.20 to 19.15). Its printed interval is not symmetric on the log scale. The log-scale midpoint is 1.9570 and the symmetry statistic is 0.5433, so the verifier flags it under a symmetric-interval assumption. The printed P of .97 matches a Wald test centered on 1.04 (implied P 0.9731), and a symmetric Wald interval would run about 0.106 to 10.18. The paper does not name its interval method, so the case is recorded as an open question for review, not as a confirmed defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the percentage checks, the counterfactual is a different count or denominator. For 926/946, a denominator of 945 would print as 97.99 and 947 as 97.78, and a count of 925 or 927 with N=946 would print as 97.78 or 97.99. The printed 97.89 therefore fixes both values within the rounding interval, and only the exact pair 926 and 946 reproduces it.

For the odds ratios, the counterfactual is the log-scale midpoint of the printed interval. The OR 1.56 check passes because the midpoint range admitted by rounding, 1.5466 to 1.5572, overlaps the printed OR range of 1.555 to 1.565. A midpoint below 1.5466 or above 1.5572 would fail. The OR 1.67 and OR 1.58 midpoints (1.6743 and 1.5779) fall within rounding of their printed values.

For the UW-Madison quality row, a symmetric interval around 1.04 with the printed P value would be about 0.106 to 10.18. The printed interval 0.20 to 19.15 would arise under an asymmetric method such as a profile-likelihood or penalized interval. Which method was used is not stated, so this row is not treated as a finding.

## Falsification Checks & Alternative Explanations

Truncation was tested against rounding for the 97.89 cell. Truncation would print 97.88 for 97.886, so the printed value is consistent with rounding and not with truncation.

The complement counts are not printed. Their use is a derived construction, so the row totals are tautological and the percentage comparisons carry the test. Any other denominator would move the printed percentages, and none of the 18 Table 1 cells required one.

Symmetric log-scale intervals were assumed for the three included odds ratios, which is the Wald form. The paper does not name its method. Those three rows reproduce under that assumption, so they do not depend on evidence against it.

For the UW-Madison quality row, two alternatives were considered: an asymmetric interval (profile-likelihood or penalized) paired with a Wald P value, and a transcription error in one bound. Neither is established by the cached source.

The PHQ-9 check assumes the screening summary describes the enrolled sample of 1156, as the sentence follows the enrolled-sample description. Other sample sizes were not tested.

## Limitations & Scope of Verdict

This verdict covers six arithmetic checks on Table 1, Table 2, and one descriptive summary. It does not evaluate the trial's efficacy, which the paper states is outside its scope, and it does not evaluate the regression models beyond the printed odds ratios and P values. Supplementary tables (Multimedia Appendix 1, Tables S7 to S13) are not in the cached source, so the sub-analyses they contain were not checked. Figures, including the CONSORT diagram and the data-quality visualizations, were not read. The registry record was not compared with the paper. The UW-Madison quality row is reported for review and is not counted in the verdict.

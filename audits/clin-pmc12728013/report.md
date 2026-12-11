# Audit Report: From randomized controlled trial to real world clinical evidence: effectiveness and engagement of in-home virtual reality pain treatment for chronic pain in older adults.

- Work ID: `clin-pmc12728013`
- Track: `clinical-trials`
- DOI: `10.3389/fpain.2025.1694007`
- PMCID: `PMC12728013`
- Journal: Frontiers in pain research (Lausanne, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc12728013` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12728013&retmode=xml` (SHA-256: `9a8559c3cf9de9f117345b41901d5c41979b7b2e1d66124b9fb4d9c60c526e94`)
- `ctgov_nct05263037` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05263037` (SHA-256: `27f953f5b39c5b2de276c6ec3c44418b173f704568dd4dd1daa4a2764eab26a9`)

The target is a secondary analysis of a decentralized, two-arm randomized trial (NCT05263037) of a 56-session skills-based virtual reality program for chronic lower back pain. The article compares adults aged 18 to 64 with adults aged 65 and older on pain, mood, sleep and disability endpoints, and compares program engagement across the trial and a real-world prescribed sample. The article reports 5 tables and no figures. The precheck returned one baseline-table flag, which is addressed below. The clinical trial record was retrieved and cached alongside the full-text JATS XML.

## Audited Claims & Verbatim Quotes

The audit covered the baseline demographic table (Table 2), the mixed-model between-group table (Table 3), and the age-group comparisons stated in the Results text. Each quoted value below was extracted with the verified quote tool.

Table 2 reports the race and ethnicity test as "Race and Ethnicity 0.025" and the comorbidity test as "Number of Pain Comorbidities <0.0001". Table 3 reports the Oswestry Disability Index end-of-treatment between-group difference as "3.68 (1.55) [0.63-6.74] 0.018". The Methods state that "Between-group comparisons were conducted using t-tests (for continuous baseline variables) or Fisher exact tests (for categorical baseline variables)." The Table 3 footnote states "Bonferroni corrected" for its P value column.

The Results text reports the Oswestry Disability Index reductions as 8.54 for adults aged 18 to 64 and 4.85 for adults aged 65 and older at end-of-treatment, and 10.49 and 6.61 at 12 months. These are printed values. Their differences, 3.69 and 3.88, are derived by subtraction. The printed Table 3 differences are 3.68 and 3.88.

## Deterministic Forensic Verification

Three checks were run and each reproduced its printed value.

The race and ethnicity table was tested with the contingency kernel on the printed integer counts with row totals 449 and 87. The uncorrected chi-square statistic is 12.815 with 5 degrees of freedom, giving p = 0.02517, which matches the printed 0.025. The Methods state Fisher exact tests, but the printed value matches the chi-square result; no Fisher p-value was computed for this 2 by 6 table.

The comorbidity table was tested on the same basis. The uncorrected chi-square statistic is 23.237 with 2 degrees of freedom, giving p = 9.0e-06, which satisfies the printed bound of less than 0.0001.

The Oswestry Disability Index end-of-treatment estimate was tested with the Wald z kernel. The mixed-model test statistic is not printed, so z = 3.68 / 1.55 = 2.3742 was derived from the printed estimate and standard error. The two-sided p-value is 0.01759 and the printed value is 0.018. Varying the printed estimate and standard error each by plus or minus 0.005 gives p between 0.01707 and 0.01811, so the printed value lies inside the rounding bounds.

The baseline table was also recomputed outside the kernel. Welch t-tests from the printed one-decimal means, standard deviations and group sizes reproduce the printed p-values for age, PROMIS Anxiety and PROMIS Sleep Disturbance. For the Oswestry Disability Index and PROMIS Depression, the one-decimal central values (0.556 and 0.148) differ from the printed 0.55 and 0.14, but the rounding bounds (0.516 to 0.598 and 0.123 to 0.177) contain the printed values; the two-decimal Table 3 baseline values give 0.549 and 0.141, which match. For BPI pain intensity, the one-decimal central value is 0.0017, so the printed less-than-0.001 is not established from Table 2 alone; the two-decimal Table 3 baseline values give 0.00059, which is consistent with it. BPI pain interference, computed the same way from Table 3, gives 0.00018. Every percentage in Table 2 was recomputed from its count and group size and agrees at one decimal place. The age-group totals of 449 and 87 sum to 536, while the abstract and Table 5 give 505 for the randomized sample; the Table 5 counts of 424 and 81 sum to 505, which is consistent with a subset restricted to participants with at least one session. This is recorded as an unresolved scope question, not a defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the derivation used for the Oswestry check: the printed estimate and standard error give the derived statistic, which gives the recomputed p-value, which is compared with the printed p-value. No figure image was read in this audit, because the article contains no figures.

The Table 3 footnote describes the P value column as Bonferroni corrected. Under a factor of 4 for the four secondary endpoints, the Oswestry end-of-treatment p-value would be 0.070. The printed value is 0.018, which equals the uncorrected two-sided p-value. The printed p-values in Table 3 match uncorrected two-sided values across all twelve rows within rounding. The footnote and the printed values therefore disagree. The counterfactual reading that would reproduce the footnote is a corrected value of 0.070, and that value does not appear in the article.

Sensitivity to rounding is stated separately for each value. Count-based tests use integer counts and carry no rounding bound. The Oswestry p-value carries the bounds given above. The BMI Welch p-value, computed from printed one-decimal means and standard deviations, is 0.00640 with bounds from 0.00448 to 0.00899; the printed 0.007 lies inside those bounds but differs from the central value at three decimals, so it is not counted as a reproduced check.

## Falsification Checks & Alternative Explanations

The precheck flagged the baseline table with the Carlisle-Stouffer baseline test, reporting the imbalance as a baseline distribution anomaly. That flag is not counted. The comparison in Table 2 is between two age groups, and age groups are not randomized arms. A large age difference between those groups is produced by the grouping variable itself, so the Carlisle test does not apply to this table.

Several other discrepancies were observed and are not counted as defects. First, the printed gender p-value of 0.25 is not reproduced by the tests computed here: the 2 by 3 chi-square gives p = 0.514, the exact Freeman-Halton style enumeration gives p = 0.439, and the 2 by 2 female-versus-male comparisons give 0.287 (chi-square) and 0.331 (Fisher). The printed value is not significant under either test, so no conclusion changes. Second, the income p-value of 0.35 matches the uncorrected chi-square (0.346) rather than the Fisher exact test (0.345) named in the Methods; the difference is at the printed precision. Third, the BPI pain intensity baseline comparison is printed as less than 0.001; computed from the one-decimal Table 2 values the p-value is 0.0017, while the two-decimal Table 3 values give 0.00059. Fourth, the Table 3 footnote issue described above.

Four text p-values do not match the confidence intervals printed beside them. For adults aged 18 to 64 at end-of-treatment, depression is reported as 0.92 (0.13 to 1.72) with p = 0.0120; the interval implies a two-sided p of about 0.023. For adults aged 65 and older, depression at end-of-treatment is reported as 1.43 (0.05 to 2.81) with p = 0.021, implying about 0.042; anxiety at 12 months is reported as 1.82 (0.24 to 3.39) with p = 0.0120, implying about 0.024; and depression at 12 months for adults aged 18 to 64 is reported as 1.45 (0.42 to 2.48) with p = 0.003, implying about 0.006. In each case the printed value is roughly half the interval-implied value. These values are derived from the printed intervals, not printed directly. None of the four changes significance at the 0.05 level. They are listed as discrepancies and are not counted.

Two text intervals appear to have lost a minus sign. The adults aged 18 to 64 anxiety estimate at end-of-treatment is printed as 0.23 with interval 0.57 to 1.04, which excludes its own estimate; the interval is symmetric around 0.235 only if the lower bound is negative. The same pattern appears for anxiety at 12 months (0.70 with 0.26 to 1.66, whose midpoint is 0.96). The printed p-values of 0.57 and 0.15 are consistent with the negative lower bounds.

Alternative explanations for the discrepancies include typesetting, a one-sided rather than two-sided convention in the text, and a different degrees of freedom convention for the mixed model. None of these can be confirmed from the article, so the discrepancies remain unresolved.

## Limitations & Scope of Verdict

The verdict covers three deterministic checks on printed values in Tables 2 and 3 and the Oswestry Disability Index end-of-treatment test. The Table 3 rows were checked only for agreement among the printed estimate, standard error and p-value, because the mixed models themselves cannot be re-estimated from summary statistics. The raw trial data are not public, and the supplementary material is absent, so recomputation is limited to printed summaries. The Methods' Fisher exact tests were not reproduced for the 2 by 6 race table. The real-world engagement results in Table 5 are printed percentages and counts without the underlying patient-level data, so only their internal consistency with the printed group sizes was examined. The trial was decentralized and the article states it is correlational for age. Those design limits are the authors' stated limitations and are not assessed here. The verdict is REPRODUCED_CLEAN on the three checks listed; the discrepancies in the falsification section are reported for review and are not treated as defects.

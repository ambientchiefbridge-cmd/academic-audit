# Audit Report: Outcomes of patients with end-stage kidney disease hospitalized with COVID-19.

- Work ID: `nutr-pmc7428720`
- Track: `nutrition-epi`
- DOI: `10.1016/j.kint.2020.07.030`
- PMCID: `PMC7428720`
- Journal: Kidney international

## Target Work & Canonical Source Anchors

- `pmc_pmc7428720` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7428720&retmode=xml` (SHA-256: `37cda42d9fc8c245de4ddcfd2685c84cc1ec92f5a3ba6ba3e795f3273e59d364`)

The target is a retrospective observational cohort study from 13 hospitals of one New York health system. Admissions with COVID-19 from March 1, 2020 to April 27, 2020 were eligible, and follow-up ran through May 27, 2020. The Results text prints a cohort of 10,482 patients: 10,063 without end-stage kidney disease (ESKD) and 419 with ESKD. The primary outcome is in-hospital death. The secondary outcomes are mechanical ventilation and a hospital length of stay of 7 days or more. The paper prints four tables. The audit used the JATS full text cached from the canonical source. The printed counts used here come from the Results paragraph on cohort flow and from Table 1, plus the HD-access sentence in the Results. Supplementary Tables S1 and S2 are cited in the text but were not retrieved for this audit. Figure 1 (cohort flowchart) was not read, and no value was taken from any figure image. The precheck found no retracted references and no trial registration identifiers. Reference-level citation lookups returned HTTP 429 and were not completed.

## Audited Claims & Verbatim Quotes

The audit tested whether printed subgroup counts sum to the printed group totals, and whether the printed percentages reproduce from those counts. Six reconciliations were run.

1. Results cohort flow: "Of the included cohort, 7624 (72.7%) were discharged home, 2684 (25.6%) died, and 174 (1.7%) were still admitted. Within the cohort, 7346 (73%) patients in the non-ESKD group were discharged home, and 278 (66.3%) in the ESKD group."
2. Table 1 race/ethnicity block for the non-ESKD group (n = 10,063) and the ESKD group (n = 419), from "Race/Ethnicity Hispanic 2096 (20.8) 87 (20.8)" through "Unknown 717 (7.1) 18 (4.3)".
3. Table 1 insurance block for both groups, from "Commercial 3104 (30.8) 37 (8.8)" through "Other 119 (1.2) 2 (0.5)".
4. Results dialysis access: "Within the HD group, 335 (82.1%) had permanent vascular access" and "73 (17.9%) had an HD catheter", with "408 (97.4%) were on hemodialysis" in the same paragraph.

The methods sentence used as the falsification anchor is: "For patients who had multiple qualifying hospital admissions, we included only the first hospitalization."

## Deterministic Forensic Verification

Each reconciliation used the `supplement_conservation` check in `denominator_conservation` mode with zero declared exclusions. Every printed count below is taken directly from the quoted text. The sums, differences, and recomputed percentages are derived by the audit.

- Check chk-1 (cohort flow): 7346 + 278 = 7624, the printed discharged total. Difference 0. Recomputed percentages: 7346 / 10063 = 73.0% (printed 73%), 278 / 419 = 66.3% (printed 66.3%), and 7624 / 10482 = 72.7% (printed 72.7%). All three round to the printed value.
- Check chk-2 (non-ESKD race): 2096 + 1991 + 3476 + 1783 + 717 = 10063, the printed group n. Difference 0. Recomputed percentages 20.8, 19.8, 34.5, 17.7, and 7.1 all match the printed values.
- Check chk-3 (ESKD race): 87 + 152 + 93 + 69 + 18 = 419, the printed group n. Difference 0. Recomputed percentages 20.8, 36.3, 22.2, 16.5, and 4.3 all match.
- Check chk-4 (non-ESKD insurance): 3104 + 2042 + 4677 + 121 + 119 = 10063. Difference 0. Recomputed percentages 30.8, 20.3, 46.5, 1.2, and 1.2 all match.
- Check chk-5 (ESKD insurance): 37 + 81 + 299 + 0 + 2 = 419. Difference 0. Recomputed percentages 8.8, 19.3, 71.4, 0.0, and 0.5 all match.
- Check chk-6 (HD access): 335 + 73 = 408, the printed HD count. Difference 0. Recomputed percentages 82.1 and 17.9 match.

Across the 25 recomputed percentages in these six reconciliations, the largest absolute difference between the recomputed value and the printed value is 0.048 percentage points. This is derived from the recomputed values and the printed values. Every value rounds to its printed one-decimal figure.

Table 2 odds ratios, intervals, and p values were compared with a two-sided Wald p value derived from the printed odds ratio and printed 95% interval on the log scale. These derived values are not counted as findings. The unadjusted in-hospital death row gives a derived p of 0.0025 against a printed 0.003. The comorbidity-adjusted death row gives 0.0076 against a printed 0.006. The unadjusted mechanical ventilation row gives 0.582 against a printed 0.60, and the demographic-adjusted row gives 0.543 against 0.56. Each pair falls on the same side of 0.05, so no significance decision changes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was confirmed, so no counterfactual value is asserted. The kernel tolerance for a one-decimal percentage flags a row only when the derived and printed values differ by more than 2 x 0.05 = 0.10 percentage points. For a whole-number percentage such as the printed 73%, the threshold is 2 x 0.5 = 1.0 point. The largest residual in the one-decimal rows is 0.048 points, and the whole-number row differs by 0.0001 points. No row approaches either threshold. The count sums have zero difference, so the denominator checks have no sensitivity to rounding in the counts themselves, which are printed as integers.

## Falsification Checks & Alternative Explanations

The denominator checks depend on the printed group totals being the denominators of the printed percentages. An alternative explanation is that the percentages were computed on a smaller non-missing denominator. The Table 1 rows that report missingness (for example BMI missing 1101 and 20) are printed separately, and the printed percentages reproduce on the full group totals, so this explanation is not supported by the printed values. A second alternative is that Table 1 counts reflect imputed data. The Methods describe multiple imputation for the regression models and describe Table 1 as descriptive proportions. The audit could not confirm which data underlie Table 1 and does not assert either reading. A third alternative is that the cohort totals differ from the subgroups because of exclusions. The Methods list transfer-out and obstetric exclusions at the cohort level, and the printed 10,482 equals 10,063 plus 419, so no subgroup-level exclusion is implied by the printed counts.

Two discrepancies were seen and are not counted as findings. First, in Table 4, the Cancer row for Model 1 prints an odds ratio of 1.96 with a 95% interval of 0.74 to 1.15. The printed interval does not contain the printed point estimate. The same row's univariable interval (0.81 to 3.32) and Model 2 interval (0.72 to 4.34) suggest a single-cell transcription issue, so this is recorded as a discrepancy only. Second, the Table 2 p values differ from the Wald values derived above by up to about 0.018 (the mechanical ventilation unadjusted row). The Methods state that pooled estimates were computed with Rubin's rules after multiple imputation, so an exact match from printed intervals is not expected. The differences do not change any significance decision and were not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that six count reconciliations from the main text and Table 1 hold, with printed subgroup counts summing to printed totals and printed percentages reproducing at one decimal place. It does not assess the regression estimates in Tables 2 to 4 beyond the interval and p value comparisons noted above. Individual-level data, the imputed datasets, and the death counts underlying the printed 31.7% and 25.4% in-hospital death rates are not printed in the paper, so those rates were not recomputed. Supplementary Tables S1 and S2 were not retrieved. The study design, the choice of covariates, and the causal interpretation of the odds ratios were not evaluated. The check set is limited to what the printed tables and text allow, and no claim about the correctness of the clinical conclusions is made.

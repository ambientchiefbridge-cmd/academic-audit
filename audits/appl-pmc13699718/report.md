# Audit Report: Heart Failure Phenotypes and Trajectory by Gender Identity in a National Veteran Cohort.

- Work ID: `appl-pmc13699718`
- Track: `applied-econ`
- DOI: `10.1016/j.jacadv.2026.103198`
- PMCID: `PMC13699718`
- Journal: JACC. Advances

## Target Work & Canonical Source Anchors

- `pmc_pmc13699718` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13699718&retmode=xml` (SHA-256: `99d88f271b971a7c3accff3a85e40883ed68bd251ba81817d2d43ef8d55e0969`)

The target is a 2026 cohort study of veterans receiving care in the Veterans Health Administration, with primary care encounters from 2010 to 2019. The analytic sample is 1,103,923 veterans: 144,300 cisgender women, 917,466 cisgender men, and 42,157 transgender and gender diverse (TGD) veterans (7,991 transfeminine, 7,129 transmasculine, and 27,037 unclassified TGD). Table 1 gives baseline characteristics by group. Tables 2 to 4 give events, incidence rates per 1,000 person-years, and Cox hazard ratios for any heart failure (HF), HFrEF, HFpEF, HFpEF with ejection fraction decline, and HF with improved ejection fraction (HFimpEF). Model 1 adjusts for age, race, Hispanic ethnicity and sexual minority identity. Model 2 adds clinical, socioeconomic and instrumental covariates. The paper states that analyses used R 4.4.1. The canonical source is the cached PMC full text in JATS form. Its four tables and their footnotes are printed in the text and were used directly. The supplemental material is referenced but was not retrieved.

## Audited Claims & Verbatim Quotes

The audit covered five groups of printed statements.

1. Table 1 counts and one-decimal percentages for each group. Example printed row: "Unknown 11,508 (8.0) 69,551 (7.6) 393 (4.9) 382 (5.4) 1,400 (5.2)".
2. Hazard ratios, confidence intervals and p values in Tables 2 to 4. Example printed cell sequence: "1.09 [0.99-1.20] 0.074" (Table 2, transmasculine, Model 2, versus cisgender women).
3. Sample flow and the TGD count in the Methods and Results: "This EHR-based cohort contains data from 1,144,148 veterans", "we excluded 40,225 individuals with prevalent HF", and "a total of 42,157 (3.8%) were classified as TGD".
4. Interpretive statements in the Results and Discussion that depend on these numbers, such as the claim that transmasculine veterans "consistently experienced lower HFpEF risk than cisgender men". These are assessed in the inventory and in the list of unsealed items below.
5. Results-text estimates that cite a table. Two do not match. The text gives the HFpEF hazard ratio for TGD veterans versus cisgender women as "1.17 [1.08-1.27]", and the Table 3 row prints "1.22 [1.13-1.31]". The text gives the transfeminine incidence rate as "6.22 (95% CI: 5.66-8.83)", and the Table 2 row prints "6.22 [5.66-6.83]".

## Deterministic Forensic Verification

The verification ran and sealed 117 kernel checks. Four are discrepancies and 113 are clean.

The four discrepancies are text-against-table comparisons (claim_consistency, mode matched), each recorded at tier 2:

- HFpEF, TGD versus cisgender women, Model 1: hazard ratio 1.17 in the text against 1.22 in Table 3 (gap 0.05), lower limit 1.08 against 1.13 (gap 0.05), and upper limit 1.27 against 1.31 (gap 0.04). The combined rounding tolerance is 0.01. The text describes the Model 1 adjustment set and cites Table 3.
- Any HF, transfeminine incidence rate: upper limit 8.83 in the text against 6.83 in Table 2 (gap 2.00). The rate and lower limit agree. The Poisson limit for 446 events is about 6.83, so the table value is the coherent one.

The 113 clean checks are:

- 56 hazard-ratio rows, one per printed Cox estimate (table_ratio_and_subgroup, mode log_ratio_ci_midpoint, with the printed p as reported_p). All 56 pass the geometric-midpoint and decision tests. Rounding the printed ratio and interval limits to their last printed digit allows a log-scale asymmetry of at most 0.0232, in Table 4 HFimpEF Model 2 versus cisgender women.
- 4 Table 1 contingency checks, one per category block whose categories sum to the group n: race, ethnicity, suicide attempt, and military sexual trauma. Each covers all five groups as columns. The counts sum to each header n, and all 80 printed one-decimal percentages reproduce on that n.
- 7 Table 1 contingency checks for single-count rows (sexual minority identity, statin use, alcohol use disorder, homelessness, depression, general anxiety, and HIV), each over the five group columns. All 35 printed percentages reproduce on the group n.
- 40 Table 1 count reconciliations (supplement_conservation, denominator conservation) for the eight blocks with footnoted missing counts (marital status, hypertension, smoker status, total cholesterol, HDL, LDL, diabetes, and chronic kidney disease), each for five groups. In every case the block's counts plus the printed number missing equal the group n.
- 6 count-sum checks: the abstract event total (99,905 + 4,783 + 3,078 = 107,766), the TGD n (7,991 + 7,129 + 27,037 = 42,157), the sample flow (1,103,923 + 40,225 = 1,144,148), and the TGD event totals in Tables 2 and 3 (3,078, 1,164 and 1,171).

Of the 113 clean checks, 67 are substantive: the 56 hazard-ratio rows and the 11 Table 1 percentage checks. The 46 count reconciliations are supporting arithmetic. The verdict rests on the four text-against-table discrepancies.

By hand, without a kernel check, all 24 printed incidence-rate intervals in Tables 2 to 4 were compared with exact Poisson limits for the printed event counts. Twenty-three match within rounding. The exception is Table 2, unclassified TGD (2,124 events, rate 8.89, interval 8.52 to 9.27). The exact upper limit is 9.276, which rounds to 9.28, not 9.27. No rate inside the printed rounding window of 8.89 reproduces both printed limits.

Unsealed items, with the computed values:

- Table 3, HFrEF, transmasculine versus cisgender men, Model 1: HR 0.76 [0.66-0.88], printed p 0.003. The log-scale Wald p implied by the printed interval lies between 0.00006 and 0.00048 across rounding bounds. The Model 2 row with the same HR and interval prints p below 0.001. The kernel mode tests decisions, not exact p values, so this row is listed rather than sealed as a finding.
- Table 3, HFrEF, transfeminine versus cisgender men, Model 1: HR 0.74 [0.63-0.86], printed p 0.001. The implied p lies between 0.00005 and 0.00038.
- The cisgender-women-to-men ratio implied by each TGD row (HR versus women divided by HR versus men) differs across rows beyond rounding. Table 2 Model 1: 1.82 to 1.85 for transfeminine against 1.63 to 1.67 for transmasculine. Table 2 Model 2: 1.48 to 1.52 against 1.36 to 1.39. Table 3 HFpEF Model 1: 1.41 to 1.43 against 1.25 to 1.28. Table 3 HFrEF Model 1: 2.66 to 2.71 against 2.44 to 2.48. A single model would give one ratio, but the Methods do not say whether one model or separate models were fitted.
- Table 1 percentages in the eight missing-data blocks use the non-missing total as denominator, which is not printed. The kernel cannot bind them. By hand, every printed percentage reproduces on the block total for all five groups.

## Counterfactual Mechanism & Sensitivity Analysis

The HFpEF sentence would match Table 3 if it read 1.22 [1.13-1.31]. Both versions are above 1 with a lower limit above 1, so the stated direction and significance do not change. The transfeminine interval would match Table 2 if one digit changed, from 8.83 to 6.83. The abstract uses neither value.

![Mechanism diagram](diagrams/mechanism.svg)

The two unsealed p values are the only printed p values in Tables 2 to 4 that fall outside the range the printed interval allows. Solving the log-scale Wald relation at the printed point estimates gives the intervals that would reproduce the printed p values. For transmasculine Model 1 (HR 0.76), a p of 0.003 requires an interval of about 0.63 to 0.91, against the printed 0.66 to 0.88. For transfeminine Model 1 (HR 0.74), a p of 0.001 requires an interval of about 0.62 to 0.89, against the printed 0.63 to 0.86. The other 54 printed p values lie within the range their intervals allow after rounding.

For the intervals, the rounding sensitivity used a half unit of the last printed digit on each of the three printed numbers. The largest log-scale asymmetry this allows is 0.0232, so the printed intervals are nearly symmetric on the log scale and the midpoint checks pass. For the unclassified TGD incidence rate, the upper limit 9.27 requires a rate of at most 8.888. The lower limit 8.52 requires a rate of at least 8.889. Both cannot hold at once, so the printed interval cannot be reproduced under the exact Poisson method at any rate within the printed rounding window. The gap is 0.006 at the printed precision.

For the cross-row ratios, the sensitivity reading depends on model structure. If one model with all identity groups was fitted, the implied cisgender-women-to-men ratio should be the same in every TGD row; the observed values do not overlap even after rounding. If separate models were fitted, variation is expected. This is the main unresolved structural question.

## Falsification Checks & Alternative Explanations

- Different model or subgroup for the HFpEF sentence. The Model 2 estimate is 1.01 [0.94-1.09], and the three subgroup estimates are 1.19, 1.25 and 1.22 in Model 1. None prints 1.17 [1.08-1.27]. The second estimate in the same sentence, versus cisgender men, matches Table 3 exactly.
- Different interval method for the transfeminine rate. The table footnote states the Poisson distribution, and only the table value fits it.
- Test choice for the two p values. The paper names Cox models but not the variance estimator or the p-value method. A profile-likelihood interval would not be symmetric on the log scale. The printed intervals are nearly symmetric, so this does not account for the gap, but the text does not confirm it either. The paper also pools 10 imputed data sets with Rubin rules and does not print the pooled degrees of freedom, on which an exact p value would depend. The two p values are therefore listed as unsealed, not as findings.
- Model structure. The Methods say cisgender men and women serve "as referent groups", which fits a single multi-category model. They do not say so explicitly, so the cross-row ratio variation is not sealed.
- Subgroup totals. The TGD n, the sample flow, and the TGD event totals reconcile exactly, so no missing-subgroup explanation is needed.
- Text statements. The Discussion says transmasculine veterans "consistently experienced lower HFpEF risk than cisgender men". The Model 1 p is 0.357 (HR 0.94, interval 0.82 to 1.07). Model 2 is 0.85 (p 0.022). The point estimate is below 1 in both models, but significance holds only in Model 2. The Results and Discussion also say TGD veterans have higher anxiety. Pooled TGD prevalence is 1,455 / 42,157 = 3.45% against 3.42% for cisgender women (printed 3.4), and transmasculine prevalence is printed as 3.2%. The difference is against cisgender men only.
- Study window. The inclusion window is October 1, 2010 to September 30, 2019, but the index-date window begins October 1, 2009. The text does not explain the difference.
- Follow-up. The Abstract gives a median follow-up of 9.4 years, while the Limitations call follow-up modest. Person-years are not printed, so neither statement can be recomputed.
- Missing data. The Methods report multiple imputation by chained equations with 10 data sets. Table 1 footnotes print large missing counts (for example 258,151 cholesterol values among cisgender men, 28.1%). The analytic n of each Cox model is not printed.
- Other labels. The footnotes list missing counts for "pain", which has no printed row. The variable described as a tally of anti-TGD policies is said to have higher values meaning more legal protections. The CKD stage label "<9" should read "<90". None of these changes a printed number.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on two places where the Results text and the tables print different numbers. The headline hazard ratios in the abstract match Table 2 and are not affected. The paper does not say which printed version of the HFpEF estimate is correct. It does not assess causal interpretation, the validity of the NLP and ICD classification (the paper reports a positive predictive value of 31.1% for TGD status), or the sensitivity analysis, whose supplemental tables were not retrieved. The kernel cannot test exact p values against intervals, single incidence rates, or cross-row model structure. Those items were checked by hand or listed as unsealed, and they do not enter the verdict. Person-years are not printed, so incidence rates can be checked only through the Poisson relation for event counts. The analytic sample size of each Cox model is not printed. Figures other than the printed tables were not used.

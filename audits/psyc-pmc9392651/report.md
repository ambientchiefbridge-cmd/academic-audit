# Audit Report: A new prediction model for ventricular arrhythmias in arrhythmogenic right ventricular cardiomyopathy.

- Work ID: `psyc-pmc9392651`
- Track: `psych-behavior`
- DOI: `10.1093/eurheartj/ehac180`
- PMCID: `PMC9392651`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc9392651` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9392651&retmode=xml` (SHA-256: `361cf1bbc04dc1b8242bbb64eaf368b23db627f3dca2ada6ea51caa68b368900`)

The target article is a cohort study of patients with definite arrhythmogenic right ventricular cardiomyopathy (ARVC) and no sustained ventricular arrhythmia (VA) at baseline. The article reports 528 patients enrolled from five registries, followed for a median of 4.83 years (interquartile range 2.44 to 9.33). The printed composite outcome is 146 patients (27.7 percent). A Cox model with bootstrap internal validation was built from eight pre-specified predictors, and the final model retains seven of them after backward selection removed left ventricular ejection fraction.

The article contains two tables. Table 1 gives baseline counts and percentages by outcome group, with group totals of 528 (all patients), 382 (no sustained VA) and 146 (sustained VA). Table 2 gives hazard ratios with 95 percent confidence intervals. The cached JATS XML was used. No value was read from a figure image.

Note on the scaffold: the work metadata lists the track as psych-behavior and the subfield as Psychology. The article is a clinical cardiology study. The metadata was left unchanged.

## Audited Claims & Verbatim Quotes

Four Table 1 rows were audited. Each row gives a count and a percentage for the total cohort and for the two outcome groups. Verbatim sources include "Male sex 236 (44.7) 155 (40.6) 81 (55.5)", "Proband status 263 (49.8) 151 (39.5) 112 (76.7)", "Treatment at baseline ICD 218 (41.3) 136 (35.6) 82 (56.2)", and "Cardiac syncope 107 (20.3) 59 (15.4) 48 (32.9)".

Two Table 2 hazard ratio rows were audited: the final-model male sex row, "1.63 (1.17-2.29)", and the final-model RVEF row, "1.03 (1.01-1.04)".

The Results text gives the first sustained VA type: "appropriate ICD therapy ( n = 102, 70.0%), followed by spontaneous sustained VT ( n = 35, 23.9%), SCA ( n = 6, 4.1%), and SCD ( n = 3, 2.0%)". The denominator 146 is the composite-outcome count printed as "146 (27.7%) patients experienced the composite outcome", and the four printed counts sum to 146 (102 + 35 + 6 + 3).

The Methods state that the association between predictors and outcome "was assessed using Cox regression", and the Table 1 footnote states that "Variables are expressed as frequency (%), mean ± standard deviation, or median (IQR)". These statements were used as the methods quotes for the checks.

Not audited as numeric checks: the optimism-corrected C-index (0.77, 95 percent CI 0.73 to 0.81), the calibration slope, the decision-curve net benefit, the 5-year survival, and the event rate of 5.6 percent. Their inputs (bootstrap output and the full model data) are not printed.

## Deterministic Forensic Verification

Six checks are counted in this bundle.

- chk-1 to chk-4 (contingency, Table 1): for each row, the printed count and percentage were compared with the group denominator (528, 382 or 146). The two-cell tables use the derived complements (for example, 382 minus 155 is 227). The row totals and column totals in each table are consistent with the printed totals. All four rows reproduce at one decimal. Example: 236 of 528 gives 44.6970 percent (derived), printed 44.7. Each neighbouring count gives a different printed value, so the counts are fixed by the percentages.
- chk-5 and chk-6 (table_ratio_and_subgroup, Table 2): the geometric midpoint of each printed confidence interval was compared with the printed hazard ratio over the rounding box of the three printed values. For male sex (final model), the midpoint is 1.6369 (derived), and the rounding box gives [1.6316, 1.6421] (derived), which overlaps the printed interval [1.625, 1.635). For RVEF (final model), the midpoint is 1.0249 (derived), and the rounding box gives [1.0199, 1.0299] (derived). Agreement holds only in the upper part of that box, so this check passes with a narrow margin.
- Not counted (event types): the four first-event percentages were compared with their counts over the denominator 146. The exact shares are 69.8630, 23.9726, 4.1096 and 2.0548 percent (derived). Rounded to one decimal, these are 69.9, 24.0, 4.1 and 2.1 percent (derived), which sum to 100.1. The printed values 70.0, 23.9 and 2.0 do not match any integer count over 146 under rounding at one decimal, and the printed values sum to 100.0. This comparison is reported as an uncounted discrepancy, not as a check (see the falsification section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three paths. The Table 1 path tests count and percentage pairs over group denominators. The Table 2 path tests whether the printed hazard ratio is the geometric midpoint of the printed interval. The event-type path tests whether the printed percentages follow from the printed counts over 146.

For the event-type percentages, the counterfactual test asks which printed value would have followed from the printed count. For appropriate ICD therapy (102 of 146), the value is 69.9 percent (derived). The printed 70.0 would need a count between 102.13 and 102.27 (derived), which is not an integer. For spontaneous VT (35 of 146), the value is 24.0 percent (derived), and 23.9 would need a count between 34.82 and 34.97 (derived). For SCD (3 of 146), the value is 2.1 percent (derived), and 2.0 would need a count between 2.85 and 2.99 (derived).

The sensitivity bound for each percentage is the rounding interval of the printed value (plus or minus 0.05 percentage points at one decimal). Under that bound, the event-type discrepancy does not depend on rounding: the gap between 70.0 and 69.86 is 0.14 percentage points, which is nearly three times the half-unit of the printed decimal place. The Table 2 checks have a narrower margin, as the RVEF row shows.

## Falsification Checks & Alternative Explanations

For each Table 1 check, the methods quote is the table-footnote statement of how frequencies are expressed. For each Table 2 check, the methods quote is the Cox-regression statement. These quotes were used to rule out a different denominator or a different model type.

For the event-type finding, the alternative explanations were tested against the printed text. A denominator other than 146 is not supported: the four printed counts sum to exactly 146, and the composite-outcome count is printed as 146. A missing-data denominator is not supported: the Table 1 footnote applies to table variables, and the four event counts are complete. A truncation convention does not explain the value: truncation gives 69.8 for 102 of 146, not 70.0. Truncation does reproduce the printed 23.9 and 2.0, but it does not account for 70.0, and under rounding none of the three values matches. A typographical error in one count is possible, but the counts sum to the printed total, so a single-count error would need a compensating error elsewhere. One benign convention does reproduce the printed set: rounding 23.9726, 4.1096 and 2.0548 down to 23.9, 4.1 and 2.0 and printing the remaining share as 100.0 minus their sum gives 70.0 exactly (derived). Because a presentational convention of this kind explains the values, the mismatch is described here and not counted as a finding.

One discrepancy was seen and not counted. The text states "Overall, 390 (73.8%) patients had complete data for the pre-specified predictors". The denominator 528 is the study total, and 390 of 528 gives 73.86 percent (derived). Under standard rounding this is 73.9 percent. The exact value lies 0.0136 percentage points above the upper bound (73.85) of the rounding interval for the printed 73.8, and the printed value is consistent with truncation. The article rounds other values half-up (for example 44.697 printed as 44.7), so this may be a convention difference. It was not counted: the sentence prints no denominator (528 is the study total from Table 1), and the gap is small enough that a truncation convention could account for it.

The other printed sums in the text are consistent. The RVEF measurement sources sum to 510 (327 + 160 + 20 + 3), which matches the printed RVEF sample size of 510. The probands (263) and family members (265) sum to 528.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on the six counted checks. The first-event percentage discrepancy is reported but not counted, because a sum-to-100 presentation convention explains it. The verdict does not assess the prediction model's validity.

The verdict does not cover the Cox coefficients, the baseline hazard, the bootstrap optimism correction, the calibration plots, the decision-curve analysis, or the supplementary tables (S5 to S8). The supplementary material was not retrieved. The model equation was not reproduced from patient-level data, which are not in the article.

The Table 2 checks are limited to the printed hazard ratios and confidence intervals. They test internal consistency of those printed values, not the analysis that produced them. The checks passed at the printed precision, but the RVEF row agrees only in part of its rounding box.

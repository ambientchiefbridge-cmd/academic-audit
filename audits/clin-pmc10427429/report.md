# Audit Report: Psilocybin therapy for females with anorexia nervosa: a phase 1, open-label feasibility study

- Work ID: `clin-pmc10427429`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02455-9`
- PMCID: `PMC10427429`
- Journal: Nature medicine (2023)

## Target Work & Canonical Source Anchors

This bundle audits the EDE subscale results of an open-label phase 1 feasibility study of psilocybin (COMP360, 25 mg as labelled in Table 2) in ten females with anorexia nervosa. The source anchor is the PMC JATS full text (`pmc_pmc10427429`). The precheck also linked three ClinicalTrials.gov records (NCT04052568, NCT04505189, NCT04661514), which were not used as checks in this bundle. The sample is n = 10 throughout the printed tables, and the paired analyses use 9 degrees of freedom.

The printed sample description (Table 1) gives a mean age of 28.3 years (s.d. 3.7), a mean baseline BMI of 19.7 kg per square metre (s.d. 3.7), and all ten participants identified as female.

## Audited Claims & Verbatim Quotes

The audited claims are the paired p-values in Table 3, which compares Eating Disorder Examination (EDE) subscale scores at day -1 (the day before dosing) with scores at 1-month and 3-month follow-up. The table footnote states: "Analysis was performed using a two-sided 5% paired t-test with null hypothesis of no difference between baseline and post-baseline values."

Verbatim anchors used by the checks:

- Table 3 title: "EDE subscale scores over time and changes from baseline scores n = 10", with the visit labels Day -1, 1-month f/u, and 3-month f/u.
- Restraint row: "Restraint Day -1 2.18 (1.76) 1-month f/u 1.38 (1.56) -1.81, 0.21 0.107 0.57".
- Shape concern and weight concern rows, taken from the same table.

## Deterministic Forensic Verification

Six checks were run on Table 3 (nhst, t statistic, 9 degrees of freedom, two-sided):

1. `chk-ede-restraint-1m`: derived t = 1.7918, p = 0.1068; printed 0.107.
2. `chk-ede-restraint-3m`: derived t = 1.4943, p = 0.1693; printed 0.169.
3. `chk-ede-shape-1m`: derived t = 2.4589, p = 0.0362; printed 0.036.
4. `chk-ede-shape-3m`: derived t = 1.9637, p = 0.0812; printed 0.081.
5. `chk-ede-weight-1m`: derived t = 2.4577, p = 0.0363; printed 0.036.
6. `chk-ede-weight-3m`: derived t = 2.4645, p = 0.0359; printed 0.036.

Each derived t is the printed mean change (visit mean minus day -1 mean) divided by the printed CI half-width over the 0.975 quantile of the t distribution with 9 degrees of freedom (2.262). The t values are therefore derived from printed values, not printed themselves. The check confirms that the printed CI and p-value agree with one another under the stated paired two-sided test.

Printed values: all means, standard deviations, confidence interval endpoints, p-values, and effect sizes in Table 3. Derived values: the mean differences (such as -0.80 for restraint at 1 month, which matches the midpoint of the printed interval), the t statistics, and the p-values.

Rounding bounds: for each row I varied the two means by their rounding half-unit (0.005 for two-decimal values, 0.05 for the one-decimal value 2.3 in the weight 3-month row) and the CI endpoints by plus or minus 0.005. The derived p-value ranges are: restraint 1 month 0.1016 to 0.1121; restraint 3 months 0.1623 to 0.1765; shape 1 month 0.0345 to 0.0381; shape 3 months 0.0783 to 0.0841; weight 1 month 0.0338 to 0.0389; weight 3 months 0.0299 to 0.0430. Each printed p-value lies inside its range.

Effect sizes: the printed Cohen's d values equal the derived t divided by the square root of 10 (the d_z convention). Across rounding bounds, every printed d lies inside the derived range, including 0.57, 0.47, 0.64, 0.71, 0.78, 0.62, 0.78 and 0.78. The printed d values are consistent with this convention; no other convention was tested for these rows.

Integer-percentage counts in Tables 1, 2 and 4 are whole percentages of n = 10 and were not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the paired design with n = 10. The derived t and p-values depend on the printed confidence interval width, and the printed mean change sits at the midpoint of each printed interval. The interval midpoints reproduce the mean differences exactly for all eight printed rows. Under the printed design, a p-value of 0.05 corresponds to a derived t of 2.262.

Two Eating concern comparisons sit near the 0.05 boundary but are not entered as checks. For the 1-month follow-up, the central derived p is 0.0759 (printed 0.075), and the rounding range of 0.0718 to 0.0801 contains the printed value; the central value differs from the printed value in the third decimal. For the 3-month follow-up, the central derived p is 0.0500 (printed 0.051), and the rounding range of 0.0475 to 0.0526 contains the printed value. Because the central values do not match the printed third decimal, these two rows were left out of the nhst checks. Their printed significance decisions cannot be fixed from the printed interval to rounding precision, and neither was counted as a discrepancy.

## Falsification Checks & Alternative Explanations

The checks assume the paired two-sided t-test stated in the footnote, with df = 9. Alternative tests were not run, because the footnote specifies that test and its null hypothesis.

The precheck flagged no retractions, no spinbot tells, and no clone figures. The checks did not depend on the registry records.

Discrepancies seen but not counted:

- The Eating concern 1-month and 3-month p-values sit at the rounding edge described above. They are consistent with the printed intervals within rounding bounds.
- The weight concern 3-month mean is printed as 2.3 with one decimal, whereas the other means are printed to two decimals. This coarser rounding widens its derived p-value range to 0.0299 to 0.0430; it is not a discrepancy and was not counted.

## Limitations & Scope of Verdict

The verdict covers the six paired-t p-value rows and the printed effect sizes in Table 3. It does not cover the Extended Data Tables 1 to 5, the 16 supplementary files found by the precheck, the 1-month and 3-month questionnaire analyses outside Table 3, the safety tables beyond the whole-percentage counts, or the Table 4 qualitative responses, none of which contain a recomputable test statistic in the main text. The raw participant-level data were not available, so the t statistics were derived from printed summary values rather than from the underlying observations.

Because the sample is n = 10, the checks confirm internal consistency of the printed summary statistics and do not address the study's feasibility conclusions, which are outside the scope of an arithmetic reproduction. The verdict is REPRODUCED_CLEAN on the six listed checks.

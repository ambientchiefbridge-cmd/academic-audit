# Audit Report: Integrating remote monitoring into heart failure patients' care regimen: A pilot study.

- Work ID: `psyc-pmc7676713`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0242210`
- PMCID: `PMC7676713`
- Journal: PloS one (2020)

## Target Work & Canonical Source Anchors

The canonical source is the cached JATS XML `pmc_pmc7676713` (`jats_xml`; SHA-256 recorded in `source_snapshot.json`). The study is a pilot of a remote monitoring regimen for heart failure patients admitted to a university-based health system between May 2018 and June 2019. The paper prints that 150 hospitalized patients were screened, 20 were enrolled, and 130 were excluded. Enrolled patients wore a wrist tracker, used a bathroom scale and a smart pill bottle, and completed surveys at baseline and at 30, 90 and 180 days. The cached XML includes the editorial correspondence and the reviewer responses, which were read for context and do not carry numerical claims that were audited here. The S1 Appendix tables and the supporting data files were not in the cache and were not used.

Printed values used here are the counts and percentages in Tables 2 and 3, the enrollment and readmission counts in the Results text, and the correlation coefficients. Derived values are the sums and percentages recomputed by the auditor. No figure image was read for values.

## Audited Claims & Verbatim Quotes

The audited claims are the following printed statements.

1. Demographics (Table 2): sex, Hispanic origin, race or ethnicity, education, annual income, NYHA class and ejection fraction, each with a printed n and printed percentages. The table row for race reads "Race or Ethnicity (n = 19), n (%)" with White 12 (63.2) and Black or African American 7 (36.8).
2. Access to technology (Table 3): thirteen yes and no questions, each with a printed n except one. The row for tablet ownership reads "Do you own a tablet? (n = 19)" with 7 (36.8) and 12 (63.2).
3. Enrollment (Results): "Two factors contributed to 50% (65/130) being excluded from the study", together with "We evaluated 150 hospitalized heart failure patients and enrolled 20 individuals."
4. Readmissions (Results): "Two (9.5%) readmissions occurred within 30 days of discharge, while 11 (52.4%) occurred between 30 and 90 days and 8 (38.1%) between 90 and 180 days", with a total of 21.

Each sealed check carries a `source_locator` produced by `python tools/desk.py quote` for its printed phrase. Because the quote window is limited, some locators show the printed row beside the header and do not show every cell of the table block; the kernel uses the printed n and the cell values listed in the check parameters.

## Deterministic Forensic Verification

Rows run and sealed:

- Table 2 (demographics): 7 variables run, 7 sealed. Each variable's categories sum to its printed n and the printed percentages reproduce at one decimal (derived: sex 50.0, 50.0; Hispanic origin 90.0, 10.0; race 63.16 and 36.84, printed 63.2 and 36.8; education 25.0, 40.0, 20.0, 15.0; income 21.05, 31.58, 10.53, 36.84, printed 21.1, 31.6, 10.5, 36.8; NYHA 18.18, 45.45, 36.36, printed 18.2, 45.5, 36.4; ejection fraction 65.0 and 35.0). Age is printed as mean and standard deviation and was not checked.
- Table 3 (access to technology): 13 rows printed, 12 run, 12 sealed. Each yes-and-no pair sums to its printed n (19 or 20, or 18 for the decision question) and each percentage pair reproduces at one decimal (derived examples: 7/19 = 36.84, printed 36.8; 10/18 = 55.56, printed 55.6; 14/20 = 70.00, printed 70.0). The row on online health information has no printed n and was not run.
- Enrollment: 1 run, 1 sealed. 130 excluded plus 20 enrolled equals the printed 150, and 65/130 is 50.0 percent.
- Readmissions: 1 run, 1 sealed. 2 + 11 + 8 equals the printed 21 readmissions, and the printed percentages reproduce (derived 9.52, 52.38 and 38.10).

Sibling rule: every category row that carries a printed n in Tables 2 and 3 was run, and no sibling split fails. The screening categories in the text were summed separately; that sum does not reconcile and is listed in the next section rather than sealed.

The verdict is REPRODUCED_CLEAN on 21 sealed checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count reconciliations use exact equality, so a change of one patient in any cell would change the result. The percentages reproduce at one decimal, which means every printed percentage lies within its half-unit rounding interval for the printed count and n.

Discrepancies recorded outside the sealed set, with derived values:

- Screening categories. The printed categories are 23 declined or discharged before approach, 32 declined, 69 ineligible and 20 enrolled, which total 144 against the 150 screened. The exclusion figure of 130 printed elsewhere would require 124 excluded from the printed categories, so six patients have no printed disposition. If six further exclusions were printed, the flow would reconcile. The headline enrollment rate of 20/150 (13.3 percent) is unaffected, because it uses the printed 150 and 20 directly.
- Text versus table on online health information. The text states 60.0 percent (the printed 60.0 would be 12 of 20). Table 3 prints 14 of 20, which is 70.0 percent, and the partner cell 6 of 20 (30.0 percent) is consistent with it. The text value would change the figure by two patients.
- Correlation intervals. The printed bounds do not match Fisher-z intervals computed at n = 20: r = -0.61 is printed with 95 percent CI (-0.09, -0.87), whereas Fisher-z gives about (-0.83, -0.23); r = -0.94 is printed with CI (-0.30, -1.00), whereas Fisher-z gives about (-0.98, -0.85); r = 0.79 is printed with CI (0.41, 0.93), whereas Fisher-z gives about (0.53, 0.91). The method is not named and the sample size for each correlation is not printed, so these are recorded and cannot be recomputed deterministically.

## Falsification Checks & Alternative Explanations

- Missing data in Table 2. The printed n values of 19 and 11 indicate item-level missingness. Each reduced n is printed in its own row and its categories sum to that n, so no missingness was inferred from the sums.
- Denominator for percentages. All percentages use the printed row n. No percentage was computed from a denominator that the paper does not print.
- Screening gap. An undisclosed set of six exclusions would reconcile the screening categories. Because the paper does not print that set, the gap is recorded as a discrepancy and no inference about its cause is drawn.
- Correlation method. A bootstrap or another interval method would produce bounds that differ from Fisher-z, so the mismatch with Fisher-z is not treated as evidence against any printed value. The method is listed as unstated.
- No intent or conduct is inferred. All statements concern printed numbers and their arithmetic.

## Limitations & Scope of Verdict

The verdict covers 21 sealed count reconciliations: seven demographic variables, twelve yes and no survey rows, one enrollment sum and one readmission sum. It does not assess usage percentages, individual-level adherence, the medians and interquartile ranges in Table 4, the correlations, or the feasibility conclusions, because the individual-level data are not printed. The supplementary appendix tables and data files were not used. The REPRODUCED_CLEAN verdict means only that the sealed printed counts add up to their printed totals and that the printed percentages reproduce; it is not a finding about the program, the patients, or the conclusions drawn by the authors.

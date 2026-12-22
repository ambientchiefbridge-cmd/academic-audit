# Audit Report: Prenatal and infant exposure to ambient pesticides and autism spectrum disorder in children: population based case-control study.

- Work ID: `psyc-pmc6425996`
- Track: `psych-behavior`
- DOI: `10.1136/bmj.l962`
- PMCID: `PMC6425996`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS XML for PMC6425996, with the SHA-256 digest recorded in `source_snapshot.json`. The article is a population-based case-control study of children with autism spectrum disorder (ASD) in eight Central Valley counties of California. Printed Table 1 reports 2961 ASD cases, of whom 445 had intellectual disability and 2516 did not, and 35370 population controls. The methods text gives a combined analytic sample of 38331 participants, which equals 2961 plus 35370. Tables 2 to 5 report odds ratios with 95% confidence intervals from logistic regression. Figure 1 is a study-area map and was not used for any value. The supplementary eMethods and eTables were not used in this run.

The bundle audits the arithmetic of Table 1 only. The precheck found five tables and one figure in the JATS, no expression of concern, and no retracted references. It found one Crossref published-correction notice dated 2019-06-25. That notice is recorded in the `prior_scrutiny` object of `proof.json`. Its text was not reviewed in this run.

## Audited Claims & Verbatim Quotes

The audited objects are the printed Table 1 counts and percentages for the three case columns (all ASD, ASD with intellectual disability, and ASD without intellectual disability) across six breakdowns: sex, year of birth, maternal age, maternal race or ethnicity, US birth, and maternal education. Maternal age is split into two checks because the ASD-with-ID missing-data cell is printed as a dash. The Table 1 caption, the header row with the three case totals, and the row windows for each breakdown are stored as verified `source_locator` and `additional_locators` entries in `proof.json`. Each numeric parameter has an `input_bindings` entry that points to a verified window. The methods sentence that restricts the sample to eight counties and gives 38331 participants is the `methods_quote` for each check.

The Results text states that individuals with ASD were mainly male, greater than 80%. The printed male count in the all-ASD column is 2403 of 2961, which is 81.2%. That is consistent with the sentence. It is derived from the printed count and total and is recorded as the primary examination item for chk-1.

## Deterministic Forensic Verification

Seven `contingency` checks were run and sealed. Each check is a count matrix with the printed column totals as the denominator and every printed percentage in those columns as a comparator at one decimal. Across the seven checks, 68 printed percentage cells in the three case columns were compared. All seven returned REPRODUCED_CLEAN with no margin anomalies. Rows run: 7. Each check is a separate breakdown or split, so the bundle has more than the two substantive checks that REPRODUCED_CLEAN requires.

Printed and derived values: group totals (n=) and every cell count are printed. Each percentage was derived by dividing the printed count by the printed column total and rounding to one decimal. No value was read from a figure image.

Rounding bounds were computed, not asserted. For the 68 case-column cells, the exact derived percentage lies within 0.0499 percentage points of the printed value, inside the half-unit tolerance of 0.05 at one decimal. Cells that sit at or near that bound (absolute deviation of 0.045 or more) are listed here, because they are the rows that a one-count error would most easily push past the bound: Sex, Males, all cases column, deviation -0.0450; Sex, Males, with ID column, deviation -0.0494; Sex, Females, all cases column, deviation +0.0450; Sex, Females, with ID column, deviation +0.0494; Maternal age, ≤19, without ID column, deviation -0.0496; Maternal age, 25-29, all cases column, deviation -0.0452; Maternal race or ethnicity, White to non-Hispanic, all cases column, deviation +0.0496; Maternal race or ethnicity, Hispanic to any race, without ID column, deviation +0.0499; Maternal race or ethnicity, Others, with ID column, deviation +0.0483; Maternal education, 9th to 12th grade, without ID column, deviation +0.0469; Maternal education, Missing data, all cases column, deviation +0.0496.

Sibling splits: every case column was run for every breakdown it prints. The all-ASD column equals the sum of the with-ID and without-ID columns in each breakdown, and no split failed. The sibling rule was applied to the controls column as well, and no control split failed either. Those control results are not sealed (see below), so no failure list is needed.

Control column, recomputed but not counted: in all six breakdowns the control counts, including the missing-data rows, sum to 35370. The 24 control percentage cells all reproduce within the half-unit tolerance, with a largest absolute deviation of 0.0477. The two control cells at or near the bound are: Maternal age, 25-29, controls column, deviation +0.0477; US born, No, controls column, deviation +0.0452. The control column was not bound in any sealed check, because the printed control counts contain a space as the thousands separator (for example 29 225), and the kernel's numeric token rule cannot bind those strings. This is a limit of the checker, not a finding.

Tables 2 to 5 were not run as checks. They print odds ratios with 95% confidence intervals and no standard errors, t statistics, or p values, so a regression check could test only interval containment, which is not substantive. The control counts in Tables 3 and 4 were transcribed and compared for all eleven substances and both developmental periods. They match in all 22 comparisons, and the Table 4 case counts are below the Table 3 case counts in all 22 comparisons. That comparison is recorded as a consistency observation, not a scored check.

Discrepancy not counted: the methods text says controls were randomly selected and matched to each case 10 to 1 on birth year and sex. Table 1 prints 35370 controls for 2961 cases, which is 11.95 controls per case. The text does not state whether the Table 1 controls are the matched set or a wider population sample, so this is recorded as an unresolved description rather than a computed failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage checks are sensitive only at the level of the one-decimal print. Changing one count changes the percentage by 100 divided by the column total. That is 0.0338 points in the all-ASD column, 0.2247 in the with-ID column, 0.0397 in the without-ID column, and 0.0028 in the control column. A one-count change in the with-ID column moves the exact value by more than one rounding step (0.1 point at one decimal), so the with-ID percentages would detect such a change in most cells. A one-count change in the control column moves the exact value by only 0.0028 points, so the control percentages could reveal it only when the exact value sits within that distance of a rounding boundary. The control column therefore relies mainly on its count sums, which reconcile. These sensitivities are derived from the printed totals.

## Falsification Checks & Alternative Explanations

The main alternative is a denominator that excludes the missing-data rows. Recomputed that way, 49 of the 63 non-missing case-column cells reproduce within the half-unit tolerance, and 14 do not. Examples that fail include the less-than-8th-grade cell in the all-ASD column, where 174 of 2924 gives 5.95 and the printed value is 5.9. The printed values therefore follow the full printed column totals, which include the missing-data rows. The primary denominator is the one used in every sealed check.

A second alternative is that the 10-to-1 matching describes a different control set than the one printed in Table 1. That is the open description noted above, and it is not a computed failure.

The methods sentence that restricts the sample to eight counties and gives 38331 participants was used as the methods anchor for each check. The printed case and control totals sum to that figure, so the sample size is internally consistent.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the printed counts and percentages in the three case columns of Table 1, as bound in the seven sealed checks. The control column was recomputed but not sealed. The verdict does not address the exposure assessment, the pesticide-use model, the adjustment set, or the odds ratios in Tables 2 to 5, which were not recomputed because the paper prints no test statistics. The supplementary eMethods and eTables were not used. The Crossref correction notice was recorded, but its content was not reviewed in this run, so this audit does not assess whether that correction changes any value in the article. The verdict does not resolve whether the controls were matched 10 to 1 as the methods describe.

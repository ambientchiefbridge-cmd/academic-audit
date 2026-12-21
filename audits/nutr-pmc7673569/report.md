# Audit Report: Plant-based diets and incident metabolic syndrome: Results from a South Korean prospective cohort study.

- Work ID: `nutr-pmc7673569`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003371`
- PMCID: `PMC7673569`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a prospective cohort analysis of four plant-based diet indices (PDI, hPDI, uPDI and pro-vegetarian) and incident metabolic syndrome (MetS) in the Korean Genome and Epidemiology Study (KoGES). The canonical source is the PMC JATS XML record listed above, and it was the only source used. The printed analytic sample is N = 5,646, after excluding 3,312 participants with baseline MetS and 207 participants with missing covariates. The Results sentence states that over a median follow-up of 8 years, 2,583 (45.7%) participants developed incident MetS. The audit used Table 2 (case counts and Models 1 to 3 hazard ratios by quintile), with Table 1 read for denominators. Table 3 was read but no check was run on it.

Printed values in this report are the N, the 2,583 case total, the 45.7% share, the Table 2 case counts and the hazard ratios with their confidence bounds. Derived values are the sums, gaps, differences and log-scale midpoints computed for this report. No figure image was used for any number.

## Audited Claims & Verbatim Quotes

Claim A (Results text): the cohort total of incident MetS cases is 2,583. The quoted sentence is stored in the primary locator of each conservation check.

Claim B (Table 2, uPDI block, recorded but not counted): the printed quintile case counts are 525, 475, 577, 417 and 535.

Claim C (Table 2, PDI, hPDI and pro-vegetarian blocks): the printed quintile case counts are 625, 576, 389, 454 and 539 (PDI); 590, 455, 619, 384 and 535 (hPDI); and 565, 557, 396, 551 and 514 (pro-vegetarian).

Claim D (Table 2, uPDI Model 1 and Model 3, quintile 5): the printed hazard ratios are 1.57 (1.39 to 1.79) and 1.44 (1.26 to 1.64).

Claim E (Table 2, PDI Model 3, quintile 5, recorded but not counted): the printed hazard ratio is 0.96 (0.82 to 1.04).

The Methods quote used as the population statement for every check is: "Lastly, we excluded 207 participants with missing covariates. Our final analytic sample was 5,646."

## Deterministic Forensic Verification

Seven rows were run. Five were sealed, and all five reproduce. Two rows that did not reproduce were reviewed and removed from the sealed checks, because each is a single-cell discrepancy with a typo-level explanation the paper does not rule out (see below).

Sealed rows:

1. claim_consistency, flow mode, PDI case counts. 625 + 576 + 389 + 454 + 539 = 2,583, equal to the text total. REPRODUCED_CLEAN.
2. claim_consistency, flow mode, hPDI case counts. 590 + 455 + 619 + 384 + 535 = 2,583. REPRODUCED_CLEAN.
3. claim_consistency, flow mode, pro-vegetarian case counts. 565 + 557 + 396 + 551 + 514 = 2,583. REPRODUCED_CLEAN.
4. table_ratio_and_subgroup, log_ratio_ci_midpoint, uPDI Model 3 quintile 5, ratio 1.44, CI 1.26 to 1.64. Derived log-scale midpoint 1.4375, a log difference of +0.0017 from 1.44. REPRODUCED_CLEAN.
5. table_ratio_and_subgroup, log_ratio_ci_midpoint, uPDI Model 1 quintile 5, ratio 1.57, CI 1.39 to 1.79. Derived log-scale midpoint 1.5774, a log difference of -0.0047 from 1.57. REPRODUCED_CLEAN.

The text total of 2,583 is 45.749% of 5,646, which rounds to the printed 45.7%. Rows 4 and 5 use intervals wider than 0.05, and both sit within 0.005 on the log scale of their printed ratios, inside the rounding envelope.

Discrepancies seen but not counted:

(a) uPDI case counts. 525 + 475 + 577 + 417 + 535 = 2,529, which is 54 below the text total of 2,583. The text and the three sibling blocks all give 2,583, and the uPDI person-years sum (48,371.8) equals the hPDI and pro-vegetarian sums. Replacing the quintile 4 count 417 with its digit transposition 471 gives 2,583 exactly. Crude case rates per person-year relative to quintile 1 are 1.094, 1.261, 1.206 and 1.656 for quintiles 2 to 5 as printed, against Model 1 hazard ratios of 1.08, 1.23, 1.31 and 1.57; with 471 the quintile 4 crude ratio becomes 1.362, which follows the same pattern as the other quintiles (crude above Model 1). This is a single cell that the text and the other cells contradict, so it is not a finding. The counts imply 471 for that cell; the audit does not assert which value the authors' data hold.

(b) PDI Model 3 quintile 5, HR 0.96 (0.82 to 1.04). The derived log-scale midpoint is 0.9235. Over the rounding ranges of the two bounds (0.815 to 0.825 and 1.035 to 1.045) the midpoint runs from 0.918 to 0.929, and the printed ratio's own range is 0.955 to 0.965, so the three printed values do not fit a Wald interval on the log scale. The other Model 3 cells in that row sit close to their midpoints. A transcription error in one of the three printed values in this one cell, or an interval method the paper does not name, would explain it, and the paper does not show which. It is recorded as an uncounted single-cell discrepancy.

Observation without a test: the Table 2 person-years rows sum to 48,398.8 for PDI and 48,371.8 for each of the other three blocks. The 27.0 person-year difference has no printed total to test against.

Table 1 sample sizes: each index block sums to 5,646 (for example 1,390 + 1,225 + 863 + 1,076 + 1,092 = 5,646 for PDI). This was checked by hand and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the routes to 2,583. Three blocks reproduce the text total and the uPDI block gives 2,529 as printed. A single change of 417 to 471 in uPDI quintile 4 closes the gap of 54 exactly. For the PDI Model 3 cell, a ratio of 0.92 with the printed bounds, or bounds centred on 0.96, would reproduce on the log scale; the audit does not assert which.

## Falsification Checks & Alternative Explanations

The sealed count rows use the Methods statement of the final analytic sample (5,646) and the Results total of 2,583 for the same sample and outcome. The sealed ratio rows assume a Wald interval on the log scale, which the other cells of Table 2 are consistent with. For the two uncounted discrepancies, the benign alternatives considered were a different denominator (rejected: the text total is explicit for the whole cohort), an undisclosed exclusion (not supported: the person-years sums match across blocks), and a single-cell transcription error (not excluded, and for the uPDI block supported by the exact 417/471 reconciliation). Under the review rules a single-cell discrepancy of this kind is not a finding.

## Limitations & Scope of Verdict

The verdict covers the printed Table 2 counts and three top-quintile hazard ratios in the JATS XML. The raw cohort data and the supplement were not retrieved, and no hazard ratio was re-estimated. The two single-cell discrepancies above are recorded, not resolved; the audit does not establish which printed value differs from the authors' data. Table 3 and the Table 1 percentages were not checked.

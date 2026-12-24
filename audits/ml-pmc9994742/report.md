# Audit Report: A growing plastic smog, now estimated to be over 170 trillion plastic particles afloat in the world's oceans-Urgent solutions required.

- Work ID: `ml-pmc9994742`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pone.0281596`
- PMCID: `PMC9994742`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc9994742` (`jats_xml`): PMC record PMC9994742, the JATS full text cached for this audit

The paper fits a time trend to 11,777 sea-surface floating-plastic stations compiled from published and unpublished samples, from 1979 to 2019. It reports modelled global counts in trillions of particles and mass in million tonnes, by year (Table 1), and a 2019 estimate of 82 to 358 trillion particles and 1.1 to 4.9 million tonnes, with means of about 171 trillion particles and 2.3 million tonnes. The methods give the count-to-mass conversion as 1.36 × 10 -2 g per particle and state that the ocean surface area used is 361,900,000 km². The Methods also give the sample breakdown by net mesh size. The JATS record carries a single table (Table 1) with 41 yearly rows.

Precheck found no retraction, expression of concern or external scrutiny flag for this record. The supplementary material (S1 Dataset, S1 Table and S1 to S4 Figures) was not in the cached source and was not examined. No value in this report was read off a figure image. Each value below is either printed in the paper or derived by the audit from printed values, as stated in each line.

## Audited Claims & Verbatim Quotes

The audited passage is the Methods description of the sample breakdown by net mesh size. It prints the total number of stations, the four mesh categories, and a percentage for each category. The relevant wording is that 0.2% of samples used a 53 μm mesh (n = 27), 2.5% used 200 μm (n = 303), 2.5% used 500-505 μm (n = 293), and 94.7% used a 320-350 μm mesh (n = 11,154), out of 11,777 samples in the study.

A second audited passage is the Results statement for 2019: 82 to 358 trillion particles, 1.1 to 4.9 million tonnes, and a mean of 171 trillion particles and 2.3 million tonnes (Table 1 row for 2019).

## Deterministic Forensic Verification

Rows run and sealed:

- Mesh-size percentages: 4 printed percentages were recomputed from the four counts over the stated denominator of 11,777. Three reproduce at one decimal (27 gives 0.2%, 293 gives 2.5%, 11,154 gives 94.7%). One does not: 303 divided by 11,777 is 2.573%, and the paper prints 2.5%. This check is sealed as chk-1 (CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 3). The four counts sum to 11,777 exactly, so the breakdown is internally complete.
- The printed percentages sum to 99.9%, which is consistent with independent rounding and is not treated as a discrepancy.
- Table 1 sample-count column: the 41 yearly counts sum to 11,777, matching the stated total. This is a count-only sum and is not counted as a substantive check.
- Table 1 mass column: for all 41 years and all three estimates (mean, lower, upper), mass = count × 1.36 × 10 -2 g reproduces the printed mass to two decimals within the half-unit rounding tolerance (123 of 123 values). No kernel mode tests a mass-from-count conversion, so these were run but not sealed.
- Table 1 interval symmetry: the lower and upper estimates were compared with the printed mean on a log scale. The largest asymmetry is 0.003 in log units. The paper does not state how the interval was built (the caption says two standard errors), so no deterministic check was sealed.
- Abstract and Results 2019 values: 81.98 rounds to 82, 357.56 rounds to 358, 1.11 rounds to 1.1, 4.86 rounds to 4.9, 171.16 rounds to 171, and 2.33 rounds to 2.3. All reproduce. These were run but not sealed.

Sealed checks: 1 (chk-1). Run but not sealed: 123 mass-conversion values, 41 count-sum values, 3 percentages that reproduce, and the 2019 restatements.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chk-1 mechanism is a single-digit mismatch in a percent-of-total. The derived percentage for the 303-station category is 303 × 100 / 11,777 = 2.5730. The count and the denominator are exact integers, so the only tolerance is the one-decimal rounding of the printed percentage. At one decimal, 2.573 rounds to 2.6, and the printed 2.5 lies outside the half-unit interval [2.45, 2.55). The paper's printed value 2.5 would be reproduced if the count were 289 to 300 (2.45% to 2.55% of 11,777) or if the denominator were 11,883 to 12,367. Neither alternative appears anywhere in the paper.

Changing one printed digit closes the check. If 2.5% were printed as 2.6% for the 200 μm category, the printed percentages would reproduce. The check is the only kernel failure in the breakdown.

Sensitivity: the discrepancy is 0.07 percentage points. The headline claim, an acceleration in floating plastic abundance after about 2005, does not depend on this category, so the headline is unaffected.

## Falsification Checks & Alternative Explanations

Three benign alternatives were tested before sealing.

First, a different denominator. The four counts sum exactly to 11,777, so the stated total is the only denominator the paper supports. A larger denominator (11,883 to 12,367) would fit the printed 2.5%, but no such total is printed, and the categories would then sum to more than the stated sample count.

Second, a different rounding convention. Truncation to one decimal would give 2.5% for 303 (2.573 truncates to 2.5), but the same truncation gives 2.4% for 293 (2.488 truncates to 2.4), which the paper prints as 2.5%. Rounding gives 2.6% for 303 and 2.5% for 293. No single convention reproduces both printed 2.5% values, so the convention cannot explain the printed figures.

Third, a missing-data or excluded-sample adjustment. The paper prints no footnote that excludes samples from these mesh categories. The only table-related pointer in the passage refers to S1 Table for the net-opening range. The supplement was not examined, and the field recorded for this check says so.

The Table 1 interval construction is not stated, so no alternative model was rerun for it. The mass conversion reproduces for every row, so the 1.36 × 10 -2 g factor stated in the Methods is the one the printed mass uses. The 2019 Results values reproduce at the printed precision.

The coefficient of variation (min 0.447, max 10.558, mean 2.602) and the model residual statistics are not reproducible from printed values and were not tested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED with a headline impact of does_not_affect_headline and tier 3 severity. It rests on one percent-of-total in the Methods. The verdict says nothing about the trend model, the wind correction, the non-detect correction, the generalized additive model fits, or the supplementary material, none of which can be checked from printed values alone. The S1 Dataset and the GitHub code were not in the cached source.

Rows run: 4 printed percentages, 41 count rows, 123 mass-conversion values, 41 interval-symmetry rows, and 6 abstract and Results restatements. Rows sealed: 1 (the 2.5% category). Rows near a threshold: the 303-station category (2.573% derived, 2.5% printed) misses by 0.023 points beyond the 2.55 rounding boundary and is the sealed check. The 293-station category (2.488% derived, 2.5% printed) passes, 0.038 points above the 2.45 boundary. The 2019 restatements in the Abstract and Results all reproduce within the half-unit tolerance. No other row is a finding.

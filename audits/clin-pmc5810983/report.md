# Audit Report: Perfluoroalkyl substances and changes in body weight and resting metabolic rate in response to weight-loss diets: A prospective study.

- Work ID: `clin-pmc5810983`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002502`
- PMCID: `PMC5810983`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors



- `pmc_pmc5810983` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5810983&retmode=xml` (SHA-256: `bac6adc4ee780be923d9c32871363e45dffb63e002bbcc3a8b8ff1d2daa62640`)
- `ctgov_nct00072995` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00072995` (SHA-256: `dfff9d0175616b8322ffa68f13f61c6d0b98ca54d2d6add664407767c7c44930`)

The report examines a 2-year diet-trial analysis of baseline plasma perfluoroalkyl substances (PFAS) and later changes in body weight and resting metabolic rate. The analysed sample is 621 participants, of whom 237 are men and 384 are women, as printed in the header of Table 1. The full-text XML is the only source used for the two checks. The registry record for NCT00072995 was retrieved for the precheck but no check here depends on it. The supplementary tables were not downloaded.

## Audited Claims & Verbatim Quotes

The audit tested two Results statements against Table 1. The Results paragraph gives the overall mean age of the 621 participants as 51.4 (SD 9.1) years and the overall mean baseline BMI as 32.6 (SD 3.8) kg/m2. Table 1 gives the sex-specific values. The Table 1 age row reads "Age (years) 51.9 ± 9.6 51.1 ± 8.8 0.26", and the BMI row reads "BMI (kg/m 2 ) 33.4 ± 3.4 32.0 ± 3.9 <0.001", under the header "Men ( n = 237) Women ( n = 384)". The Results sentence that sets the analysed sample reads "The current analysis included 621 participants with available fasting plasma samples collected at baseline." The sex-specific counts add to that total: 237 + 384 = 621.

Other printed claims were read but not tested by a sealed check. Race white is printed as 89.9% for men and 74.7% for women. Smoking status is printed for each sex, and education is printed for each sex. Tables 2 to 4 print least-square means with standard errors and trend p values for tertiles of PFAS concentration, and the Results text repeats several of them, for example "4.0 (0.8) versus 2.1 (0.9) kg for PFOS (Ptrend = 0.01)" in women. Those text values match the Table 3 cells printed for women.

## Deterministic Forensic Verification

Two substantive checks were run and sealed, and both reproduce. Each is a sample-size-weighted mean and pooled-SD conservation check on the two disjoint sex groups of Table 1, compared with the overall raw mean stated in the Results text. The kernel uses the printed n of 237 and 384 and the printed means and SDs, with half-unit rounding bounds.

For age, the n-weighted mean is 51.405 (derived), with a rounding range of 51.355 to 51.455, which contains the printed 51.4. The pooled SD from the within-group and between-group identity has a central value of 9.114 (derived) and a feasible range of 9.062 to 9.166, which contains the printed 9.1.

For BMI, the n-weighted mean is 32.534 (derived), with a rounding range of 32.484 to 32.584. The printed 32.6 is 0.066 above the central value. That gap is inside the kernel tolerance of two half-units at one decimal (0.1), and the upper edge of the range, 32.584, rounds to 32.6. The pooled SD has a central value of 3.776 (derived) and a feasible range of 3.718 to 3.834, which contains the printed 3.8.

Rows run: 2 substantive checks. Rows sealed: 2. Both are REPRODUCED_CLEAN. The BMI mean passes only in the upper part of its rounding range (32.55 to 32.584), so it is listed as near the threshold. Hand recomputations that were not sealed are listed here. The age p value of 0.26 was recomputed with a pooled Student t from the printed means, SDs and sample sizes: t = 1.063 on 619 degrees of freedom gives a central two-sided p of 0.288, and the rounding range gives about 0.23 to 0.36, so the printed value is consistent. The BMI p value below 0.001 is consistent with a pooled t of 4.56. The race percentages reproduce as 213 of 237 (89.9%) and 287 of 384 (74.7%) at one decimal. Those are whole-number matches and are not substantive.

Two blocks were not sealed. Women's education shares sum to 94.0% (9.0 + 23.2 + 61.8) against 384 women. The paper prints no missing count for education, and a participant may leave that item unanswered, so the shortfall is listed as unsealed and not treated as a finding. Men's education shares sum to 100.0%. The smoking shares sum to 100.0% for each sex. Tables 2 to 4 were not tested: tertile sizes and the covariance of the model estimates are not printed, so the least-square means and trend p values cannot be recomputed from the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The overall mean in each check is the n-weighted average of the two sex means, so its sensitivity to each printed mean is the weight of that group. Moving the men's mean by its half-unit (0.05) moves the combined BMI by 0.05 times 237/621, about 0.019, and moving the women's mean by 0.05 moves it by about 0.031. The largest combined shift from both inputs at their rounding limits is 0.05, which is the sum of those two terms. The printed BMI of 32.6 is reached only if both sex means sit near the top of their rounding ranges. For example, a combined value of at least 32.55 needs a men's mean of at least 33.37 when the women's mean is at the top of its rounding range (32.05), and at least 33.45 when the women's mean is 32.00. Both fall within the rounding ranges of the printed values.

For age the same logic applies. The combined mean lies between 51.355 and 51.455 across the rounding ranges, so the printed 51.4 is reproduced across the whole input space. The pooled SD depends on the two group SDs and on the 0.8-year gap between the group means. Across the rounding of all six inputs the feasible range is 9.062 to 9.166, so the printed 9.1 holds across the stated rounding.

Every number in this section is derived from the printed values in Table 1 and the Results text. No value was read from a figure. The printed values are the means, SDs and counts in Table 1 and the Results text. The derived values are the weighted means, pooled SDs, t statistics and p values quoted above.

## Falsification Checks & Alternative Explanations

The most direct alternative is that the overall mean comes from a different group than the sex rows. The sex rows sum to 621, which equals the analysed sample stated in the Results, so the denominators agree and no other n is printed for the overall mean.

A second alternative is that the SDs were computed with a divisor of n rather than n minus 1. With that choice the central pooled SDs are 9.107 for age and 3.773 for BMI, and both still round to the printed values of 9.1 and 3.8. The conclusion therefore does not depend on the SD convention.

A third alternative is missing data. The footnotes disclose one missing insulin value and 30 men and 60 women with missing free T3 and T4 values. Neither affects the age or BMI rows, so the denominators for these two checks are the full 237 and 384.

A fourth alternative concerns the p values. The Table 1 footnote names Student's t for normally distributed variables. The age p value is consistent with that test over the rounding range. Welch's test would give a similar answer for these group sizes, but it was not used for a sealed check because it is not named in the paper.

The women's education shortfall has a plausible explanation that the paper does not give. Unanswered items would produce the same gap, so it is not treated as a finding. The least-square-mean tables depend on model inputs that are not printed, so no alternative reading of them was tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the two sealed checks: the age and BMI overall means of the 621 participants against the sex-specific rows of Table 1. It does not confirm the trial's main findings, the least-square means and trend p values in Tables 2 to 4, or any claim about causation or effect size in the later analyses. The supplementary tables were not downloaded, so any analysis that depends on them is outside this audit. The education shortfall and the printed p values that were recomputed by hand are reported as observations, not as sealed results.

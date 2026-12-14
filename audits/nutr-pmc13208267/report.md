# Audit Report: Cross-Sectional Associations of Metabolically Healthy Obesity, Lifestyle Factors, and Steatotic Liver Disease in Adults from the Fels Longitudinal Study.

- Work ID: `nutr-pmc13208267`
- Track: `nutrition-epi`
- DOI: `10.3390/metabo16050299`
- PMCID: `PMC13208267`
- Journal: Metabolites

## Target Work & Canonical Source Anchors

- `pmc_pmc13208267` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13208267&retmode=xml` (SHA-256: `cbd67361f3154cfb5d466cbda636ef3a4a51af274d624234bfbd96c81d841c52`)

The target is a cross-sectional analysis of 704 adults from the Fels Longitudinal Study who had an MRI-measured liver fat content. Metabolic health is defined by the presence of at least one of five metabolic dysfunctions, with a secondary definition requiring at least two. Obesity is defined from DXA body fat percentage, with a secondary definition using BMI of 30 kg/m2 or more. Participants are grouped into four phenotypes: metabolically healthy normal weight (MHNW), metabolically healthy obesity (MHO), metabolically unhealthy normal weight (MUNW), and metabolically unhealthy obesity (MUO). The stated counts are 141, 100, 138, and 297, which sum to 676 after 28 participants with missing DXA data were excluded.

The primary models are multivariable linear regression for log-transformed liver fat and probit regression for steatosis, both with MHNW as the reference phenotype. Family structure is handled with SOLAR mixed-effects procedures. The analysis used the PMC JATS XML anchored above, from which Tables 1 to 3 were extracted as text. Figures 1 to 3 are image files and were not read for values. The supplementary tables (S1 to S3) were not available in the cache and were not audited.

## Audited Claims & Verbatim Quotes

The audit covered four claims that rest on printed numbers which can be recomputed deterministically:

1. Table 2, MHO row, log-transformed liver fat: printed beta 0.291, SE 0.083, p 0.0005. The text reports this as 33.8 percent greater liver fat (95% CI 13.7 to 57.5 percent).
2. Table 3, MHO row, log-transformed liver fat: printed beta 0.350, SE 0.060. The text reports 41.9 percent (26.2 to 59.6 percent).
3. Table 3, MUO row, log-transformed liver fat: printed beta 0.941, SE 0.068. The text reports 156.2 percent (124.3 to 192.8 percent).
4. Table 1, steatosis row: printed counts 4, 14, 30 and 145 for MHNW, MHO, MUNW and MUO, with the phenotype sizes 141, 100, 138 and 297 from the Methods.

The methods sentence that defines the models is quoted in the falsification section below. Each source locator in the proof file was generated with the quote tool against the cached JATS XML.

## Deterministic Forensic Verification

Values are labelled as printed (taken from the paper), derived (computed by the audit), or read off a figure image (none were used). Derived values are computed as follows. Percent differences are exp(beta) minus 1, times 100. Beta-scale intervals are the natural logarithm of one plus each printed percentage bound, because the text gives percentages rather than coefficient intervals. Two-sided p values are from the normal approximation, z equal to beta divided by SE. Rounding bounds were computed by varying beta and SE by half a unit in the last printed place.

Four checks were run and all returned REPRODUCED_CLEAN. Each regression check passes the printed beta and SE together with the beta-scale interval derived from the text's percentage interval, and the verifier tests whether beta plus or minus 1.968 times SE (300 residual df, the verifier default; the result is the same under a normal critical value) reproduces that interval within 0.003 on the log scale, a tolerance that covers the rounding of the printed SE and percentages. Check 1 (`regression_consistency`, Table 2 MHO) uses printed beta 0.291 and SE 0.083 against the text interval 13.7 to 57.5 percent (beta scale 0.1284 to 0.4543, derived). The SE-implied interval is 0.1277 to 0.4543 (derived), within tolerance. The derived z of 3.506 gives p 0.00045 (range 0.00041 to 0.00050), consistent with the printed p of 0.0005; this p comparison is auditor arithmetic and is not part of the sealed check. Check 2 (`regression_consistency`, Table 3 MHO) uses printed beta 0.350 and SE 0.060 against the text interval 26.2 to 59.6 percent (beta scale 0.2327 to 0.4675, derived). The SE-implied interval is 0.2319 to 0.4681 (derived), and exp(beta) gives 41.91 percent, matching the printed 41.9. Check 3 (`regression_consistency`, Table 3 MUO) uses printed beta 0.941 and SE 0.068 against the text interval 124.3 to 192.8 percent (beta scale 0.8078 to 1.0743, derived). The SE-implied interval is 0.8072 to 1.0748 (derived), and exp(beta) gives 156.25 percent (rounding range 156.13 to 156.38), matching the printed 156.2. Check 4 (`contingency`, Table 1 steatosis) tests the printed steatosis percentages against the printed phenotype sizes: 4 of 141 is 2.84 percent, 14 of 100 is 14.0 percent, 30 of 138 is 21.74 percent, 145 of 297 is 48.82 percent, and the full-sample 210 of 704 is 29.83 percent, all matching the printed values. The non-steatosis counts (137, 86, 108 and 152) are derived as phenotype size minus steatosis count, so the row totals of 141, 100, 138 and 297 hold by construction and are not independent evidence; the substantive content of this check is the five percentages.

Discrepancies that were seen but not counted:

- Table 2, MUNW text, 28.1 percent. Derived exp(0.247) minus 1 is 28.02 percent, with rounding range 27.95 to 28.08. The printed value misses the upper bound by 0.02 points, which is below the 0.2 point threshold.
- Table 2, steatosis p values. Derived p for MHO is 0.00075 (range 0.00073 to 0.00077) against printed 0.0003. Derived p for MUNW is 0.00032 against printed less than 0.0001. Derived p for female sex is 0.0128 against printed 0.011. Derived p for physical activity is 0.064 against printed 0.058. All four mismatches leave the significance decision unchanged.
- Table 2, probit predicted increases for males. Using MHNW probability 0.08 (printed) and the MHO and MUNW coefficients (0.984 and 0.958), the derived increases are 0.249 to 0.264 (MHO) and 0.240 to 0.254 (MUNW), against printed 0.27 and 0.26. Both misses are below 0.2 points, and the recomputation assumes the mixed-effects handling is equivalent to a marginal probit, which the paper does not specify.
- Table 1, BMI-based obesity, full sample. The printed value of 30.4 percent matches a denominator of 700 (derived 30.43), not 704 (derived 30.26). The difference is 0.14 points, below the threshold.
- Table 3, Age squared by sex, log-liver row. The printed beta of 1.599 is inconsistent with the adjacent SE of 0.0001 and p of 0.216, and is treated as a single-cell typo.
- Table 1, dietary subset. The four phenotype counts 129, 92, 193 and 298 sum to 712, against the stated dietary N of 613. The MUNW cell of 193 exceeds the full-sample MUNW count of 138. Replacing 193 with 94 would give 613, so the cell is treated as a single-cell typo. The MUO cell of 298 exceeds the full-sample count of 297 by one.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the percent differences derived from the printed Table 2 coefficients. For the linear model, the relationship between a coefficient and its percent difference is exponential, so the rounding of a printed beta changes the derived percent by a small, computable amount. For beta 0.291, the rounding range of 0.2905 to 0.2915 gives a percent range of 33.71 to 33.84, which contains the printed 33.8. No printed linear-model value needed a counterfactual to reproduce it.

For the probit predicted increases, a counterfactual was computed for the printed male MHO value of 0.27. Holding the MHNW probability at 0.08 within its rounding range of 0.075 to 0.085, the derived increase ranges from 0.249 to 0.264. Reproducing 0.27 would require an MHO coefficient of about 1.00 or a different MHNW reference probability, which the printed values do not support within rounding. The probability calculation was not verified further because the paper does not state how the family random effect was integrated out.

For the steatosis column of Table 3, the derived increases match the printed values within rounding for males (0.32, 0.36, 0.63) and for females (0.24, 0.27, 0.57). No counterfactual was needed.

## Falsification Checks & Alternative Explanations

The methods sentence used for the regression checks is: "liver fat content (on the log scale), we used multivariable linear regression models, and to model the binary steatosis outcome, we used probit models." The methods sentence used for the phenotype count check reads: "resulting in 141, 100, 138, and 297 participants in each phenotype, respectively."

Alternative explanations were considered for each discrepancy. The p mismatches in the steatosis columns could arise from a t distribution with finite degrees of freedom, a Wald test with a different variance estimate, or the mixed-model adjustment for the family structure. The paper reports the model type but not the degrees of freedom, so these alternatives cannot be excluded. The probit increase mismatches could arise from averaging predicted probabilities across the family random effect rather than evaluating the fixed-effect linear predictor at the stated mean covariate values. The contingency check does not test the GLIMMIX p values in Table 1, which the paper obtains from a model with a family random effect; the check tests only the arithmetic of the printed counts and percentages. The dietary-subset count discrepancy could reflect a different dietary sample definition, but no such definition appears in the text, so it is reported as an unresolved count inconsistency.

## Limitations & Scope of Verdict

The verdict covers four printed-value checks: three regression coefficient and standard error consistency checks and one phenotype-by-steatosis percentage check. It does not cover the full Table 1 means, the Table 1 p values, the supplementary tables, or the figures. The raw data were not available, so no check re-estimates a model. The probit predicted probabilities were not recomputed as a verified check, because the random-effect handling is not stated. The REPRODUCED_CLEAN verdict means only that the four checks agree with the printed values within rounding bounds. It does not assess the causal interpretation, which the paper itself describes as limited by the cross-sectional design. The discrepancies listed above are reported for the record and are not findings.

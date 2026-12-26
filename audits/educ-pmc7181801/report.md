# Audit Report: Longitudinal relationship of favorable weight change to academic performance in children

- Work ID: `educ-pmc7181801`
- Track: `education-policy`
- DOI: `10.1038/s41539-020-0063-z`
- PMCID: `PMC7181801`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

- `pmc_pmc7181801` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7181801&retmode=xml` (SHA-256: `0304d60a49fbcdf29d72057aa364fa1c8115d6210568acef745769e97dd111d8`)

The target is a two-year longitudinal study of 197 seventh-grade children aged 12 to 13 years (98 boys and 99 girls). Academic performance is the sum of grade points across five school subjects, with a maximum of 25. The main analysis is a four-step hierarchical multiple regression predicting the two-year change in grade points (Table 2). Baseline BMI, two-year BMI change, and their product are central to the reported interaction. All values in this audit come from the JATS full text and its printed tables. The supplementary material (Supplementary Fig. 1, Supplementary Fig. 2 and the Supplementary Table of group demographics) was not retrieved. Figure images were not read, so no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit covers four groups of printed numbers.

1. Table 1 count blocks. The table footnote reads "Values are presented as N (%) or mean ± SD (range)". The Results state that "A total of 197 seventh-grade children completed the 2-year study period (boy = 98, girl = 99)". Each count block in Table 1 is tested against the printed N of 197 and the printed percentages.
2. Table 2 coefficients. Each printed unstandardized coefficient B, its standard error SE B, and its t value were tested for internal agreement at the rounding bounds of the printed B and SE.
3. Results text for the headline interaction. The Results state a "significant interaction effect of BMI at baseline and change in BMI over 2 years (B = −0.10, SE B = 0.03, β = −0.40, t = −3.37, p < 0.001)". The same values appear in the Abstract.
4. Results text for secondary models. These include the simple slopes at one standard deviation either side of the mean baseline BMI, the subject-level models for Japanese, Mathematics, Social studies, Sciences and English, the sex three-way term, and the split-group validation in groups A and B.

## Deterministic Forensic Verification

The audit ran 31 sealed checks in total. Seventeen are contingency checks, one for each count block of Table 1 at each time point where the block has two columns. Fourteen are regression_consistency checks. Eight of these are failing Table 2 coefficients, and six are coefficients quoted in the Results text that reproduce.

Table 1 (17 of 17 blocks sealed; all reproduce). Each block's counts sum to the printed N of 197 at both time points, and every printed percentage equals the exact value rounded to the printed integer precision. The 17 blocks are sex, household income, maternal education, exercise frequency (two time points), weekday and weekend exercise duration (two time points each), TV time, electronic device time, and weekday and weekend learning duration (two time points each).

Table 2 (45 coefficient cells run; 8 sealed as failing; 37 reproduced and not sealed individually). For each cell, the kernel computes the range of B divided by SE over the half-unit rounding bounds of the printed B and SE and tests whether the printed t falls inside it. No degrees of freedom are needed for this test. The eight failing cells are listed below. Printed values are B, SE B and t. Allowed ranges are derived from the printed decimals.

| Table 2 cell | Printed B | Printed SE B | Printed t | Range of possible t at printed precision |
|---|---|---|---|---|
| Sex, Step 4 | 0.07 | 0.30 | 0.20 | 0.213 to 0.254 |
| Socioeconomic status, Step 3 | 0.11 | 0.15 | 0.67 | 0.677 to 0.793 |
| Exercise habits at baseline, Step 2 | 0.11 | 0.16 | 0.59 | 0.636 to 0.742 |
| Screen time at baseline, Step 4 | 0.37 | 0.17 | 2.03 | 2.086 to 2.273 |
| Change in exercise habits, Step 4 | 0.10 | 0.22 | 0.40 | 0.422 to 0.488 |
| Change in screen time, Step 4 | 0.51 | 0.17 | 2.79 | 2.886 to 3.121 |
| BMI at baseline × change in exercise habits, Step 4 | 0.08 | 0.06 | 1.10 | 1.154 to 1.545 |
| BMI at baseline × change in screen time, Step 4 | −0.05 | 0.05 | −0.78 | 0.818 to 1.222 (magnitude) |

Each of the eight printed t values lies outside the range that the printed B and SE allow, so each is sealed as a failing check with the verdict REGRESSION_CI_STAT_IMPOSSIBILITY. The overall verdict is FINDING_CONFIRMED. The headline interaction between baseline BMI and BMI change (B = −0.10, t = −3.37) is not among the eight, and it reproduces.

Text values (6 sealed, all reproduce). The six sealed Results checks are the change in screen time at Step 3 (B = 0.48, SE 0.19, t = 2.57), the change in learning duration at Step 3 (B = 0.68, SE 0.18, t = 3.82), the headline interaction at Step 4 (B = −0.10, SE 0.03, t = −3.37), the simple slope at one standard deviation above the mean baseline BMI (B = −0.26, SE 0.13, t = −1.97), the Japanese subject model (B = −0.02, SE 0.008, t = −2.65), and the group B split-sample model (B = −0.14, SE 0.05, t = −2.78). Each printed t lies inside the range allowed by its printed B and SE.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three inputs to each check: the printed table or text value, the rounding bounds of the printed decimals, and the kernel comparison. For the eight failing cells, the printed t can be reproduced by changing one printed value by one unit in its second decimal place. These single-value alternatives are arithmetic only and say nothing about what the authors computed.

- Sex, Step 4: t = 0.20 is reproduced if the printed SE were 0.32, or if the printed B were 0.06.
- Socioeconomic status, Step 3: t = 0.67 is reproduced if the printed SE were 0.16 or 0.17, or if the printed B were 0.10.
- Exercise habits at baseline, Step 2: t = 0.59 is reproduced if the printed SE were 0.18, or if the printed B were 0.09 or 0.10.
- Screen time at baseline, Step 4: t = 2.03 is reproduced if the printed SE were 0.18, or if the printed B were 0.35 or 0.36.
- Change in exercise habits, Step 4: t = 0.40 is reproduced if the printed SE were 0.24, or if the printed B were 0.09.
- Change in screen time, Step 4: t = 2.79 is reproduced if the printed SE were 0.18 (range 2.73 to 2.94), or if the printed B were 0.49.
- BMI at baseline × change in exercise habits, Step 4: t = 1.10 is reproduced if the printed SE were 0.07 or 0.08, or if the printed B were 0.06 or 0.07.
- BMI at baseline × change in screen time, Step 4: |t| = 0.78 is reproduced if the printed SE were 0.06 or 0.07, or if the printed B were 0.04.

The printed values are N, percentages, counts, B, SE B and t. The derived values are the rounding ranges, the ratio ranges, and the residual degrees of freedom (177 and 182 for Steps 4 and 3), which follow from N = 197 and the number of predictors listed in the Methods. No derived degree of freedom was used in any sealed check.

## Falsification Checks & Alternative Explanations

Each failing check was tested against the benign alternatives that the paper does not rule out.

1. Degrees of freedom. The t value of a single coefficient equals its B divided by its SE, so the comparison does not depend on the residual degrees of freedom. No df choice can clear any of the eight cells.
2. Rounding. The printed B and SE have two decimals, so each may differ from its true value by up to 0.005. The allowed t ranges above already include that tolerance. The printed t lies outside the allowed range for all eight cells, so the rounding tolerance does not account for the differences.
3. Alternative standard errors. The Methods describe a standard hierarchical multiple regression. No robust, clustered or bootstrap standard error is stated. The printed t values therefore cannot be explained by a different standard error within the paper's stated method.
4. Missing data. The paper does not describe listwise deletion for the Table 2 models, and the N of 197 is printed for the sample. No subset is stated, so no alternative denominator was available to test.

The following items were examined and not sealed, for the reasons given.

- Table 2, Step 3, grade points at baseline, printed as −2.53 with the marker **. The footnote gives ** as p < 0.01. The two-sided p for t = 2.53 is 0.012 at 182 degrees of freedom, and the normal-reference two-sided p is 0.011, which is the smallest value any finite degree of freedom can give. The one-sided p is 0.006, but the p values printed in the text are two-sided (for example t = 2.20 with p = 0.03), and the same column marks the larger t of 2.57 with a single *. The marker therefore does not fit its own t value. It is recorded here and not sealed, because the kernel needs the residual degrees of freedom and the paper does not print them.
- Subject-level models in the Results. Recomputed two-sided p values at 177 degrees of freedom are 0.009 for Japanese (printed 0.009), 0.017 for Mathematics (printed 0.02), 0.107 for Social studies (printed 0.11), 0.049 for Sciences (printed 0.05) and 0.057 for English (printed 0.06). All agree with the printed values at printed precision. The residual degrees of freedom are derived, not printed, so these p values are not sealed. Sciences and English sit near the 0.05 threshold.
- Simple slope at one standard deviation below the mean, printed p = 0.03 for t = 2.20. Recomputed p is 0.029 at 177 degrees of freedom. Not sealed for the same reason.
- Simple slope at one standard deviation above the mean, printed p = 0.05 for t = −1.97. Recomputed p is 0.050 at 177 degrees of freedom. This sits on the 0.05 threshold and is not sealed.
- Group A (printed t = −2.39, p = 0.02). Recomputed p is 0.018 to 0.019 for degrees of freedom between 80 and 177, which rounds to the printed 0.02. Group sizes are not printed in the main text, so the degrees of freedom are not fixed.
- Group B (printed t = −2.78, p = 0.007). Recomputed p is 0.0068 at 80 degrees of freedom, about 0.0065 at 100, and 0.0061 at 150. The printed 0.007 therefore matches only for group sizes below about 100. The group sizes are in the Supplementary Table, which was not retrieved. Not sealed.
- Sex × baseline BMI × change, printed t = 0.37, p = 0.71. Recomputed p is 0.712 at 177 degrees of freedom. Consistent. Not sealed because the degrees of freedom are derived.
- F-change statistics in Table 2. Step 1 F = 1.00 (recomputed p = 0.39 at 3 and 193 degrees of freedom, consistent with the text's p > 0.39). Step 2 F = 0.37 (p = 0.90 at 6 and 187). Step 3 F = 6.70 (p < 0.001 at 5 and 182). Step 4 F = 2.74 (p = 0.021 at 5 and 177, consistent with the text's p = 0.02). The rounding ranges of the printed R-squared values give F ranges of 0.98 to 1.65, 0.16 to 0.48, 6.32 to 6.84 and 2.51 to 3.01 respectively, each containing the printed value. No degree of freedom is printed, so these are not sealed.
- Change in R-squared at Step 3. The printed values are 0.17 and 0.03, giving a difference of 0.14, while the printed change is 0.15. The rounding ranges (0.13 to 0.15) include 0.15, so this is within rounding and is not a finding.
- Table 1 effect-size column, mean ± SD rows, and ranges. No count or printed percentage can be recomputed from these, so no kernel check applies.
- Recruitment text. The text states that 20 schools were approached, 11 declined, 3 did not allow questionnaires and 2 were excluded. The number of participating schools is not printed, so the sequence cannot be totalled.
- Variance inflation factors (at most 3.2), the Johnson–Neyman interval and the diagnostic plots are stated in the text but are not recomputable from the printed values.

## Limitations & Scope of Verdict

The verdict rests on arithmetic that can be checked from the printed tables and text. It does not assess the choice of covariates, the model specification, the measurement of BMI or grade points, or the causal reading of the results. The supplementary material was not retrieved, and no figure image was read. Degrees of freedom for the subject-level, group, simple-slope and F-change values are not printed, so those values are reported above but not sealed.

Eight Table 2 coefficient t values fail the algebraic check against their printed B and SE values. The bundle records these as failing checks. It does not establish how they arose, and the published table may differ from the analysis file. The headline interaction reproduces, so the failures are classed as not affecting the headline finding, and as tier 2 table arithmetic. Seventeen Table 1 count blocks and six Results text coefficients reproduce.

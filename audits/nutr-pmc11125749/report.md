# Audit Report: Social and Structural Determinants of Health Associated with COVID-19 Vaccine Hesitancy among Older Adults in the United States.

- Work ID: `nutr-pmc11125749`
- Track: `nutrition-epi`
- DOI: `10.3390/vaccines12050521`
- PMCID: `PMC11125749`
- Journal: Vaccines

## Target Work & Canonical Source Anchors

- `pmc_pmc11125749` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11125749&retmode=xml` (SHA-256: `d348ad2b20729940ae3c04eafa0f6f55676f2d6150614c970ace66b71f51ef6e`)

The target study analyzes older adults in the United States, using the Health and Retirement Study dataset as described in the paper. The paper reports a total sample of N = 2311 (printed in the note to Table 1). The printed outcome is a four-level vaccine intention variable (Not Hesitant, Little Hesitant, Somewhat Hesitant, Very Hesitant), with Not Hesitant as the reference outcome category as printed in the note to Table 2. The methods section states that the analysis used descriptive statistics and a multinomial multivariable logistic regression, and the Table 1 caption and Results section describe the descriptive counts as unweighted. The publication is dated 2024 in the journal Vaccines. The canonical source is the PMC JATS XML record listed above, which was cached locally for this audit.

## Audited Claims & Verbatim Quotes

The audit tested five adjusted odds ratios from Table 2 with their printed 95 percent confidence intervals and printed p-values. Each quote below was extracted with the verification tool from the cached JATS XML.

- Female sex, very hesitant column: printed AOR 1.90, CI 1.42 to 2.55, p below 0.001. Quote: "Female 1.90 1.42 2.55 <0.001".
- Black race, very hesitant column: printed AOR 2.54, CI 1.83 to 3.53, p below 0.001. Quote: "Black 2.54 1.83 3.53 <0.001".
- Graduate degree, very hesitant column: printed AOR 0.39, CI 0.21 to 0.72, p 0.003. Quote: "Graduate 0.39 0.21 0.72 0.003".
- Age 65 to 74 years relative to 85 years and older, very hesitant column: printed AOR 1.76, CI 1.12 to 2.77, p 0.02. Quote: "65-74 years 1.76 1.12 2.77 0.02".
- Graduate degree, somewhat hesitant column: printed AOR 0.38, CI 0.20 to 0.72, p 0.003. The same table row carries this value as quoted in the Graduate line of Table 2.

The methods quote used for the falsification field is the sentence stating that a multinomial multivariable logistic regression was conducted to examine the association of the social determinants of health.

## Deterministic Forensic Verification

Five checks of the `table_ratio_and_subgroup` type were run in the `log_ratio_ci_midpoint` mode, with the ratio kind set to adjusted odds ratio, decimals set to 2, and a 95 percent interval level. The check tests whether the geometric midpoint of the printed interval agrees with the printed ratio within rounding, and whether the interval-excludes-one decision agrees with the printed p-value.

Printed values are the AOR, the interval bounds, and the p-values exactly as they appear in Table 2. Derived values are the geometric midpoint of each interval, the log-scale standard error implied by the interval, the Wald z statistic, and the two-sided Wald p-value. Derived values were computed in Python with the standard normal distribution and the 1.959964 critical value. No value in this section was read from a figure image, and the paper contains no figures in the cached record.

For the Female row, the derived geometric midpoint is 1.903 against the printed 1.90, and the derived Wald p-value is about 0.00002. For the Black row, the derived midpoint is 2.542 against the printed 2.54, and the derived p-value is below 0.00001. For the Graduate row in the very hesitant column, the derived midpoint is 0.389 against the printed 0.39, and the derived p-value is 0.00274, with a rounding range of 0.00185 to 0.00394 obtained by varying each printed two-decimal bound by plus or minus 0.005. For the age 65 to 74 row, the derived midpoint is 1.761, the derived p-value is 0.01440, and the rounding range is 0.01326 to 0.01560, which contains the printed value 0.02 only when the printed value is read as a two-decimal rounding of a value between 0.015 and 0.025, so the overlap is narrow but present. For the Graduate row in the somewhat hesitant column, the derived midpoint is 0.380, the derived p-value is 0.00307, and the rounding range is 0.00209 to 0.00438.

Every check returned agreement within the stated rounding bounds. The verification gate determines the final check status when the bundle is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed table values to the derived geometric midpoint and Wald p-value for each row. The counterfactual question for each check is whether the printed ratio is the value implied by the printed interval, and whether the printed p-value is the value implied by the interval. For the Female, Black, and Graduate rows in the very hesitant column, the derived midpoints (1.903, 2.542, and 0.389) round to the printed values 1.90, 2.54, and 0.39, so no alternative printed ratio is needed to reproduce the table.

The sensitivity question for the p-value rows is whether the rounding of the printed interval bounds changes agreement. For the age 65 to 74 row, the derived p-value ranges from 0.01326 to 0.01560 across the rounding corners, which lies below 0.015. The printed p-value 0.02 is read as a two-decimal value in the interval from 0.015 to 0.025, so agreement holds only at the boundary of that interval. This narrow overlap is reported as printed and derived, and it is not asserted as a discrepancy. The gate determines the check outcome.

## Falsification Checks & Alternative Explanations

The falsification field for each check is the methods sentence stating the use of a multinomial multivariable logistic regression. A benign explanation for any mismatch between the derived and printed p-values would be that the software computed p-values from the model's own standard errors, which can differ from a symmetric log-scale interval when the model uses a different variance estimator. This explanation was not tested because the variance estimator is not printed. A second explanation is that the printed p-values were rounded from more decimal places than the printed interval supports, which is consistent with the rounding ranges above.

## Limitations & Scope of Verdict

This audit verified internal arithmetic consistency between five printed adjusted odds ratios, their 95 percent intervals, and their printed p-values in Table 2. It did not reconstruct the regression, did not access the Health and Retirement Study microdata, did not verify the survey weights, and did not test the descriptive percentages in Table 1 beyond the printed counts. The methods are described as multinomial logistic regression, and the audit did not check the reference category choices beyond the printed note. The verdict is limited to the five audited rows. It does not characterize the remaining rows of Table 2, the choice of covariates, or the causal interpretation of the associations described in the discussion.

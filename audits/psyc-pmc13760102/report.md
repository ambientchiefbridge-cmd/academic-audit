# Audit Report: Childhood maltreatment and hair cortisol in pregnancy: role of recent stress.

- Work ID: `psyc-pmc13760102`
- Track: `psych-behavior`
- DOI: `10.1016/j.cpnec.2026.100389`
- PMCID: `PMC13760102`
- Journal: Comprehensive psychoneuroendocrinology

## Target Work & Canonical Source Anchors

- `pmc_pmc13760102` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13760102&retmode=xml` (SHA-256: `23848ab429f7ed1bd0bcadbf66f413056fabc3b962c75866f3d6b8ada10e9c32`)

The target study analyzes 148 pregnant women from the Maternal Health, Maternal Biology sub-study of the Nurses' Health Study 3. Hair cortisol was measured in a 3 cm proximal segment, log-transformed, and modeled with multivariable linear regression. The exposure was childhood maltreatment scored on the Childhood Trauma Questionnaire, and the secondary exposures were five indicators of recent stress. The editorial metadata in the cached source lists receipt on 2026-03-24, acceptance on 2026-10-31 and publication on 2026-11-02. The study was not pre-registered, according to the paper's methods text.

The sample flow can be partly recomputed from printed numbers. Of 365 women who agreed to donate hair, 158 returned samples, which is 43.3 percent (derived as 158 divided by 365). The printed exclusions are 5 samples under 10 mg, 2 with high assay coefficient of variation, 2 with incomplete questionnaires, and 1 participant with more than 16 missing CTQ items. Subtracting these 10 from 158 gives 148, which matches the printed analytic n. Nine participants below the assay limit of detection were set aside in a sensitivity analysis, leaving 139 (derived). The second-trimester subset of 87 minus 34 participants whose four-week window extended into the first trimester gives 53 (derived), which matches the printed window subset.

The source cache also contains Table 1, Table 2 and Table 3 as parsed JATS tables. Supplementary Tables 1 through 8, the supplementary methods and Figure 1 (a Spearman correlation matrix) were not recomputed. Figure 1 values were not read off the image.

## Audited Claims & Verbatim Quotes

The headline claim is that past-year stressful life events were associated with lower hair cortisol, and that childhood maltreatment itself was not. The second claim audited here is the exploratory interaction between moderate-to-severe maltreatment and high insomnia symptoms, which the paper reports as hypothesis-generating. The Table 1 comparisons across the four maltreatment groups are also audited because they are checkable from printed counts and summary statistics.

Quoted strings, each shorter than the paper's sentences and taken from the source by the verification tool:

- Table 2, life events past year row: `-0.135`, `-0.172`, `0.065`, `-0.263, -0.006`, `0.040`.
- Table 3, severe maltreatment by insomnia row: `-0.946`, `0.46`, `-1.863, -0.029`, `0.043`.
- Table 1, batch row: `87 (58.8)`, `17 (60.7)`, `25 (59.5)`, `23 (53.5)`, `22 (62.9)`, `0.85`.
- Table 1, age row: `33.53 (3.46)`, group values `33.77 (3.19)`, `32.81 (3.50)`, `33.45 (3.81)`, `34.29 (3.10)`, `0.30`.

Wording differences between text and tables are listed in the falsification section and were not counted as failures.

## Deterministic Forensic Verification

Four checks were run and each reproduced within printed rounding.

Check 1 (`nhst`, Table 2, past-year life events). The printed B is -0.135 and the printed SE is 0.065. The derived t is -2.077 (B divided by SE). With 142 residual degrees of freedom, the two-sided p is 0.0396. Rounding bounds on B and SE give p between 0.0374 and 0.0419, which contains the printed 0.040. The 142 df is derived from the methods: an intercept, one stress indicator and four covariates (gestational age, batch, exercise or swimming, cortisol medication), giving 6 parameters and 148 minus 6 residual df. Recomputing the printed 95 percent interval from B and SE with a t critical value gives (-0.2635, -0.0065); rounding bounds give lower limit -0.265 to -0.262 and upper limit -0.008 to -0.005, both containing the printed values.

Check 2 (`nhst`, Table 3, severe maltreatment by insomnia). The printed interaction B is -0.946 and SE is 0.46. The derived t is -2.057 with 140 df (148 minus 8 parameters, including the two binary terms, the interaction and four covariates). The recomputed two-sided p is 0.0416, with rounding bounds 0.0393 to 0.0439, which contain the printed 0.043. The printed 95 percent interval is reproduced by the t critical value within rounding. The third decimal place was not used as the comparison precision for this check, because the SE is printed to two decimals and its rounding alone moves the p-value by about 0.002.

Check 3 (`contingency`, Table 1 batch row). The batch-2 counts by group are 17, 25, 23 and 22, and the complements are 11, 17, 20 and 13. Pearson chi-square on this 2 by 4 table is 0.790 with 3 df, p = 0.852 (derived), against a printed p of 0.85. The group totals 28, 42, 43 and 35 sum to 148, and the batch-2 total of 87 matches the printed row. The smallest expected cell count is 11.5, so the approximation is adequate for this row.

Check 4 (`nhst`, F test, Table 1 age). The one-way F across the four maltreatment groups was computed from the printed group means, SDs and group sizes. The result is F(3,144) = 1.229 and p = 0.301 (derived). Rounding bounds on means and SDs give F between 1.207 and 1.252 and p between 0.293 and 0.310, containing the printed 0.30. A second row, gestational age, reproduces the same way (derived F = 0.289, p = 0.833 against printed 0.83), though it was not entered as a separate check. The weighted group means reproduce the printed overall means: 33.528 for age and 18.273 for gestational age (derived).

Other derived values were computed and matched printed values, including the chi-square p-values for high perceived stress (0.066, printed 0.07), high depressive symptoms (0.079, printed 0.08), high anxiety (0.962, printed 0.96), high insomnia (0.601, printed 0.60) and past-month life events (0.636, printed 0.64). They are not counted as checks, because they are the same test family as Check 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The figure traces the printed and derived sample counts through the three sensitivity analyses. The primary life-events estimate reports p = 0.040. Removing the nine participants below the detection limit (n = 139) gives a printed p of 0.05. Restricting to the second-trimester subset (n = 87) gives a printed beta of -0.162 with p = 0.048. Restricting further to participants whose four-week window lies wholly in the second trimester (n = 53) gives a printed B of -0.159 with p = 0.058. All of these p-values are printed; none was recomputed, because the subset tables are supplementary.

The sign and rough size of the association are consistent across these subsets, while the p-value crosses 0.05 in one of them. Using the printed B and SE of the n = 53 subset is not possible here, since only B and the interval are printed. The printed interval (-0.323, 0.005) gives a derived SE of about 0.082 (half-width 0.164 divided by a t critical value near 2.01, with df near 51, which is the assumed value for the subset of 53). That SE gives a two-sided p of about 0.057 (derived), and rounding bounds on the interval endpoints and on B give p between 0.0557 and 0.0586 (derived), which contains the printed 0.058.

The power statement in the methods was recomputed. Using a non-central F with 5 numerator and 142 denominator df, the power is 21.2 percent for f-squared 0.02, 50.8 percent for 0.05 and 96.5 percent for 0.15, and the minimum detectable effect at 80 percent power is f-squared 0.090. These match the printed 21, 51, 97 percent and minimum detectable effect 0.09. A single-numerator-df calculation does not match (for example 40.1 percent at f-squared 0.02), so the printed power analysis corresponds to the five-predictor model. These power values are derived.

The paper applies a Bonferroni threshold of 0.010 (0.05 divided by 5) within the secondary analyses and explicitly applies no correction across the five primary indicators. Under a five-indicator threshold the life-events p-value of 0.040 would not meet 0.010. This is a scope statement about significance, not a recomputation error.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the life-events p-value is rounding or a different degree-of-freedom convention. Across a df range of 100 to 146 the recomputed p runs from 0.0404 to 0.0396, so the printed 0.040 is not sensitive to the df choice in this range.

A second alternative is that the text and tables describe the same numbers in different precision. The results paragraph reports life events as B = -0.13, while Table 2 prints -0.135. Rounding -0.135 to two decimals gives -0.14, so the text value is a truncation or a typo-level difference. The text reports the exploratory interaction as beta = -0.95, but Table 3 is labeled as unstandardized B and prints -0.946. The check used the table value. These are reporting-label discrepancies and were not counted.

A third point concerns labels in Table 1. The column headers read "Low maltreatment (CTQ 26-29)", "Medium (30-36)" and "High (>36)", while the table note and the text use "very low", "low" and "moderate-to-severe" for the same bands. The bands themselves are consistent with the counts, so this is a labeling discrepancy only.

A fourth point concerns the test named in the methods. The methods name chi-square tests and Student's t-tests. A single omnibus p across four groups is matched by a one-way F-test, not by a t-test, so the verified check uses the F-test. This is an interpretive choice and is noted as ambiguous, not as a failed reproduction.

A fifth point concerns the chi-square for the past-year life-events distribution in Table 1 (printed p = 0.05). A six-by-four chi-square on the printed counts gives p = 0.047, consistent with rounding. However, 11 of 24 expected cells fall below 5, with a minimum of 0.76, so the approximation is poor and an exact test would be more appropriate. This is not counted as a failed check.

The 18.2 percent prevalence of high insomnia (27 of 148) is described as the top 20 percent. The difference may reflect ties at the cutoff, which the paper does not describe. It is noted, not counted.

## Limitations & Scope of Verdict

The verdict covers four checks: two regression p-values from printed coefficients and standard errors, one contingency test from printed counts in Table 1, and one one-way F-test from printed summary statistics. It does not cover the supplementary tables, the subset analyses that depend on supplementary tables, the standardized coefficients (which need predictor standard deviations not printed in the paper), the Spearman correlation matrix in Figure 1, or the exploratory dichotomized analyses beyond Table 3.

The degrees of freedom for the regression checks are derived from the methods description of the covariates, not printed. The conclusion holds for any df from 100 to 146 in the tested range. Raw data are not available, so the regression coefficients cannot be refit.

The verdict is REPRODUCED_CLEAN for the printed statistics that were checked. It does not evaluate the causal interpretation, the choice of covariates, the measurement validity of the Childhood Trauma Questionnaire or the post-hoc nature of the insomnia interaction, all of which the paper describes itself. The significance of the life-events finding depends on a p-value of about 0.04 that is not adjusted across five indicators, and the sensitivity analyses show that the p-value moves to 0.058 in the most restricted subset.

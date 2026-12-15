# Audit Report: Measuring Teacher Engagement: Development of the Engaged Teachers Scale (ETS)

- Work ID: `educ-ej1090832`
- Track: `education-policy`
- Journal: Frontline Learning Research (2013), volume 2, pages 33-52

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1090832` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1090832.pdf` (SHA-256: `7fa490af3c1215f01fcc49b9324a1b609b0733d297c8c95c9cd15cbfb9d96094`)

The paper reports scale development for a 16-item, four-factor Engaged Teachers Scale (ETS) in five steps. Step 2 used 224 teachers for principal component item reduction. Step 3 used 265 teachers for exploratory factor analysis. Step 4 administered the 16-item scale to 321 teachers, of whom eight cases were excluded as outliers, and tested four confirmatory factor models. Step 5 used the same 321 teachers for CFAs of the UWES and TSES and for two canonical correlation analyses. The audit read the PDF text layer with the `desk.py quote` tool. Tables were read from the extracted layout text. No supplementary material, raw data or figure image was analyzed.

Row count: 6 deterministic rows were run and 6 were sealed. All six are RMSEA recomputations from printed chi-square, degrees of freedom and sample size.

## Audited Claims & Verbatim Quotes

Each RMSEA value was extracted with `desk.py quote` and sealed with its chi-square and degrees of freedom:

- Model 1, four first-order factors: "(2 (98) = 292.67, p < .05; CFI = .97; GFI = .90; NFI = .96; RMSEA = .08; 90% CI = .07, .09)" (page 8).
- Model 2, SES excluded: "(2 (51) = 155.65, p < .05; CFI = .97; GFI = .93; NFI = .96; RMSEA = .08; 90% CI = .07, .09)" (page 10).
- Model 3, SEC excluded: "(2 (51) = 179.33, p < .05; CFI = .97; GFI = .91; NFI = .96; RMSEA = .09; 90% CI = .08, .11)" (page 10).
- Model 4, second-order factor: "(2 (100)= 296.94, p < .05; CFI = .97; GFI = .89; NFI = .95; RMSEA = .08; 90% CI = .07, .09)" (page 10).
- UWES, three factors: "( 2 (24)= 78.51, p < .05; CFI = .98; GFI = .95; NFI = .97; RMSEA = .08; 90% CI = ..." (page 12).
- TSES, three factors: "( 2 (41)= 112.90, p < .05; CFI = .98; GFI = .94; NFI = .97; RMSEA = .07; 90% CI = .06, .09)" (page 13).

The sample size used for Steps 4 and 5 is quoted from the Methods: "Data were checked for multivariate normality through inspection of univariate and multivariate outliers (Kline, 2005), with eight cases excluded as a result." The Step 5 text reads: "The sample consisted of the same 321 participants described in Step 4."

## Deterministic Forensic Verification

Each RMSEA was recomputed as the square root of (chi-square minus df) divided by (df times (N minus 1)), with the printed chi-square and df. All values below are derived in this audit. The printed RMSEA is two decimals, so the rounding bound is plus or minus 0.005.

Step 4 models used N = 313, the 321 teachers minus the eight excluded cases. Derived values at N = 321 are shown for comparison.

- chk-1, Model 1 (chi-square 292.67, df 98): derived RMSEA 0.0798 at N = 313 (0.0788 at N = 321). Printed .08. Inside the bound.
- chk-2, Model 2 (chi-square 155.65, df 51): derived 0.0811 at N = 313 (0.0801 at N = 321). Printed .08. Inside the bound.
- chk-3, Model 3 (chi-square 179.33, df 51): derived 0.0898 at N = 313 (0.0887 at N = 321). Printed .09. Inside the bound.
- chk-4, Model 4 (chi-square 296.94, df 100): derived 0.0794 at N = 313 (0.0784 at N = 321). Printed .08. Inside the bound.
- chk-5, UWES (chi-square 78.51, df 24, N = 321): derived 0.0842. Printed .08. Inside the bound.
- chk-6, TSES (chi-square 112.90, df 41, N = 321): derived 0.0740. Printed .07. Inside the bound. At N = 313 the derived value would be 0.0750, on the rounding boundary, so the sample size used for this row matters.

The kernel tolerance for this check mode flags only an error above 0.015 in RMSEA, which is wider than the printed rounding. All six rows therefore confirm arithmetic consistency at two decimals and would not detect a smaller error. Each row was given the verdict REPRODUCED_CLEAN.

Discrepancies and observations not counted as findings:

1. Table 6, Model 2 chi-square ratio: printed 3.85. The derived value from the same row is 155.65 divided by 51, which is 3.05. The other three ratios reproduce (2.99, 3.52 and 2.97 derived from 292.67/98, 179.33/51 and 296.94/100). This is a single-cell discrepancy contradicted by the other cells and by the text, so it was not counted.
2. Chi-square difference values: printed 137.02 (df 47) for Model 2 against Model 1, and 113.34 (df 47) for Model 3 against Model 1. Both equal the absolute difference of the printed chi-square values (derived). Models 2 and 3 have lower chi-square values than Model 1 because they analyze 12 indicators rather than 16 (df 51 against df 98). The chi-square difference test assumes nested models on the same observed variables, so the comparison as described does not meet that assumption. This is an observation about the design, not a numeric finding. Model 4 against Model 1 gives a derived difference of 4.27 with 2 df (printed 4.27), and a derived p of about 0.118, consistent with the text's statement of no significant difference.
3. Item accounting in Step 3: the text begins with 27 items and removes one item for loading on its own factor, eight items below .70, and one redundant item. That is 10 removals, which leaves 17 by subtraction. The final scale has 16 items, four per factor, as Table 1 lists. One item is not accounted for in the text.
4. Demographic percentages: the experience categories sum to 98.0 percent (48.7, 23.7 and 25.6), and the school level categories sum to 97.3 percent (43.3, 17, 28 and 9). The text does not list residual categories. The "10 years" label of the first category is lost in the extracted text, so the boundary is not verified.
5. Canonical correlation tests (Step 5). Printed ETS against TSES: canonical correlations .58 and .25 with chi-square 149.02 (df 12) and 22.03 (df 6). Printed ETS against UWES: .73 and .37 with chi-square 286.92 (df 12) and 46.37 (df 6). The third canonical correlation is not printed, so the Bartlett tests cannot be recomputed exactly. A feasibility search over the printed rounding bounds found an unprinted third correlation near .09 that reproduces the ETS against TSES pair at N = 313 to within 0.001. The ETS against UWES pair did not reproduce both printed values to the printed decimals at N = 313 (best fit error about 0.6 chi-square units) or N = 321 (about 0.04). I am unsure whether this reflects rounding, an unstated sample size or a different Bartlett correction. No kernel check type covers canonical tests, so these were not sealed.
6. Table 7 redundancy for the TSES set is printed .19. The derived redundancy, percent of variance (.59) times the squared canonical correlation (.58 squared is .336), is .199, which rounds to .20. Using the percent of variance derived from the printed structure coefficients (about .583) gives about .196. The gap is small, and the redundancy is not a kernel check type, so it was not counted.
7. Reliability: the printed alphas for the four Step 4 factors are .84, .87, .83 and .79 (CE, EE, SES, SEC). Congeneric omega values derived from the standardized loadings in Table 2 are about .84, .87, .83 and .81. The SEC alpha is at or below the derived value, which is consistent with alpha being a lower bound. The mean inter-item correlation was not printed, so the alpha bounds check was not run.
8. Bartlett's sphericity test, chi-square 4402.20 with df 351 and n = 265. The df equals 27 times 26 divided by 2, which matches 27 items. The statistic cannot be recomputed without the correlation matrix.
9. EFA variance: 40.25 + 13.84 + 9.56 + 7.66 = 71.31, matching the printed total.
10. Step 2 counts: the Figure 1 dimension counts sum to 48 (7 + 7 + 12 + 11 + 11), and the text's removal of three items leaves 45. The 23 items retained plus the four added items give 27, matching Step 3.

Rows near a rounding edge: the UWES derived value (0.0842) sits 0.0008 below the 0.085 edge, and the TSES derived value (0.0740) sits 0.0010 below the 0.075 edge at N = 321. At N = 313 the TSES value would be 0.0750, on the edge. The other rows sit at least 0.003 from an edge.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four Step 4 models, the printed two-decimal RMSEA values reproduce at both candidate sample sizes (313 and 321). For the TSES model, the printed value .07 reproduces at N = 321 (derived .0740) but not at N = 313 (derived .0750, which rounds to .08). Moving from N = 313 to N = 321 lowers each derived RMSEA by about 0.001, so the sample size used changes the outcome only for the TSES row. No printed value would need to change for the sealed rows to reproduce.

For the Model 2 chi-square ratio, the printed 3.85 would be reproduced only if the df were about 40 rather than 51, or if the chi-square were about 196. Neither alternative is stated in the text, so the single printed cell was not treated as a finding.

## Falsification Checks & Alternative Explanations

The RMSEA rows were checked against two candidate sample sizes, the 313 retained cases and the 321 recruited cases, because the text reports both. The result is the same for the Step 4 models at two decimals. The TSES row depends on the sample size, and the sealed row uses 321 as the stated Step 5 sample.

Alternative explanations for the discrepancies in items 1 to 7 above were not resolved. The Model 2 ratio could be a typo or a different df convention. The item-count gap could be an item removed in the text but not counted, or a count of one item that was retained. The canonical correlation mismatch could reflect a different sample for the canonical analysis, a listwise deletion that the text does not describe, or rounding of the printed canonical correlations. The paper does not state these choices, so none could be decided from the text.

No retraction or prior scrutiny was found. The scaffold carried no DOI or PMCID, and the Crossref and PubPeer checks were not run for this bundle.

## Limitations & Scope of Verdict

The verdict covers six recomputed RMSEA values. It does not cover the CFI, GFI or NFI values, the 90 percent confidence intervals for RMSEA, the Bartlett sphericity statistic, the canonical correlation tests, the factor correlations in Table 3, the zero-order correlations in Table 9, the alpha values beyond the derived omega comparison, or the item-level loadings. The extracted PDF text was the only source. The layout of the Table 3 factor correlation matrix is ambiguous in extraction, so it was not used. The raw data were not available. The verdict REPRODUCED_CLEAN means that the six sealed RMSEA rows are arithmetically consistent with their printed chi-square, degrees of freedom and sample size at two decimals. The kernel tolerance for these rows is 0.015, which is wider than the printed rounding, so these rows would not detect a small error. The discrepancies listed above were not counted and are not findings under the rules applied in this audit.
